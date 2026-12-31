<!--
Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

File        : README.md
Description : How to run the Sense-to-Motion simulation harness

Component   : Test
Module      : Sense-to-Motion Harness
Layer       : Test

Requirements: N/A
API         : N/A

Author      : KritvaOS
Created     : 06-12-2026
-->

# Sense-to-Motion simulation harness

Software and simulation only. A pass here is not physical or safety validation (DEP-004).

The harness feeds deterministic IMU samples from kritva-sense into a small velocity policy, sends the resulting
command through the kritva-motion driver on its scripted S1 simulator, and replays the input journal on a fresh
engine. Python standard library only; it is outside CMake and does not change the C++ build.

## Pinned revisions (kritva-program D-201)

| Repository | Pin | SHA |
|---|---|---|
| kritva-sense | v0.2.0 | `543f5743d6ffd8fa1ed1ee5fdbf8295ae6a69a77` |
| kritva-motion | v0.1.0 preview tag (D-190) | `4e072fd085d60cee6ef9361a64cbc716fa709db9` |

Since kritva-program D-235 these pins are read from the integration set in [integration/manifest.json](../../../integration/manifest.json), which is authoritative; the table repeats them for reading, and `scripts/check_integration_manifest.py` reports any disagreement. The submodule pointers of this repository are not used and are not changed (the sense and motion gitlinks are registration-only in the manifest). The harness runs against the
checkouts named by `KRITVA_SENSE_DIR` and `KRITVA_MOTION_DIR` and fails if either is not at its pinned SHA.
It also imports Motion test helpers, so a different Motion revision is not a supported way to run it.

## Run it

```bash
git worktree add --detach /tmp/pin-sense  543f5743d6ffd8fa1ed1ee5fdbf8295ae6a69a77   # from a kritva-sense clone
git worktree add --detach /tmp/pin-motion 4e072fd085d60cee6ef9361a64cbc716fa709db9   # from a kritva-motion clone
KRITVA_SENSE_DIR=/tmp/pin-sense KRITVA_MOTION_DIR=/tmp/pin-motion make test-sense-motion
```

## Scenario

Seed 7 `imu.base` gives a first sample with `gyro_z` -0.501137 rad/s. The policy issues `SET_VELOCITY` 0.1 rad/s
when `|gyro_z| >= 0.5` (the boundary value acts). The command completes with `DURATION_ELAPSED` on the simulator,
and replaying the journal reproduces the command record.

## Negative controls and the integration set (KCI-X-03)

[test_negative_controls.py](test_negative_controls.py) breaks one link at a time and checks that the chain stops
or the run fails. Before the policy looks at a sample, the harness consumer calls Sense's own `usability()` (Sense
contract section 6.1) with a 100 ms freshness limit; the positive control shows a fresh, valid sample still issues
the command.

| Break | Expected result |
|---|---|
| Stale sample (older than 100 ms) | `STALE_DATA`; no command, no event |
| Sample the producer marked `INVALID` | not usable; no command, no event |
| Sample with a required measurement removed | not conformant; no command, no event |
| Sample on another Sense contract version | `UNSUPPORTED_CONTRACT_VERSION`; no command, no event |
| `SET_VELOCITY` 2.0 rad/s, over the joint's 1.0 rad/s limit | Motion admission refuses it (`LIMIT_VELOCITY`); no command is created |
| Motion checkout at another commit | the pin check reports it, so the run fails |

The `Integration set` workflow ([.github/workflows/integration-set.yml](../../../.github/workflows/integration-set.yml))
runs integration set IS-001 of the manifest, as the Owner chose for the first integration job (2026-12-24): Sense's
`make test-unit` and Motion's `make test` at their pins, this harness with the controls above, a deliberate break
in CI (Motion pointed at a checkout at the wrong commit) that must make the harness fail, and the
kritva-core Debug build and CTest suite at the pinned gitlink. It is started by hand and is not a required check.

What it does not cover: Core exchanges no data with Sense or Motion at these pins (no transport exists yet), so
no step connects Core to the other two; the policy is the harness's own; Mind, Skill, Sim and the SDK are not in
the integration set. A pass is a software and simulation fact about these pins, not hardware, safety or
readiness evidence.

## First simulated slice: pass criteria (KCI-X-21)

This harness is the first simulated vertical slice, Sense to Motion, hosted in this repository. The Owner settled
its pass criteria on 2026-12-31 (chat: "Agree with all three", on keeping the slice here, running it by hand on
one commit, and adding `make e2e`), from the eight proposed on 2026-12-23, with the eighth changed to a run started
by hand. Software and simulation only.

| # | Criterion | Where it is checked |
|---|---|---|
| 1 | Runs at the integration-set pins and fails on any mismatch | `test_checkouts_are_at_the_pinned_shas`; the pin control in `test_negative_controls.py` |
| 2 | Every Sense sample passes Sense's reference validator before use | the harness consumer (`harness.py`) |
| 3 | The policy acts at and above its boundary only, and below it issues no command | `test_the_policy_acts_at_and_above_the_boundary_only`, `test_a_sample_below_the_threshold_issues_no_command` |
| 4 | Motion admits the command and it completes with the expected outcome on the S1 simulator | `test_seed_7_command_completes_when_the_duration_elapses` |
| 5 | Two runs with the same seed give identical records, and replaying the journal on a fresh engine reproduces the command record | `test_the_run_is_deterministic`, `test_replaying_the_input_journal_reproduces_the_command` |
| 6 | An invalid or stale sample issues no command, and a command outside Motion's limits is refused | `test_negative_controls.py` (table above) |
| 7 | `make e2e` runs the slice | `make e2e`, another name for `make test-sense-motion` |
| 8 | The slice runs in CI when started by hand on one exact commit, under the Kritva CI policy; it is not a required check | the `Sense-to-Motion harness` and `Integration set` workflows |

For the next milestone, not this one: this repository exports a scenario record that Sim's conformance suite
accepts. No physical, safety or runtime claim.

Changing a pin needs a decision in kritva-program and an update to `pins.py`, the workflow and this file together.
