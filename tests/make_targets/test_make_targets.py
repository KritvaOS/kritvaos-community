#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_make_targets.py
# Description : Regression tests for the Makefile gate targets (they run real checks or exit 3, never a fake pass).
#
# Component   : Infrastructure
# Module      : Development Infrastructure
# Layer       : Development Infrastructure
#
# Requirements: REPO-001 (audit finding KCI-COMM-02)
# API         : GNU Make
#
# Author      : KritvaOS
# Created     : 16-12-2026
#==============================================================================
"""Regression tests for the gate targets of the Makefile.

The gate targets lint, test-unit, test-integration, test and docs-check must run the repository's existing checks
(CTest, the Python tool tests, the Sense-to-Motion harness, the header and README checks) instead of exiting 3.
test-regression and acceptance have nothing to run here and must still exit 3 (NOT_IMPLEMENTED), never pass.
Every CTest test this repository defines must be selected by exactly one of test-unit and test-integration, so a
test with a new name suffix cannot drop out of both. The dry runs use `make -n`, so nothing is built.
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def make(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["make", "--no-print-directory", "-C", str(ROOT), *args],
                          capture_output=True, text=True, timeout=120)


def make_var(name: str) -> str:
    out = make("-s", f"print-{name}")
    if out.returncode != 0:
        raise AssertionError(f"make print-{name} failed: {out.stdout}{out.stderr}")
    return out.stdout.strip()


class GateTargets(unittest.TestCase):
    WRAPS = {
        "lint": ["check_source_headers.py"],
        "test-unit": ["ctest", "$(UNIT_TESTS)", "unittest discover -s tests/readme_check"],
        "test-integration": ["ctest", "$(INTEGRATION_TESTS)"],
        "test": ["ctest", "tests/python/sense_motion", "tests/readme_check"],
        "docs-check": ["check_readme.py"],
    }

    def dry_run(self, target: str) -> str:
        out = make("-n", target)
        return out.stdout + out.stderr

    def test_gate_targets_run_real_checks(self):
        for target, needles in self.WRAPS.items():
            with self.subTest(target=target):
                text = self.dry_run(target)
                self.assertNotIn("NOT_IMPLEMENTED", text)
                for needle in needles:
                    needle = needle.replace("$(UNIT_TESTS)", make_var("UNIT_TESTS"))
                    needle = needle.replace("$(INTEGRATION_TESTS)", make_var("INTEGRATION_TESTS"))
                    self.assertIn(needle, text)

    def test_ctest_targets_fail_on_an_empty_selection(self):
        for target in ("test-unit", "test-integration"):
            with self.subTest(target=target):
                self.assertIn("--no-tests=error", self.dry_run(target))

    def test_targets_with_nothing_to_run_still_exit_3(self):
        for target in ("test-regression", "acceptance"):
            with self.subTest(target=target):
                out = make(target)
                self.assertEqual(out.returncode, 2, out.stdout + out.stderr)  # make exits 2 when a recipe fails
                self.assertIn("NOT_IMPLEMENTED", out.stdout)
                self.assertIn("Error 3", out.stderr)

    def test_every_ctest_test_is_unit_or_integration(self):
        names = re.findall(r"add_test\(NAME\s+([A-Za-z0-9_]+)", (ROOT / "tests" / "CMakeLists.txt").read_text())
        self.assertGreater(len(names), 0)
        unit, integration = re.compile(make_var("UNIT_TESTS")), re.compile(make_var("INTEGRATION_TESTS"))
        for name in names:
            with self.subTest(name=name):
                self.assertEqual(bool(unit.search(name)) + bool(integration.search(name)), 1,
                                 f"{name} must match exactly one of UNIT_TESTS and INTEGRATION_TESTS")


if __name__ == "__main__":
    unittest.main()
