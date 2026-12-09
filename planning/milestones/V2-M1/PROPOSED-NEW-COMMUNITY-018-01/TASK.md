# PROPOSED-NEW-COMMUNITY-018-01: Capability contract inventory and compatibility matrix

Status: IN_PROGRESS. Program planning row `PROPOSED-NEW-COMMUNITY-018-01` (APPROVED_PLAN, estimate 4, M1). It is baselined in kritva-program v19 (D-220) and mapped to the repository milestone `V2-M1-COMMUNITY-001` by D-217. Execution is authorized by kritva-program D-227 (Owner, chat, 2026-12-09). The criteria in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) are PROPOSED until the Owner approves them and kritva-program records it.

## Start

On 2026-12-09, after KOS-SKILL-001 was credited, the Owner was asked how to start 018-01 and chose to authorize it and have the task record and criteria drafted. D-217 consequence (2) requires that execution decision, in the order 002, 018-01, 018-02; Community-002 was accepted under D-218.

## Scope

A machine-readable record of the capability and platform contracts and of every consumer-to-provider edge between them, at a pinned snapshot. It is the data form of sections 3 to 5 of [docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md](../../../../docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md), refreshed to current heads.

Planned deliverables:

- `docs/architecture/contracts/contract_inventory.json`: snapshot pins, components (placement, submodule path and pointer, integration state), contracts (provider repository, task, task status, artifact, version, tag object and peeled commit, maturity, approval state, waived, deferred and provisional conditions), and edges (consumer, provider, what crosses, compatibility state, record). Each entry has a source link and an audit pin.
- `docs/architecture/contracts/contract_inventory.schema.json`: JSON Schema Draft 2020-12 for that file.
- `docs/architecture/COMPATIBILITY_MATRIX.md`: generated from the inventory and never edited by hand.
- `scripts/gen_contract_matrix.py`: validates the inventory against the schema and the consistency rules in AC-006, writes the matrix (`--write`), and fails when the matrix differs (`--check`). Its tests are in `scripts/test_gen_contract_matrix.py`. Make targets and a CI step run both.

## Not in scope

- Comparing declared pins with submodule gitlinks or tags, and any automated pin or version compatibility check. That is `PROPOSED-NEW-COMMUNITY-018-02`. This task records pins; it does not police them.
- Changing any capability contract, submodule pointer, the Community build, a task ID, weight, baseline or credit.
- Approving a contract, or treating a preview tag as a stable release. An unknown or unapproved edge stays UNKNOWN or UNRESOLVED.
- Integrating SDK, Sim, Studio or the Control Plane, or any physical, hardware-in-loop or safety validation (V2-M6 is HOLD).

## Work so far

- 2026-12-09: task record and proposed criteria (this pull request); execution authorization recorded in kritva-program D-227.

## Open before acceptance

1. Owner approval of the criteria, recorded in kritva-program, before the deliverables are built.
2. Owner clarification of "approved capability contracts" in the milestone outcome (audit finding CM1-03). The inventory records each contract's real approval state either way.
3. Owner review of the deliverables under interim D-047 (not independent), then the program acceptance record, a Community status report and credit.
