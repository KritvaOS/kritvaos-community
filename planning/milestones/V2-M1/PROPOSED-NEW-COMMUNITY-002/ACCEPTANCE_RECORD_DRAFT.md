# PROPOSED-NEW-COMMUNITY-002 — Acceptance record (DRAFT)

**Status:** DRAFT for the owner. Not an acceptance. It becomes one only if the owner reviews revision 2 of the document and kritva-program records the decision below. `<MERGE_SHA>` is the merge commit of the Community pull request that adds [REVIEW.md](REVIEW.md); fill it in only after that merge, and re-read the document at that commit before deciding.

## Proposed program decision (next free ID in `v2/DECISIONS.md`)

**Decision.** `PROPOSED-NEW-COMMUNITY-002` (cross-capability architecture documentation) is accepted (Dinesh, chat, <date>, after reviewing revision 2 of `docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md`; review pack prepared by Claude, advisory only). Evidence: kritvaos-community commit `<MERGE_SHA>`; criteria AC-001 to AC-008 as approved by D-217; per-criterion evidence in `planning/milestones/V2-M1/PROPOSED-NEW-COMMUNITY-002/REVIEW.md` at that commit; `make check` and `make check-readme` passing; required checks green on that commit (run IDs: <secret-scan>, <commit-message-check>, <ci>).

**Rationale.** D-217 mapped the row to `V2-M1-COMMUNITY-001`, authorized it and approved its criteria. The review found eight gaps in revision 1 (R-01 to R-08), all fixed in revision 2; every criterion is MET on the evidence above.

**Consequences.**
1. The task is ACCEPTED in the program planning inventory; the owner's review is held under the interim roles of D-047 and is not independent.
2. No credit and no weight: the row stays an APPROVED_PLAN estimate (4) until a separately frozen baseline amendment includes it.
3. The document is a snapshot. Accepting it does not approve any capability contract, does not make a preview tag a release, and does not claim integration or any physical property.
4. The `V2-M1-COMMUNITY-001` outcome ("approved capability contracts", audit finding CM1-03) is not decided by this record. V2-M1 stays CLOSED on its exit conditions and is not reopened.
5. `PROPOSED-NEW-COMMUNITY-018-01` may be proposed for authorization next; it is not authorized by this record.

**Status.** Owner decision in chat; recorded by merging the kritva-program PR.
