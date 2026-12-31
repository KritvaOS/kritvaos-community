<!--
Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

File        : README.md
Description : Repository overview and navigation map (Kritva README standard)

Component   : KritvaOS
Module      : Documentation
Layer       : Documentation

Author      : KritvaOS Development Team
Created     : 19-10-2026
-->

# KritvaOS Community

> The integration repository of the KritvaOS Open Robotic Computing Platform: it assembles the Kritva Core submodule, the KOS-I2 application runtime, the KOS-I3 hardware abstraction with mock devices and the KOS-I4 remote (Nexus and Edge) layer, all as software verified on a host computer. It is pre-alpha. The visibility class of this repository is PUBLIC (D-063).

| Property | Value |
|---|---|
| Project | KritvaOS |
| Repository | `KritvaOS/kritvaos-community` |
| Repository Type | Platform integration (application runtime, hardware abstraction and remote layer; parent of the `core` submodule and of six registration-only submodules: `sense`, `mind`, `motion`, `skill`, `sdk`, `sim`) |
| Visibility Class | PUBLIC (owner decision D-063 in kritva-program; it is an exception to the D-039 recommendation of PRIVATE, and no release review is recorded) |
| GitHub Setting | PUBLIC, the same as the class (D-063 in kritva-program keeps this repository public and takes it out of the return-to-private plan); OWNER-ATTESTED, UNVERIFIED: no independent check of the setting and no verification date is recorded here |
| Lifecycle Status | ACTIVE (pre-alpha) |
| Repository Owner | Project owner (role; see section 15) |
| Security Owner | Security Owner role ([SECURITY.md](SECURITY.md)) |
| Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) and [docs/architecture/](docs/architecture/) |
| Milestones | [planning/MILESTONE.md](planning/MILESTONE.md), [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) and [planning/milestones/](planning/milestones/) |
| Tasks | [planning/TASKS.md](planning/TASKS.md) and the `TASKS.md` of each milestone under [planning/milestones/](planning/milestones/) |
| Acceptance Criteria | `ACCEPTANCE_CRITERIA.md` in each milestone folder under [planning/milestones/](planning/milestones/) |
| Status Reporting | [status/README.md](status/README.md) and [status/status.json](status/status.json) (generated) Generated progress view: [status/STATUS.md](status/STATUS.md) (see section 10). |
| License | [LICENSE](LICENSE) (Apache License 2.0) |

