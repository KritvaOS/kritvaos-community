# PROPOSED-NEW-COMMUNITY-002 — Review against AC-001 to AC-008

**Reviewed:** `docs/architecture/CROSS_CAPABILITY_ARCHITECTURE.md` revision 1 (Community `main` at `b4a5b09`, after PRs #53 and #54), and revision 2 in the pull request that adds this file.
**Criteria:** AC-001 to AC-008 as approved by kritva-program D-217 (file pinned at `4222e876c0bbc9dfb80e7e41929102168cbcae81`, sha256 `ad24f9ec647cb21ee7f9aa45073d896e8649f4a84e843ffaecd498c8e2023022`).
**Reviewer:** prepared by Claude (advisory). It is not the owner's review: the task is accepted only when the owner reviews revision 2 under the interim roles of D-047 (not independent) and kritva-program records the acceptance.
**Method:** every factual cell was re-checked on 2026-12-08 against the owning repository at the commits in the document's section 10 (none had moved since revision 1), the program ledger at `9cefb6474f99d349bfc0a1ac48f93fcde5de5aaa`, and annotated tags read with `git ls-remote --tags`.

## 1. Findings on revision 1

| ID | Criterion | Finding | Fixed in revision 2 |
|---|---|---|---|
| R-01 | AC-001 | Section 3 gave placement but no responsibility for any component. | Responsibility column added for all nine components. |
| R-02 | AC-003 | The vocabulary defines "implemented", but no component's implementation state was given, so a reader could not tell Sense (implemented, accepted) from Skill (specification only). | Implementation column added, quoting each repository's own README. |
| R-03 | AC-002 | ADR-004 (preconditions) was labelled UNDEFINED. Skill's dependency register records it as ARCHITECTURE DECIDED / CONTRACT NOT DEFINED. | Corrected in section 7. |
| R-04 | AC-002, AC-007 | The Mind–Skill row said no review finding existed. Mind's own review of Skill's design is recorded AGREED (2026-11-04), and contract-level findings were posted on kritva-mind#48 on 2026-12-08. | Section 5 and section 7 rows rewritten with both records. |
| R-05 | AC-002 | Tag objects and peeled commits were 7-character abbreviations. | Full 40-character SHAs. |
| R-06 | AC-005 | Most statements cited decision IDs without links; the Studio snapshot row named a branch, not a commit. | Contract artifacts link to their tags; decision IDs link to the ledger at a pinned commit (section 11); Studio pinned to `c9f97349`. |
| R-07 | AC-006 | README section 1 still said Sense, Mind, Motion, Skill, Sim and SDK are "PLANNED or PROPOSED only" and that none exists here, although they are registered submodules and several are implemented in their own repositories (audit CM1-05, CM1-10). README section 8 still said the Studio rows were not re-homed (D-169, D-170 did) and named no placement for the Control Plane or Sim. | Both README passages rewritten against D-149, D-166, D-169, D-170, D-205, D-206, D-208. |
| R-08 | AC-003 | `docs/architecture/REPOSITORY_ARCHITECTURE.md` section 67 still says simulation "may remain in the main repository". Outside AC-006's named files, but it contradicts the document. | A dated current-state note added; the original guidance is kept. |

Not changed, recorded as known:

- `ARCHITECTURE.md` "Related Documents" links nine paths that do not exist (SOC, FPGA, Renode and other documents, `docs/api/`, `docs/adr/`). This predates the task and is not a placement statement; it is left for a separate fix.
- Submodule pointers differ from the preview-tag commits (for example `skill` at `e7fc1df`, the tag at `1608385`). The document says so; checking it is task 018-02.
- The kritva-motion#76 findings are drafted but not posted at this snapshot; the document says exactly that.

## 2. Criteria against revision 2

| ID | Verdict | Evidence |
|---|---|---|
| AC-001 | MET | Section 3 (responsibility of all nine components), section 5 (dependency table, diagram and five direction rules, each citing its contract). |
| AC-002 | MET | Section 4: five capability contracts, each with repository, task and its state, artifact link at the tag, version, full tag-object and peeled SHAs, and maturity with its decision. Cross-checked: Core D-212 (DRAFT line retained, central approval pending); Sense README and D-081; Mind `COMPLETION_RECORD.md` (seven WAIVED rows) and `contract/README.md` (0.1.0-draft); Motion `MOTION_CONTRACT.md` line 4 (DRAFT revision 6) and `planning/TASKS.md`; Skill `ACCEPTANCE_CRITERIA.md` section 3A and D-209. |
| AC-003 | MET | Section 2 defines the four states; section 3 gives each component's repository, implementation and relation to Community separately; only Core is called integrated. README and REPOSITORY_ARCHITECTURE no longer contradict it (R-07, R-08). |
| AC-004 | MET | Section 1 states only Sense is an approved capability contract; preview tags are defined as not a release (section 2); section 5 says no edge is executable; section 8 lists what is not claimed. No sentence claims integration, a stable interface or a physical property. |
| AC-005 | MET | Section 10 pins every repository by full SHA; section 11 links every decision ID to the ledger at a pinned commit; section 4 links each contract at its tag; issue and review records are linked where cited. Remaining bare IDs (D-047, D-085, D-088, D-148, D-156, D-162, D-163, DEP-009) resolve in the same linked ledger or dependency map. |
| AC-006 | MET | `ARCHITECTURE.md` section 7 (PR #53) and README sections 1, 2 and 8 (PR #53 and this PR) match D-205, D-206, D-208 and the six registered submodules. `make check-readme` passes. |
| AC-007 | MET | Section 7: ten open, provisional or undefined items, each with an owner and the record that tracks it. |
| AC-008 | MET | kritva-program D-217 (PR #272). |

## 3. Gates

| Gate | Result |
|---|---|
| `make check` | passed |
| `make check-readme` | PASS, 0 problems |
| Unit, integration, regression | not applicable (documentation only) |

## 4. What acceptance needs

1. The owner reviews revision 2 after it merges and confirms or overrides the verdicts above.
2. kritva-program records the acceptance against the merge commit of the pull request that adds this file (draft text in [ACCEPTANCE_RECORD_DRAFT.md](ACCEPTANCE_RECORD_DRAFT.md)).
3. Credit needs a separately frozen baseline amendment that includes this row; acceptance alone earns none.
4. The milestone outcome wording ("approved capability contracts", audit finding CM1-03) is a separate Owner question; accepting this task does not answer it.
