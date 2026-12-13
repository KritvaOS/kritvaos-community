# Kritva Repository Architecture

**Current state (2026-12-13).** KritvaOS is built from separate repositories. This repository, `kritvaos-community`, is the system architecture and integration repository: it holds the root `ARCHITECTURE.md`, the runtime and hardware-abstraction libraries, examples, tests and planning, and it attaches the capability repositories as pinned Git submodules (section 4). The roster and order of repositories are owned by kritva-program (`v2/planning/repo-pipeline.json`), and program decisions are recorded in kritva-program `v2/DECISIONS.md` (section 33). Sections that still show a single source tree (for example sections 8 to 15, 18 to 20 and 84) describe the intended layout inside each owning repository or a future destination, not what this repository contains; each section says which.

## 1. Purpose

This document defines how the Kritva source tree is organized to implement the system architecture defined in the root [`ARCHITECTURE.md`](../../ARCHITECTURE.md).

It answers:

- Where each Kritva component lives
- Which components are tightly coupled
- Where repository boundaries may exist
- How dependencies should flow
- How Git submodules may be used
- How hardware, software, simulation, and verification are organized
- How the repository can evolve without premature fragmentation

The repository architecture is an implementation structure, not a replacement for the system architecture.

---

## 2. Relationship to System Architecture

The architectural hierarchy is:

```text
ARCHITECTURE.md
      ↓
System / Component Boundaries
      ↓
REPOSITORY_ARCHITECTURE.md
      ↓
Source Tree
      ↓
Build / Test / Verification
```

The root `ARCHITECTURE.md` defines **what the system is**.

This document defines **where the implementation lives**.

---

## 3. Repository Philosophy

Kritva should initially optimize for:

1. Architectural clarity
2. Fast cross-layer development
3. Easy simulation
4. Easy verification
5. Low integration overhead
6. Reusable interfaces
7. Clear ownership
8. Controlled dependency direction

The project should avoid splitting repositories merely because directories represent different components.

Repository boundaries should be introduced when there is a concrete engineering or organizational reason.

---

## 4. Repository Model

KritvaOS uses **separate repositories with one integration repository**.

`kritvaos-community` is the integration point. The capability and library repositories are attached here as Git submodules, each pinned to a reviewed commit:

