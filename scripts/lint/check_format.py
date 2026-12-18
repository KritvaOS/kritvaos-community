#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : check_format.py
# Description : clang-format ratchet: fails when a tracked C/C++ file has more formatting changes than its baseline.
#
# Component   : Infrastructure
# Module      : Format Check
# Layer       : Development Infrastructure
#
# Requirements: N/A - development tooling (audit finding KCI-COMM-08)
# API         : Command-line interface
#
# Author      : KritvaOS
# Created     : 16-12-2026
#==============================================================================
"""clang-format ratchet for the tracked C and C++ files (audit finding KCI-COMM-08).

  check_format.py [--baseline config/clang_format_baseline.json] [--clang-format PATH] [--update-baseline]
  check_format.py --init-baseline      (only when the baseline file does not exist yet)

For each tracked C or C++ file, the checker asks clang-format (major version 18, as toolchain/VERSIONS.yaml
requires, with the repository .clang-format) how many replacements it would make. A file fails when it needs more
than its baseline entry allows; a file without an entry is allowed none, so new files must be formatted. Files below
their entry are reported; --update-baseline then lowers those entries and drops entries of deleted or clean files.
It never raises an entry: a file that got worse still fails. Exit 0 pass, 1 a file exceeds its baseline,
2 clang-format is missing, the wrong version or rejects the style file. Stdlib only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = ROOT / "config" / "clang_format_baseline.json"
EXTENSIONS = (".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx")
MAJOR = "18"


class ToolError(Exception):
    pass


def find_clang_format(explicit: str | None = None) -> str | None:
    """The first clang-format of major version 18: the argument, $CLANG_FORMAT, clang-format-18, clang-format."""
    for cand in (explicit, os.environ.get("CLANG_FORMAT"), "clang-format-18", "clang-format"):
        path = cand and shutil.which(cand)
        if not path:
            continue
        out = subprocess.run([path, "--version"], capture_output=True, text=True)
        m = re.search(r"clang-format version (\d+)\.", out.stdout)
        if m and m.group(1) == MAJOR:
            return path
    return None


def tracked_files(repo: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(repo), "ls-files", "-z"], check=True, capture_output=True, text=True)
    return sorted(p for p in out.stdout.split("\0") if p.endswith(EXTENSIONS) and (repo / p).is_file())


def count_replacements(tool: str, repo: Path, path: str) -> int:
    out = subprocess.run([tool, "--style=file", "--output-replacements-xml", path], cwd=repo, capture_output=True,
                         text=True)
    if out.returncode != 0:
        raise ToolError(f"clang-format failed on {path}: {out.stderr.strip()}")
    return out.stdout.count("<replacement ")


def run(repo: Path, baseline_path: Path, tool: str, update: bool = False) -> tuple[int, list[str]]:
    data = json.loads(baseline_path.read_text(encoding="utf-8")) if baseline_path.exists() else {"files": {}}
    allowed: dict[str, int] = data.get("files", {})
    lines, worse, new_allowed = [], 0, {}
    try:
        files = tracked_files(repo)
        for path in files:
            count, limit = count_replacements(tool, repo, path), allowed.get(path, 0)
            if count > limit:
                worse += 1
                lines.append(f"{path}: {count} clang-format replacement(s), allowed {limit}")
            elif count < limit:
                lines.append(f"note: {path}: {count} replacement(s), below its baseline of {limit}")
            if count and count <= limit:
                new_allowed[path] = count
            elif count > limit and limit:
                new_allowed[path] = limit
    except ToolError as exc:
        return 2, [f"ERROR: {exc}"]
    for path in sorted(set(allowed) - set(files)):
        lines.append(f"note: {path}: in the baseline but not a tracked C/C++ file")
    if update:
        data["files"] = dict(sorted(new_allowed.items()))
        baseline_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        lines.append(f"baseline written: {len(new_allowed)} file(s), {sum(new_allowed.values())} replacement(s)")
    total = sum(count for count in new_allowed.values())
    lines.append(f"{'FAIL' if worse else 'PASS'}: {len(files)} file(s) checked, {worse} above baseline; "
                 f"{total} replacement(s) still allowed by the baseline")
    return (1 if worse else 0), lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--baseline", default=str(BASELINE))
    ap.add_argument("--clang-format", dest="tool")
    ap.add_argument("--update-baseline", action="store_true",
                    help="lower entries of improved files and drop entries of clean or deleted files")
    ap.add_argument("--init-baseline", action="store_true",
                    help="write today's counts as the baseline; refused when the baseline file exists")
    args = ap.parse_args(argv)
    tool = find_clang_format(args.tool)
    if not tool:
        print(f"check_format: ERROR: clang-format {MAJOR}.x not found (toolchain/VERSIONS.yaml; the development "
              f"container kritvaos-dev:0.1 has it)", file=sys.stderr)
        return 2
    if args.init_baseline:
        path = Path(args.baseline)
        if path.exists():
            print(f"check_format: ERROR: {path} exists; use --update-baseline, which only lowers entries",
                  file=sys.stderr)
            return 2
        try:
            counts = {f: c for f in tracked_files(ROOT) for c in [count_replacements(tool, ROOT, f)] if c}
        except ToolError as exc:
            print(f"check_format: ERROR: {exc}", file=sys.stderr)
            return 2
        path.write_text(json.dumps({"files": dict(sorted(counts.items()))}, indent=2) + "\n", encoding="utf-8")
        print(f"check_format: baseline written: {len(counts)} file(s), {sum(counts.values())} replacement(s)")
        return 0
    code, lines = run(ROOT, Path(args.baseline), tool, update=args.update_baseline)
    for line in lines:
        print(f"check_format: {line}", file=sys.stderr if code == 2 else sys.stdout)
    return code


if __name__ == "__main__":
    sys.exit(main())
