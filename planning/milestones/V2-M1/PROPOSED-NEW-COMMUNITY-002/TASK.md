# PROPOSED-NEW-COMMUNITY-002: Cross-capability architecture documentation

Status: IN_PROGRESS. Program planning row `PROPOSED-NEW-COMMUNITY-002` (APPROVED_PLAN, estimate 4, M1; D-109 plan register). Repository milestone: `V2-M1-COMMUNITY-001` ("Public architecture description matches the approved capability contracts."). The program's record of that milestone still has an empty task list; this file does not map the task to it.

## Start

The owner (Dinesh) instructed in chat on 2026-12-08: "start Community-002 (the architecture document) in kritvaos-community". That instruction starts the work. It is not an approval record, not a program decision, not a baseline entry and not task acceptance. The M1 closure execution plan in kritva-program (section 4.2) classes this row as Owner-discretionary and says execution needs a separate Owner decision recorded in the program; that record is still to be made.

## Scope

A public description of how the Kritva capabilities and platform components relate at the contract level, as they stand at a pinned snapshot:

- what each component is, where it lives, and how Community relates to it (separate repository, registered submodule, integrated, implemented);
- the contract each capability publishes, its exact revision and tag, and its maturity and approval state;
- the dependency direction between capabilities, and the rules that hold across them;
- the interfaces that are open, provisional or undefined, and who owns them;
- correction of Community statements that contradict recorded program decisions (Control Plane placement under D-205, Sim placement under D-206/D-208, the submodule count after Community PR #51).

The deliverable is [docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md](../../../../docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md).

## Not in scope

- The machine-readable contract inventory and compatibility matrix (`PROPOSED-NEW-COMMUNITY-018-01`) and the automated pin checks (`PROPOSED-NEW-COMMUNITY-018-02`). This task describes; it does not build the matrix or a checker.
- Any change to a capability contract, a submodule pointer, the Community build, a task ID, weight, baseline or credit.
- Approving any contract, or treating a preview tag as a stable release.
- Physical, hardware-in-loop or safety validation (V2-M6 is HOLD).

## Acceptance criteria

[ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md): PROPOSED, awaiting Owner approval.

## Work so far

- 2026-12-08: task record, proposed criteria and the first draft of the architecture document; Control Plane, Sim and submodule wording corrected in `ARCHITECTURE.md` and `README.md`.

## Open before acceptance

1. Owner decision in kritva-program authorizing execution of this row, approving the criteria and saying whether it maps to `V2-M1-COMMUNITY-001` (audit finding CM1-02).
2. Owner clarification of the milestone outcome "approved capability contracts", given that Mind, Motion, Skill and Core are preview-tagged drafts (audit finding CM1-03).
3. Owner review of the document under interim D-047 (not independent).
4. A baseline amendment before any credit; this repository creates none.
