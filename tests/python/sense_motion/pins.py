#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : pins.py
# Description : Pinned Sense and Motion revisions and the exact-SHA check
#
# Component   : Test
# Module      : Sense-to-Motion Harness
# Layer       : Test
#
# Requirements: Python 3 standard library only
# API         : N/A
#
# Author      : KritvaOS
# Created     : 06-12-2026
#==============================================================================
"""The two revisions this harness is allowed to run against, and the check that enforces it.

D-201 pins: Sense v0.2.0 and the Motion v0.1.0 PREVIEW tag (D-190). The harness does not follow the
submodule pointers of this repository (they stay as they are, AGENTS.md section 23). It runs against
checkouts named by KRITVA_SENSE_DIR and KRITVA_MOTION_DIR, and refuses any checkout whose HEAD is not
the pinned SHA. Software and simulation only: no physical or safety validation (DEP-004).
"""
import os
import subprocess
from pathlib import Path

SENSE_SHA = "543f5743d6ffd8fa1ed1ee5fdbf8295ae6a69a77"    # kritva-sense v0.2.0
MOTION_SHA = "4e072fd085d60cee6ef9361a64cbc716fa709db9"   # kritva-motion v0.1.0 preview tag (D-190)

REPO = Path(__file__).resolve().parents[3]


def checkout(name, env_var):
    """The checkout directory for `name`: the environment variable, else the submodule path."""
    return Path(os.environ.get(env_var) or (REPO / name)).resolve()


def head_sha(path):
    """HEAD of the git checkout at `path`, or None when it is not a git checkout."""
    try:
        out = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.stdout.strip()


def pin_problems():
    """One message per checkout that is missing or not at its pinned SHA. Empty means both match."""
    problems = []
    for name, env_var, want in (("sense", "KRITVA_SENSE_DIR", SENSE_SHA), ("motion", "KRITVA_MOTION_DIR", MOTION_SHA)):
        path = checkout(name, env_var)
        got = head_sha(path)
        if got is None:
            problems.append("%s: %s is not a git checkout (set %s)" % (name, path, env_var))
        elif got != want:
            problems.append("%s: %s is at %s, the pin is %s" % (name, path, got, want))
    return problems
