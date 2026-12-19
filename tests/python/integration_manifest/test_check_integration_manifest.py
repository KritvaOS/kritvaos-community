#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_check_integration_manifest.py
# Description : Tests of the integration manifest checker
#
# Component   : Test
# Module      : Integration Manifest
# Layer       : Test
#
# Requirements: Python 3 standard library only (jsonschema optional); kritva-program D-235
# API         : N/A
#
# Author      : KritvaOS
# Created     : 19-12-2026
#==============================================================================
"""Tests of scripts/check_integration_manifest.py against the committed manifest and scratch repositories."""
import contextlib
import copy
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "tests" / "python" / "sense_motion"))
import check_integration_manifest as cim  # noqa: E402

SHA_A = "a" * 40
SHA_B = "b" * 40
SHA_C = "c" * 40


def manifest(core=SHA_A, sense=SHA_B, reg=SHA_C):
    return {
        "manifest_version": "1.0.0",
        "decision": "test",
        "integration_set": {
            "id": "IS-001", "approved_by": "t", "approved_on": "2026-12-19", "decision": "test",
            "components": [
                {"name": "core", "repository": "KritvaOS/kritva-core", "commit": core, "tag": None,
                 "consumed_as": [{"kind": "gitlink", "path": "core"}], "contracts": [], "approvals": [], "evidence": "t"},
                {"name": "sense", "repository": "KritvaOS/kritva-sense", "commit": sense, "tag": "v0.2.0",
                 "consumed_as": [{"kind": "harness", "path": "x"}],
                 "contracts": [{"name": "Sense contract", "version": "0.1.0"}], "approvals": [], "evidence": "t"},
            ],
        },
        "registration_only": [{"path": "mind", "repository": "KritvaOS/kritva-mind", "recorded_gitlink": reg}],
        "toolchain_baseline": {},
    }


HARNESS = """steps:
  - id: pins
    run: |
      echo "sense=$(python3 scripts/check_integration_manifest.py --print-pin sense)" >> "$GITHUB_OUTPUT"
  - uses: actions/checkout@x
    with:
      repository: KritvaOS/kritva-sense
      ref: ${{ steps.pins.outputs.sense }}
      path: _pinned/sense
"""
PINS_PY = 'SENSE_SHA = manifest_pin("sense")\n'


def git(root, *args):
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def scratch_repo(d, gitlinks, data, workflow=None, pins_py=None):
    """A git repository with the given gitlinks committed, a manifest, a harness workflow and pins.py."""
    root = Path(d)
    git(root, "init", "-q")
    lines = []
    for path, sha in gitlinks.items():
        lines += ['[submodule "%s"]' % path, "\tpath = %s" % path, "\turl = https://example.invalid/%s" % path]
        git(root, "update-index", "--add", "--cacheinfo", "160000,%s,%s" % (sha, path))
    (root / ".gitmodules").write_text("\n".join(lines) + "\n")
    (root / "integration").mkdir()
    (root / "integration" / "manifest.json").write_text(json.dumps(data))
    (root / ".github" / "workflows").mkdir(parents=True)
    (root / ".github" / "workflows" / "sense-motion-harness.yml").write_text(workflow or HARNESS)
    (root / "tests" / "python" / "sense_motion").mkdir(parents=True)
    (root / "tests" / "python" / "sense_motion" / "pins.py").write_text(pins_py or PINS_PY)
    git(root, "add", ".gitmodules", "integration", ".github", "tests")
    git(root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "t")
    return root


