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


def git(root, *args):
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def scratch_repo(d, gitlinks, data, workflow_refs=()):
    """A git repository with the given gitlinks committed, a manifest and a harness workflow."""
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
    (root / ".github" / "workflows" / "sense-motion-harness.yml").write_text(
        "steps:\n" + "".join("  - with:\n      ref: %s\n" % r for r in workflow_refs))
    git(root, "add", ".gitmodules", "integration", ".github")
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
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest(), [SHA_B])
            ok, bad = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertEqual(bad, [])
            self.assertEqual(len(ok), 2)

    def test_integration_gitlink_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_B, "mind": SHA_C}, manifest())
            _, bad = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("gitlink core is" in b for b in bad), bad)

    def test_registration_only_gitlink_moved(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_B}, manifest())
            _, bad = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("registration-only gitlink mind is" in b for b in bad), bad)

    def test_unlisted_submodule(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C, "extra": SHA_A}, manifest())
            _, bad = cim.check_gitlinks(root, cim.load_manifest(root))
            self.assertTrue(any("extra is in .gitmodules but not in the manifest" in b for b in bad), bad)


class WorkflowRefs(unittest.TestCase):
    def test_unknown_literal_ref(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest(), [SHA_C])
            _, bad = cim.check_workflow_refs(root, cim.load_manifest(root))
            self.assertEqual(len(bad), 1)

    def test_no_literal_refs(self):
        with tempfile.TemporaryDirectory() as d:
            root = scratch_repo(d, {"core": SHA_A, "mind": SHA_C}, manifest())
            ok, bad = cim.check_workflow_refs(root, cim.load_manifest(root))
            self.assertEqual(bad, [])
            self.assertIn("reads the manifest", ok[0])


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
        ok, bad = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual((len(ok), bad), (2, []))

    def test_tag_on_another_commit_and_unrecorded_exact_tag(self):
        tags = {"KritvaOS/kritva-core": {"v9": SHA_A}, "KritvaOS/kritva-sense": {"v0.2.0": SHA_C}}
        _, bad = cim.check_tags(manifest(), lister=tags.get)
        self.assertEqual(len(bad), 2)
        self.assertIn("SHA-only, but tag(s) v9", bad[0])
        self.assertIn("resolves to " + SHA_C, bad[1])

    def test_unreadable_repository(self):
        _, bad = cim.check_tags(manifest(), lister=lambda repo: None)
        self.assertEqual(len(bad), 2)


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