This README follows the Kritva README standard ([`common/readme/README_STANDARD.md`](https://github.com/KritvaOS/kritva-standard/blob/main/common/readme/README_STANDARD.md) in [kritva-standard](https://github.com/KritvaOS/kritva-standard)). It is a navigation map; the documents it links own the detail. The long vision text that used to be the README is kept as [docs/architecture/KRITVA_VISION.md](docs/architecture/KRITVA_VISION.md); it describes intent, not implemented state.

## Community Overview Video

[![Kritva Community Overview video](docs/images/Kritva_Community_YouTube_Thumbnail.png)](https://www.youtube.com/watch?v=rQcDzfT_VqM)

An eight-minute narrated introduction to Kritva Community: the opportunity, the modular building blocks (Core, Sense, Mind, Motion, Skill, Sim and SDK), the Nexus and Edge computing platforms, and how to contribute. Watch it on [YouTube](https://www.youtube.com/watch?v=rQcDzfT_VqM).

## 1. Purpose and Scope

Kritva is intended to be an open, hardware-aware robotic computing platform that connects Physical AI to physical action. This repository is where the platform's software parts are assembled and exercised together. It holds the application runtime, the hardware abstraction, mock devices, the transport and remote layer, examples, tests, the toolchain definition and the planning records for the KOS-I2, KOS-I3 and KOS-I4 milestones.

**This repository owns** the application runtime (`runtime/`), the hardware abstraction, mock endpoints, transport and remote layer (`hardware/`), the examples, the integration tests, the top-level CMake build, the toolchain definition and its own planning and status records.

**This repository does not own** the Core library (it lives in `kritva-core` and is included as the `core` submodule), the program plan, baseline and approvals (kritva-program), real hardware drivers, any robot algorithm, or actuator hardware, firmware and mechanics (the kritva-actuator repositories).

**Implementation state.** IMPLEMENTED (as host software): the KOS-I2 runtime host, component composition, configuration, observation and failure handling; the KOS-I3 device and endpoint abstraction, registry, typed sensor and actuator endpoints, mock IMU, motor and endpoint, and diagnostics; the KOS-I4 frame format, protocol codec, deterministic simulated transport, `EdgeHost`, remote device and endpoint, failure handling for the remote link, and a Nexus to Edge reference demo that runs in one process. NOT IMPLEMENTED in this repository: Sense, Mind, Motion, Skill, Sim and SDK live in their own repositories and are registered here as submodules only (gitlinks, with no source, build or runtime link); Studio and the Control Plane are separate repositories with no link here; their own implementation state is summarized in [docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md](docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md). PLANNED or PROPOSED only: SoC, real transports and real hardware (concrete drivers belong to device-family repositories, D-229 in kritva-program), and the later phases described in [docs/architecture/KRITVA_VISION.md](docs/architecture/KRITVA_VISION.md). NOT YET IMPLEMENTED: any physical device, real network transport or real-time behaviour. The KOS-I3 and KOS-I4 human safety reviews are CLOSED for the software contract only (kritva-program gate records C014 and C015, 2026-11-20); see section 13. The planning records' words "Done", "IMPLEMENTED" and "SOFTWARE IMPLEMENTATION COMPLETE" are this repository's own statements; they are not central acceptance by kritva-program and do not mean safe, released or fit for any robot.

## 2. Position in the KritvaOS Ecosystem

This repository is the parent of the `core` submodule (`kritva-core`) and integrates it with the runtime and hardware layers. Its documented layering is in [ARCHITECTURE.md](ARCHITECTURE.md) and [docs/architecture/REPOSITORY_ARCHITECTURE.md](docs/architecture/REPOSITORY_ARCHITECTURE.md). Sense, Mind, Motion, Skill, the SDK and Sim are attached as registered Git submodules (`sense/`, `mind/`, `motion/`, `skill/`, `sdk/`, `sim/`) with no source, build or runtime link here (section 7). The other Kritva repositories (raas and the actuator family) are separate repositories; whether and how they are attached here is decided in kritva-program, and none of them is attached today. The roster and order of repositories are owned by kritva-program (`v2/planning/repo-pipeline.json`), not by this README. Platform component placement follows decision D-144 in kritva-program, as superseded for the SDK by D-149 (separate repository `KritvaOS/kritva-sdk`) and for Studio by D-166 (separate repository `KritvaOS/kritva-studio`); neither is an in-tree component of this repository, so neither `sdk/` nor `studio/` is planned here. The Control Plane implementation is private to the Enterprise/RaaS programme (D-156, D-205), so the repository planned in D-144 is not created; its public API contract is the separate repository `KritvaOS/kritva-control-plane-api` (D-162), with no link here (section 7). Sim lives in its own repository `KritvaOS/kritva-sim` (D-206), attached here as the registered `sim` submodule. Concrete device drivers live in device-family repositories, not here (D-229). The repository model is described in [docs/architecture/REPOSITORY_ARCHITECTURE.md](docs/architecture/REPOSITORY_ARCHITECTURE.md) sections 4 and 17.

## 3. Architecture

[ARCHITECTURE.md](ARCHITECTURE.md) is the canonical system architecture and [docs/architecture/REPOSITORY_ARCHITECTURE.md](docs/architecture/REPOSITORY_ARCHITECTURE.md) says where functionality belongs. Component documents: [runtime](docs/architecture/runtime/RUNTIME_ARCHITECTURE.md), [device and endpoint](docs/architecture/hardware/DEVICE_ENDPOINT_ARCHITECTURE.md), and the KOS-I4 [protocol](docs/architecture/KOS-I4_PROTOCOL.md), [transport](docs/architecture/KOS-I4_TRANSPORT_ARCHITECTURE.md) and [remote architecture](docs/architecture/KOS-I4_REMOTE_ARCHITECTURE.md). The runtime and hardware layers are C++ libraries under `runtime/` and `hardware/`, built on the Core library. The architecture documents describe the intended system as well as what exists; read each document's own status and the implementation state in section 1. The block diagram is in section 7 of [ARCHITECTURE.md](ARCHITECTURE.md); it marks the SDK, Studio and Control Plane as planned.

## 4. Documents to Read First

Role first, then the status the document declares. A label is a role, not an approval; where a document does not declare a status in its header, none is shown here.

| # | Document | Label, status | What it answers |
|---|---|---|---|
| 1 | [AGENTS.md](AGENTS.md) | AUTHORITATIVE for agent and contributor rules; in force | How to work here: authority order, boundaries, submodule and governance rules |
| 2 | [ARCHITECTURE.md](ARCHITECTURE.md) | AUTHORITATIVE for the system architecture; status per the file | What the platform is meant to be and its boundaries |
| 3 | [docs/architecture/](docs/architecture/) | AUTHORITATIVE for the component architectures; status per file | Runtime, device, protocol, transport and remote architecture |
| 4 | [docs/requirements/](docs/requirements/) | AUTHORITATIVE for the requirements; status per file | What the runtime and device layers must do |
| 5 | [docs/verification/](docs/verification/) | AUTHORITATIVE for the verification and regression strategy; status per file | What is verified and how |
| 6 | [toolchain/VERSIONS.yaml](toolchain/VERSIONS.yaml) | AUTHORITATIVE for supported tool versions (pre-alpha definition) | Which tools and versions are supported |
| 7 | [planning/README.md](planning/README.md) | AUTHORITATIVE for planning and execution control | How milestones and tasks are run |
| 8 | [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) | REFERENCE: a consolidated view of milestone status and closure gates | Where each milestone and its open reviews stand |
| 9 | [planning/MILESTONE.md](planning/MILESTONE.md) | REFERENCE: the active milestone and the V2 program milestone alignment; follows kritva-program, which wins on any disagreement | Which milestones the program records for Community |
| 10 | [planning/TASKS.md](planning/TASKS.md) | REFERENCE: a pointer to the active task list; each milestone's `TASKS.md` under [planning/milestones/](planning/milestones/) is the task list | Where tasks live |
| 11 | [planning/REVIEW_CHECKLIST.md](planning/REVIEW_CHECKLIST.md) | REFERENCE: the general planning review list; each milestone folder holds its own review checklist | What a planning reviewer checks |
| 12 | [planning/GIT_COMMIT_STEP.md](planning/GIT_COMMIT_STEP.md) | REFERENCE | The task commit standard and where the milestone convention is documented |
| 13 | [CONTRIBUTING.md](CONTRIBUTING.md) and [CLA.md](CLA.md) | CONTRIBUTING.md is AUTHORITATIVE for contribution rules: contributions are accepted under the DCO (`git commit -s`) and contributors keep their copyright. CLA.md is a DEFERRED draft, not in force (kritva-program D-140, D-141) | Licence, contribution and review rules; the DCO sign-off check (D-141) is paused while the repository is closed to outside contributors and comes back before they are let in (Owner, 2026-12-30); a CLA would need a separate owner decision after legal review |
| 14 | [SECURITY.md](SECURITY.md) | AUTHORITATIVE for vulnerability reporting (route tested 18 October 2026, owner-attested; independent test waived, D-119) | How to report a vulnerability |
| 15 | [status/README.md](status/README.md) | REFERENCE | How the status report is generated and what it does not mean |
| 16 | [docs/architecture/KRITVA_VISION.md](docs/architecture/KRITVA_VISION.md) | REFERENCE: vision and target narrative, not implemented state | The long-term intent that the old README described |
| 17 | [CHANGELOG.md](CHANGELOG.md) | REFERENCE | What changed |

## 5. Repository Structure and File Responsibilities

Labels: INPUT is edited by hand and read by a tool or review; GENERATED is written by a tool and never edited; EVIDENCE supports a claim; AUTHORITATIVE owns a rule; REFERENCE governs nothing. A label is a role, not an approval.

| Path | Content | Label, status | Notes |
|---|---|---|---|
| [core/](core/) | Git submodule `kritva-core` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | INPUT; IMPLEMENTED upstream | This repository never changes Core; the pointer is changed only by an explicit decision. Its commit is the Core entry of the approved integration set in [integration/manifest.json](integration/manifest.json) (D-235) |
| [sense/](sense/) | Git submodule `kritva-sense` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235). The Sense-to-Motion harness checks out `kritva-sense` at its D-201 pin, a different commit from this pointer; the pointer is changed only by an explicit decision |
| [mind/](mind/) | Git submodule `kritva-mind` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235); the pointer is changed only by an explicit decision |
| [motion/](motion/) | Git submodule `kritva-motion` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235). The Sense-to-Motion harness checks out `kritva-motion` at its D-201 pin, a different commit from this pointer; the pointer is changed only by an explicit decision |
| [skill/](skill/) | Git submodule `kritva-skill` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235); the pointer is changed only by an explicit decision |
| [sdk/](sdk/) | Git submodule `kritva-sdk` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235); the pointer is changed only by an explicit decision |
| [sim/](sim/) | Git submodule `kritva-sim` (pointer recorded in the repository; checked out only with `--recurse-submodules` or `make submodules`) | REGISTRATION-ONLY; not integrated | No source, build or runtime link exists here and the recorded commit has no top-level `CMakeLists.txt`, so nothing is built from it; CI does not fetch it (CI fetches only `core`); the `integration-manifest` check compares the pointer with the commit recorded for it as registration-only in [integration/manifest.json](integration/manifest.json) (D-235); the pointer is changed only by an explicit decision |
| [integration/](integration/) | `manifest.json`, the approved cross-repository integration set (Core, Sense and Motion pins with their tags and contract versions), the registration-only gitlinks and the toolchain baseline; `manifest.schema.json`, its schema | AUTHORITATIVE (kritva-program D-235); changed only with Owner approval | [scripts/check_integration_manifest.py](scripts/check_integration_manifest.py) checks it against the gitlinks, the Sense-to-Motion harness, the pinned tags and the SDK provenance records; enforced in CI: a discrepancy fails the `integration-manifest` workflow; registration-only gitlinks are exempt and only reported |
| [runtime/](runtime/) | KOS-I2 application runtime host, configuration and observation | INPUT; IMPLEMENTED (host software) | |
| [hardware/](hardware/) | `abstraction/`, `mock/`, `transport/` and `remote/` (KOS-I3 and KOS-I4) | INPUT; IMPLEMENTED (host software, mock devices and simulated transport only) | No real hardware driver or physical transport |
| [examples/](examples/) | `kritva_demo`, `device_demo` and `nexus_edge_demo` | INPUT; IMPLEMENTED | Demos run in one process; they are not hardware demonstrations |
| [tests/](tests/) | Runtime, hardware, source-header and commit-message tests | EVIDENCE; IMPLEMENTED | Host tests only |
| [docs/](docs/) | Architecture, requirements, verification and development documents | MIXED: AUTHORITATIVE and REFERENCE per document | |
| [planning/](planning/) | Milestone plans, tasks, acceptance criteria, review checklists, change logs | MIXED: planning records and views | Governs execution and acceptance of milestones |
| [project/](project/) | Roadmap, release checklist and matrix, tracking registers | REFERENCE; status per file | May lag the planning records |
| [scripts/](scripts/) | Toolchain check, status generator, source-header lint, commit checkers | INPUT; IMPLEMENTED | |
| [status/](status/) | Status report, generated progress view ([status/STATUS.md](status/STATUS.md)), pinned program snapshot, schema, curated evidence file | GENERATED (`status.json`, `STATUS.md`); INPUT (`program_snapshot.json`, pinned from kritva-program; `evidence.json`, owner-curated) | Never hand-edit `status.json` or `STATUS.md`; see section 10 |
| [toolchain/](toolchain/), [config/](config/), [.devcontainer/](.devcontainer/), [.githooks/](.githooks/) | Toolchain definition, header-lint configuration, development container, Git hooks | INPUT | |
| [CMakeLists.txt](CMakeLists.txt), [CMakePresets.json](CMakePresets.json), [Makefile](Makefile) | Build, presets and local commands | INPUT; IMPLEMENTED | `make help` lists the commands |
| `drivers/`, `soc/`, `tools/` | Not present here and not planned here | ABSENT by design | Concrete drivers live in device-family repositories (D-229 in kritva-program) and SoC platforms in future Nexus and Edge repositories; see [docs/architecture/REPOSITORY_ARCHITECTURE.md](docs/architecture/REPOSITORY_ARCHITECTURE.md) sections 6, 17 and 18. The SDK source and Studio are not developed here either: D-149 places the SDK in `KritvaOS/kritva-sdk` (attached only as the registered `sdk` submodule) and D-166 places Studio in `KritvaOS/kritva-studio` |
| [FOLDER.md](FOLDER.md), [ownership.md](ownership.md), [responsibilities.md](responsibilities.md), [document.md](document.md), [plan.md](plan.md) | Early structure and planning notes | REFERENCE; may be stale | [docs/development/REPOSITORY_STRUCTURE.md](docs/development/REPOSITORY_STRUCTURE.md) is the structure document |
| `.github/` | CODEOWNERS, pull request template, workflows, agent instructions | AUTHORITATIVE | |