def run_main(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = cim.main(list(argv))
    return rc, out.getvalue()


class CommittedManifest(unittest.TestCase):
    def test_loads_and_has_no_discrepancy_in_this_repository(self):
        rc, out = run_main("--root", str(REPO))
        self.assertEqual(rc, 0, out)
        self.assertIn("0 discrepancies", out)

    def test_first_integration_set_is_the_approved_one(self):
        m = cim.load_manifest(REPO)
        got = {c["name"]: (c["commit"], c["tag"]) for c in m["integration_set"]["components"]}
        self.assertEqual(got, {
            "core": ("e437d810add62ae68fe0cf7e1633867d2b1957ab", None),
            "sense": ("543f5743d6ffd8fa1ed1ee5fdbf8295ae6a69a77", "v0.2.0"),
            "motion": ("4e072fd085d60cee6ef9361a64cbc716fa709db9", "v0.1.0"),
        })
        self.assertEqual(sorted(r["path"] for r in m["registration_only"]),
                         ["mind", "motion", "sdk", "sense", "sim", "skill"])

    def test_harness_reads_its_pins_from_the_manifest(self):
        import pins
        m = cim.load_manifest(REPO)
        self.assertEqual(pins.SENSE_SHA, cim.component(m, "sense")["commit"])
        self.assertEqual(pins.MOTION_SHA, cim.component(m, "motion")["commit"])

    def test_print_pin(self):
        rc, out = run_main("--root", str(REPO), "--print-pin", "motion")
        self.assertEqual((rc, out.strip()), (0, "4e072fd085d60cee6ef9361a64cbc716fa709db9"))

    def test_schema_accepts_the_manifest(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        schema = json.loads((REPO / "integration" / "manifest.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(json.loads((REPO / "integration" / "manifest.json").read_text()))


class Gitlinks(unittest.TestCase):
    def test_all_agree(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest())
            ok, bad, notes = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertEqual((bad, notes), ([], []))
            self.assertEqual(len(ok), 2)

    def test_integration_gitlink_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_B, "mind": SHA_C}, manifest())
            _, bad, _ = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("gitlink core is" in b for b in bad), bad)

    def test_registration_only_gitlink_moved_is_exempt(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_B}, manifest())
            _, bad, notes = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertEqual(bad, [])
            self.assertTrue(any("registration-only gitlink mind is" in n for n in notes), notes)
            rc, out = run_main("--root", str(root), "--enforce")
            self.assertEqual(rc, 0, out)
            self.assertIn("NOTE", out)

    def test_registration_only_gitlink_missing_is_exempt(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A}, manifest())
            _, bad, notes = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertEqual(bad, [])
            self.assertEqual(len(notes), 1)

    def test_integration_gitlink_missing(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"mind": SHA_C}, manifest())
            _, bad, _ = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("core" in b and "not" in b for b in bad), bad)

    def test_unlisted_submodule(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C, "extra": SHA_A}, manifest())
            _, bad, _ = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("extra is in .gitmodules but not in the manifest" in b for b in bad), bad)


class Harness(unittest.TestCase):
    def check(self, workflow=None, pins_py=None):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest(), workflow, pins_py)
            return cim.check_harness(root, cim.load_manifest(root))

    def test_reads_the_manifest(self):
        ok, bad = self.check()
        self.assertEqual(bad, [])
        self.assertEqual(len(ok), 2)

    def test_literal_integration_commit_passes(self):
        ok, bad = self.check(HARNESS.replace("${{ steps.pins.outputs.sense }}", SHA_B))
        self.assertEqual(bad, [])

    def test_mismatched_literal_pin_fails(self):
        _, bad = self.check(HARNESS.replace("${{ steps.pins.outputs.sense }}", SHA_C))
        self.assertTrue(any("the integration set pins " + SHA_B in b for b in bad), bad)

    def test_other_component_output_fails(self):
        _, bad = self.check(HARNESS.replace("--print-pin sense", "--print-pin core").replace("outputs.sense", "outputs.core"))
        self.assertTrue(any("not at the manifest pin of sense" in b for b in bad), bad)

    def test_pin_missing_from_the_manifest_fails(self):
        _, bad = self.check(HARNESS.replace("--print-pin sense", "--print-pin motion").replace("outputs.sense", "outputs.motion"))
        self.assertTrue(any("reads the pin motion" in b for b in bad), bad)

    def test_checkout_without_ref_fails(self):
        _, bad = self.check(HARNESS.replace("      ref: ${{ steps.pins.outputs.sense }}\n", ""))
        self.assertTrue(any("with no ref" in b for b in bad), bad)

    def test_repository_not_in_the_set_fails(self):
        _, bad = self.check(HARNESS.replace("KritvaOS/kritva-sense", "KritvaOS/kritva-sim"))
        self.assertTrue(any("not in the integration set" in b for b in bad), bad)

    def test_literal_in_pins_py_fails(self):
        _, bad = self.check(pins_py='SENSE_SHA = "%s"\n' % SHA_B)
        self.assertTrue(any("literal commit" in b for b in bad), bad)


