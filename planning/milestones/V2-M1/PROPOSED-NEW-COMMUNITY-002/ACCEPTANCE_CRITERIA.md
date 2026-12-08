# PROPOSED-NEW-COMMUNITY-002 — Acceptance Criteria

Status: PROPOSED. Drafted 2026-12-08 from the candidate criteria in [planning/audits/COMMUNITY_V2_M1_ALIGNMENT_AUDIT_v1.0.md](../../../audits/COMMUNITY_V2_M1_ALIGNMENT_AUDIT_v1.0.md) section 11. Not approved: the criteria become normative only when the owner approves them and kritva-program records it. Until then they guide the draft and nothing more.

| ID | Criterion | Evidence |
|---|---|---|
| AC-001 | The document states the responsibility and dependency direction of Core, Sense, Mind, Motion and Skill, and where SDK, Sim, Studio and the Control Plane sit relative to them. | document review |
| AC-002 | Every capability contract is listed with its repository, task, contract artifact, version, annotated tag and peeled commit, and its maturity and approval state exactly as its own repository and the program record it. | review against the pinned sources |
| AC-003 | Repository placement, submodule registration, integration and implementation are distinguished for every component, and no component is described as integrated where it is only registered. | document review |
| AC-004 | No unapproved API, stable compatibility promise, executable integration or physical validation is claimed. PREVIEW, DRAFT, PROVISIONAL and PROPOSED stay labelled as such. | document review |
| AC-005 | Every factual statement links to the contract, task or decision record it rests on, and the source snapshot (commit SHAs) is recorded. | link and pin review |
| AC-006 | Community statements that contradict recorded program decisions on Control Plane, Sim and submodule placement are corrected in `ARCHITECTURE.md` and `README.md`. | diff review; `make check-readme` passes |
| AC-007 | Open, provisional and undefined cross-capability interfaces are listed with their owner and the record that tracks them. | document review |
| AC-008 | The task is recorded in kritva-program (execution authorization, criteria approval and milestone mapping) by an Owner decision. | program PR record |

## Gates

| Gate | Command | State |
|---|---|---|
| Structure | `make check` | applies |
| README | `make check-readme` | applies |
| Unit, integration, regression | — | not applicable: documentation only, no code |

## Authority

This file states criteria only. Acceptance, approval, baseline and credit are decided in kritva-program. Owner review is held under the interim roles of D-047 and is not independent.
