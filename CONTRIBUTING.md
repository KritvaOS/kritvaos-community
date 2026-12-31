# Contributing to KritvaOS Community

Thank you for contributing to **KritvaOS Community**.

KritvaOS Community is intended to be the permanent open-source foundation of the KritvaOS platform. Contributions should preserve the openness, architectural integrity, quality, and long-term maintainability of the project.

## 1. Community License

KritvaOS Community source code is licensed under the **Apache License, Version 2.0**.

The Community license is Apache-2.0 (owner decision D-064).

See `LICENSE`.

The Apache-2.0 license applies unless a file or component explicitly identifies another applicable license.

## 2. Contribution and Enterprise Use

KritvaOS Enterprise may use accepted KritvaOS Community contributions together with separately licensed Enterprise components.

```text
Contributor
     │
     │ contribution
     ▼
KritvaOS Community
     │
     ├──────────────► Community releases
     │
     └──────────────► KritvaOS Enterprise
```

Community code remains governed by its applicable Community license. Inclusion in an Enterprise product does not convert Community code into proprietary software.

## 3. Contributor Rights

Contributors generally retain copyright ownership of their original contributions unless a separate written agreement provides otherwise.

By submitting a contribution, the contributor grants the project the rights necessary to review, maintain, reproduce, modify, integrate, test, distribute, and otherwise use the contribution under the applicable project and contribution terms.

No Contributor License Agreement is required today. Contributions are accepted under the Developer Certificate of Origin (section 4). A CLA is deferred; see [CLA.md](CLA.md).

## 4. Developer Certificate of Origin (DCO)

