# Changelog

All notable changes to Kritva are documented in this file.

The format is based on the principles of
Keep a Changelog, with Kritva-specific additions for
architecture, hardware, verification, and breaking changes.

## [Unreleased]

### Changed

- The DCO sign-off check is paused while the repository is closed to outside contributors (Owner, 2026-12-30): `commit-message-check` and `make preflight` no longer run `scripts/security/check_dco_signoff.py`, and commits need no `Signed-off-by:` line. The checker, its tests and the DCO terms in `CONTRIBUTING.md` stay; the check comes back before outside contributions open. The `commit-message-check` job and its name are unchanged.

### Added

- `make e2e` runs the first simulated slice, Sense to Motion: it is another name for `make test-sense-motion`.
  `tests/python/sense_motion/README.md` records the slice's eight pass criteria as the Owner settled them on
  2026-12-31, with the slice run in CI only when started by hand (KCI-X-21). The README command table lists both
  names. No test changes.

- Light automatic CI (Kritva CI policy, kritva-standard `ci/CI_POLICY.md`, approved by the Owner on 2026-12-30): one workflow, `Preflight`, with the check `Preflight (light)`, replaces `Source Header Check`, `Status Report Check`, `readme-check`, `progress-check` and `integration-manifest`, runs the Makefile gate-target test and the clang-format ratchet of `KritvaOS CI`, and builds and runs this repository's own CTest tests in Debug (`make test-light`, on the runner's compiler). `KritvaOS CI`, `Integration set` and `Sense-to-Motion harness` no longer start on pull requests and pushes: they are started by hand on one exact commit, and the nightly run of `Integration set` ends (Owner's decision of 2026-12-30). `scripts/ci/check_ci_policy.py` (`make ci-policy-check`) fails when a workflow gets another automatic trigger. No test, script or pin changes.
- Integration set workflow (`.github/workflows/integration-set.yml`, audit finding KCI-X-03): integration set IS-001 (Core, Sense, Motion, the Owner's choice of 2026-12-24) at the pins in `integration/manifest.json`. It runs kritva-sense `make test-unit` and kritva-motion `make test` at their pins, the Sense-to-Motion harness with new negative controls (`tests/python/sense_motion/test_negative_controls.py`: stale, producer-invalid, non-conformant and other-version samples issue no command; a command over Motion's joint limit is refused; a checkout at the wrong commit fails), a deliberate break that must fail the harness, and the kritva-core Debug build and CTest suite at the pinned gitlink. The harness gains `usable()`, `Run.act_if_usable()` and `Run.submit_velocity()`; its existing tests are unchanged. Not a required check. No pin, gitlink or other repository changes. Simulation and build only; Core exchanges no data with Sense or Motion at these pins, so no step connects them.

#### Platform Architecture

- Established Kritva as an Open Robotic Computing Platform.
- Added system-level architecture covering KritvaOS and the Kritva
  Hardware Platform.
- Defined Nexus / Edge / Subnode / Endpoint computing hierarchy.
- Added repository architecture definition.
- Added project lifecycle structure for roadmap, milestones,
  tracking, releases, plans, and baselines.

#### Development Environment

- Established the Kritva v0.1 development toolchain baseline.
- Added centralized toolchain definition through
  `toolchain/VERSIONS.yaml`.
- Added containerized KritvaOS development environment using
  `kritvaos-dev:0.1`.
- Added development-container configuration under `.devcontainer/`.
- Added automated toolchain validation through
  `scripts/check_toolchain.py`.
- Added Makefile targets for toolchain validation and CI execution.
- Added CI toolchain profile for reproducible validation.
- The Makefile gate targets `lint`, `test-unit`, `test-integration`,
  `test` and `docs-check` now run the existing checks (header check,
  CTest through the Debug preset, the Python tool tests, the
  Sense-to-Motion harness, the README check) instead of exiting 3;
  `make build` is new. `test-regression` and `acceptance` still exit
  3. `tests/make_targets` checks this in CI and `make preflight`.

#### Toolchain Profiles

- Added `default` profile for core development.
- Added `ci` profile for continuous integration.
- Added `simulation` profile for Renode and Verilator workflows.
- Added `soc` profile for FPGA and SoC development tools.
- Added `robotics` profile for ROS2, ros2_control, micro-ROS,
  and EtherCAT environments.
- Added `full` profile combining SoC, robotics, and AI toolchains.

#### Integration Repository

- Registered `sense`, `mind`, `motion` and `skill` as Git submodules,
  pinned to their commits at the time and not integrated (#31).
- Registered `sdk` and `sim` as Git submodules, not integrated (#51).
- Added an optional Edge-side ceiling on the heartbeat timeout
  accepted in a HELLO (default off; the protocol range is unchanged),
  with a unit test, and
  `docs/architecture/hardware/DRIVER_SAFETY_CONTRACT.md`, which says
  what a real actuator driver and integrator must provide. It
  approves nothing about safety (#28).
- Added the generated progress view: `status/STATUS.md`, its
  generator `scripts/progress_report.py`, the pinned
  `status/program_snapshot.json` and the `progress-check` workflow
  (#18); added the task table to the view (#19).
- Added `make preflight`, which runs the CI checks that can run
  locally and lists every failure, and a pre-push hook that runs it
  (#35).
- Added a pull-request template and `scripts/security/check_commit_format.py`
  (#6).
- Added `integration/manifest.json` and its schema, which record the
  approved integration set (Core, Sense v0.2.0 and Motion v0.1.0 by
  full commit SHA), the six registration-only gitlinks and the
  toolchain baseline (kritva-program D-235). No gitlink or dependency
  changed. Added `scripts/check_integration_manifest.py`, its tests,
  the make targets `integration-manifest-check` and
  `integration-manifest-test`, and the report-only
  `integration-manifest` workflow. The Sense-to-Motion harness now
  reads its pins from the manifest.
- The `integration-manifest` check is enforced: a discrepancy between
  the manifest and an integration-set gitlink, the Sense-to-Motion
  harness, a pinned tag or the SDK provenance fails the workflow.
  The checker also rejects unexpected keys, duplicate repositories or
  gitlink paths and malformed entries. Registration-only gitlinks are
  exempt and reported as notes (kritva-program D-235).

### Changed

- README section 12 states that the repository is not open to outside contributors yet and will not be in 2027 unless the owner decides otherwise (owner decision of 2026-12-29), and what would come with opening it (audit findings KCI-COMM-06 and KCI-COMM-03).

#### Platform Positioning

- Expanded Kritva positioning from a humanoid robotics operating
  system to an open robotic computing platform.
- Defined KritvaOS as the software platform within the broader
  Kritva architecture.
- Clarified Kritva Core as a platform foundation rather than a
  container for all runtime, driver, and hardware functionality.

#### Repository

- Defined a modular monorepo as the initial Kritva repository
  strategy.
- Established separation between architecture documentation,
  source implementation, project management, and CI/development
  infrastructure.
- README marks each of the six gitlinks other than `core` (`sense`,
  `mind`, `motion`, `skill`, `sdk`, `sim`) as registration-only: no
  top-level `CMakeLists.txt` at the recorded commit, not fetched by
  CI and not checked against a pin. The CI comments name all six.

- The Makefile follows the program's Makefile standard: `make` and
  `make help` list the targets, and an unimplemented gate exits 3
  (NOT_IMPLEMENTED), never a pass (#13).
- Changed the copyright holder in file headers to Kritva Robotics
  Private Limited (#22). The header lint accepted both wordings during
  the change (#21) and now requires the new holder line (#23).
- The CI build jobs fetch only the `core` submodule, because the other
  submodules are not built (#34).
- `CONTRIBUTING.md` asks contributors to run `make preflight` before
  pushing (#37), and now describes this repository rather than
  kritva-core (#70).

### Architecture

- Defined the common Kritva computing stack:

  `Application → SDK → Skill → Mind / Motion → Sense → Core →
  Hardware Abstraction → Nexus → Edge → Subnode → Endpoint`

- Defined Nexus and Edge as compute platform families rather than
  single fixed SoCs.
- Established the boundary between KritvaOS software and the
  Kritva Hardware Platform.
- Established the initial repository architecture for future
  software, hardware, simulation, FPGA, and silicon development.
- Defined the intended software-to-hardware development path from
  simulation through physical robotic systems.

- Added a first draft of
  `docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md` with the
  PROPOSED-NEW-COMMUNITY-002 task record (#53), then its review pack
  and revision 2 (#55). Draft only; not accepted.
- Refreshed `docs/architecture/REPOSITORY_ARCHITECTURE.md` to the
  repository model in use: this integration repository with pinned
  submodules and separate program repositories (#58).
- Recorded in `ARCHITECTURE.md` section 16 that the scenario record
  exporter for the simulated slice is this repository's
  responsibility, with `kritva-sim` providing the contracts and
  conformance rules its records must satisfy (Owner decision of
  2026-12-22, audit finding KCI-SIM-07). Ownership only; no exporter
  is built and no manifest, pointer or workflow changes.

### Toolchain

- Established the v0.1 validated core development environment:
  - CMake 3.28.3
  - Ninja 1.11.1
  - Clang 18.1.3
  - clang-format 18.1.3
  - Python 3.12.3
  - Git 2.43.0
- Validated `clang-tidy` 18.1.3 as part of the CI profile.
- Established minimum and recommended tool versions through
  `toolchain/VERSIONS.yaml`.
- Established versioned development-container identity:
  `kritvaos-dev:0.1`.
- Established the principle that builds, tests, formatting,
  simulation, and releases should use the Kritva-defined toolchain.

### Verification

- Established the intended verification path:

  `Unit → Contract → Integration → Simulation → Renode → FPGA →
  HIL → Silicon → Robot`

- Added machine-readable JSON output for toolchain validation.
- Added strict toolchain validation for CI.
- Validated the default toolchain profile successfully.
- Validated the CI toolchain profile successfully.
- Validated `make ci` successfully.
- Confirmed zero toolchain warnings and failures for the validated
  core and CI profiles.
- The `commit-message-check` workflow enforces the commit format, and
  a `readme-check` workflow checks the README against the standard
  (#9).
- Added the Sense-to-Motion simulation harness at pinned revisions
  (`tests/python/sense_motion/`), `make test-sense-motion` and its own
  CI workflow (#49).
- Added a merge-conflict-marker check: the `commit-message-check`
  workflow and `make preflight` run
  `scripts/security/check_conflict_markers.py` over the files a
  pull request or branch changes.
- Added a clang-format 18 ratchet: `scripts/lint/check_format.py`
  counts the formatting changes clang-format would make to each
  tracked C/C++ file and fails when a file exceeds its entry in
  `config/clang_format_baseline.json` (147 files, 8101 changes on
  16-12-2026; new files are allowed none). The Build and Test CI job
  and `make format-check` (part of `make preflight`) run it.
  `.clang-format` now parses with clang-format 18
  (`AllowShortLoopsOnASingleLine` takes `false`, not `Never`); until
  then no clang-format 18 run could read it.
- Pinned every GitHub Actions `uses:` to a full commit SHA with the
  tag as a comment (`actions/checkout@<sha> # v5.1.0`,
  `actions/setup-python@<sha> # v6.3.0`; 16 references in 7
  workflows). The `commit-message-check` workflow and
  `make preflight` run `scripts/security/check_action_pins.py`,
  which fails on any new tag- or branch-pinned `uses:` (KCI-X-15).

### Breaking Changes

None.

### Deprecated

None.

### Fixed

- Recorded the owner's acceptance of PROPOSED-NEW-COMMUNITY-002
  (kritva-program D-218, 2026-12-08) in the header of
  `docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md`, the task
  record and the README milestone table, which still said
  IN_PROGRESS.
- `scripts/progress_report.py` is again a byte-identical copy of
  the kritva-program template (kritva-program PR #314): the stale
  limit is the program's documented 60 days (D-165) instead of 14,
  and `make progress-check` and the `progress-check` workflow now
  fail instead of warning when `status/program_snapshot.json` is
  more than 60 days old or its `generated_at` cannot be read.
- Improved tool version detection so Clang-family tools report
  normalized installed versions rather than truncated command output.
- Corrected Makefile profile invocation to use
  `TOOLCHAIN_PROFILE=<profile>`.
- Corrected the README CI section: eight workflows, not six (adds
  `progress-check` and the Sense-to-Motion harness), `readme-check`
  is a required check, and the required-check list is now the one
  read from the `protect-main` ruleset (also in README section 12
  and AGENTS.md section 48). `scripts/check_readme_facts.py`, run by
  `make check-readme` and the `readme-check` workflow, fails when the
  workflow count or table drifts; `--live` compares the
  required-check list with the ruleset.

### Removed

- Removed `.github/README.md`. GitHub showed it instead of the root
  `README.md` as the repository landing page, and it described a
  documentation and governance repository rather than this
  integration repository. GitHub now shows the root `README.md`.

### Security

- Added the `secret-scan` workflow (gitleaks over the full git
  history on pull requests and pushes to `main`) and the
  `commit-message-check` workflow, which rejects AI session trailers
  and session links, with its checker, tests and a commit-msg hook
  (#1).
- `SECURITY.md` and the README record the reporting route that the
  Security Owner attested as tested on 18 October 2026 (D-068) (#10).
- Contributions are accepted under the Developer Certificate of
  Origin, with the CLA deferred (#32); `commit-message-check` requires
  a DCO sign-off on each new commit (#33).

---

## [0.1.0] - TBD

### Added

- Initial Kritva Core Foundation.
- Initial hardware abstraction.
- Initial Nexus / Edge interfaces.
- Initial simulation and verification infrastructure.
- Initial SDK interfaces.

### Architecture

- First validated Kritva vertical slice.

### Verification

- Initial unit and contract test coverage.
- Initial system integration validation.

### Breaking Changes

Document breaking API or architecture changes here.

### Security

Document security-related changes here.

---

## Release Format

Each release should document changes under:

- Added
- Changed
- Architecture
- Verification
- Fixed
- Deprecated
- Removed
- Breaking Changes
- Security

Hardware-related releases may additionally include:

- Nexus
- Edge
- FPGA
- Firmware
- Silicon

[Unreleased]: TBD