## 6. Toolchain and Development Workflow

| Tool | Purpose | Version | Check |
|---|---|---|---|
| CMake | Configure, build, test | 3.24 or later (the project requires C++20) | `cmake --version` |
| A C++20 compiler | Build | see [toolchain/VERSIONS.yaml](toolchain/VERSIONS.yaml); CI builds inside the development container | `c++ --version` |
| Python 3 | Header lint, status, toolchain and commit scripts | see the toolchain definition | `python3 --version` |
| Docker or a dev container | The CI environment | [.devcontainer/Dockerfile](.devcontainer/Dockerfile) | `docker --version` |
| GNU make | Convenience wrapper | any | `make --version` |

The toolchain definition is [toolchain/VERSIONS.yaml](toolchain/VERSIONS.yaml); the CI toolchain baseline is in [integration/manifest.json](integration/manifest.json), with what cannot be pinned exactly in [integration/TOOLCHAIN_EXCEPTIONS.md](integration/TOOLCHAIN_EXCEPTIONS.md) (D-235); `python3 scripts/check_toolchain.py --profile ci --strict` checks an environment against it. Development follows [AGENTS.md](AGENTS.md): read the architecture and requirements first, keep to the owning repository's boundaries, and do not change the Core pointer unless explicitly asked.

```bash
git clone --recurse-submodules https://github.com/KritvaOS/kritvaos-community   # modify: creates a local working copy
cd kritvaos-community
cmake --preset debug                                                           # generate: writes build configuration under build/debug
cmake --build build/debug                                                      # modify: writes build outputs under build/debug
ctest --test-dir build/debug --output-on-failure                               # check: runs the host test suite
```