KritvaOS Community accepts contributions under the Developer Certificate of Origin, version 1.1 (<https://developercertificate.org>). No Contributor License Agreement is required today.

By adding a `Signed-off-by:` line to a commit, the contributor certifies the DCO for that commit. In short, the contributor confirms that they wrote the contribution or otherwise have the right to submit it under the project license (Apache-2.0), and that they understand the contribution and the sign-off are public and kept with the project.

- Sign off each commit with `git commit -s`, which appends `Signed-off-by: Your Name <you@example.com>` using your Git name and email. Use your real name.
- Contributors keep the copyright in their contributions. Contributions are licensed to the project and its users under Apache-2.0, the same licence as the rest of KritvaOS Community. No copyright assignment is requested.
- Contributions made for an employer or organisation need that employer's or organisation's authorisation before they are signed off.
- The `Signed-off-by:` line goes beside the `Task:` footer described in section 20 and does not replace it.

While this repository is closed to outside contributors (see [README.md](README.md)), commits do not need a `Signed-off-by:` line and no check asks for one (Owner, 2026-12-30). The terms above stay the terms for outside contributions. Before outside contributions open, the sign-off becomes required again and the check below comes back in `commit-message-check`.

Enforcement when the check is on: the `commit-message-check` workflow runs `scripts/security/check_dco_signoff.py` on every pull request. Each new commit needs a `Signed-off-by: Name <email>` line whose email matches the commit author or committer, and commits by GitHub bot accounts are exempt. Existing history is not checked. To fix a missing sign-off, run `git commit --amend -s` for the last commit, or `git rebase --signoff origin/main` for several, then force-push your branch. You can check locally with `python3 scripts/security/check_dco_signoff.py --range origin/main..HEAD`.

A CLA is deferred, not rejected. [CLA.md](CLA.md) is kept as an unadopted draft. Adopting a CLA would be a separate owner decision, after legal review, and would be recorded in kritva-program. It would not change the permanent Apache-2.0 status of KritvaOS Community.

## 5. Who Can Contribute?

Contributions may come from individual developers, KritvaOS employees, interns, contractors, students, universities, research organizations, robotics companies, semiconductor companies, and other organizations.

Contributors must have authority to submit the material they contribute.

## 6. Intern Contributions

Intern contributions are subject to the same technical and contribution requirements as other contributions.

Before submission:

1. define the work package;
2. understand ownership/IP requirements;
3. check applicable internship or employment agreements;
4. complete applicable contributor requirements;
5. pass normal review.

## 7. Corporate Contributions

If acting on behalf of an organization, the contributor must have appropriate authorization.

Do not submit employer-owned, customer-owned, confidential, or proprietary third-party code without authorization.

## 8. Third-Party Code

Do not copy third-party code into KritvaOS Community without checking its license.

Document, where applicable:

```text
Project:
Source:
Copyright:
License:
URL:
Modification:
```

Preserve original notices where required.

## 9. License Compatibility

Do not intentionally introduce material with licensing terms incompatible with the intended Community distribution.

Particular care is required for proprietary code, code without a license, source-available software, restrictive licenses, copied snippets of uncertain origin, and generated code with unclear licensing status.

When uncertain, request a licensing review before submission.

## 10. Intellectual Property and Patents

Contributors must not knowingly submit technology they do not have the right to contribute.

Known patent or intellectual-property concerns relevant to a contribution should be disclosed.

The final treatment of copyright and patent rights is governed by the applicable project license and the Developer Certificate of Origin sign-off described in section 4.

## 11. What Makes a Good Contribution?

A good contribution should be:

- technically correct;
- architecturally appropriate;
- testable;
- documented;
- maintainable;
- reproducible;
- focused on a clearly defined problem.

Where applicable:

```text
Requirement
    ↓
API
    ↓
Implementation
    ↓
Test
```

## 12. Before Starting Development

For significant changes:

1. check existing issues and architecture documentation;
2. identify the affected component;
3. identify applicable requirements;
4. discuss architectural changes before implementation;
5. define the intended API;
6. define verification expectations.

Avoid implementing large architectural changes solely inside a pull request without prior design discussion.

## 13. Coding Standards

Follow the standards of the affected repository.

For C++:

- C++20 unless otherwise specified;
- repository `.clang-format` (`make format-check`: a new file must be formatted, and no file may get worse than its entry in `config/clang_format_baseline.json`);
- clear ownership and lifetime semantics;
- explicit interfaces;
- warnings treated seriously;
- no unnecessary platform dependencies.

Documentation must preserve terminology defined by the architecture.

## 14. What Belongs in This Repository

This repository holds the KritvaOS host software: the KOS-I2 runtime host (`runtime/`), the KOS-I3 device and endpoint abstraction with mock devices and the KOS-I4 protocol, simulated transport and remote endpoints (`hardware/`), the demos in `examples/` and their tests. [README.md](README.md) section 5 lists every directory and its state.

- `core/`, `sense/`, `mind/`, `motion/`, `skill/`, `sdk/` and `sim/` are Git submodules that point at their own repositories. Contribute to that code in its own repository, under that repository's contribution rules. A change to a submodule pointer here needs an explicit decision.
- There is no RTL, SoC or concrete hardware-driver code here, and none is planned here. Concrete drivers belong to device-family repositories and SoC platforms to future Nexus and Edge repositories; see [docs/architecture/REPOSITORY_ARCHITECTURE.md](docs/architecture/REPOSITORY_ARCHITECTURE.md).
- Before adding a dependency, follow the dependency discipline in [AGENTS.md](AGENTS.md) section 21; [ARCHITECTURE.md](ARCHITECTURE.md) sets the component boundaries.

## 15. Testing Requirements

Contributions should include appropriate tests.

Depending on the change:

```text
Unit Test
Contract Test
Integration Test
Simulation Test
Hardware-in-the-Loop Test
```

For changes to a public interface (runtime, device abstraction or protocol), unit tests and contract tests are normally expected. The testing and regression strategy is in [docs/verification/](docs/verification/), and `make preflight` runs the local build and tests (section 20).

## 16. Documentation Requirements

Public API changes should update the documents that own the affected facts:

```text
ARCHITECTURE.md                 system architecture
docs/architecture/              component and repository architecture
docs/requirements/              requirements
docs/verification/              verification, testing and regression strategy
CHANGELOG.md                    notable changes
```

New public APIs should document purpose, ownership, lifetime, inputs, outputs, failure behavior, thread-safety assumptions where relevant, and compatibility expectations.

## 17. File Header Standard

KritvaOS Community source files use the standard header. Templates for each file type are in [docs/development/templates/](docs/development/templates/), and `make header-check` validates the headers. The C++ template is:

```cpp
//==============================================================================
// Copyright (c) 2026 Kritva Robotics Private Limited.
// SPDX-License-Identifier: Apache-2.0
//
// File        : <filename>
// Description : <short description>
//
// Component   : <component>
// Module      : <module>
// Layer       : <architectural layer>
//
// Requirements: <requirement IDs>       // Optional
// API         : <API reference>         // Optional
//
// Author      : <team/name>
// Created     : DD-MM-YYYY
//==============================================================================
```

The legal copyright holder may be updated in the future when the legal ownership structure is finalized.

## 18. Pull Request Process

```text
Issue / Requirement
        ↓
Design / Architecture Review
        ↓
Implementation
        ↓
Local Tests
        ↓
Pull Request
        ↓
CI
        ↓
Code Review
        ↓
Architecture Review (if required)
        ↓
Approval
        ↓
Merge
```

## 19. Pull Request Description

A meaningful pull request should describe:

- **Problem** — what problem is solved?
- **Solution** — what changed?
- **Scope** — which components are affected?
- **Requirements** — which requirement IDs are addressed?
- **Verification** — what tests were run?
- **Compatibility** — does public API or behavior change?
- **Licensing** — does it contain third-party material?

## 20. Commit Guidelines

Commit messages follow the Kritva commit standard (kritva-program decision D-053, adopted here by D-061 and D-062). The controlling text is [AGENTS.md](AGENTS.md), section 48.

- Header: `type(scope): summary`, at most 90 characters. Types: feat, fix, docs, refactor, test, build, ci, chore, perf, revert, security.
- One footer line: `Task: <ID>` or `Tasks: <ID>, <ID>`. A docs or chore commit that implements no task uses `Tasks: None (reason)`.
- A `Signed-off-by:` line (`git commit -s`, section 4) is not required while the repository is closed to outside contributors. The commit-format check accepts it beside the `Task:` footer.
- Do not add a `Claude-Session:` trailer or a claude.ai session link. A `Co-Authored-By:` line is allowed.
- Check your commits with `python3 scripts/security/check_commit_format.py --range origin/main..HEAD`; the `commit-message-check` workflow runs the same check.
- Before you push, run `git fetch origin` and `make preflight`. It runs the CI checks that can run on your machine (header and README checks, commit message and format checks, status checks, and the debug build with tests) and lists every failure instead of stopping at the first. `make hooks-install` makes `git push` run it for you, and `git push --no-verify` skips it once. It does not run `secret-scan` or the Release, ASan and UBSan builds. CI does not start those builds by itself either: start `KritvaOS CI` by hand on the final commit of a change to C++ code. [README.md](README.md) lists the exact steps.
- Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text.

Examples:

```text
feat(runtime): add lifecycle state API

Task: <task ID from the planning records>
```

```text
docs(readme): correct the build command

Tasks: None (record correction)
```

Avoid messages such as:

```text
fix
changes
update
test
misc
```


## 21. Review Responsibilities

### Code Review

Correctness, maintainability, style, tests, and implementation quality.

### Architecture Review

System boundaries, API design, dependency direction, compatibility, and architectural consistency.

### Verification Review

Requirement traceability, test adequacy, regression coverage, and evidence.

### Security Review

Security-sensitive changes, trust boundaries, input validation, credentials/secrets, and vulnerability implications.

## 22. Security Vulnerabilities

Do not report security vulnerabilities through public GitHub issues.

Use the process described in `SECURITY.md`.

## 23. No Guarantee of Acceptance

A contribution is not guaranteed to be accepted.

Maintainers may accept, request changes, defer, reject, redesign, replace, or partially accept a contribution based on technical, architectural, security, licensing, or project requirements.

## 24. Community Governance

Significant architectural decisions are recorded, not left implicit in code. This repository keeps no `docs/adr/` directory and no second decision log: a program-wide decision is proposed as a row in kritva-program `v2/DECISIONS.md`, and rationale local to another repository goes in that repository's own decision record ([AGENTS.md](AGENTS.md) section 25).

## 25. Enterprise Boundary

KritvaOS Community should remain a useful and functional open-source platform.

KritvaOS Enterprise may provide additional capabilities such as:

- commercial support;
- enterprise deployment;
- fleet management;
- advanced security;
- enterprise observability;
- certified releases;
- proprietary integrations;
- commercial hardware;
- proprietary IP;
- customer-specific services.

## 26. License Compliance

Contributors and maintainers must preserve applicable license obligations.

For Apache-2.0 code, this includes applicable copyright notices, license notices, NOTICE requirements, attribution requirements, and patent provisions.

Enterprise distributions containing Community components must maintain applicable Apache-2.0 compliance information.

## 27. Contributor Recognition

KritvaOS may recognize contributors through Git history, release notes, contributor lists, documentation, and project acknowledgements.

Recognition does not by itself determine copyright ownership.

## 28. Questions About Contribution Rights

If you are uncertain whether you can contribute something, do not guess.

Examples:

```text
Can I contribute this code?
Is this library license compatible?
Does my employer own this code?
Can I submit this university project?
Can this third-party snippet be used?
```

Raise the question before submitting the material.

For legal questions, obtain appropriate professional legal advice.

## 29. Core Community Principle

> **KritvaOS Community is the permanent open-source foundation of KritvaOS.**

The objective is to build a reusable, open, hardware-aware robotic computing platform that can be used by the broader robotics community while providing a stable foundation for KritvaOS Enterprise.

## 30. Final Contribution Principle

```text
Open contribution
       ↓
Strong architecture
       ↓
Verified implementation
       ↓
Apache-2.0 Community
       ↓
Reusable KritvaOS foundation
       ↓
KritvaOS Enterprise
```

Thank you for contributing to KritvaOS Community.
