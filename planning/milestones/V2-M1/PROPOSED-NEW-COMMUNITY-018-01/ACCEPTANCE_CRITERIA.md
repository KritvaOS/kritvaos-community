# PROPOSED-NEW-COMMUNITY-018-01 — Acceptance Criteria

Status: PROPOSED. Drafted 2026-12-09 from the candidate criteria in [planning/audits/COMMUNITY_V2_M1_ALIGNMENT_AUDIT_v1.0.md](../../../audits/COMMUNITY_V2_M1_ALIGNMENT_AUDIT_v1.0.md) section 11. Not approved: the criteria become normative only when the owner approves them and kritva-program records it.

Compatibility states used below form a closed set:

| State | Meaning |
|---|---|
| `COMPATIBLE` | Both ends are APPROVED contracts and a pinned record states the consumer was checked against the provider's exact revision. |
| `PINNED_DRAFT` | The consumer names an exact revision of a provider contract that is DRAFT, PREVIEW or PROPOSED. Pinned, not approved. |
| `PROVISIONAL` | Both sides describe the edge, but at least one side marks the relevant part PROVISIONAL, or recorded review findings are not yet applied on both sides. |
| `UNRESOLVED` | A recorded difference or open item between the two sides is not closed. |
| `UNDEFINED` | The provider interface does not exist yet. |
| `UNKNOWN` | No record establishes the edge's state. |

No other value, and no "PASS", is allowed.

| ID | Criterion | Evidence |
|---|---|---|
| AC-001 | The inventory has one entry for each capability contract (Core, Sense, Mind, Motion, Skill) and each platform contract or boundary (SDK, Sim, Studio, Control Plane API). Each entry gives provider repository, task ID, task status, contract artifact, version or revision, annotated tag object and peeled commit (or an explicit none), maturity, approval state and approval record, and its waived, deferred and PROVISIONAL conditions. | review against the pinned sources |
| AC-002 | Every consumer-to-provider edge in section 5 of the cross-capability architecture document, and any further edge found in the pinned sources, has exactly one state from the closed set above, with what crosses the edge and the record it rests on. An edge with no record is `UNKNOWN`; an edge touching a non-APPROVED contract is never `COMPATIBLE`. | review against the pinned sources; consistency check |
| AC-003 | Maturity, task status and approval labels for Sense, Mind, Motion and Skill match their own repositories' records and the program ledger at the snapshot, including KOS-SKILL-001 accepted under D-226 on contract 0.1.1-draft while the `v0.1.0` tag still identifies 0.1.0-draft. | review against the pinned sources |
| AC-004 | SDK, Sim, Studio and the Control Plane appear with their ownership boundary, repository placement, submodule registration and integration state, and none is described as integrated where it is only registered or planned. | review |
| AC-005 | Every component, contract and edge entry has a source link and an audit pin (40-character commit SHA), and the snapshot table records the head read for each repository and the date tags were read. | schema and consistency check; pin review |
| AC-006 | The inventory validates against its JSON Schema (Draft 2020-12). A consistency check fails when: an edge names an unknown component; a `COMPATIBLE` edge has a non-APPROVED end; an entry lacks a source link or pin; a tag is recorded without its peeled commit; or `COMPATIBILITY_MATRIX.md` differs from what the inventory generates. | `make contract-matrix-check` |
| AC-007 | Unit tests cover: a valid inventory; an unrecorded edge staying `UNKNOWN`; a `COMPATIBLE` edge with a draft end failing; a missing pin failing; an unknown component failing; a hand-edited matrix failing. The tests and the check run in CI. | `make contract-matrix-tests`; CI run on the merge commit |
| AC-008 | No capability contract, submodule pointer, build file, task ID, weight, baseline or credit changes. No pin-versus-gitlink comparison is built (that is 018-02). PREVIEW, DRAFT, PROVISIONAL and PROPOSED stay labelled. The architecture document's section 9 links the inventory and matrix. | diff review |
| AC-009 | Execution authorization and criteria approval are recorded in kritva-program by Owner decisions. | program PR records |

## Gates

| Gate | Command | State |
|---|---|---|
| Structure | `make check` | applies |
| README | `make check-readme` | applies if README changes |
| Inventory and matrix | `make contract-matrix-check`, `make contract-matrix-tests` | applies; added by this task |
| Integration, regression | — | not applicable: data and a documentation generator, no runtime code |

## Authority

This file states criteria only. Acceptance, approval, baseline and credit are decided in kritva-program. Owner review is held under the interim roles of D-047 and is not independent.
