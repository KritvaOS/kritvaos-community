#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : check_readme_facts.py
# Description : Checks the README's CI workflow count, workflow table and required-check list against the repository.
#
# Component   : Infrastructure
# Module      : README Check
# Layer       : Development Infrastructure
#
# Requirements: N/A - documentation tooling (audit finding KCI-COMM-04)
# API         : Command-line interface
#
# Author      : KritvaOS
# Created     : 16-12-2026
#==============================================================================
"""Check three README facts that drift when CI changes (audit finding KCI-COMM-04).

  check_readme_facts.py [README.md] [--workflows DIR]
  check_readme_facts.py --live [--repo OWNER/NAME] [--branch main]
  check_readme_facts.py --print-required-checks [--repo OWNER/NAME] [--branch main]

Offline checks (always run):
  1. the sentence "CI runs N workflows" (N as a digit or an English word) states the number of
     *.yml and *.yaml files in the workflows directory;
  2. every workflow's top-level name (the file name when it has none) appears, in backticks, as the first
     item of a row in the table that follows that sentence, and every row names an existing workflow;
  3. a paragraph starting "**Required checks.**" lists the required status checks in backticks.
--live also reads the branch rules from the GitHub API (GET /repos/OWNER/NAME/rules/branches/BRANCH, using
GITHUB_TOKEN or GH_TOKEN when set) and fails when the README list differs from the ruleset.
--print-required-checks prints that paragraph's sentence generated from the API, to paste into the README.
Exit 0 if every check passes, 1 if a fact is wrong, 2 on a usage, read or network error. Stdlib only.
A PASS shows only that these statements match; it does not show that the rest of the README is accurate.
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}
COUNT = re.compile(r"\bCI runs (\w+) workflows\b")
REQUIRED = "**Required checks.**"
REQUIRED_HEAD = re.compile(r"status checks on `main` \(read from the GitHub API on [0-9-]+\): ")


def workflow_names(wf_dir: Path) -> list[str]:
    """Top-level `name:` of each workflow file, or the file name when it has none."""
    names = []
    for path in sorted(p for p in wf_dir.iterdir() if p.suffix in (".yml", ".yaml")):
        m = re.search(r"^name:\s*(.+?)\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
        names.append(m.group(1).strip("'\"") if m else path.name)
    return names


def table_after(lines: list[str], start: int) -> list[str]:
    """The data rows of the first Markdown table after line `start`."""
    rows, i = [], start + 1
    while i < len(lines) and not lines[i].startswith("|"):
        i += 1
    while i < len(lines) and lines[i].startswith("|"):
        rows.append(lines[i])
        i += 1
    return [r for r in rows[2:]]  # drop the header and the separator


def readme_required_checks(text: str) -> list[str] | None:
    """Backticked names in the required-checks sentence, or None when there is no such paragraph."""
    for line in text.splitlines():
        if line.startswith(REQUIRED):
            m = REQUIRED_HEAD.search(line)
            if not m:
                return None
            rest = line[m.end():]
            end = rest.find(". ")
            return re.findall(r"`([^`]+)`", rest if end < 0 else rest[:end])
    return None


def check(readme: Path, wf_dir: Path) -> list[str]:
    text = readme.read_text(encoding="utf-8")
    lines = text.splitlines()
    names = workflow_names(wf_dir)
    problems = []
    hits = [(i, m) for i, line in enumerate(lines) for m in [COUNT.search(line)] if m]
    if len(hits) != 1:
        problems.append(f"{readme.name}: expected one 'CI runs N workflows' sentence, found {len(hits)}"
                        if hits else f"{readme.name}: no 'CI runs N workflows' sentence")
    else:
        i, m = hits[0]
        word = m.group(1).lower()
        stated = int(word) if word.isdigit() else WORDS.get(word)
        if stated != len(names):
            problems.append(f"{readme.name}:{i + 1}: says {stated if stated is not None else word!r} workflows, "
                            f"but {wf_dir.name}/ holds {len(names)} files")
        rows = {}
        for row in table_after(lines, i):
            first = row.strip("|").split("|")[0]
            ticks = re.findall(r"`([^`]+)`", first)
            if ticks:
                rows[ticks[0]] = row
        for n in names:
            if n not in rows:
                problems.append(f"{readme.name}: workflow {n!r} is not in the README workflow table")
        for r in rows:
            if r not in names:
                problems.append(f"{readme.name}: workflow table row {r!r} names no workflow in {wf_dir.name}/")
    if readme_required_checks(text) is None:
        problems.append(f"{readme.name}: no '{REQUIRED}' paragraph in the expected form "
                        f"(regenerate it with --print-required-checks)")
    return problems


def ruleset_required_checks(rules: list[dict]) -> list[str]:
    out = []
    for rule in rules:
        if rule.get("type") == "required_status_checks":
            out += [c["context"] for c in rule.get("parameters", {}).get("required_status_checks", [])]
    return out


def compare_required(readme_list: list[str], ruleset_list: list[str]) -> list[str]:
    problems = [f"required check {c!r} is not listed in the README" for c in ruleset_list if c not in readme_list]
    problems += [f"README lists {c!r}, which is not required by the ruleset" for c in readme_list
                 if c not in ruleset_list]
    return problems


def required_checks_sentence(checks: list[str], date: str) -> str:
    listed = ", ".join(f"`{c}`" for c in checks)
    return (f"{REQUIRED} The `protect-main` ruleset requires these status checks on `main` "
            f"(read from the GitHub API on {date}): {listed}. ")


def fetch_rules(repo: str, branch: str) -> list[dict]:
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/rules/branches/{branch}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "check-readme-facts"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("readme", nargs="?", default=str(ROOT / "README.md"))
    ap.add_argument("--workflows", default=str(ROOT / ".github" / "workflows"))
    ap.add_argument("--live", action="store_true", help="also compare the required checks with the branch ruleset")
    ap.add_argument("--print-required-checks", action="store_true", help="print the README sentence from the API")
    ap.add_argument("--repo", default="KritvaOS/kritvaos-community")
    ap.add_argument("--branch", default="main")
    args = ap.parse_args(argv)
    readme, wf_dir = Path(args.readme), Path(args.workflows)
    try:
        if args.print_required_checks:
            today = datetime.date.today().isoformat()
            print(required_checks_sentence(ruleset_required_checks(fetch_rules(args.repo, args.branch)), today))
            return 0
        problems = check(readme, wf_dir)
        if args.live:
            listed = readme_required_checks(readme.read_text(encoding="utf-8")) or []
            problems += compare_required(listed, ruleset_required_checks(fetch_rules(args.repo, args.branch)))
    except (OSError, ValueError, KeyError) as exc:
        print(f"check_readme_facts: ERROR: {exc}", file=sys.stderr)
        return 2
    for p in problems:
        print(f"check_readme_facts: {p}")
    print(f"check_readme_facts: {'FAIL' if problems else 'PASS'} ({readme.name}, {len(problems)} problem(s))")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
