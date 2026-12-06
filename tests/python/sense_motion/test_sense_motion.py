#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_sense_motion.py
# Description : Tests of the Sense-to-Motion simulation harness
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
"""Software and simulation evidence only (DEP-004). Run with `make test-sense-motion`."""
import copy
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as H  # noqa: E402
import pins  # noqa: E402


class TestPins(unittest.TestCase):
    def test_checkouts_are_at_the_pinned_shas(self):
        self.assertEqual(pins.pin_problems(), [])


class TestHarness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = H.load()

    def test_seed_7_first_sample_is_the_known_value(self):
        s = H.samples(self.m, 7)[0]
        self.assertEqual(s["sensor_id"], "imu.base")
        self.assertEqual(H.gyro_z(s), -0.501137)

    def test_the_policy_acts_at_and_above_the_boundary_only(self):
        s = copy.deepcopy(H.samples(self.m, 7)[0])
        for value, want in ((-0.501137, 0.1), (0.5, 0.1), (-0.5, 0.1), (0.499999, None), (-0.499999, None), (0.0, None)):
            s["measurements"]["gyro_z"]["value"] = value
            with self.subTest(gyro_z=value):
                self.assertEqual(H.policy(s), want)

    def test_seed_7_command_completes_when_the_duration_elapses(self):
        run = H.Run(self.m)
        cid = run.act(H.samples(self.m, 7)[0], "r1", 10)
        self.assertIsNotNone(cid)
        self.assertEqual(len(run.issued), 1)
        self.assertEqual(run.issued[0]["parameters"]["target_velocity"], 0.1)
        self.assertEqual(run.issued[0]["parameters"]["unit"], "rad/s")
        self.assertEqual(run.command(cid)["operation"], "SET_VELOCITY")
        run.advance(400, start_ms=10)
        c = run.command(cid)
        self.assertEqual((c["state"], c["reason_code"]), ("COMPLETED", "DURATION_ELAPSED"))

    def test_a_sample_below_the_threshold_issues_no_command(self):
        run = H.Run(self.m)
        s = copy.deepcopy(H.samples(self.m, 7)[0])
        s["measurements"]["gyro_z"]["value"] = 0.499999
        self.assertIsNone(run.act(s, "r1", 10))
        self.assertEqual(run.sink.events, [])

    def test_the_run_is_deterministic(self):
        outcomes = []
        for _ in range(2):
            run = H.Run(self.m)
            cid = run.act(H.samples(self.m, 7)[0], "r1", 10)
            run.advance(400, start_ms=10)
            outcomes.append((run.command(cid), run.sink.events))
        self.assertEqual(outcomes[0], outcomes[1])

    def test_replaying_the_input_journal_reproduces_the_command(self):
        run = H.Run(self.m)
        cid = run.act(H.samples(self.m, 7)[0], "r1", 10)
        run.advance(400, start_ms=10)
        self.assertGreater(len(run.journal), 0)
        again = run.replayed()
        self.assertEqual(again.command(cid), run.command(cid))


if __name__ == "__main__":
    unittest.main()
