#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_check_format.py
# Description : Regression tests for scripts/lint/check_format.py (clang-format ratchet).
#
# Component   : Infrastructure
# Module      : Format Check
# Layer       : Development Infrastructure
#
# Requirements: N/A - development tooling (audit finding KCI-COMM-08)
# API         : N/A
#
# Author      : KritvaOS
# Created     : 16-12-2026
#==============================================================================
"""Regression tests for the clang-format ratchet.

The checker counts clang-format replacements per tracked C/C++ file and fails when a file has more than the
baseline allows (a file not in the baseline is allowed none). These tests build a scratch Git repository with the
repository's own .clang-format, so they need clang-format 18; they are skipped without it, and the CI step runs
in the development container, which has it. The last tests run the checker on this repository.
"""
import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "lint" / "check_format.py"
_spec = importlib.util.spec_from_file_location("check_format", CHECKER)
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

CLANG_FORMAT = F.find_clang_format()
CLEAN = "int add(int a, int b) {\n    return a + b;\n}\n"
MESSY = "int  add( int a,int b ){return a+b;}\n"
MESSIER = "int  add( int a,int b ){return a+b;}\nint  sub( int a,int b ){return a-b;}\n"


@unittest.skipUnless(CLANG_FORMAT, "clang-format 18 is not installed")
class CheckFormat(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        shutil.copy(ROOT / ".clang-format", self.repo / ".clang-format")
        self.baseline = self.repo / "baseline.json"

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        (self.repo / name).write_text(text)
        subprocess.run(["git", "-C", str(self.repo), "add", name], check=True)

    def run_check(self, baseline=None, update=False):
        if baseline is not None:
            self.baseline.write_text(json.dumps({"files": baseline}))
        return F.run(self.repo, self.baseline, CLANG_FORMAT, update=update)

    def test_clean_file_passes(self):
        self.write("a.cpp", CLEAN)
        code, lines = self.run_check({})
        self.assertEqual(code, 0, lines)

    def test_new_unformatted_file_fails(self):
        self.write("a.cpp", MESSY)
        code, lines = self.run_check({})
        self.assertEqual(code, 1)
        self.assertTrue(any(line.startswith("a.cpp:") and "allowed 0" in line for line in lines), lines)

    def test_file_at_its_baseline_passes(self):
        self.write("a.hpp", MESSY)
        count = F.count_replacements(CLANG_FORMAT, self.repo, "a.hpp")
        self.assertGreater(count, 0)
        code, lines = self.run_check({"a.hpp": count})
        self.assertEqual(code, 0, lines)

    def test_file_that_gets_worse_fails(self):
        self.write("a.cpp", MESSY)
        count = F.count_replacements(CLANG_FORMAT, self.repo, "a.cpp")
        self.write("a.cpp", MESSIER)
        code, lines = self.run_check({"a.cpp": count})
        self.assertEqual(code, 1, lines)

    def test_improved_file_passes_and_update_lowers_the_baseline(self):
        self.write("a.cpp", CLEAN)
        code, lines = self.run_check({"a.cpp": 7, "gone.cpp": 3})
        self.assertEqual(code, 0, lines)
        self.assertTrue(any("a.cpp" in line and "below its baseline" in line for line in lines), lines)
        code, _ = self.run_check(update=True)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(self.baseline.read_text())["files"], {})

    def test_update_never_raises_the_baseline(self):
        self.write("a.cpp", MESSY)
        code, _ = self.run_check({}, update=True)
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(self.baseline.read_text())["files"], {})

    def test_invalid_style_file_is_an_error(self):
        (self.repo / ".clang-format").write_text("AllowShortLoopsOnASingleLine: Never\n")
        self.write("a.cpp", CLEAN)
        code, lines = self.run_check({})
        self.assertEqual(code, 2, lines)

    def test_repository_style_file_parses(self):
        out = subprocess.run([CLANG_FORMAT, "--style=file", "--dump-config"], cwd=ROOT, capture_output=True,
                             text=True)
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_this_repository_passes(self):
        code, lines = F.run(ROOT, ROOT / "config" / "clang_format_baseline.json", CLANG_FORMAT)
        self.assertEqual(code, 0, "\n".join(lines))


if __name__ == "__main__":
    unittest.main()