If the clone was made without submodules, run `make submodules` (or `git submodule update --init`) first; the build needs the `core` submodule. The other presets are `release`, `asan` and `ubsan`; see [CMakePresets.json](CMakePresets.json).

## 7. Dependencies and Interfaces

| Dependency | Direction | Kind | Contract | State |
|---|---|---|---|---|
| kritva-core | upstream | Git submodule (`core`) and CMake source dependency | The public API and compatibility contract of Core | Configured in `.gitmodules`; the recorded pointer is the Core commit of the approved integration set in [integration/manifest.json](integration/manifest.json) (D-235), which the `integration-manifest` check compares with it; CI checks the submodule out recursively and builds against it |
| Platform contracts of Core | upstream | Core defines the platform contracts; this repository supplies the runtime and mock and simulated implementations | `core/include/kritva/core/platform/` | Contracts exist upstream; only simulated and mock implementations exist here; no real platform adapter is verified here |
| Third-party libraries | upstream | see [toolchain/VERSIONS.yaml](toolchain/VERSIONS.yaml) | The toolchain definition | Not listed individually here |
| kritva-program | upstream | governance and status | status schema 2.0 ([status/README.md](status/README.md)) | planning-only reporting; no program credit |
| kritva-sense, kritva-mind, kritva-motion, kritva-skill, kritva-sdk, kritva-sim | peers | Git submodules (`sense`, `mind`, `motion`, `skill`, `sdk`, `sim`) only | none | Registration-only: registered in `.gitmodules` with a recorded pointer; no source, build or runtime link exists here, and none of them has a top-level `CMakeLists.txt` at its recorded commit; the conditional `add_subdirectory` hooks in [CMakeLists.txt](CMakeLists.txt) would build one only if it gained one. CI fetches only `core`, so these pointers are not fetched; [integration/manifest.json](integration/manifest.json) records them as registration-only (D-235) and the `integration-manifest` check compares them with it; the Sense-to-Motion harness uses the D-201 pins of Sense and Motion from the manifest's integration set, not these pointers |
| Control Plane | peer | none attached | none | The implementation is private to the Enterprise/RaaS programme and the repository planned in D-144 is not created; the public API contract is the separate repository `kritva-control-plane-api`, a 0.x proposal that is not approved (D-205 in kritva-program). The SDK (`kritva-sdk`, D-149) is intended to consume that API once it is approved. No source or runtime link exists here |
| kritva-actuator family and other Kritva repositories | peers or downstream | none attached | none | PLANNED or PROPOSED in the program's repository plan; no source or runtime link exists here |

