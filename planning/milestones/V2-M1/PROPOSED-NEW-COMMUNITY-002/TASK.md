# PROPOSED-NEW-COMMUNITY-002: Cross-capability architecture documentation

Status: ACCEPTED (owner acceptance 2026-12-08, kritva-program D-218, on merge commit `31044d1`, PR #55). Program planning row `PROPOSED-NEW-COMMUNITY-002` (APPROVED_PLAN, estimate 4, M1; D-109 plan register). Repository milestone: `V2-M1-COMMUNITY-001` ("Public architecture description matches the approved capability contracts."), mapped by kritva-program D-217 (2026-12-08; merged in kritva-program PR #272). The mapping is a planning allocation: the program's `milestones.json` keeps an empty task list, as its validator requires until a baselined task exists.

## Start

The owner (Dinesh) instructed in chat on 2026-12-08: "start Community-002 (the architecture document) in kritvaos-community". That instruction started the work. Execution is authorized by kritva-program D-217, which the M1 closure execution plan (section 4.2) required for this Owner-discretionary row. Neither is a baseline entry or task acceptance.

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

[ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md): AC-001 to AC-008 approved as written by kritva-program D-217, pinned to commit `4222e876c0bbc9dfb80e7e41929102168cbcae81` (sha256 `ad24f9ec647cb21ee7f9aa45073d896e8649f4a84e843ffaecd498c8e2023022`). The file's own status line still reads PROPOSED and is deliberately left unchanged, because any edit would break that pin; D-217 is the approval record.

## Work so far

- 2026-12-08: task record, proposed criteria and the first draft of the architecture document; Control Plane, Sim and submodule wording corrected in `ARCHITECTURE.md` and `README.md` (PR #53).
- 2026-12-08: mapping, execution authorization and criteria approval recorded in kritva-program D-217 (PR #272).
- 2026-12-08: review against AC-001 to AC-008 ([REVIEW.md](REVIEW.md)): eight findings on revision 1, all fixed in revision 2 of the document and in README and REPOSITORY_ARCHITECTURE; draft acceptance record in [ACCEPTANCE_RECORD_DRAFT.md](ACCEPTANCE_RECORD_DRAFT.md).

## Open before acceptance

1. ~~Owner decision on execution, criteria and mapping (audit finding CM1-02)~~: done, kritva-program D-217. This also meets AC-008.
2. Owner clarification of the milestone outcome "approved capability contracts", given that Mind, Motion, Skill and Core are preview-tagged drafts (audit finding CM1-03).
3. Owner review of revision 2 under interim D-047 (not independent), then the program acceptance record.
4. A baseline amendment before any credit; this repository creates none.