class SdkProvenance(unittest.TestCase):
    def prov(self, d, **over):
        entry = {"file": "f", "upstream_repo": "KritvaOS/kritva-sense", "commit": SHA_B, "tag": "v0.2.0",
                 "contract_version": "0.1.0"}
        entry.update(over)
        p = Path(d) / "PROVENANCE.json"
        p.write_text(json.dumps({"files": [entry]}))
        return p

    def test_matches(self):
        with tempfile.TemporaryDirectory() as d:
            ok, bad = cim.check_sdk_provenance(manifest(), self.prov(d))
            self.assertEqual((len(ok), bad), (1, []))

    def test_other_commit_tag_and_version(self):
        with tempfile.TemporaryDirectory() as d:
            _, bad = cim.check_sdk_provenance(manifest(), self.prov(d, commit=SHA_A, tag="v0.3.0", contract_version="0.2.0"))
            self.assertEqual(len(bad), 1)
            for word in ("commit", "tag", "contract version"):
                self.assertIn(word, bad[0])


class Tags(unittest.TestCase):
    def test_exact_tag_and_sha_only(self):
        tags = {"KritvaOS/kritva-core": {"v0.1.0": SHA_C}, "KritvaOS/kritva-sense": {"v0.2.0": SHA_B}}
        ok, bad, notes = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual((len(ok), bad, notes), (2, [], []))

    def test_recorded_tag_on_another_commit_fails(self):
        tags = {"KritvaOS/kritva-core": {}, "KritvaOS/kritva-sense": {"v0.2.0": SHA_C}}
        _, bad, _ = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual(len(bad), 1)
        self.assertIn("resolves to " + SHA_C, bad[0])

    def test_recorded_tag_missing_fails(self):
        tags = {"KritvaOS/kritva-core": {}, "KritvaOS/kritva-sense": {}}
        _, bad, _ = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual(len(bad), 1)
        self.assertIn("does not exist", bad[0])

    def test_new_exact_tag_on_a_sha_only_commit_is_a_note(self):
        tags = {"KritvaOS/kritva-core": {"v9": SHA_A}, "KritvaOS/kritva-sense": {"v0.2.0": SHA_B}}
        _, bad, notes = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual(bad, [])
        self.assertIn("SHA-only, but tag(s) v9", notes[0])

    def test_tag_mismatch_fails_under_enforce(self):
        saved = cim.remote_tags
        cim.check_tags.__defaults__ = ({"KritvaOS/kritva-core": {}, "KritvaOS/kritva-sense": {"v0.2.0": SHA_C}}.get,)
        try:
            with tempfile.TemporaryDirectory() as d:
                root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest())
                self.assertEqual(run_main("--root", str(root), "--remote")[0], 0)
                self.assertEqual(run_main("--root", str(root), "--remote", "--enforce")[0], 1)
        finally:
            cim.check_tags.__defaults__ = (saved,)

    def test_unreadable_repository(self):
        _, bad, _ = cim.check_tags(manifest(), lister=lambda repo: None)
        self.assertEqual(len(bad), 2)


class Shape(unittest.TestCase):
    def problems(self, edit):
        data = copy.deepcopy(manifest())
        edit(data)
        return cim.shape_problems(data)

    def test_valid(self):
        self.assertEqual(self.problems(lambda m: None), [])

    def test_short_sha(self):
        p = self.problems(lambda m: m["integration_set"]["components"][1].update(commit=SHA_B[:12]))
        self.assertTrue(any("full 40-character SHA" in x for x in p), p)

    def test_missing_entry_field(self):
        p = self.problems(lambda m: m["integration_set"]["components"][1].pop("commit"))
        self.assertTrue(any("missing commit" in x for x in p), p)

    def test_unexpected_keys(self):
        p = self.problems(lambda m: (m.update(extra=1), m["integration_set"]["components"][0].update(pin="x")))
        self.assertEqual(sum("unexpected key" in x for x in p), 2, p)

    def test_duplicate_name_repository_and_registration(self):
        def edit(m):
            comps = m["integration_set"]["components"]
            comps.append(copy.deepcopy(comps[1]))
            m["registration_only"].append(copy.deepcopy(m["registration_only"][0]))
        p = self.problems(edit)
        for word in ("duplicates the name", "duplicates the repository", "duplicates the path"):
            self.assertTrue(any(word in x for x in p), (word, p))

    def test_gitlink_both_integration_and_registration_only(self):
        p = self.problems(lambda m: m["registration_only"].append(
            {"path": "core", "repository": "KritvaOS/kritva-core", "recorded_gitlink": SHA_A}))
        self.assertTrue(any("also an integration-set gitlink" in x for x in p), p)

    def test_bad_kind_and_repository(self):
        def edit(m):
            m["integration_set"]["components"][0]["consumed_as"][0]["kind"] = "vendored"
            m["integration_set"]["components"][1]["repository"] = "someone/kritva-sense"
        p = self.problems(edit)
        self.assertTrue(any("kind must be one of" in x for x in p), p)
        self.assertTrue(any("repository must be KritvaOS" in x for x in p), p)

    def test_empty_integration_set(self):
        p = self.problems(lambda m: m["integration_set"].update(components=[]))
        self.assertTrue(any("non-empty list" in x for x in p), p)