Five kinds of relationship are kept apart: program ordering, Git submodule, source or build dependency, runtime integration, and governance or status reporting. A PROPOSED or PLANNED dependency is not an integration that exists.

## 8. Milestones and Implementation Plan

Work is organised in milestones, each with a folder under [planning/milestones/](planning/milestones/). The milestone IDs and their repository-declared status, from [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md):

| Milestone | Subject | Repository-declared status |
|---|---|---|
| KOS-I2 | Application runtime (host, composition, configuration, observation, failure handling, reference demo) | IMPLEMENTED; predecessor baseline |
| KOS-I3 | Device and endpoint integration | IMPLEMENTED; human safety review CLOSED (kritva-program gate record C014, 2026-11-20); software contract only |
| KOS-I4 | Remote layer: protocol, transport, Edge host, remote endpoint, distributed failure handling, Nexus to Edge demo | Software implementation complete; human safety review CLOSED (kritva-program gate record C015, 2026-11-20); KOS-CI-001 (Release, ASan and UBSan in CI) CLOSED (gate record C011); software contract only |
| KOS-M0 | V2-M0 governance task KOS-COMMUNITY-M0-001 (security mailbox verification) | DESCOPED by the owner (kritva-program D-119); not tested, not accepted, no credit |

V2 program milestones. The repository milestones the program records for Community, from [planning/MILESTONE.md](planning/MILESTONE.md) (which follows kritva-program `v2/planning/milestones.json`; the program record wins on any disagreement):

| ID | Program milestone | Status recorded here | Outcome (proposed) |
|---|---|---|---|
| V2-M0-COMMUNITY-001 | V2-M0 FOUNDATION | DESCOPED (D-119); no credit | Security reporting path working (SECURITY.md contact tested). |
| V2-M1-COMMUNITY-001 | V2-M1 STUDIO | PROPOSED; three planning rows mapped by kritva-program D-217, Community-002 accepted (D-218) (see [planning/MILESTONE.md](planning/MILESTONE.md)) | Public architecture description matches the approved capability contracts. |
| V2-M3-COMMUNITY-001 | V2-M3 CONTROL PLANE | PROPOSED; no tasks yet | Public integration guide matches the control-plane contract. |
| V2-M7-COMMUNITY-001 | V2-M7 LIVE & RESULTS | PROPOSED; no tasks yet | Public documentation reflects the live and results interfaces. |
| V2-M8-COMMUNITY-001 | V2-M8 PRODUCTION | PROPOSED; no tasks yet | Release, security disposition and licence review complete. |

The approved plan register in kritva-program (D-109) also lists Community planning rows in V2-M2 and V2-M5 (build and simulator artifact handoff, simulator job execution), phases in which Community has no repository milestone; those rows are not tasks here. Where the SDK, Studio, Control Plane and Sim live is decided in kritva-program D-144, as superseded for the SDK by D-149 (the separate repository `kritva-sdk`), for Studio by D-166 (the separate repository `kritva-studio`), for the Control Plane by D-205 (private implementation in the Enterprise/RaaS programme; public API contract in `kritva-control-plane-api`) and for Sim by D-206 and D-208 (the separate repository `kritva-sim`). The six SDK planning rows moved to `kritva-sdk` (D-151, D-152) and the two Studio rows to `kritva-studio` (D-169, D-170). [docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md](docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md) describes every component's placement, contract and maturity. The target dates are in the program record and are proposed planning dates, not delivery commitments.

The current milestone pointer is [planning/README.md](planning/README.md), which names KOS-I4 as current, the same as [planning/MILESTONE.md](planning/MILESTONE.md) and [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md); if they ever disagree, treat the status document as the later record and check all three. Planned V2 work is not listed as repository tasks: [planning/MILESTONE.md](planning/MILESTONE.md) records proposed Community milestones that hold no tasks until kritva-program baselines them. Those are this repository's own planning records: central acceptance and baseline membership are decided in kritva-program, and dates are planning information, not delivery commitments. [project/roadmap/ROADMAP.md](project/roadmap/ROADMAP.md) holds the longer roadmap and is a plan, not a commitment.

## 9. Tasks and Acceptance Criteria

- **Where tasks live.** The `TASKS.md` of each milestone under [planning/milestones/](planning/milestones/) (task IDs I2-xxx, I3-xxx and I4-xxx; the count is not copied here because it goes stale); [planning/TASKS.md](planning/TASKS.md) is the general list.
- **Acceptance.** Each milestone folder holds its `ACCEPTANCE_CRITERIA.md`, `REVIEW_CHECKLIST.md` and test plan. The safety gates are listed separately and left unchecked until a human signs them off.
- Work is not accepted because code compiles, a commit or merged pull request exists, a test passes locally or a milestone says "Done". Public API changes, boundary changes, safety and security behaviour, real-time guarantees and major dependency changes need human review ([AGENTS.md](AGENTS.md)).

## 10. Status Reporting and Program Integration