| Path here | Repository | Role |
|---|---|---|
| `core/` | [KritvaOS/kritva-core](https://github.com/KritvaOS/kritva-core) | Core Foundation library; the runtime and hardware layers here build against it |
| `sense/` | [KritvaOS/kritva-sense](https://github.com/KritvaOS/kritva-sense) | Sense data contract and reference validator |
| `mind/` | [KritvaOS/kritva-mind](https://github.com/KritvaOS/kritva-mind) | Mind request, context and result contracts |
| `motion/` | [KritvaOS/kritva-motion](https://github.com/KritvaOS/kritva-motion) | Motion command and state contract |
| `skill/` | [KritvaOS/kritva-skill](https://github.com/KritvaOS/kritva-skill) | Skill manifest and execution contract |
| `sdk/` | [KritvaOS/kritva-sdk](https://github.com/KritvaOS/kritva-sdk) | Developer-facing Python SDK (kritva-program D-149) |
| `sim/` | [KritvaOS/kritva-sim](https://github.com/KritvaOS/kritva-sim) | Simulation artifact and scenario/replay contracts (D-206) |

Only `core/` is a build dependency of this repository. The other submodules are registered with no source, build or runtime link here; see [README.md](../../README.md) for the integration state and [CROSS_CAPABILITY_ARCHITECTURE.md](CROSS_CAPABILITY_ARCHITECTURE.md) for how the capability contracts relate.

Other repositories in the program are separate and are not attached here:

| Repository | Role |
|---|---|
| [KritvaOS/kritva-program](https://github.com/KritvaOS/kritva-program) | Program decisions, baseline, approvals, status and tooling |
| [KritvaOS/kritva-studio](https://github.com/KritvaOS/kritva-studio) | Developer workflow application, through the SDK (D-166) |
| [KritvaOS/kritva-control-plane-api](https://github.com/KritvaOS/kritva-control-plane-api) | Public Control Plane API contract (D-162); the implementation is private (D-156, D-205) |
| [KritvaOS/kritva-actuator](https://github.com/KritvaOS/kritva-actuator) and its child repositories (`-s`, `-m`, `-l`, `-embedded`) | Actuator family: KritvaOS-facing driver and integration in the parent, firmware in `-embedded`, variant mechanical design in `-s`, `-m`, `-l` |

Whether and how any of these is attached here is decided in kritva-program.

---

## 5. How the Model Evolved

The project began as a single modular monorepo, because pre-alpha changes often crossed several layers and the boundaries were not yet known. The original plan placed `core/`, `sense/`, `mind/`, `motion/`, `skill/`, `sim/`, `sdk/`, `hardware/`, `drivers/` and `soc/` in one tree.

The capability layers were split into their own repositories once the criteria of section 48 held for them: each has its own contract, version, owner, acceptance criteria and CI, and each is reviewed and tagged on its own cadence. The monorepo layout is kept in this document only as the source of the directory names used inside each repository.

Cross-layer work is now coordinated by:

- versioned contracts in the owning repository, consumed only through declared, pinned versions;
- submodule pointers here, changed only by an explicit, reviewed pointer update;
- the capability contract inventory and compatibility matrix (kritvaos-community task `PROPOSED-NEW-COMMUNITY-018-01`, authorized by kritva-program D-227);
- program decisions in kritva-program for anything that changes ownership or placement.

---

## 6. Top-Level Directory Structure

Main directories and files of this repository (main branch, 2026-12-13; planning notes and hidden configuration directories are left out):

```text
kritvaos-community/
│
├── core/  sense/  mind/  motion/  skill/  sdk/  sim/   (Git submodules, section 4)
│
├── runtime/        KOS runtime library
├── hardware/       hardware abstraction, mock, remote and transport libraries (section 16)
├── examples/
├── tests/
├── config/
├── toolchain/
├── scripts/
├── planning/
├── status/
├── project/
│
├── docs/
│   ├── architecture/
│   ├── development/
│   ├── requirements/
│   ├── verification/
│   └── images/
│
├── README.md
├── ARCHITECTURE.md
├── AGENTS.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CMakeLists.txt
├── CMakePresets.json
├── Makefile
├── LICENSE
└── NOTICE
```

There is no `drivers/`, `soc/` or `tools/` directory here, and none is planned in this repository (sections 17 and 18). There is no `docs/adr/` directory (section 33).

---

## 7. Software Components

The main KritvaOS software modules are:

```text
core
sense
mind
motion
skill
sim
sdk
```

Their responsibilities should remain aligned with the system architecture.

Each module is its own repository, attached here as a submodule (section 4). The directory structures shown in sections 8 to 15 are the intended internal layout of each repository and are owned and documented there; the owning repository's README and contract are authoritative when they differ from this document.

---

## 8. `core/`

`core/` contains the platform-independent Kritva Core Foundation.

Recommended structure:

```text
core/
├── include/
│   └── kritva/
│       └── core/
│           ├── types/
│           ├── lifecycle/
│           ├── status/
│           ├── health/
│           ├── statistics/
│           ├── error/
│           ├── event/
│           ├── capability/
│           ├── configuration/
│           └── core.hpp
│
├── src/
├── tests/
│   ├── unit/
│   └── contract/
│
├── examples/
├── docs/
├── scripts/
│
├── CMakeLists.txt
├── CMakePresets.json
├── AGENTS.md
├── README.md
├── ARCHITECTURE.md
├── REQUIREMENTS.md
├── API.md
├── TESTING.md
├── CONTRIBUTING.md
├── INTERNSHIP.md
├── CODEOWNERS
├── CHANGELOG.md
├── VERSION
└── .clang-format
```

Core should remain small and stable.

---

## 9. Core Dependency Boundary

Preferred dependency direction:

```text
Application
    ↓
SDK
    ↓
Skill
    ↓
Mind / Motion
    ↓
Sense
    ↓
Core
```

Core should not depend on higher-level robotics modules.

In particular:

```text
Core
  X→ Mind
  X→ Motion
  X→ Skill
  X→ Sense
  X→ Application
```

This prevents architectural inversion.

---

## 10. `sense/`

`sense/` contains perception and sensor-related software.

Potential structure:

```text
sense/
├── include/
├── src/
├── tests/
│   ├── unit/
│   ├── contract/
│   └── integration/
├── examples/
├── docs/
└── CMakeLists.txt
```

Potential subcomponents may include:

```text
sense/
├── sensors/
├── synchronization/
├── fusion/
├── perception/
├── tracking/
└── estimation/
```

Subdirectories should be introduced only when their interfaces are understood.

---

## 11. `mind/`

`mind/` contains intelligence and reasoning components.

Potential structure:

```text
mind/
├── include/
├── src/
├── models/
├── runtimes/
├── planning/
├── reasoning/
├── world_model/
├── tests/
├── examples/
└── docs/
```

AI model artifacts should not automatically become source-code dependencies.

Model storage and deployment should remain configurable.

---

## 12. `motion/`

`motion/` contains motion and control software.

Potential structure:

```text
motion/
├── include/
├── src/
├── kinematics/
├── dynamics/
├── planning/
├── locomotion/
├── manipulation/
├── control/
├── safety/
├── tests/
└── docs/
```

Low-level hardware drivers should not be placed here merely because they control motors.

Motion should consume hardware abstractions.

---

## 13. `skill/`

`skill/` contains reusable robotic capabilities.

Potential structure:

```text
skill/
├── include/
├── src/
├── skills/
├── composition/
├── lifecycle/
├── tests/
├── examples/
└── docs/
```

Skills may depend on:

```text
Skill
 ├── Mind
 ├── Motion
 └── Sense
```

Skills should not directly depend on hardware-specific drivers.

---

## 14. `sim/`

`sim/` contains simulation and validation integration.

Potential structure:

```text
sim/
├── environments/
├── robots/
├── sensors/
├── actuators/
├── scenarios/
├── digital_twin/
├── sil/
├── hil/
├── regression/
├── tests/
└── docs/
```

Simulation should reuse the same APIs used by physical implementations wherever practical.

---

## 15. `sdk/`

`sdk/` contains developer-facing interfaces.

Potential structure:

```text
sdk/
├── include/
├── src/
├── examples/
├── tools/
├── bindings/
├── tests/
└── docs/
```

The SDK should expose supported customer-facing APIs without exposing unnecessary internal implementation details.

---

## 16. Hardware Directory

`hardware/` contains the KOS-I3 hardware abstraction and the libraries built on it:

```text
hardware/
├── abstraction/   device and endpoint interfaces (library; depends on Core only)
├── mock/          mock devices and endpoints for tests and examples (no driver, bus or transport)
├── remote/        Nexus-side remote proxies and the Edge service (KOS-I4)
└── transport/     Nexus-Edge protocol and transport layer, with a simulated transport (KOS-I4)
```

The abstraction is described in [DEVICE_ENDPOINT_ARCHITECTURE.md](hardware/DEVICE_ENDPOINT_ARCHITECTURE.md), and what a real actuator driver must provide is in [DRIVER_SAFETY_CONTRACT.md](hardware/DRIVER_SAFETY_CONTRACT.md).

The endpoint abstraction is a software abstraction only. This repository owns no concrete device driver, no firmware and no physical safety authority (kritva-program D-229).

Integration adapters between the capability contracts and the endpoint abstraction belong here: for example, Motion's Execution Backend Interface implemented over actuator endpoints, and Sense sample producers over sensor endpoints. Capability repositories do not depend on this repository (D-229).

---

## 17. Drivers

Concrete drivers do not live in this repository (kritva-program D-229):

| Kind | Where it lives |
|---|---|
| Platform services (scheduler, clock, timer, watchdog) | Contracts in kritva-core; implementations in platform adapters supplied by the integrator |
| Actuator driver facing KritvaOS | The kritva-actuator parent repository (`software/`) |
| Actuator firmware | kritva-actuator-embedded |
| Sensor drivers | A sensor-driver repository, created only when a real sensor task exists |

Drivers implement the endpoint interfaces of section 16 and depend downward toward hardware. When implementation of the kritva-actuator driver starts, it needs the endpoint abstraction as a dependency; at that point the owner decides between pinning this repository from the actuator parent and moving the abstraction into a dedicated repository (D-229). Neither happens automatically.

---

## 18. SoC Directory

The `soc/` directory contains hardware/software co-design assets for Kritva compute platforms.

```text
soc/
├── nexus/
└── edge/
```

Each platform is treated as a family rather than one fixed chip.

No `soc/` directory exists in this repository. Sections 18 to 20 describe the intended structure of future Nexus and Edge platform repositories; where they are created is a kritva-program decision.

---

## 19. Nexus Repository Structure

Recommended initial structure:

```text
soc/nexus/
├── rtl/
├── sw/
├── fpga/
├── renode/
├── sim/
├── verification/
├── docs/
├── tests/
├── scripts/
└── README.md
```

Potential future separation:

```text
kritva-nexus-hw
kritva-nexus-sw
kritva-nexus-verification
```

should happen only when justified.

---

## 20. Edge Repository Structure

Recommended initial structure:

```text
soc/edge/
├── rtl/
├── sw/
├── fpga/
├── renode/
├── sim/
├── verification/
├── docs/
├── tests/
├── scripts/
└── README.md
```

Edge software may include:

- Firmware
- Drivers
- Real-time runtime
- Communication stack
- Local diagnostics

---

## 21. Nexus / Edge Boundary

The repository should preserve the conceptual boundary:

```text
Nexus
├── System-level compute
├── AI
├── Vision
├── Planning
└── Global services

Edge
├── Real-time compute
├── Motion control
├── I/O
├── EtherCAT
└── Local diagnostics
```

However, the physical implementation may vary by product.

---

## 22. Subnode and Endpoint

Subnode and Endpoint implementations may be distributed across:

```text
hardware/                 (this repository: abstraction, mock, remote)
device-family repositories (concrete drivers and firmware, section 17)
future Edge platform repositories
```

depending on their ownership and implementation.

The architectural model is:

```text
Nexus
  ↓
Edge
  ↓
Subnode
  ↓
Endpoint
```

The repository does not need one directory for every architectural abstraction.

---

## 23. Tests Directory

The top-level `tests/` directory provides cross-component verification.

Recommended structure:

```text
tests/
├── unit/
├── contract/
├── integration/
├── system/
├── simulation/
├── renode/
├── fpga/
├── hil/
└── regression/
```

Component-specific unit tests should remain near their implementation.

Cross-component tests belong in the top-level verification structure.

---

## 24. Test Ownership

A useful rule is:

```text
Component behavior
    → Component tests

Interface behavior
    → Contract tests

Cross-component behavior
    → Integration tests

System behavior
    → System tests

Hardware behavior
    → FPGA / HIL tests
```

This prevents the top-level test directory from becoming a second source tree.

---

## 25. Examples

`examples/` contains small, runnable demonstrations.

Potential examples:

```text
examples/
├── core/
├── sense/
├── motion/
├── skill/
├── mind/
├── sdk/
├── simulation/
├── nexus/
└── edge/
```

Examples should demonstrate supported public interfaces.

---

## 26. Tools

`tools/` contains developer and validation utilities.

Examples:

```text
tools/
├── cli/
├── codegen/
├── analysis/
├── testing/
├── simulation/
├── documentation/
└── packaging/
```

Tools should not become a dumping ground for application logic.

---

## 27. Scripts

`scripts/` contains repository-level automation.

Examples:

```text
scripts/
├── build/
├── test/
├── lint/
├── format/
├── ci/
├── release/
└── documentation/
```

Scripts should be small, reproducible, and documented.

---

## 28. Documentation Structure

Recommended documentation layout:

```text
docs/
├── architecture/
├── requirements/
├── api/
├── verification/
└── adr/
```

---

## 29. Architecture Documentation

```text
docs/architecture/
├── REPOSITORY_ARCHITECTURE.md
├── SOC_ARCHITECTURE.md
├── FPGA_ARCHITECTURE.md
├── RENODE_ARCHITECTURE.md
├── DISTRIBUTED_COMPUTING.md
├── REALTIME_ARCHITECTURE.md
├── SAFETY_ARCHITECTURE.md
└── SECURITY_ARCHITECTURE.md
```

The root `ARCHITECTURE.md` remains the canonical system-level architecture.

---

## 30. Requirements Documentation

```text
docs/requirements/
├── SYSTEM_REQUIREMENTS.md
├── CORE_REQUIREMENTS.md
├── HARDWARE_REQUIREMENTS.md
├── REALTIME_REQUIREMENTS.md
├── SAFETY_REQUIREMENTS.md
└── SECURITY_REQUIREMENTS.md
```

Requirements should be traceable to implementation and verification.

---

## 31. API Documentation

```text
docs/api/
├── CORE_API.md
├── SENSE_API.md
├── MIND_API.md
├── MOTION_API.md
├── SKILL_API.md
├── SDK_API.md
└── HARDWARE_API.md
```

Stable public APIs should be distinguished from internal APIs.

---

## 32. Verification Documentation

```text
docs/verification/
├── VERIFICATION_PLAN.md
├── TEST_STRATEGY.md
├── TRACEABILITY.md
├── SIMULATION.md
├── RENODE.md
├── FPGA.md
└── HIL.md
```

Verification should map back to requirements.

---

## 33. Decision Records

Program-wide decisions (ownership, placement, scope, baselines, gates) are recorded only in kritva-program [`v2/DECISIONS.md`](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md). This repository keeps no second central decision log and has no `docs/adr/` directory (kritva-program D-228).

Repository-local rationale stays in each repository's own format, for example:

| Repository | Decision record |
|---|---|
| kritva-core | `docs/security/SECURITY_DECISIONS.md` and the release reviews under `planning/milestones/` |
| kritva-motion | `architecture/MOTION_DECISIONS.md` |
| kritva-skill | ADRs under `docs/architecture/` |
| kritva-sdk | `docs/adr/` |
| kritva-actuator | `planning/v1/DECISIONS.md` (ACT-DEC records) |

The questions earlier planned here as ADRs are tracked as follows: the repository model in sections 4 and 5; the Core boundary in kritva-core `docs/architecture/BOUNDARIES.md`; hardware abstraction and driver placement in D-229; ROS 2 integration and the real-time model as gaps AG-08 and AG-04 of the [Architecture Gap Closure Proposal v1.1](https://github.com/KritvaOS/kritva-program/blob/main/v2/proposals/ARCHITECTURE_GAP_CLOSURE_v1.1.md) (D-228).

---

## 34. Dependency Direction

The preferred dependency direction is:

```text
Application
    ↓
SDK
    ↓
Skill
    ↓
Mind / Motion
    ↓
Sense
    ↓
Core
    ↓
Hardware Abstraction
    ↓
Drivers / Platform
    ↓
Hardware
```

Hardware implementations must not force dependencies upward into application-level modules.

---

## 35. Dependency Rules

### Rule 1 — Core is foundational

Core must not depend on higher-level robotic modules.

### Rule 2 — Higher layers consume lower-layer contracts

Higher layers should use interfaces rather than implementation details.

### Rule 3 — Hardware dependencies stay below abstraction

Robot-specific hardware code should not leak into Mind or Skill.

### Rule 4 — Simulation follows interfaces

Simulation should implement or emulate the same contracts where practical.

### Rule 5 — Tests may observe multiple layers

Verification code may cross boundaries when validating system behavior.

---

## 36. Public vs Internal APIs

Each component should distinguish:

```text
Public API
Internal API
Experimental API
```

Suggested convention:

```text
include/kritva/
    → supported public interfaces

src/
    → implementation

internal/
    → implementation-specific interfaces
```

Experimental APIs should be explicitly marked.

---

## 37. Include / Dependency Hygiene

Public headers should avoid unnecessary dependencies.

Prefer:

```text
Public API
    ↓
Stable Core Types
    ↓
Minimal Dependencies
```

Avoid exposing:

- Hardware-specific headers
- Vendor-specific types
- ROS2 types
- DDS types
- Internal implementation classes

unless they are intentionally part of the public API.

---

## 38. Build Architecture

CMake is the recommended baseline build system for C++ components.

Potential top-level build:

```text
CMakeLists.txt
CMakePresets.json
```

Each major component should be independently buildable where practical.

Example:

```text
cmake
  ↓
core
sense
motion
mind
skill
sdk
```

---

## 39. Component Build Independence

A component should ideally support:

```text
Build alone
Build with dependencies
Build as part of complete system
```

For example:

```text
core
   → standalone library

core + sense
   → perception development

core + sense + motion
   → robotics integration

full tree
   → system build
```

This is especially useful for internships and parallel development.

---

## 40. Continuous Integration

CI should progressively validate:

```text
Formatting
   ↓
Static Analysis
   ↓
Build
   ↓
Unit Tests
   ↓
Contract Tests
   ↓
Integration Tests
   ↓
Simulation
   ↓
Packaging
```

Hardware CI can be added separately.

---

## 41. Static Analysis

The repository should establish consistent tooling for:

- Compiler warnings
- Clang-format
- Clang-tidy
- Sanitizers
- Static analyzers
- Dependency checks
- License checks
- Security scanning

Tool selection may evolve.

---

## 42. Versioning

The project should maintain explicit versioning.

Recommended files:

```text
VERSION
CHANGELOG.md
```

Public APIs should follow documented compatibility rules.

Early pre-alpha releases may intentionally allow breaking changes.

---

## 43. Release Structure

A release should define:

- Source revision
- API revision
- Hardware compatibility
- Simulation compatibility
- Verification status
- Known limitations

Example:

```text
Kritva v0.1
│
├── KritvaOS
├── Nexus platform revision
├── Edge platform revision
├── Simulation revision
└── Verification status
```

---

## 44. Hardware / Software Version Matrix

As the platform matures, compatibility should be explicit.

Example:

| KritvaOS | Nexus | Edge | Simulation |
|---|---|---|---|
| v0.1 | N0.1 | E0.1 | S0.1 |
| v0.2 | N0.2 | E0.1 | S0.2 |

The exact scheme can evolve.

---

## 45. Git Submodules

Git submodules may be used for components that have:

- Independent ownership
- Independent release cadence
- Significant reuse
- Large repository size
- Separate access requirements
- Stable interfaces
- External collaboration

They should not be used merely to make the directory tree appear modular.

The submodules in use are listed in section 4. A submodule pointer is changed only by an explicit, reviewed update in this repository; changes to a submodule are made and committed in that repository first ([AGENTS.md](../../AGENTS.md)).

---

## 46. Further Repository Candidates

Sim has already been split (kritva-sim, D-206). Remaining candidates are the Nexus and Edge platforms and independent hardware or IP repositories. No component should be split before its boundary is sufficiently stable (section 48).

---

## 47. Hybrid Repository Model

The hybrid model is in use: separate repositories for Core, the capability layers, the SDK and Sim, attached here as submodules, with this repository as the integration point (section 4). Nexus and Edge platform repositories would join the same model when created.

---

## 48. Repository Split Criteria

A component should be considered for repository separation when several of these conditions are true:

1. API boundary is stable.
2. Ownership is distinct.
3. Release cadence is distinct.
4. Component is reused externally.
5. Independent CI is beneficial.
6. Repository size creates meaningful overhead.
7. Access control requires separation.
8. IP/licensing requirements require separation.

If these conditions are not present, keeping the component inside an existing repository is usually simpler.

---

## 49. Repository Ownership

Each major component should eventually have an explicit owner.

Example:

```text
Core          → Core Lead
Sense         → Perception Lead
Mind          → AI Lead
Motion        → Robotics Control Lead
Skill         → Robotics Platform Lead
Sim           → Simulation Lead
Nexus         → Compute Hardware Lead
Edge          → Real-Time Hardware Lead
SDK           → Developer Platform Lead
Verification   → Verification Lead
```

Ownership can be represented using `CODEOWNERS`.

---

## 50. CODEOWNERS

A future `CODEOWNERS` file may define:

```text
/core/          @kritva/core
/sense/         @kritva/sense
/mind/          @kritva/mind
/motion/        @kritva/motion
/skill/         @kritva/skill
/sim/           @kritva/sim
/sdk/           @kritva/sdk
/soc/nexus/     @kritva/nexus
/soc/edge/      @kritva/edge
/tests/         @kritva/verification
```

Actual organization names should follow the project's GitHub organization.

---

## 51. Contribution Model

Contributors should work within defined component boundaries.

A change should normally include:

```text
Requirement
   ↓
Design / API
   ↓
Implementation
   ↓
Tests
   ↓
Documentation
```

Cross-component changes should identify affected owners.

---

## 52. Intern Work Packages

The repository structure should support bounded internship projects.

Example:

```text
Intern 1
   → core/

Intern 2
   → hardware/abstraction/

Intern 3
   → a sensor-driver repository, when a real sensor task exists (section 17)

Intern 4
   → soc/edge/

Intern 5
   → sim/

Intern 6
   → tests/verification/
```

Each work package should have a clear:

- Scope
- API
- Requirements
- Tests
- Acceptance criteria

---

## 53. AI-Assisted Engineering

AI tools may assist contributors with:

- Implementation
- Test generation
- Documentation
- Static analysis
- Refactoring
- Review
- Traceability

However, generated code should pass the same:

```text
Build
Test
Static Analysis
Review
Verification
```

requirements as manually written code.

---

## 54. Generated Artifacts

Generated files should be separated from source where practical.

Avoid committing:

```text
build/
coverage/
generated temporary logs
local cache
IDE metadata
```

Generated source that is required for reproducible builds should have explicit ownership and generation instructions.

---

## 55. Configuration Files

Repository-level configuration may include:

```text
.editorconfig
.clang-format
.gitignore
CMakePresets.json
```

Component-specific configuration should remain local when it does not affect the whole project.

---

## 56. Documentation Ownership

Documentation should follow the architecture it describes.

```text
System Architecture
    → ARCHITECTURE.md

Repository Architecture
    → docs/architecture/REPOSITORY_ARCHITECTURE.md

Core Architecture
    → core/ARCHITECTURE.md

SoC Architecture
    → docs/architecture/SOC_ARCHITECTURE.md

Verification
    → docs/verification/
```

Avoid duplicating the same architecture in multiple documents.

---

## 57. Single Source of Truth

The repository should establish clear sources of truth.

| Topic | Canonical Location |
|---|---|
| System architecture | `ARCHITECTURE.md` |
| Repository architecture | `docs/architecture/REPOSITORY_ARCHITECTURE.md` |
| Requirements | `docs/requirements/` |
| Public APIs | Component headers here; each capability repository's contract |
| Verification | `docs/verification/` |
| Program decisions | kritva-program `v2/DECISIONS.md` (section 33) |
| Repository-local decisions | Each repository's own decision record (section 33) |
| Repository roster and order | kritva-program `v2/planning/repo-pipeline.json` |
| Project overview | `README.md` |

---

## 58. Avoid Documentation Drift

When an architectural boundary changes:

1. Update the canonical architecture.
2. Update repository architecture.
3. Update requirements if necessary.
4. Update implementation.
5. Update tests.
6. Update related documentation.

Architecture documentation should not describe structures that no longer exist.

---

## 59. Integration Branching

The exact Git branching strategy may evolve.

The repository should support:

```text
main
  │
  ├── feature/*
  ├── hardware/*
  ├── simulation/*
  └── release/*
```

The project should prefer short-lived branches and frequent integration once interfaces are stable.

---

## 60. Tagging

Releases should be tagged.

Example:

```text
v0.1.0
v0.2.0
v1.0.0
```

Hardware revisions may use related identifiers.

---

## 61. Security of the Repository

Repository security should include:

- Protected branches
- Review requirements
- Dependency scanning
- Secret scanning
- Signed releases where appropriate
- Controlled hardware/IP repositories
- Access control

Commercial IP should not accidentally be committed to public repositories.

---

## 62. Open Source Boundary

The public KritvaOS repository can contain open software and interfaces.

Future proprietary components may include:

- Commercial hardware
- Silicon implementations
- Specialized accelerators
- Customer-specific IP
- Production security components

The boundary should be explicitly documented before proprietary material is introduced.

---

## 63. Licensing Boundary

The repository should clearly identify licensing for:

```text
Open Source
Third-Party
Commercial
Customer-Specific
Generated
```

Every future independent repository should have its own licensing documentation where required.

---

## 64. Third-Party Dependencies

Third-party dependencies should be:

- Explicit
- Version-pinned or bounded
- License-reviewed
- Security-reviewed
- Reproducible

A dependency should not become a hidden architectural requirement.

---

## 65. ROS2 Repository Boundary

ROS2 integration should not force the entire Kritva repository to depend on ROS2.

Preferred model:

```text
Kritva Core
     │
     ├── Native Kritva interfaces
     │
     └── ROS2 Integration Layer
              │
             ROS2
```

This keeps Kritva architecture independent while supporting the ROS2 ecosystem.

---

## 66. EtherCAT Repository Boundary

EtherCAT should be treated as a communication technology within the hardware and real-time architecture.

Possible organization:

```text
device-family or platform repositories (EtherCAT drivers, section 17)
future Edge platform repositories
tests/ethercat/   (integration tests here, when a real task exists)
```

The exact implementation may later become an independent repository if warranted.

---

## 67. Simulation Repository Boundary

Simulation is a cross-layer concern.

> **Current state (2026-12-08):** the split below has happened. Simulation is the separate repository `kritva-sim` under the SIM workstream (kritva-program D-206, D-208), registered here as the `sim` submodule and not integrated. No in-tree `sim/` source exists. The text below is kept as the original guidance.

Initially:

```text
sim/
```

may remain in the main repository.

Later it may become:

```text
kritva-sim
```

if independent development and release justify the split.

---

## 68. FPGA Repository Boundary

FPGA assets may initially live with their associated SoC:

```text
soc/nexus/fpga/
soc/edge/fpga/
```

If FPGA development becomes independently reusable, it may move to:

```text
kritva-fpga
```

or dedicated platform repositories.

---

## 69. Silicon / IP Repository Boundary

Silicon development may require stronger access control.

Potential future organization:

```text
KritvaOS
    → Open software

Kritva-HW
    → Reference hardware

Kritva-IP
    → Commercial IP

Kritva-Silicon
    → Silicon implementation
```

This is a future possibility, not an immediate requirement.

---

## 70. Customer Program Repositories

Customer-specific development should avoid contaminating the common open repository.

Potential model:

```text
KritvaOS
    │
    ├── Common platform
    │
    └── Customer integration repository
              │
              ├── Customer configuration
              ├── Customer hardware
              └── Customer application
```

Reusable improvements should be evaluated for upstream contribution.

---

## 71. Reference Hardware

Reference hardware should be versioned separately from customer-specific hardware where practical.

Example:

```text
hardware/
├── reference/
│   ├── nexus/
│   └── edge/
└── customer/
```

Customer material should not be placed in a public repository without appropriate authorization.

---

## 72. Robot Definitions

Robot-specific configuration can be organized as:

```text
robots/
├── humanoid/
├── manipulator/
├── mobile/
├── quadruped/
└── aerial/
```

This directory is optional initially.

Robot-specific software should remain in the appropriate module rather than creating large robot-specific forks.

---

## 73. Deployment Artifacts

Deployment artifacts may include:

```text
images/
packages/
firmware/
containers/
models/
configs/
```

These should be generated or released through controlled build pipelines rather than manually committed binaries.

---

## 74. Containerization

Containers may be used for:

- Development
- CI
- Simulation
- AI environments
- Toolchains

Containers should not be assumed to be the deployment mechanism for hard real-time components.

---

## 75. Reproducible Development Environment

The repository should eventually provide:

```text
Dockerfile
docker/
devcontainer/
toolchain/
```

where useful.

The goal is to allow a new developer to reproduce the supported build and test environment.

---

## 76. Cross-Compilation

The repository should support target-specific toolchains as hardware matures.

Potential targets:

```text
x86
ARM
RISC-V
MCU
FPGA
```

Toolchain configuration should be isolated from application source code.

---

## 77. Hardware Build Separation

Hardware build artifacts should not be mixed with software build artifacts.

Example:

```text
build/
├── software/
└── hardware/
```

Actual CI/build implementation may use separate workspaces.

---

## 78. Traceability Across Repository

A complete change should be traceable:

```text
Requirement
    ↓
ADR / Architecture
    ↓
Directory
    ↓
Source File
    ↓
API
    ↓
Test
    ↓
Verification Result
```

This is particularly important for Core, real-time, safety, security, and hardware interfaces.

---

## 79. Initial Implementation Priority

Recommended implementation order:

```text
1. Repository skeleton
2. Core Foundation
3. Core tests
4. Hardware abstraction
5. Minimal Endpoint
6. Minimal Edge
7. Nexus interface
8. Communication path
9. Simulation
10. Renode
11. First vertical slice
12. Sense / Motion integration
13. Skill
14. Mind
15. SDK
```

The exact ordering can change based on the first customer or hardware target.

---

## 80. First Vertical Slice Repository Path

The first complete path should be easy to locate.

Conceptually:

```text
examples/
    robot_vertical_slice/

core/            (submodule)
hardware/
tests/
    integration/
    renode/
device-family repositories   (drivers, section 17)
future Nexus and Edge repositories
```

The objective is to prove:

```text
Application
 → Skill
 → Core
 → Nexus
 → EtherCAT
 → Edge
 → Motor + Encoder
```

and return feedback through the same system.

---

## 81. Repository Success Criteria

The repository architecture is successful when:

1. Developers can identify where a capability belongs.
2. Dependencies have a predictable direction.
3. Components can be developed independently where appropriate.
4. Cross-layer integration remains straightforward.
5. Tests are located according to responsibility.
6. Simulation can reuse production interfaces.
7. Hardware and software development can proceed in parallel.
8. Future repository splits can occur without redesigning the architecture.
9. Customer-specific work can remain isolated.
10. The source tree reflects the system architecture.

---

## 82. Anti-Patterns

The repository should avoid:

### 82.1 Everything in Core

Do not put drivers, robotics algorithms, AI, or applications into Core.

### 82.2 Hardware Leakage

Do not expose vendor-specific hardware types throughout the software stack.

### 82.3 Premature Micro-Repositories

Do not create many repositories before interfaces stabilize.

### 82.4 Duplicate APIs

Do not create competing definitions of the same public interface.

### 82.5 Test Duplication

Do not copy the same integration test into multiple component directories.

### 82.6 Customer Fork Explosion

Do not permanently fork the common platform for every customer.

### 82.7 Documentation Duplication

Do not maintain multiple conflicting architecture documents.

---

## 83. Repository Evolution

The repository may evolve through:

```text
Phase 1
Monorepo
   ↓
Phase 2
Stable Component Boundaries
   ↓
Phase 3
Selected Git Submodules
   ↓
Phase 4
Independent Platform Repositories
   ↓
Phase 5
Open + Commercial Repository Ecosystem
```

The transition should be driven by engineering needs rather than organizational fashion.

As of 2026-12-13 the program is between phase 3 and phase 4: the capability layers, SDK and Sim are separate repositories attached as submodules, and the Nexus and Edge platform repositories do not exist yet.

---

## 84. Recommended Long-Term Repository Model

A possible long-term structure is:

```text
KritvaOS
├── Core
├── Sense
├── Mind
├── Motion
├── Skill
└── SDK

Kritva-Sim
└── Simulation / Digital Twin

Kritva-Nexus
├── RTL
├── FPGA
├── Firmware
└── Verification

Kritva-Edge
├── RTL
├── FPGA
├── Firmware
└── Verification

Kritva-Hardware
└── Reference Platforms

Kritva-IP
└── Commercial Robotics Compute IP
```

This is a target architecture, not a requirement for the current pre-alpha repository.

---

## 85. Final Repository Principle

The repository should reflect the architecture without becoming a constraint on it.

> **Keep the architecture stable, keep implementation modular, and split repositories only when the boundary has earned the split.**

The initial Kritva strategy is therefore:

```text
Common Architecture
       ↓
Modular Monorepo
       ↓
Stable Interfaces
       ↓
Validated Components
       ↓
Selective Git Submodules
       ↓
Independent Repositories Where Justified
```

This provides a practical path from an early open-source project to a larger robotic computing platform.

---

## Status

**Repository Architecture Status:** Pre-Alpha. Revised on 2026-12-13 to the separate-repository model (kritva-program D-228 gap AG-15 and D-229).

This document should evolve together with `ARCHITECTURE.md`, requirements, APIs, verification plans and the decision records of section 33.


## KOS-I3 Hardware Abstraction Placement

KOS-I3 introduces the first concrete use of the repository's hardware abstraction area.

Recommended initial placement:

```text
hardware/
└── abstraction/
    ├── include/
    │   └── kritva/
    │       └── hardware/
    │           ├── device.hpp
    │           ├── endpoint.hpp
    │           ├── sensor_endpoint.hpp
    │           ├── actuator_endpoint.hpp
    │           └── device_registry.hpp
    ├── src/
    └── CMakeLists.txt
```

Mock implementations are a reusable library shared by tests and examples:

```text
hardware/mock/    (library kritva_hardware_mock; depends only on hardware/abstraction)
```

The reference executable belongs under:

```text
examples/device_demo/
```

This placement does not imply that every future Device/Endpoint implementation belongs in one directory. Physical drivers live in device-family repositories (section 17, kritva-program D-229), and platform-specific implementations in future Edge platform repositories.

The repository must preserve the following dependency direction:

```text
Runtime
  ↓
Hardware Abstraction
  ↓
Driver / Platform
  ↓
Hardware
```

The abstraction must not depend upward on Motion, Mind, Skill, or application code.