def paths(node, prefix=()):
    """Every key or index path in a JSON value, containers included; toolchain_baseline's inside is free-form."""
    yield prefix
    if prefix == ("toolchain_baseline",):
        return
    items = node.items() if isinstance(node, dict) else enumerate(node) if isinstance(node, list) else ()
    for key, child in items:
        yield from paths(child, prefix + (key,))


def replaced(data, path, value):
    data = copy.deepcopy(data)
    node = data
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return data


WRONG = ([], {}, 7, None, "", ["x"], {"a": 1})


class Malformed(unittest.TestCase):
    """A manifest with any field of the wrong type gives messages and exit 2, never a traceback."""

    def committed(self):
        return json.loads((REPO / "integration" / "manifest.json").read_text())

    def test_wrong_types_never_raise(self):
        base = self.committed()
        for path in list(paths(base))[1:]:
            for value in WRONG:
                with self.subTest(path=path, value=value):
                    cim.shape_problems(replaced(base, path, value))  # must not raise

    def test_reviewed_cases_exit_2(self):
        base = self.committed()
        comp = ("integration_set", "components", 1)
        cases = [
            (comp + ("name",), []),
            (comp + ("consumed_as", 0, "path"), []),
            (("registration_only", 0, "path"), {}),
            (("integration_set", "approved_by"), []),
            (("integration_set", "approved_on"), "19-12-2026"),
            (("integration_set", "decision"), {}),
            (comp + ("evidence",), 7),
            (comp + ("contracts", 0), {"name": [], "version": {}}),
            (comp + ("approvals",), [1]),
            (comp + ("tag",), ""),
        ]
        for path, value in cases:
            with self.subTest(path=path, value=value), tempfile.TemporaryDirectory() as d:
                (Path(d) / "integration").mkdir()
                (Path(d) / "integration" / "manifest.json").write_text(json.dumps(replaced(base, path, value)))
                rc, out = run_main("--root", d, "--enforce")
                self.assertEqual(rc, 2, out)
                self.assertTrue(out.startswith("ERROR"), out)
                self.assertNotIn("Traceback", out)

    def test_rejects_whatever_the_schema_rejects(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        schema = json.loads((REPO / "integration" / "manifest.schema.json").read_text())
        validator = jsonschema.Draft202012Validator(schema)
        base = self.committed()
        self.assertTrue(validator.is_valid(base))
        self.assertEqual(cim.shape_problems(base), [])
        checked = 0
        for path in list(paths(base))[1:]:
            for value in WRONG:
                data = replaced(base, path, value)
                if not validator.is_valid(data):
                    checked += 1
                    with self.subTest(path=path, value=value):
                        self.assertNotEqual(cim.shape_problems(data), [])
        self.assertGreater(checked, 100)


class Modes(unittest.TestCase):
    def test_report_only_exits_0_and_enforce_exits_1(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_B, "mind": SHA_C}, manifest())
            rc, out = run_main("--root", str(root))
            self.assertEqual(rc, 0)
            self.assertIn("DISCREPANCY", out)
            rc, _ = run_main("--root", str(root), "--enforce")
            self.assertEqual(rc, 1)

    def test_malformed_manifest_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            bad = copy.deepcopy(manifest())
            bad["integration_set"]["components"][0]["commit"] = "abc"
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, bad)
            rc, out = run_main("--root", str(root))
            self.assertEqual(rc, 2)
            self.assertIn("full 40-character SHA", out)


if __name__ == "__main__":
    unittest.main()