**Progress view.** [status/STATUS.md](status/STATUS.md) is a generated progress view: a bar of accepted weight, with execution, evidence, acceptance and release readiness kept apart. `scripts/progress_report.py` renders it from the pinned snapshot `status/program_snapshot.json`, which kritva-program writes (`tools/publish_repo_progress.py`, decision D-120). The `progress-check` workflow runs on pull requests and on pushes to main, runs `python3 scripts/progress_report.py --check` (read-only), and fails when the report and the snapshot differ or when the snapshot is more than 60 days old (kritva-program D-165). The view is a derived snapshot of the program and can lag it; it records no acceptance, and its figures are not repeated in this README (README standard, rule 4).

`status/status.json` (schema 2.0, workstream COMMUNITY) is generated by `scripts/gen_status.py`; never edit it by hand. It reports the tasks listed in those milestone files (no count is copied here). This repository reports facts only and earns no program credit; credit comes only from the baseline, approvals and evidence recorded in kritva-program ([status/README.md](status/README.md)).

| Dimension | Source record | Authority |
|---|---|---|
| Execution | the milestone `TASKS.md` files, reported in `status/status.json` (`COMPLETE` means the task's status says Done) | The task owner records it |
| Evidence | each task's `ACCEPTANCE_CRITERIA.md` (a criteria reference, never proof) and the owner-curated [status/evidence.json](status/evidence.json) (commit-bound CI runs) | The author records it; a reviewer other than the author checks it |
| Acceptance | the milestone acceptance criteria, the architect review, and the central approvals in kritva-program | The independent reviewer and the owner, never a status report |
| Release readiness | the release checklist ([project/releases/RELEASE_CHECKLIST.md](project/releases/RELEASE_CHECKLIST.md)) and the safety gates (closed for the software contract only; see section 13) | The owner, through the central gates |

A run recorded in the evidence file is a fact about a commit, not acceptance. A generated view is a snapshot that can lag its inputs, cannot approve its own work and does not establish program credit; `readiness` in the report is a fixed default and is not safety clearance.

## 11. Build, Test, Regression and Validation

CI runs six workflows, following the [Kritva CI policy](https://github.com/KritvaOS/kritva-standard/blob/main/ci/CI_POLICY.md): `Preflight`, `commit-message-check` and `secret-scan` start by themselves, and the long validations are started by hand (**Actions**, the workflow, **Run workflow**). Nothing runs on a schedule. `make check` is a local command and is not the same as CI.

| Workflow | Trigger | What it runs |
|---|---|---|
| `Preflight` (check `Preflight (light)`) | pull requests; push to `main` | one job with every light check: the CI policy check (`scripts/ci/check_ci_policy.py`); the source-header check; the README checker's tests, structure and facts checks; the status generator tests, status facts, schema checksum and schema validation; the progress report against its snapshot; the Makefile gate-target test; the integration manifest check (D-235: gitlinks, harness pins, pinned tags and the SDK's `PROVENANCE.json`, enforced); the clang-format ratchet; and `make test-light`, a Debug build with this repository's CTest tests, on the runner's compiler and not in the development container. Every part runs, also after another one failed |
| `KritvaOS CI` (`ci.yml`) | by hand, on one exact commit | in the development container: toolchain validation; a Debug build and the whole `ctest` suite (Core's tests too); the `release`, `asan` and `ubsan` presets (build and `ctest`); the Makefile gate-target test; the source-header check; the clang-format ratchet. `complete` runs all of it; another choice runs one part and is recorded as not complete |
| `commit-message-check` | pull requests | the unit tests of both commit checkers, then `check_commit_messages.py` on the commits in the pull request (rejects session trailers and links) and `check_commit_format.py` on the same commits (the D-053 form; blocking since D-061) |
| `secret-scan` | push; pull requests; manual dispatch | gitleaks |
| `Sense-to-Motion harness` | by hand, on one exact commit | reads the D-201 pins of kritva-sense and kritva-motion from [integration/manifest.json](integration/manifest.json), checks both out at those commits and runs `make test-sense-motion` (simulation only) |
| `Integration set` | by hand, on one exact commit | integration set IS-001 at the pins in [integration/manifest.json](integration/manifest.json), as the Owner chose for the first integration job (KCI-X-03, 2026-12-24): kritva-sense `make test-unit` and kritva-motion `make test` at their pins; the Sense-to-Motion chain with its negative controls (`make test-sense-motion`); a deliberate break (Motion at the wrong commit) that must fail the harness; and the kritva-core Debug build and `ctest` at the pinned gitlink. Simulation and build only: Core exchanges no data with Sense or Motion at these pins, so no step connects them, and no hardware, safety or readiness claim is made |

The planning record once said Release, ASan and UBSan results were local evidence only. KOS-CI-001 (Release, ASan and UBSan in CI) is now CLOSED (kritva-program gate record C011), and D-143 made those jobs required checks. Under the CI policy they are started by hand; a pull request that changes C++ code names its `KritvaOS CI` run on the final commit, or says that it is missing. A CI run is a fact about a commit, not acceptance.

**Required checks.** The `protect-main` ruleset requires these status checks on `main` (read from the GitHub API on 2026-12-30): `source-header-check`, `status-report-check`, `secret-scan`, `commit-message-check`, `progress-check`, `readme-check`, `Build and Test (asan)`, `Build and Test (ubsan)`, `Toolchain Validation`, `Build and Test`, `Build and Test (release)`, `Integration manifest`. Only `secret-scan` and `commit-message-check` of these still start by themselves. The Owner replaces the other ten with `Preflight (light)` when that workflow is merged; a former name that stays required leaves every pull request pending, because nothing reports it any more. It also requires Code Owner review and resolved review threads. `Sense-to-Motion harness` and `Integration set` are not required checks. `python3 scripts/check_readme_facts.py --print-required-checks` regenerates this sentence from the API and `python3 scripts/check_readme_facts.py --live` fails when it differs from the ruleset; CI runs only the offline checks, so after a ruleset change this list is updated by hand from that command.

| Command | Effect | Notes |
|---|---|---|
| `make help`, `make info`, `make docs`, `make tree`, `make environment`, `make status`, `make branch`, `make submodule-status`, `make git-hooks`, `make header-check-version` | read-only | information only |
| `make header-check` | check | source-header lint |
| `make format-check` | check | clang-format 18 ratchet: no tracked C/C++ file may need more formatting changes than [config/clang_format_baseline.json](config/clang_format_baseline.json) allows, and a new file must be formatted; `scripts/lint/check_format.py --update-baseline` lowers entries after reformatting and never raises one; needs clang-format 18 (the development container has it) |
| `make check` | check | runs `header-check` only; it does not build or test |
| `make integration-manifest-check`, `make integration-manifest-test` | check | `integration-manifest-check` compares the gitlinks and the Sense-to-Motion harness with [integration/manifest.json](integration/manifest.json) and fails on a discrepancy, as CI does (`--enforce`, D-235); registration-only gitlinks are exempt; `scripts/check_integration_manifest.py --remote --sdk-provenance FILE` adds the pinned tags and an SDK provenance record; `integration-manifest-test` runs the checker's tests |
| `make check-readme` | check | structural check of this README (metadata, topics, relative links, placeholders) and the README facts check (workflow count and table, form of the required-check list); a PASS does not show the content is accurate; not part of `make check` |
| `make pre-pr` | check | runs `make check` and `make status` |
| `make preflight` | generate (writes `build/debug`) | the CI checks that run on this machine, locally: the CI policy check, the header check (`make check`), the README check and its tests, the commit checker tests and the commit checks over your branch commits, the progress report check, the status generator tests, the status facts check, the status schema check, the integration manifest tests and check, the CMake debug build with CTest (`make build-test`, which needs `cmake` and the `core` submodule) and the Makefile gate-target test (`make make-targets-test`); lists every failure; run `git fetch origin` first; it does not run `secret-scan` or the toolchain validation and does not replace CI |
| `make hooks-install`, `make preflight-hook-off` | modify | `hooks-install` makes `git push` run `make preflight` in this clone; `preflight-hook-off` turns that off (`git push --no-verify` skips it once) |
| `make submodules` | modify (fetches every registered submodule: `core`, `sense`, `mind`, `motion`, `skill`, `sdk`, `sim`) | needs network |
| `make clean` | modify (deletes local generated artefacts) | local only |
| `make build`, `make test-unit`, `make test-integration`, `make test` | generate (writes `build/debug`) | `build` configures with the Debug preset and builds (needs the `core` submodule); `test-unit` runs this repository's CTest tests named `*_unit`, `*_hygiene` or `*_consistency` and the Python tool tests; `test-integration` runs those named `*_integration`, `*_system` or `*_sanity`; `test` runs the whole CTest suite (Core's tests too), the Python tool tests and the Sense-to-Motion harness, which needs `KRITVA_SENSE_DIR` and `KRITVA_MOTION_DIR` set to checkouts at its pins, and fails if any step fails |
| `make e2e`, `make test-sense-motion` | check | the first simulated slice, Sense to Motion: runs the harness in [tests/python/sense_motion/](tests/python/sense_motion/README.md) against checkouts at its pins, set in `KRITVA_SENSE_DIR` and `KRITVA_MOTION_DIR`; `e2e` is another name for `test-sense-motion`; in CI it runs only when started by hand, in the `Sense-to-Motion harness` and `Integration set` workflows |
| `make test-light` | generate (writes `build/light`) | a Debug build and this repository's CTest tests without Core's own, as the light check in CI runs them; needs the `core` submodule |
| `make lint`, `make docs-check` | check | `lint` is the source-header check (no clang-tidy or other static analysis yet); `docs-check` is `make check-readme` (README only; other Markdown files are not checked) |
| `make test-regression`, `make acceptance` | read-only | exit 3 (NOT_IMPLEMENTED), never a pass: no regression inventory exists here, and acceptance is decided in kritva-program |

`make build` and the `make test*` targets wrap the Debug preset and CTest shown in section 6; the other presets are run with `cmake` directly. A passing `make check` confirms only that the source-header check passed: it does not build or test the code, run the status checks or run any other CI workflow. Passing CI shows that the workflows' own commands passed on that commit. It does not show that the design is right, that a gate is closed, that the runtime meets a real-time requirement or that a robot using it is safe. No hardware, real-time or physical test exists here.

## 12. Git Workflow and Review

Controlling statement: [AGENTS.md](AGENTS.md), section 48, "Program Governance Rules" gives the D-053 form: `type(scope): summary` with one `Task:` or `Tasks:` footer, small logical commits and a merge-commit merge. [CONTRIBUTING.md](CONTRIBUTING.md) section 20 gives the same rule (D-062). The owner adopted the Kritva commit standard in this repository (D-061, the community part of PD-019): the `commit-message-check` workflow runs `scripts/security/check_commit_format.py` on every commit in a pull request, together with the `Claude-Session:` trailer and session-link check. Work on a branch and open a pull request; do not push to `main`, force-push a shared branch or rewrite history without the owner's explicit approval. `main` is protected by the `protect-main` ruleset, which requires the status checks listed in section 11 and Code Owner review (D-040, D-143); with one owner the PR author cannot self-approve, so use the owner bypass or a second reviewer. Submodule changes are committed in the submodule's own repository, and this repository's pointer is not changed unless explicitly requested.

**Outside contributions:** this repository is not open to outside contributors yet, and will not be in 2027 unless the owner decides otherwise (owner decision, 2026-12-29). That is why it has no issue templates, no Discussions and no code of conduct, and why the commit checker's task IDs come from the program record, which outsiders cannot obtain. If the owner opens the repository to outside contributors later, the terms in [CONTRIBUTING.md](CONTRIBUTING.md) (Developer Certificate of Origin, D-140) apply, and templates, a code of conduct and one contact channel come with that decision.

## 13. Safety and Security

This repository contains software for robotic devices, including an actuator write path (motor commands, limits, a heartbeat-timeout stop and fault-to-safe-state behaviour) that is exercised only against mock devices and a simulated transport. It is not a safety-certified component and no safety case is made for it. The KOS-I3 and KOS-I4 human safety reviews are CLOSED (kritva-program gate records C014 and C015, 2026-11-20; recorded in [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md)): the KOS-I3 review (`MotorCommand`, motor limits, fault-to-zero behaviour, velocity command semantics, mock safety behaviour, any future mapping to physical actuator control) and the KOS-I4 review (the actuator write paths: Edge limit validation, duplicate and replay protection, heartbeat-timeout stop, fault-to-safe-state). **The closures cover the software contract only and do not approve a physical actuator deployment** (see [docs/architecture/hardware/DRIVER_SAFETY_CONTRACT.md](docs/architecture/hardware/DRIVER_SAFETY_CONTRACT.md)). Software tests, mock devices and simulation do not establish physical safety, and nothing here should be called validated or safe on that evidence. The safety gate records are kept centrally in kritva-program, not only here.

**Reporting a vulnerability:** follow [SECURITY.md](SECURITY.md). It names GitHub private vulnerability reporting as the first route and gives a direct-contact fallback. The Security Owner reports having tested the reporting route on 18 October 2026 (D-068); that is ATTESTED, not independently verified: the independent mailbox test (PD-017) was waived by the owner (D-119) and not performed. Nothing here promises a response time. Never put details of an unfixed vulnerability in a public issue, pull request or commit message.

- Never commit secrets, private keys, tokens, passwords or production data. Use obviously fake values. The `secret-scan` workflow runs on every push and pull request; do not add allowlist entries to silence it.
- If a secret is committed by mistake, tell the Security Owner at once; removing it in a later commit does not make it safe.

## 14. Release and Versioning

The build version is set in [CMakeLists.txt](CMakeLists.txt) (0.1.0) and the release notes are in [CHANGELOG.md](CHANGELOG.md). The release checklist and matrix are in [project/releases/](project/releases/). The repository is pre-alpha: APIs, module boundaries and interfaces may change significantly, and no release is recorded by this README. A release is complete only when the release gate and the open safety gates are met, not when code is merged.

## 15. Ownership and Escalation

| Role | Responsibility |
|---|---|
| Repository owner (Dinesh; `.github/CODEOWNERS`) | Directs the work, decides, approves and merges |
| Security Owner | Handles vulnerability reports and committed secrets |
| Independent reviewer (architect) | Reviews and accepts tasks against the milestone acceptance criteria |
| Human safety reviewer | Signed off the KOS-I3 and KOS-I4 safety reviews (closed 2026-11-20; software contract only) |
| Implementers (people and agents) | Implement approved scope, write tests, record evidence and follow `AGENTS.md` |

## 16. Related Repositories and References

| Repository | Relationship |
|---|---|
| [kritva-program](https://github.com/KritvaOS/kritva-program) | Program plan, baseline, decisions, approvals, status consolidation, README standard |
| [kritva-core](https://github.com/KritvaOS/kritva-core) | The `core` submodule: the platform-independent runtime foundation library |
| [kritva-sense](https://github.com/KritvaOS/kritva-sense) | The `sense` submodule: registration-only, not integrated |
| [kritva-mind](https://github.com/KritvaOS/kritva-mind) | The `mind` submodule: registration-only, not integrated |
| [kritva-motion](https://github.com/KritvaOS/kritva-motion) | The `motion` submodule: registration-only, not integrated |
| [kritva-skill](https://github.com/KritvaOS/kritva-skill) | The `skill` submodule: registration-only, not integrated |
| [kritva-sdk](https://github.com/KritvaOS/kritva-sdk) | The `sdk` submodule: registration-only, not integrated |
| [kritva-sim](https://github.com/KritvaOS/kritva-sim) | The `sim` submodule: registration-only, not integrated |

## 17. License

Apache License 2.0 for the code in this repository. Copyright (c) 2026 Kritva Robotics Private Limited. See [LICENSE](LICENSE) and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution and licensing terms. The owner confirmed Apache-2.0 as the licence of this repository (program decision D-064). The documents say the same without the word "permanently": [CONTRIBUTING.md](CONTRIBUTING.md) states the Apache-2.0 licence, and [docs/architecture/KRITVA_VISION.md](docs/architecture/KRITVA_VISION.md) (REFERENCE) says that future components outside this repository may be licensed differently. That is a statement of intent, not a licence term; only the licence file governs.
