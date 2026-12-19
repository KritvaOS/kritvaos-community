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

Checks, each reported as OK or DISCREPANCY:
  * the manifest itself: required fields, full 40-character SHAs, unique names and paths;
  * every gitlink in .gitmodules is either consumed by an integration-set component or listed as registration-only;
  * each gitlink matches the manifest (the integration-set commit, or the recorded registration-only commit);
  * every 40-character `ref:` in the Sense-to-Motion harness workflow is an integration-set commit;
  * with --sdk-provenance FILE (repeatable): every KritvaOS/kritva-sense entry of an SDK PROVENANCE.json names the
    integration-set Sense commit, tag and contract versions;
  * with --remote: each recorded tag resolves to exactly its commit, and no tag resolves to a SHA-only commit.

Report-only by default: discrepancies are printed and the exit status is 0. --enforce makes any discrepancy
exit 1. An unreadable or malformed manifest exits 2 in both modes. --print-pin NAME prints one component's
commit (used by the harness workflow). Nothing here changes a pin, a gitlink or a file.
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


def shape_problems(data):
    """Structural problems of the manifest, as messages; empty when it is well formed."""
    out = []
    if not isinstance(data, dict):
        return ["the manifest is not a JSON object"]
    for key in ("manifest_version", "decision", "integration_set", "registration_only", "toolchain_baseline"):
        if key not in data:
            out.append("missing %s" % key)
    iset = data.get("integration_set")
    comps = iset.get("components") if isinstance(iset, dict) else None
    if not isinstance(comps, list) or not comps:
        out.append("integration_set.components must be a non-empty list")
        comps = []
    names = set()
    for i, comp in enumerate(comps):
        where = "integration_set.components[%d]" % i
        if not isinstance(comp, dict):
            out.append("%s is not an object" % where)
            continue
        missing = COMPONENT_KEYS - comp.keys()
        if missing:
            out.append("%s missing %s" % (where, ", ".join(sorted(missing))))
        if not SHA_RE.match(str(comp.get("commit", ""))):
            out.append("%s commit is not a full 40-character SHA" % where)
        tag = comp.get("tag")
        if tag is not None and (not isinstance(tag, str) or not tag):
            out.append("%s tag must be a non-empty string or null" % where)
        name = comp.get("name")
        if name in names:
            out.append("%s duplicates the name %s" % (where, name))
        names.add(name)
    regs = data.get("registration_only")
    if not isinstance(regs, list):
        out.append("registration_only must be a list")
        regs = []
    paths = set()
    for i, reg in enumerate(regs):
        where = "registration_only[%d]" % i
        if not isinstance(reg, dict):
            out.append("%s is not an object" % where)
            continue
        missing = REGISTRATION_KEYS - reg.keys()
        if missing:
            out.append("%s missing %s" % (where, ", ".join(sorted(missing))))
        if not SHA_RE.match(str(reg.get("recorded_gitlink", ""))):
            out.append("%s recorded_gitlink is not a full 40-character SHA" % where)
        if reg.get("path") in paths:
            out.append("%s duplicates the path %s" % (where, reg.get("path")))
        paths.add(reg.get("path"))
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
    """(ok, discrepancy) messages for .gitmodules and every gitlink."""
    ok, bad = [], []
    consumed = {}
    for comp in components(manifest):
        for p in gitlink_paths(comp):
            consumed[p] = comp
    registered = {r["path"]: r for r in manifest["registration_only"]}
    for p in sorted(set(consumed) & set(registered)):
        bad.append("gitlink %s is both in the integration set and registration-only" % p)
    for p in gitmodule_paths(root):
        if p not in consumed and p not in registered:
            bad.append("gitlink %s is in .gitmodules but not in the manifest" % p)
    for p, comp in sorted(consumed.items()):
        got = gitlink_commit(root, p)
        if got is None:
            bad.append("gitlink %s (integration set %s) is not present at HEAD" % (p, comp["name"]))
        elif got != comp["commit"]:
            bad.append("gitlink %s is %s, the integration set pins %s" % (p, got, comp["commit"]))
        else:
            ok.append("gitlink %s matches the integration set (%s)" % (p, got[:12]))
    for p, reg in sorted(registered.items()):
        got = gitlink_commit(root, p)
        if got is None:
            bad.append("registration-only gitlink %s is not present at HEAD" % p)
        elif got != reg["recorded_gitlink"]:
            bad.append("registration-only gitlink %s is %s, the manifest records %s" % (p, got, reg["recorded_gitlink"]))
        else:
            ok.append("registration-only gitlink %s matches its recorded commit (%s)" % (p, got[:12]))
    return ok, bad


def check_workflow_refs(root, manifest, workflow=HARNESS_WORKFLOW):
    """Every literal 40-character `ref:` in the harness workflow must be an integration-set commit."""
    path = Path(root) / workflow
    if not path.is_file():
        return [], ["%s is missing" % workflow]
    pins = {c["commit"]: c["name"] for c in components(manifest)}
    ok, bad = [], []
    refs = re.findall(r"^\s*ref:\s*['\"]?([0-9a-f]{40})['\"]?\s*$", path.read_text(encoding="utf-8"), flags=re.M)
    for ref in refs:
        if ref in pins:
            ok.append("%s ref %s is the integration-set %s pin" % (workflow, ref[:12], pins[ref]))
        else:
            bad.append("%s ref %s is not an integration-set commit" % (workflow, ref))
    if not refs:
        ok.append("%s has no literal commit refs (it reads the manifest)" % workflow)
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
    """Each recorded tag resolves to exactly its commit; a SHA-only commit has no exact tag."""
    ok, bad = [], []
    for comp in components(manifest):
        tags = lister(comp["repository"])
        if tags is None:
            bad.append("%s: cannot list the tags of %s" % (comp["name"], comp["repository"]))
            continue
        exact = sorted(t for t, sha in tags.items() if sha == comp["commit"])
        if comp["tag"] is None:
            if exact:
                bad.append("%s: SHA-only, but tag(s) %s resolve to exactly %s" % (comp["name"], ", ".join(exact), comp["commit"]))
            else:
                ok.append("%s: SHA-only, and no tag resolves to %s" % (comp["name"], comp["commit"][:12]))
        elif comp["tag"] not in tags:
            bad.append("%s: tag %s does not exist in %s" % (comp["name"], comp["tag"], comp["repository"]))
        elif tags[comp["tag"]] != comp["commit"]:
            bad.append("%s: tag %s resolves to %s, not the pinned %s" % (comp["name"], comp["tag"], tags[comp["tag"]], comp["commit"]))
        else:
            ok.append("%s: tag %s resolves to exactly %s" % (comp["name"], comp["tag"], comp["commit"][:12]))
    return ok, bad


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
    ok, bad = [], []
    for o, b in (check_gitlinks(args.root, manifest), check_workflow_refs(args.root, manifest)):
        ok += o
        bad += b
    for path in args.sdk_provenance:
        o, b = check_sdk_provenance(manifest, path)
        ok += o
        bad += b
    if args.remote:
        o, b = check_tags(manifest)
        ok += o
        bad += b
    for line in ok:
        print("OK          %s" % line)
    for line in bad:
        print("DISCREPANCY %s" % line)
    mode = "enforced" if args.enforce else "report-only"
    print("integration manifest %s: %d OK, %d discrepancies (%s)"
          % (manifest["integration_set"]["id"], len(ok), len(bad), mode))
    return 1 if (bad and args.enforce) else 0


if __name__ == "__main__":
    sys.exit(main())
