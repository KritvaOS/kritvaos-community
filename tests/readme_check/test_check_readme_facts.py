#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_check_readme_facts.py
# Description : Regression tests for scripts/check_readme_facts.py (README workflow and required-check facts).
#
# Component   : Infrastructure
# Module      : README Check
# Layer       : Development Infrastructure
#
# Requirements: N/A - documentation tooling (audit finding KCI-COMM-04)
# API         : N/A
#
# Author      : KritvaOS
# Created     : 16-12-2026
#==============================================================================
"""Regression tests for the README facts checker.

The checker compares three README statements with the repository and, when asked, with the branch ruleset: the
stated number of CI workflows, the workflow table, and the list of required status checks. The last test runs it on
this repository's own README so that a stale count fails here as well as in the workflow.
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "check_readme_facts.py"
_spec = importlib.util.spec_from_file_location("check_readme_facts", CHECKER)
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

WF_A = "name: alpha\non:\n  pull_request:\njobs:\n  a:\n    runs-on: x\n"
WF_B = "name: Beta Check\non:\n  pull_request:\njobs:\n  b:\n    runs-on: x\n"


def readme(count, rows, required="`alpha`, `Beta Check`"):
    table = "| Workflow | Trigger | What it runs |\n|---|---|---|\n" + "".join(
        f"| `{r}` | pull requests | something |\n" for r in rows)
    return (f"## 11. Build\n\nCI runs {count} workflows. Other text.\n\n{table}\n"
            f"**Required checks.** The `protect-main` ruleset requires these status checks on `main` "
            f"(read from the GitHub API on 2026-12-16): {required}. It also requires Code Owner review.\n")


class CheckReadmeFacts(unittest.TestCase):
    def run_check(self, text, workflows=(("a.yml", WF_A), ("b.yaml", WF_B))):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            wf = d / ".github" / "workflows"
            wf.mkdir(parents=True)
            for name, body in workflows:
                (wf / name).write_text(body)
            (d / "README.md").write_text(text)
            return F.check(d / "README.md", wf)

    def test_true_statements_pass(self):
        self.assertEqual(self.run_check(readme("two", ["alpha", "Beta Check"])), [])

    def test_digit_count_passes(self):
        self.assertEqual(self.run_check(readme("2", ["alpha", "Beta Check"])), [])

    def test_wrong_count_fails(self):
        problems = self.run_check(readme("six", ["alpha", "Beta Check"]))
        self.assertTrue(any("says 6 workflows" in p and "2 files" in p for p in problems), problems)

    def test_missing_count_sentence_fails(self):
        text = readme("two", ["alpha", "Beta Check"]).replace("CI runs two workflows.", "CI runs workflows.")
        self.assertTrue(any("no 'CI runs N workflows' sentence" in p for p in self.run_check(text)))

    def test_workflow_missing_from_table_fails(self):
        problems = self.run_check(readme("two", ["alpha"]))
        self.assertTrue(any("'Beta Check'" in p and "not in the README workflow table" in p for p in problems),
                        problems)

    def test_stale_table_row_fails(self):
        problems = self.run_check(readme("two", ["alpha", "Beta Check", "gone"]))
        self.assertTrue(any("'gone'" in p and "no workflow" in p for p in problems), problems)

    def test_workflow_without_name_uses_file_name(self):
        nameless = "on:\n  pull_request:\njobs:\n  c:\n    runs-on: x\n"
        text = readme("two", ["alpha", "c.yml"])
        self.assertEqual(self.run_check(text, (("a.yml", WF_A), ("c.yml", nameless))), [])

    def test_readme_required_checks_parsed(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "README.md"
            p.write_text(readme("two", ["alpha"], "`x`, `Build and Test (asan)`, `y`"))
            self.assertEqual(F.readme_required_checks(p.read_text()), ["x", "Build and Test (asan)", "y"])

    def test_missing_required_checks_sentence_fails(self):
        text = readme("two", ["alpha", "Beta Check"]).replace("**Required checks.**", "**Checks.**")
        self.assertTrue(any("no '**Required checks.**' paragraph" in p for p in self.run_check(text)))

    def test_ruleset_comparison(self):
        rules = [{"type": "deletion"},
                 {"type": "required_status_checks",
                  "parameters": {"required_status_checks": [{"context": "alpha"}, {"context": "gamma"}]}}]
        self.assertEqual(F.ruleset_required_checks(rules), ["alpha", "gamma"])
        problems = F.compare_required(["alpha", "Beta Check"], ["alpha", "gamma"])
        self.assertTrue(any("'gamma'" in p and "not listed in the README" in p for p in problems), problems)
        self.assertTrue(any("'Beta Check'" in p and "not required by the ruleset" in p for p in problems), problems)
        self.assertEqual(F.compare_required(["gamma", "alpha"], ["alpha", "gamma"]), [])

    def test_generated_sentence_lists_every_check(self):
        line = F.required_checks_sentence(["b", "a"], "2026-12-16")
        self.assertEqual(F.readme_required_checks(line), ["b", "a"])

    def test_this_repository_readme_is_true(self):
        self.assertEqual(F.check(ROOT / "README.md", ROOT / ".github" / "workflows"), [])


if __name__ == "__main__":
    unittest.main()
