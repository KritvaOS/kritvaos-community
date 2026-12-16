#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_check_conflict_markers.py
# Description : Unit tests of check_conflict_markers.py (shared KritvaOS copy plus this header)
#
# Component   : Infrastructure
# Module      : Repository Security Controls
# Layer       : Development
#
# Requirements: Python 3 (standard library only); audit finding KCI-X-12
# API         : unittest module, run directly
#
# Author      : KritvaOS
# Created     : 15-12-2026
#==============================================================================
import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "check_conflict_markers.py")
class T(unittest.TestCase):
    def run_on(self, text):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt") as f:
            f.write(text)
        try:
            return subprocess.run([sys.executable, SCRIPT, f.name], capture_output=True, text=True).returncode
        finally:
            os.unlink(f.name)
    def test_markers_fail(self):
        self.assertEqual(self.run_on("a\n<<<<<<< HEAD\nx\n=======\ny\n>>>>>>> main\n"), 1)
    def test_underline_passes(self):
        self.assertEqual(self.run_on("Title\n=======\n\ntext\n"), 0)
    def test_clean_passes(self):
        self.assertEqual(self.run_on("nothing here\n"), 0)
unittest.main()
