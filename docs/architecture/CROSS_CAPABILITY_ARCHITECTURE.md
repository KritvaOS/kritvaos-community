# Kritva Cross-Capability Architecture

**Status:** DRAFT for task `PROPOSED-NEW-COMMUNITY-002` (IN_PROGRESS; criteria PROPOSED). Not approved, not reviewed, not a contract. It describes contracts owned by other repositories and changes none of them.
**Snapshot:** 2026-12-08. Every state below is as recorded at the commits in [section 10](#10-source-snapshot). States change; the owning repository and kritva-program are the record, and this document loses to them on any disagreement.

## 1. Purpose

[ARCHITECTURE.md](../../ARCHITECTURE.md) describes the intended system. This document describes what the capability contracts actually say today, how they depend on each other, and how mature each one is. It is the public reading aid for the V2-M1 Community outcome "public architecture description matches the approved capability contracts".

Most capability contracts are not approved. Sense is the only capability contract with owner approval as a contract; Core, Mind, Motion and Skill are draft contracts with M1 preview tags. This document therefore describes the reviewed revisions and labels their maturity, rather than claiming they are approved. Whether that satisfies the milestone outcome is an Owner decision (audit finding CM1-03).

## 2. Vocabulary

Two kinds of state are kept apart: where a component lives, and how mature its contract is.

**Placement and integration** (per component, relative to this repository):

| Term | Meaning |
|---|---|
| Separate repository | The component has its own repository. Says nothing about Community. |
| Registered submodule | Community records a gitlink to the repository in `.gitmodules`. No source, build or runtime link exists. |
| Integrated | Community code builds against or calls the component. |
| Implemented | Executable code for the component exists in its own repository. |

**Contract maturity:**

| Term | Meaning |
|---|---|
| APPROVED | The owner approved the contract text (interim D-047 review, not independent). Still a 0.x contract that may change with a decision. |
| DRAFT, PREVIEW-TAGGED | A `v0.1.0` annotated tag points at a reviewed draft for the V2-M1 exit condition. The tag identifies a revision; it is not a release, not an approval of the text and not a compatibility promise. |
| PROVISIONAL | A section is specified but waits on an upstream contract. A preview tag does not freeze it. |
| PROPOSED | Written, not approved. |
| UNDEFINED | Needed, but no contract or task exists. |

A submodule pointer is not a contract pin. On Community `main` the registered pointers do not equal the preview-tag commits (for example `skill` points at `e7fc1df`, the Skill tag at `1608385`). Pin checking is task `PROPOSED-NEW-COMMUNITY-018-02`.

## 3. Components and placement

| Component | Repository | Relation to Community | Placement record |
|---|---|---|---|
| Core | `KritvaOS/kritva-core` | Submodule `core`, **integrated**: Community builds against it (pointer `e437d81`). Community planning treats Core R1.0 (tag `kritva-core-r1.0` → `4acce3b`) as the released baseline. | pre-V2 |
| Sense | `KritvaOS/kritva-sense` | Registered submodule `sense`; not integrated. | kritva-program `repo-pipeline.json` |
| Mind | `KritvaOS/kritva-mind` | Registered submodule `mind`; not integrated. | kritva-program `repo-pipeline.json` |
| Motion | `KritvaOS/kritva-motion` | Registered submodule `motion`; not integrated. | kritva-program `repo-pipeline.json` |
| Skill | `KritvaOS/kritva-skill` | Registered submodule `skill`; not integrated. | kritva-program `repo-pipeline.json` |
| SDK | `KritvaOS/kritva-sdk` | Registered submodule `sdk` (PR #51); not integrated. | D-149 |
| Sim | `KritvaOS/kritva-sim` | Registered submodule `sim` (PR #51); not integrated. No simulator backend is selected. | D-206, D-208 |
| Studio | `KritvaOS/kritva-studio` | Separate repository; not a submodule and not an in-tree component. | D-166 |
| Control Plane | Implementation: private, Enterprise/RaaS programme. Public API contract: `KritvaOS/kritva-control-plane-api`. | None. | D-205 (with D-148, D-156, D-162) |

The Sense-to-Motion simulation harness in this repository (Community PR #49) uses Sense `v0.2.0` and Motion `v0.1.0` at pinned revisions. It is a V2-M5 software and simulation item (D-201, DEP-009), not integration of either capability and not V2-M1 work.

## 4. Capability contracts

| Capability | Task-001 | Contract artifact | Version | Tag object → commit | Maturity | Records |
|---|---|---|---|---|---|---|
| Core | KF-CORE-M0-001 (ACCEPTED, M0) | `docs/development/ENGINEERING_CONTRACT.md` + `.pin.json` | text pin `71a82e9` | `656729d` → `8ac173f` | DRAFT, PREVIEW-TAGGED; central approval pending | D-212, D-213 |
| Sense | KOS-SENSE-001 (ACCEPTED) | `contract/SENSE_CONTRACT.md`; stream and frame-graph contracts | 0.1.0 (each) | `v0.1.0` `d8c6a41` → `07c48d5`; `v0.2.0` `5fcadf1` → `543f574` | APPROVED (sample, stream D-088, frame graph D-085) | D-081 |
| Mind | KOS-MIND-001 (ACCEPTED, seven criteria WAIVED) | `contract/` (request, context, result, common schemas; `SEMANTICS.md`) | 0.1.0-draft | `05e2026` → `8cc3329` | DRAFT, PREVIEW-TAGGED | D-182 |
| Motion | KOS-MOTION-001 (ACCEPTED) | `contract/MOTION_CONTRACT.md` revision 6 and schemas | v0.1.0-draft | `1be4e65` → `4e072fd` | DRAFT, PREVIEW-TAGGED; section 16 PROVISIONAL | D-190 |
| Skill | KOS-SKILL-001 (IN_PROGRESS; criteria approved D-209) | `contract/SKILL_CONTRACT.md`, manifest and execution-report schemas | 0.1.0-draft | `3d84269` → `1608385` | DRAFT, PREVIEW-TAGGED; sections 3.1, 5.1, 5.2, 6.1, 7.2 PROVISIONAL | D-195, D-211 |

Platform and tool contracts that the capabilities meet:

| Component | Contract | Maturity | Records |
|---|---|---|---|
| SDK | Python client library; consumes upstream contracts through its [contract dependency register](https://github.com/KritvaOS/kritva-sdk/blob/main/planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md), which pins only APPROVED contracts. KOS-SDK-001 (architecture and API design) is accepted. | No tag | D-149 |
| Sim | `contract/SCENARIO_RECORD_CONTRACT.md` (KOS-SIM-002, accepted as a draft 1.0.x documentation and schema contract); `contract/ARTIFACT_INTERFACE_CONTRACT.md` (KOS-SIM-003, approved to start) | DRAFT; not exercised by any executable check | D-214, D-215, D-216 |
| Studio | No contract; KOS-STUDIO-001 architecture and plan approved | APPROVED_PLAN | D-171 |
| Control Plane | Public API 0.x proposal | PROPOSED; approval explicitly not given | D-205, D-163 |

## 5. Dependency direction

Arrows point from consumer to provider and show contract dependencies only. None of them is an executable integration.

```text
            Studio ──► SDK ─ ─ ─ ─ ─ ─ ─ ─► Control Plane API (PROPOSED)
                        │ (approved contracts only)
                        ▼
                      Skill ──────────────► Motion
                        │  proposals in       ▲   commands (PROVISIONAL mapping)
                        ▼                     │
                      Mind                    │
                        │  observations       │
                        ▼                     │
                      Sense                   │
                                              │
     Core security interface (UNDEFINED) ◄────┴──── Skill, Motion
                                    Sim ──► Motion journal semantics (scenario record)
```

| Consumer → provider | What crosses | State | Record |
|---|---|---|---|
| Mind → Sense | Sense samples as observations, through the versioned Sense contract only | Pinned: Sense 0.1.0 at `v0.2.0` / `543f574` in Mind's criteria | Mind `ACCEPTANCE_CRITERIA.md`, AC-005 |
| Skill → Mind | A Mind result with proposed skills. Skill treats it as an untrusted proposal and decides itself. | Mapping PROVISIONAL; joint review requested (kritva-mind#48); no finding recorded at this snapshot | Skill contract section 4, ADR-005 |
| Skill → Motion | One Motion command at a time, tracked to its terminal outcome | PROVISIONAL (Skill 7.2, Motion 16); joint review requested (kritva-motion#76); no finding recorded at this snapshot | Skill ADR-007 |
| Skill, Motion → Core | Identity assertion, principal, role and permission | UNDEFINED: Core has no authentication or authorization boundary | Motion open item 1; Skill ADR-001 |
| SDK → Sense | Sample, stream and frame-graph models | Pinned to APPROVED Sense contracts | SDK dependency register |
| SDK → Mind, Motion, Skill | Adapters | Not pinned: drafts are never pinned as approved | SDK dependency register |
| Studio → SDK | All platform access, including the Control Plane | Planned (OD-04, OD-08); no released SDK yet | D-171, D-173 |
| Sim → Motion | Motion journal semantics in the scenario record | Checked against the inventoried journal; draft | D-215 |

Direction rules that every contract states and this architecture keeps:

- Capability repositories never depend on Skill. Skill orchestrates them through their declared interfaces (Skill AC-005).
- Mind never commands Motion and never authorizes anything. A Mind result has no execute field (Mind result schema).
- Mind consumes Sense only through the versioned Sense contract, never its internals (Mind AC-005).
- Studio reaches the platform only through the SDK (OD-04, OD-08).
- No capability relies on being an internal Kritva component for authorization (Motion 16.4).

## 6. Cross-capability rules

These rules are stated in more than one contract. Where two contracts differ, both are cited and the difference is listed in section 7.

| Rule | Where it is stated |
|---|---|
| A proposal is advice. Skill validates identity, version, parameters, release eligibility, authorization and preconditions independently, and a declined proposal dispatches nothing. | Mind result schema; Skill section 4 |
| Only COMPLETED Mind results are eligible in Skill's initial policy; PARTIAL proposals are advisory and FAILED or CANCELLED proposals are never executed. | Mind `SEMANTICS.md` 4; Skill section 4 |
| Identifiers use `A-Z a-z 0-9 . _ : -`, 1 to 128 characters, so a Mind or Skill identifier can be reused in a Motion submission without encoding. | Mind `SEMANTICS.md` 7; Skill 2.2 |
| Version selectors use a closed grammar (exact, caret, range); a selector filters held, approved releases and is never a pin. | Mind `SEMANTICS.md` 3; Skill 2.3 |
| Admission is not execution: Motion `ACCEPTED` does not mean motion started, and Skill `RUNNING` does not mean Motion admitted anything. | Motion 7.2; Skill 7.1, 7.2 |
| A cancel request is not a stop. A command is `CANCELLED` only after termination is confirmed; an unconfirmed termination faults the joint and leaves its state `UNKNOWN`. | Motion 6.1, 7.8, 10.6; Skill 7.1 |
| Initial orchestration is sequential within one Skill run; concurrent or coordinated dispatch is excluded. | Skill 7.3, ADR-007 |
| Emergency stop is independent of Skill and must not depend on Skill being responsive. | Skill 7.4 |
| Timestamps name their clock. Sense samples carry `monotonic` or `utc` and are compared only within one clock; Motion audits in UTC and runs deadlines and timeouts on its own monotonic clock. Freshness across unsynchronized clocks is never decided. | Sense sections 4 and 6.1; Mind `SEMANTICS.md` 6; Motion 10.1, 10.2 |

## 7. Open interfaces and known differences

| Item | Owner | State | Tracked in |
|---|---|---|---|
| Core identity, role and permission interface | Core | UNDEFINED; no task or date | Motion open item 1; Skill ADR-001 |
| Skill release approval registry | Skill | UNDEFINED | Skill ADR-002 |
| Capability vocabulary for manifests | Skill | UNDEFINED | Skill ADR-003 |
| Trusted state source and freshness for preconditions | Skill | UNDEFINED | Skill ADR-004 |
| Mind–Skill field mapping, `context_ref` shape, digest canonicalization | Mind and Skill | PROVISIONAL; review requested, no finding recorded | kritva-mind#48 |
| Proposal ordering: Mind says consumers order by priority; Skill does not adopt it as a scheduling rule | Mind and Skill | OPEN; targeted at V2-M5 | Mind `SEMANTICS.md` 4; Skill 4.1 |
| Motion command, query and cancel mapping; idempotency scope | Motion and Skill | PROVISIONAL; review requested, no finding recorded | kritva-motion#76 |
| Control Plane API approval | Control Plane API owners | Not approved; D-163 gaps A to F open | D-205 |
| Simulator backend | Sim | Not selected | D-208, D-216 |
| Physical, hardware-in-loop and safety validation | Program | Out of scope; V2-M6 HOLD | DEP-004, PD-002 |

## 8. What this document does not claim

- That any of Core, Mind, Motion or Skill is an approved or stable contract, or that a preview tag is a release.
- That any capability is integrated with Community or with another capability. Only Core is integrated here.
- That any cross-capability edge in section 5 is executable or tested end to end.
- Any physical or safety property.
- Any program credit, acceptance or milestone state.

## 9. Related tasks

- `PROPOSED-NEW-COMMUNITY-018-01` turns sections 3 to 5 into a machine-readable inventory and compatibility matrix in which an unknown or unapproved edge stays UNKNOWN or UNRESOLVED.
- `PROPOSED-NEW-COMMUNITY-018-02` checks declared pins against submodule pointers and tags automatically.

## 10. Source snapshot

| Repository | Commit read |
|---|---|
| kritvaos-community | `b07b0d7ce1320611c2073425783bed6009ce06c2` |
| kritva-program | `8593879` (decisions through D-216) |
| kritva-core | tag `v0.1.0` → `8ac173f8a331ed15e3180126d199482040b70964` |
| kritva-sense | `44ab5e1` |
| kritva-mind | `f7160641b1096f4eb529b4f850ff2ad2bd1c132e` |
| kritva-motion | `5fd4d15c38e2b926325b7f972415c7eb851c5001` |
| kritva-skill | `18c7f15749eb31ae4face0b02ad61e40cc7617c2` |
| kritva-sdk | `3c85112a37138fc1f6b639977b1d50938d6702bd` |
| kritva-sim | `764bbb0` |
| kritva-studio | `main`, 2026-12-08 |
| kritva-control-plane-api | `24a417a` |

Tag objects and peeled commits were read with `git ls-remote --tags` on 2026-12-08.
