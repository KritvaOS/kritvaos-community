#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : check_integration_manifest.py
# Description : Check the integration manifest against the gitlinks and pins
#
# Component   : Infrastructure
# Module      : Integration Manifest
# Layer       : Development Infrastructure
#
# Requirements: Python 3 standard library only; kritva-program D-235
# API         : N/A
#
# Author      : KritvaOS
# Created     : 19-12-2026
#==============================================================================
"""Check integration/manifest.json (kritva-program D-235) against what this repository actually pins.

Checks, each reported as OK, DISCREPANCY or NOTE:
  * the manifest itself, with the rules of integration/manifest.schema.json: required and unexpected keys, full
    40-character SHAs, KritvaOS repository names, consumer kinds, and no duplicate name, repository, gitlink path
    or registration;
  * every gitlink in .gitmodules is either an integration-set gitlink or registration-only, and each
    integration-set gitlink is registered and at its pinned commit;
  * the Sense-to-Motion harness: each KritvaOS checkout in its workflow uses its component's manifest pin
    (`${{ steps.pins.outputs.NAME }}` from --print-pin NAME, or the literal integration-set commit), every
    --print-pin names a component, and pins.py reads the manifest and holds no literal commit;
  * with --sdk-provenance FILE (repeatable): every KritvaOS/kritva-sense entry of an SDK PROVENANCE.json names the
    integration-set Sense commit, tag and contract versions;
  * with --remote: each recorded tag exists and resolves to exactly its commit (read with git ls-remote; nothing
    is fetched or installed).

Registration-only gitlinks are exempt from enforcement (D-235 decision 5): a moved or missing one is a NOTE.
So is a tag that now resolves exactly to a commit the manifest records as SHA-only: the pin still agrees.

Report-only by default: discrepancies are printed and the exit status is 0. --enforce makes any discrepancy
exit 1; notes never fail. An unreadable or malformed manifest exits 2 in both modes. --print-pin NAME prints one
component's commit (used by the harness workflow). Nothing here changes a pin, a gitlink or a file.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MANIFEST = "integration/manifest.json"
HARNESS_WORKFLOW = ".github/workflows/sense-motion-harness.yml"
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
COMPONENT_KEYS = {"name", "repository", "commit", "tag", "consumed_as", "contracts", "approvals", "evidence"}
REGISTRATION_KEYS = {"path", "repository", "recorded_gitlink"}
TOP_KEYS = {"_note", "manifest_version", "decision", "integration_set", "registration_only", "registration_only_note",
            "toolchain_baseline"}
SET_KEYS = {"id", "approved_by", "approved_on", "decision", "components"}
KINDS = {"gitlink", "cmake", "harness", "provenance"}
NAME_RE = re.compile(r"^[a-z][a-z0-9-]*$")
REPO_RE = re.compile(r"^KritvaOS/[A-Za-z0-9._-]+$")
PINS_MODULE = "tests/python/sense_motion/pins.py"
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
SET_ID_RE = re.compile(r"^IS-[0-9]{3}$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


class ManifestError(Exception):
    """The manifest cannot be read or does not have the required shape."""


def load_manifest(root):
    """The manifest as a dict; raises ManifestError when it is missing, not JSON or malformed."""
    path = Path(root) / MANIFEST
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ManifestError("%s: cannot read (%s)" % (MANIFEST, exc)) from exc
    except ValueError as exc:
        raise ManifestError("%s: not valid JSON (%s)" % (MANIFEST, exc)) from exc
    problems = shape_problems(data)
    if problems:
        raise ManifestError("; ".join(problems))
    return data


def unexpected(obj, allowed, where):
    extra = sorted(str(k) for k in set(obj) - set(allowed))
    return ["%s has unexpected key(s) %s" % (where, ", ".join(extra))] if extra else []


def is_str(value, nonempty=False):
    return isinstance(value, str) and (bool(value) or not nonempty)


def check_str(obj, key, where, out, required=True, nonempty=False, pattern=None, what=None):
    """Append a problem when obj[key] is not a string of the required form; a missing optional key is fine."""
    if key not in obj:
        if required:
            out.append("%s missing %s" % (where, key))
        return
    value = obj[key]
    if not is_str(value, nonempty) or (pattern is not None and not pattern.fullmatch(value)):
        out.append("%s %s must be %s" % (where, key, what or ("a non-empty string" if nonempty else "a string")))


def check_str_list(obj, key, where, out):
    """obj[key], when present, must be a list of strings."""
    if key in obj and (not isinstance(obj[key], list) or not all(isinstance(v, str) for v in obj[key])):
        out.append("%s %s must be a list of strings" % (where, key))


def shape_problems(data):
    """Structural problems of the manifest, as messages; empty when it is well formed.

    The same rules as integration/manifest.schema.json, without needing jsonschema: required and unexpected keys,
    the type and form of every field, full SHAs, repository names, consumer kinds, and duplicate names, repositories,
    gitlink paths and registrations. Every value's type is checked before it is used, so a malformed manifest
    gives messages (exit 2), never a traceback.
    """
    out = []
    if not isinstance(data, dict):
        return ["the manifest is not a JSON object"]
    out += unexpected(data, TOP_KEYS, "the manifest")
    check_str(data, "_note", "the manifest", out, required=False)
    check_str(data, "registration_only_note", "the manifest", out, required=False)
    check_str(data, "manifest_version", "the manifest", out, pattern=SEMVER_RE, what="MAJOR.MINOR.PATCH")
    check_str(data, "decision", "the manifest", out, nonempty=True)
    if "toolchain_baseline" not in data:
        out.append("missing toolchain_baseline")
    elif not isinstance(data["toolchain_baseline"], dict):
        out.append("toolchain_baseline must be an object")

    iset = data.get("integration_set")
    comps = []
    if "integration_set" not in data:
        out.append("missing integration_set")
    elif not isinstance(iset, dict):
        out.append("integration_set must be an object")
    else:
        out += unexpected(iset, SET_KEYS, "integration_set")
        check_str(iset, "id", "integration_set", out, pattern=SET_ID_RE, what="IS-NNN")
        check_str(iset, "approved_by", "integration_set", out, nonempty=True)
        check_str(iset, "approved_on", "integration_set", out, pattern=DATE_RE, what="a YYYY-MM-DD date")
        check_str(iset, "decision", "integration_set", out, nonempty=True)
        comps = iset.get("components")
        if not isinstance(comps, list) or not comps:
            out.append("integration_set.components must be a non-empty list")
            comps = []

    names, repos, links = set(), set(), set()
    for i, comp in enumerate(comps):
        where = "integration_set.components[%d]" % i
        if not isinstance(comp, dict):
            out.append("%s is not an object" % where)
            continue
        out += unexpected(comp, COMPONENT_KEYS | {"tag_note"}, where)
        check_str(comp, "name", where, out, pattern=NAME_RE, what="a lower-case name")
        check_str(comp, "repository", where, out, pattern=REPO_RE, what="KritvaOS/<name>")
        check_str(comp, "commit", where, out, pattern=SHA_RE, what="a full 40-character SHA")
        if "tag" not in comp:
            out.append("%s missing tag" % where)
        elif comp["tag"] is not None and not is_str(comp["tag"], nonempty=True):
            out.append("%s tag must be a non-empty string or null" % where)
        check_str(comp, "tag_note", where, out, required=False)
        check_str(comp, "evidence", where, out)
        name, repo = comp.get("name"), comp.get("repository")
        if is_str(name):
            if name in names:
                out.append("%s duplicates the name %s" % (where, name))
            names.add(name)
        if is_str(repo):
            if repo in repos:
                out.append("%s duplicates the repository %s" % (where, repo))
            repos.add(repo)
        uses = comp.get("consumed_as")
        if "consumed_as" not in comp:
            out.append("%s missing consumed_as" % where)
            uses = []
        elif not isinstance(uses, list) or not uses:
            out.append("%s consumed_as must be a non-empty list" % where)
            uses = []
        for j, use in enumerate(uses):
            w = "%s.consumed_as[%d]" % (where, j)
            if not isinstance(use, dict):
                out.append("%s is not an object" % w)
                continue
            out += unexpected(use, {"kind", "path", "detail"}, w)
            kind = use.get("kind")
            if not is_str(kind) or kind not in KINDS:
                out.append("%s kind must be one of %s" % (w, ", ".join(sorted(KINDS))))
            check_str(use, "path", w, out, nonempty=True)
            check_str(use, "detail", w, out, required=False)
            if kind == "gitlink" and is_str(use.get("path"), nonempty=True):
                if use["path"] in links:
                    out.append("%s duplicates the gitlink path %s" % (w, use["path"]))
                links.add(use["path"])
        if "contracts" not in comp:
            out.append("%s missing contracts" % where)
        elif not isinstance(comp["contracts"], list):
            out.append("%s contracts must be a list" % where)
        else:
            for j, con in enumerate(comp["contracts"]):
                w = "%s.contracts[%d]" % (where, j)
                if not isinstance(con, dict):
                    out.append("%s is not an object" % w)
                    continue
                out += unexpected(con, {"name", "version", "note"}, w)
                check_str(con, "name", w, out)
                check_str(con, "version", w, out)
                check_str(con, "note", w, out, required=False)
        if "approvals" not in comp:
            out.append("%s missing approvals" % where)
        else:
            check_str_list(comp, "approvals", where, out)

    regs = data.get("registration_only")
    if "registration_only" not in data:
        out.append("missing registration_only")
        regs = []
    elif not isinstance(regs, list):
        out.append("registration_only must be a list")
        regs = []
    paths = set()
    for i, reg in enumerate(regs):
        where = "registration_only[%d]" % i
        if not isinstance(reg, dict):
            out.append("%s is not an object" % where)
            continue
        out += unexpected(reg, REGISTRATION_KEYS, where)
        check_str(reg, "path", where, out, nonempty=True)
        check_str(reg, "repository", where, out, pattern=REPO_RE, what="KritvaOS/<name>")
        check_str(reg, "recorded_gitlink", where, out, pattern=SHA_RE, what="a full 40-character SHA")
        path = reg.get("path")
        if is_str(path, nonempty=True):
            if path in paths:
                out.append("%s duplicates the path %s" % (where, path))
            if path in links:
                out.append("%s path %s is also an integration-set gitlink" % (where, path))
            paths.add(path)
    return out


def components(manifest):
    return manifest["integration_set"]["components"]


def component(manifest, name):
    for comp in components(manifest):
        if comp["name"] == name:
            return comp
    return None


def gitlink_paths(comp):
    return [c["path"] for c in comp.get("consumed_as", []) if c.get("kind") == "gitlink"]


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)


def gitmodule_paths(root):
    """Paths registered in .gitmodules, in file order."""
    path = Path(root) / ".gitmodules"
    if not path.is_file():
        return []
    return re.findall(r"^\s*path\s*=\s*(\S+)\s*$", path.read_text(encoding="utf-8"), flags=re.M)


def gitlink_commit(root, path):
    """The commit recorded for gitlink `path` at HEAD, or None when HEAD has no gitlink there."""
    out = git(root, "ls-tree", "HEAD", "--", path)
    parts = out.stdout.split()
    if out.returncode != 0 or len(parts) < 3 or parts[0] != "160000":
        return None
    return parts[2]


def check_gitlinks(root, manifest):
    """(ok, discrepancies, notes) for .gitmodules and every gitlink.

    Integration-set gitlinks are enforced. Registration-only gitlinks are exempt (D-235 decision 5): a moved or
    missing one is a note, never a discrepancy, in either mode. A gitlink the manifest does not list at all is a
    discrepancy, because it is neither approved nor registered.
    """
    ok, bad, notes = [], [], []
    consumed = {}
    for comp in components(manifest):
        for p in gitlink_paths(comp):
            consumed[p] = comp
    registered = {r["path"]: r for r in manifest["registration_only"]}
    modules = gitmodule_paths(root)
    for p in modules:
        if p not in consumed and p not in registered:
            bad.append("gitlink %s is in .gitmodules but not in the manifest" % p)
    for p, comp in sorted(consumed.items()):
        got = gitlink_commit(root, p)
        if p not in modules:
            bad.append("gitlink %s (integration set %s) is not registered in .gitmodules" % (p, comp["name"]))
        if got is None:
            bad.append("gitlink %s (integration set %s) is not present at HEAD" % (p, comp["name"]))
        elif got != comp["commit"]:
            bad.append("gitlink %s is %s, the integration set pins %s" % (p, got, comp["commit"]))
        else:
            ok.append("gitlink %s matches the integration set (%s)" % (p, got[:12]))
    for p, reg in sorted(registered.items()):
        got = gitlink_commit(root, p)
        if got is None:
            notes.append("registration-only gitlink %s is not present at HEAD (exempt from enforcement)" % p)
        elif got != reg["recorded_gitlink"]:
            notes.append("registration-only gitlink %s is %s, the manifest records %s (exempt from enforcement)"
                         % (p, got, reg["recorded_gitlink"]))
        else:
            ok.append("registration-only gitlink %s matches its recorded commit (%s)" % (p, got[:12]))
    return ok, bad, notes


def check_harness(root, manifest, workflow=HARNESS_WORKFLOW, pins_module=PINS_MODULE):
    """The Sense-to-Motion harness takes its pins from the manifest.

    In the workflow, every checkout of a KritvaOS repository must use the manifest pin of that repository's
    component, either through `${{ steps.pins.outputs.NAME }}` (filled by --print-pin NAME) or as a literal
    integration-set commit; every --print-pin NAME must name an integration-set component. pins.py must read the
    manifest and hold no literal commit.
    """
    ok, bad = [], []
    path = Path(root) / workflow
    if not path.is_file():
        return [], ["%s is missing" % workflow]
    text = path.read_text(encoding="utf-8")
    by_name = {c["name"]: c for c in components(manifest)}
    by_commit = {c["commit"]: c for c in components(manifest)}
    printed = re.findall(r"--print-pin\s+([a-z][a-z0-9-]*)", text)
    for name in printed:
        if name not in by_name:
            bad.append("%s reads the pin %s, which the integration set does not have" % (workflow, name))
    checkouts = re.findall(r"repository:\s*['\"]?(KritvaOS/[A-Za-z0-9._-]+)['\"]?\s*\n((?:\s+[a-z-]+:.*\n?)*)", text)
    if not checkouts:
        bad.append("%s checks out no KritvaOS repository" % workflow)
    for repo, rest in checkouts:
        comp = next((c for c in components(manifest) if c["repository"] == repo), None)
        m = re.search(r"^\s*ref:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", rest, flags=re.M)
        ref = m.group(1).strip() if m else None
        if comp is None:
            bad.append("%s checks out %s, which is not in the integration set" % (workflow, repo))
        elif ref is None:
            bad.append("%s checks out %s with no ref (it would follow the default branch)" % (workflow, repo))
        elif SHA_RE.match(ref):
            if by_commit.get(ref) is comp:
                ok.append("%s checks out %s at its integration-set commit %s" % (workflow, repo, ref[:12]))
            else:
                bad.append("%s checks out %s at %s, the integration set pins %s" % (workflow, repo, ref, comp["commit"]))
        else:
            out = re.fullmatch(r"\$\{\{\s*steps\.pins\.outputs\.([a-z][a-z0-9-]*)\s*\}\}", ref)
            if out and out.group(1) == comp["name"] and comp["name"] in printed:
                ok.append("%s checks out %s at the manifest pin %s (%s)" % (workflow, repo, comp["name"], comp["commit"][:12]))
            else:
                bad.append("%s checks out %s at %s, not at the manifest pin of %s" % (workflow, repo, ref, comp["name"]))
    pins = Path(root) / pins_module
    if not pins.is_file():
        bad.append("%s is missing" % pins_module)
    else:
        src = pins.read_text(encoding="utf-8")
        literals = re.findall(r"\b[0-9a-f]{40}\b", src)
        if literals:
            bad.append("%s holds literal commit(s) %s instead of reading the manifest" % (pins_module, ", ".join(literals)))
        elif "manifest_pin(" not in src:
            bad.append("%s does not read its pins from the manifest" % pins_module)
        else:
            ok.append("%s reads its pins from the manifest" % pins_module)
    return ok, bad


def check_sdk_provenance(manifest, provenance_path):
    """Every KritvaOS/kritva-sense entry of the SDK provenance must name the integration-set Sense pin."""
    sense = next((c for c in components(manifest) if c["repository"] == "KritvaOS/kritva-sense"), None)
    if sense is None:
        return [], ["the integration set has no KritvaOS/kritva-sense component to check the SDK provenance against"]
    try:
        prov = json.loads(Path(provenance_path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [], ["SDK provenance %s cannot be read (%s)" % (provenance_path, exc)]
    versions = {c["version"] for c in sense.get("contracts", [])}
    ok, bad = [], []
    entries = [f for f in prov.get("files", []) if f.get("upstream_repo") == "KritvaOS/kritva-sense"]
    if not entries:
        bad.append("SDK provenance has no KritvaOS/kritva-sense entries")
    for f in entries:
        name = f.get("file")
        problems = []
        if f.get("commit") != sense["commit"]:
            problems.append("commit %s, the integration set pins %s" % (f.get("commit"), sense["commit"]))
        if f.get("tag") != sense["tag"]:
            problems.append("tag %s, the integration set records %s" % (f.get("tag"), sense["tag"]))
        if versions and f.get("contract_version") not in versions:
            problems.append("contract version %s is not one the integration set records" % f.get("contract_version"))
        if problems:
            bad.append("SDK provenance %s: %s" % (name, "; ".join(problems)))
        else:
            ok.append("SDK provenance %s matches the integration-set Sense pin" % name)
    return ok, bad


def remote_tags(repository):
    """{tag: peeled commit} for one GitHub repository, or None when it cannot be read."""
    out = subprocess.run(["git", "ls-remote", "--tags", "https://github.com/%s" % repository],
                         capture_output=True, text=True)
    if out.returncode != 0:
        return None
    direct, peeled = {}, {}
    for line in out.stdout.splitlines():
        sha, ref = line.split("\t", 1)
        name = ref[len("refs/tags/"):]
        if name.endswith("^{}"):
            peeled[name[:-3]] = sha
        else:
            direct[name] = sha
    return {t: peeled.get(t, sha) for t, sha in direct.items()}


def check_tags(manifest, lister=remote_tags):
    """(ok, discrepancies, notes): each recorded tag exists and resolves to exactly its commit.

    A tag that resolves exactly to a SHA-only commit is a note: the manifest may then record it (an Owner-approved
    manifest change), but the pin itself still agrees.
    """
    ok, bad, notes = [], [], []
    for comp in components(manifest):
        tags = lister(comp["repository"])
        if tags is None:
            bad.append("%s: cannot list the tags of %s" % (comp["name"], comp["repository"]))
            continue
        exact = sorted(t for t, sha in tags.items() if sha == comp["commit"])
        if comp["tag"] is None:
            if exact:
                notes.append("%s: SHA-only, but tag(s) %s now resolve to exactly %s; the manifest may record it"
                             % (comp["name"], ", ".join(exact), comp["commit"]))
            else:
                ok.append("%s: SHA-only, and no tag resolves to %s" % (comp["name"], comp["commit"][:12]))
        elif comp["tag"] not in tags:
            bad.append("%s: tag %s does not exist in %s" % (comp["name"], comp["tag"], comp["repository"]))
        elif tags[comp["tag"]] != comp["commit"]:
            bad.append("%s: tag %s resolves to %s, not the pinned %s" % (comp["name"], comp["tag"], tags[comp["tag"]], comp["commit"]))
        else:
            ok.append("%s: tag %s resolves to exactly %s" % (comp["name"], comp["tag"], comp["commit"][:12]))
    return ok, bad, notes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=str(REPO), help="repository root (default: this repository)")
    parser.add_argument("--sdk-provenance", metavar="FILE", action="append", default=[],
                        help="a kritva-sdk PROVENANCE.json (repeatable), e.g. src/kritva_sdk/_schemas/sense/PROVENANCE.json")
    parser.add_argument("--remote", action="store_true", help="also check the recorded tags against GitHub")
    parser.add_argument("--enforce", action="store_true", help="exit 1 on any discrepancy (default: report only)")
    parser.add_argument("--print-pin", metavar="NAME", help="print the commit of one integration-set component and exit")
    args = parser.parse_args(argv)
    try:
        manifest = load_manifest(args.root)
    except ManifestError as exc:
        print("ERROR %s" % exc)
        return 2
    if args.print_pin:
        comp = component(manifest, args.print_pin)
        if comp is None:
            print("ERROR no integration-set component named %s" % args.print_pin)
            return 2
        print(comp["commit"])
        return 0
    ok, bad, notes = check_gitlinks(args.root, manifest)
    o, b = check_harness(args.root, manifest)
    ok += o
    bad += b
    for path in args.sdk_provenance:
        o, b = check_sdk_provenance(manifest, path)
        ok += o
        bad += b
    if args.remote:
        o, b, n = check_tags(manifest)
        ok += o
        bad += b
        notes += n
    for line in ok:
        print("OK          %s" % line)
    for line in notes:
        print("NOTE        %s" % line)
    for line in bad:
        print("DISCREPANCY %s" % line)
    mode = "enforced" if args.enforce else "report-only"
    print("integration manifest %s: %d OK, %d discrepancies, %d notes (%s)"
          % (manifest["integration_set"]["id"], len(ok), len(bad), len(notes), mode))
    return 1 if (bad and args.enforce) else 0


if __name__ == "__main__":
    sys.exit(main())
