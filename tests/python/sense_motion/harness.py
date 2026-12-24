#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : harness.py
# Description : Sense samples, a velocity policy, and the Motion driver on the S1 simulator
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
"""The Sense-to-Motion simulation harness (software and simulation only, DEP-004).

Sense produces deterministic IMU samples (kritva_sense.generator). A small policy turns a sample into at most
one Motion SET_VELOCITY command. The command goes through the real Motion driver, stores and lifecycle engine
on the scripted S1 simulator, and the input journal is replayed on a fresh engine. Nothing here is a device,
a transport or a physical or safety validation.

Motion test fixtures (its tests/ helpers) are imported, which is why the exact pins in pins.py matter.
"""
import copy
import sys

import pins

sys.dont_write_bytecode = True      # never write .pyc files into the pinned checkouts

THRESHOLD = 0.5          # rad/s: the policy acts when |gyro_z| is at or above this value
COMMAND_VELOCITY = 0.1   # rad/s
DURATION_MS = 100
CLIENT = "client-A"
JOINT = "joint-1"


def load():
    """Put the pinned checkouts on sys.path and import what the harness needs. Returns a namespace dict."""
    sense, motion = pins.checkout("sense", "KRITVA_SENSE_DIR"), pins.checkout("motion", "KRITVA_MOTION_DIR")
    for path in (sense / "src", motion / "src", motion / "tests" / "validator", motion / "tests" / "lifecycle",
                 motion / "tests" / "runtime"):
        if str(path) not in sys.path:
            sys.path.insert(0, str(path))
    from kritva_sense import generator, validator
    import lifecycle_support as S
    import runtime_support as T
    from kritva_motion.lifecycle import LifecycleEngine
    from kritva_motion.runtime import Driver
    from kritva_motion.stores import (CommandHistory, ConfigurationRegistry, Coordinator, EventPublisher,
                                      IdempotencyStore, InputJournal, RecordingEngine, replay)
    return dict(generator=generator, validator=validator, S=S, T=T, LifecycleEngine=LifecycleEngine, Driver=Driver,
                CommandHistory=CommandHistory, ConfigurationRegistry=ConfigurationRegistry, Coordinator=Coordinator,
                EventPublisher=EventPublisher, IdempotencyStore=IdempotencyStore, InputJournal=InputJournal,
                RecordingEngine=RecordingEngine, replay=replay)


def samples(m, seed, count=1):
    """Valid IMU samples for imu.base from the pinned Sense generator."""
    doc = m["generator"].generate_samples("imu", "imu.base", count, seed)
    for s in doc["samples"]:
        assert not m["validator"].validate_sample(s), "the generator produced an invalid sample"
    return doc["samples"]


def gyro_z(sample):
    return sample["measurements"]["gyro_z"]["value"]


# The consumer side of the Sense contract (section 6.1): before the policy looks at a sample, Sense's own
# usability() decides whether the sample may be used at all. This is the real Sense consumer interface, not a
# stand-in; the clock is the generator's ("monotonic").
CLOCK = "monotonic"
MAX_AGE_NS = 100_000_000   # 100 ms: the oldest sample the harness consumer accepts


def usable(m, sample, now_ns, max_age_ns=MAX_AGE_NS):
    """(usable, violation codes) from the pinned Sense validator's usability(). Only VALID, conformant, fresh
    samples are usable; anything else issues no command."""
    ok, violations = m["validator"].usability(sample, now_ns, CLOCK, max_age_ns)
    return ok, [v.code for v in violations]


def policy(sample):
    """The velocity the policy asks for, or None. It acts when |gyro_z| >= THRESHOLD (the boundary acts)."""
    return COMMAND_VELOCITY if abs(gyro_z(sample)) >= THRESHOLD else None


class Run:
    """One Motion stack on the scripted S1 simulator, with its input journal."""

    def __init__(self, m):
        self.m = m
        T, S = m["T"], m["S"]
        self.backend = m["T"].Simulator({"joints": {T.J1: T.joint_script(), T.JP: T.joint_script()}}, T.declaration())
        self.journal = m["InputJournal"](self.backend.describe_capabilities())
        self.engine = m["RecordingEngine"](m["LifecycleEngine"](None, self.backend.describe_capabilities(), None),
                                           self.journal)
        store, self.sink = m["IdempotencyStore"](20000), T.ListSink()
        pub = m["EventPublisher"]([self.sink])
        outcome = m["ConfigurationRegistry"](self.engine, S.base.CAPS, store).activate(copy.deepcopy(T.config()), 0)
        assert outcome["outcome"] == "ACTIVATED", outcome
        S.ready(self.engine, T.J1, t=0)
        S.ready(self.engine, T.JP, t=0)
        self.coordinator = m["Coordinator"](self.engine, store, m["CommandHistory"](100000), pub)
        self.driver = m["Driver"](self.engine, self.coordinator, self.backend)
        self.issued = []     # the commands the policy submitted, in order

    @staticmethod
    def utc(t):
        return "2026-12-06T00:%02d:%02dZ" % (t // 60, t % 60)

    def act(self, sample, request_id, now_ms):
        """Apply the policy to one sample. Returns the command id, or None when the policy did not act."""
        v = policy(sample)
        if v is None:
            return None
        cmd = self.m["S"].vel_cmd(vel=v, jid=JOINT, duration=DURATION_MS, client_request_id=request_id)
        self.issued.append(cmd)
        res = self.driver.submit(CLIENT, cmd, now_ms, self.utc(now_ms))
        assert res.admission.accepted, res.admission
        return res.command_id

    def act_if_usable(self, sample, request_id, now_ms, now_ns, max_age_ns=MAX_AGE_NS):
        """Check the sample with Sense's usability() first, then apply the policy. Returns (command id or None,
        violation codes). A sample that is not usable never reaches the policy or Motion."""
        ok, codes = usable(self.m, sample, now_ns, max_age_ns)
        if not ok:
            return None, codes
        return self.act(sample, request_id, now_ms), []

    def submit_velocity(self, velocity, request_id, now_ms):
        """Submit a SET_VELOCITY command directly, without the policy, and return Motion's admission result.
        Used by the negative control that checks Motion's own limits refuse an out-of-range command."""
        cmd = self.m["S"].vel_cmd(vel=velocity, jid=JOINT, duration=DURATION_MS, client_request_id=request_id)
        return self.driver.submit(CLIENT, cmd, now_ms, self.utc(now_ms))

    def advance(self, until_ms, step_ms=10, start_ms=0):
        for t in range(start_ms, until_ms + 1, step_ms):
            self.driver.poll(t, self.utc(t))

    def command(self, command_id):
        return self.engine.command(command_id)

    def replayed(self):
        """The journal applied to a fresh engine."""
        factory = lambda backend: self.m["LifecycleEngine"](None, backend, None)
        return self.m["replay"](self.journal, factory)
