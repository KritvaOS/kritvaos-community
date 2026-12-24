#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_negative_controls.py
# Description : Negative controls of the integration set: each break must stop the chain or fail the run
#
# Component   : Test
# Module      : Sense-to-Motion Harness
# Layer       : Test
#
# Requirements: Python 3 standard library only
# API         : N/A
#
# Author      : KritvaOS
# Created     : 24-12-2026
#==============================================================================
"""Negative controls for the Core, Sense and Motion integration set (audit finding KCI-X-03).

Software and simulation evidence only (DEP-004). Each test breaks one link on purpose and shows that the chain
stops or the run fails: Sense's own validator rejects a broken sample before the policy sees it, Motion's own
admission refuses a command outside its limits, and the pin check fails a checkout at the wrong commit.
Run with `make test-sense-motion`.
"""
import copy
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as H  # noqa: E402
import pins  # noqa: E402

NOW_NS = 10_000_000   # 10 ms after the first sample of seed 7 (its timestamp is 0 ns): fresh


class TestSenseGate(unittest.TestCase):
    """A sample that Sense's own usability() rejects never reaches the policy or Motion."""

    @classmethod
    def setUpClass(cls):
        cls.m = H.load()

    def sample(self):
        return copy.deepcopy(H.samples(self.m, 7)[0])

    def assert_stopped(self, sample, now_ns, code):
        run = H.Run(self.m)
        cid, codes = run.act_if_usable(sample, "r1", 10, now_ns)
        self.assertIsNone(cid)
        self.assertIn(code, codes)
        self.assertEqual(run.issued, [])
        self.assertEqual(run.sink.events, [])

    def test_a_valid_fresh_sample_goes_through(self):
        # The positive control: the same path issues the command when nothing is broken.
        run = H.Run(self.m)
        cid, codes = run.act_if_usable(self.sample(), "r1", 10, NOW_NS)
        self.assertEqual(codes, [])
        self.assertIsNotNone(cid)
        run.advance(400, start_ms=10)
        c = run.command(cid)
        self.assertEqual((c["state"], c["reason_code"]), ("COMPLETED", "DURATION_ELAPSED"))

    def test_a_stale_sample_issues_no_command(self):
        self.assert_stopped(self.sample(), H.MAX_AGE_NS + 1, "STALE_DATA")

    def test_a_sample_the_producer_marked_invalid_issues_no_command(self):
        s = self.sample()
        s["validity"] = "INVALID"
        s["error_code"] = "SENSOR_FAULT"
        ok, codes = H.usable(self.m, s, NOW_NS)
        self.assertFalse(ok)
        self.assert_stopped(s, NOW_NS, codes[0])

    def test_a_sample_with_a_missing_measurement_issues_no_command(self):
        s = self.sample()
        del s["measurements"]["gyro_z"]
        ok, codes = H.usable(self.m, s, NOW_NS)
        self.assertFalse(ok)
        self.assert_stopped(s, NOW_NS, codes[0])

    def test_a_contract_version_change_issues_no_command(self):
        # A producer on another contract version is a break between the two repositories, not a usable sample.
        s = self.sample()
        s["contract_version"] = "0.2.0"
        self.assert_stopped(s, NOW_NS, "UNSUPPORTED_CONTRACT_VERSION")


class TestMotionLimits(unittest.TestCase):
    """Motion's own admission refuses a command outside the configured joint limit, so nothing moves."""

    @classmethod
    def setUpClass(cls):
        cls.m = H.load()

    def test_a_velocity_above_the_joint_limit_is_refused(self):
        run = H.Run(self.m)
        res = run.submit_velocity(2.0, "r1", 10)
        self.assertFalse(res.admission.accepted)
        self.assertEqual(res.admission.code, "LIMIT_VELOCITY")
        # A refused command is not created, so no command event is published.
        self.assertIsNone(res.command_id)
        self.assertEqual(run.sink.events, [])

    def test_the_policy_velocity_is_inside_the_limit(self):
        run = H.Run(self.m)
        res = run.submit_velocity(H.COMMAND_VELOCITY, "r1", 10)
        self.assertTrue(res.admission.accepted)


class TestPinBreak(unittest.TestCase):
    """A checkout at the wrong commit fails the pin check, which fails the whole run."""

    def test_a_checkout_at_another_commit_is_reported(self):
        sense_dir = os.environ.get("KRITVA_SENSE_DIR") or str(pins.REPO / "sense")
        # Point the Motion variable at the Sense checkout: a real git checkout at the wrong commit.
        with mock.patch.dict(os.environ, {"KRITVA_MOTION_DIR": sense_dir}):
            problems = pins.pin_problems()
        self.assertTrue(any(p.startswith("motion: ") and "the pin is " + pins.MOTION_SHA in p for p in problems),
                        problems)


if __name__ == "__main__":
    unittest.main()
