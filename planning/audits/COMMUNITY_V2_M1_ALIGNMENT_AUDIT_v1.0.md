# Community V2-M1 Alignment Audit v1.0

**Audit date:** 2026-12-07  
**Audit status:** DRAFT — evidence snapshot for Owner review  
**Subject repository:** `KritvaOS/kritvaos-community`  
**Controlling programme:** `KritvaOS/kritva-program`  
**Target milestone:** `V2-M1-COMMUNITY-001` → `V2-M1` (P1 STUDIO)  
**Programme target date:** 2026-12-31 (approved planning date; not a delivery commitment)

> This is an evidence-based alignment audit, not an approval, task acceptance, baseline amendment, programme decision, or milestone completion record. The programme repository owns V2 milestone scope, task mapping, baseline, approvals, credit and closure. Community records may explain those facts but may not redefine them.

## 1. Executive assessment

Community V2-M1 is **not ready for closure**.

The programme's M1 phase-level exit conditions are partly satisfied:
- DEP-001 / P0 exit: recorded as satisfied by the Owner under D-182, referring to V2-M0 closure D-118.
- Sense, Motion and Mind task-001 review/tag dispositions: recorded, with the Motion and Mind tags explicitly treated as M1-specific PREVIEW tags rather than stable releases.
- Studio ownership location: decided as the separate `KritvaOS/kritva-studio` repository under D-166.
- Skill task-001: **not complete**. `KOS-SKILL-001` remains IN_PROGRESS; the normative manifest and execution schemas, upstream contract review, and v0.1.0 tag remain outstanding.
- Programme M1 completion record: absent. `v2/planning/milestones.json` has no M1 closure record.

Community-specific alignment also has open traceability and documentation issues:
1. The programme status report lists three Community M1 planning rows, but `V2-M1-COMMUNITY-001` has an empty task list in the programme repository-milestone registry.
2. Community's `planning/MILESTONE.md` still says the M1 Community milestone has no tasks; it does not explain the three programme planning rows.
3. Community architecture text still describes Sim placement as open and the Control Plane as a proposed `kritva-control-plane` repository. Those statements no longer match the latest owner-approved or owner-directed programme records.
4. The README's repository-type row still says four registered sibling submodules, while the merged Community PR #51 registers six (Sense, Mind, Motion, Skill, SDK and Sim), in addition to Core.
5. Community's generated status snapshot and pinned programme snapshot predate the latest Community main commit and current programme baseline.

**Conclusion:** continue with an alignment and evidence pass. Do not mark the Community milestone ACCEPTED, close it, award credit, change weights, or claim that all four capability contracts are approved.

## 2. Audit authority and rules

The following authority order applies:

1. `kritva-program/v2/planning/milestones.json` owns phase milestones, target dates, exit conditions and repository-milestone records.
2. `kritva-program/v2/tracking/STATUS_DETAIL.md` and its generated companion views own the current programme status and task-plan reporting.
3. `kritva-program/v2/planning/repo-pipeline.json` owns repository identity, workstream, repository order, dependencies, required approvals and local gates.
4. Capability repositories own their contract documents, task records, review evidence and local status.
5. Community owns its public system/repository architecture description, Community integration boundaries, its submodule registry and its own planning/status views.
6. Community documentation must not promote a DRAFT or PREVIEW contract into an approved stable dependency.

The approved V2 acceptance standard requires task evidence to be bound to immutable commits and CI runs. A merge, green CI run, tag or local task status does not independently close a programme milestone. Milestone closure requires an approved `COMPLETION_RECORD.md` under the programme acceptance standard.

This audit does not create or amend task acceptance criteria. Any new or changed task criteria, task mapping, weights, baseline entries, waivers or milestone outcomes require the applicable programme/Owner approval.

## 3. Source snapshot and immutable references

The audit used the following repository heads and source records. These are evidence pins for this audit, not new dependency pins.

| Repository | Source commit | Audit use |
|---|---|---|
| `kritvaos-community` | `76dcf05d939749243bdb134d76e8a67075be0f51` | Main after merge of Community PR #51 |
| `kritva-program` | `e8dbfde03284f91e1a1724f6d1584c2453c9aefe` | V2 milestone plan, repo registry, decisions and status |
| `kritva-sense` | `44ab5e12d6f082fcc8858f4c7959fe8129f19a31` | Sense contract/task/status |
| `kritva-motion` | `5fd4d15c38e2b926325b7f972415c7eb851c5001` | Motion contract/task/status |
| `kritva-mind` | `f7160641b1096f4eb529b4f850ff2ad2bd1c132e` | Mind contract/task/status |
| `kritva-skill` | `67a8d1cfc42271d7427e5f98d0c982910eca4c98` | Skill task/architecture status |
| `kritva-sdk` | `3c85112a37138fc1f6b639977b1d50938d6702bd` | SDK submodule pointer registered by PR #51 |
| `kritva-sim` | `4df3a9c32dd60479aac37cc09900dfcce73f50d9` | SIM planning source recorded by D-208 |

Primary programme records inspected:
- `v2/planning/milestones.json`
- `v2/planning/repo-pipeline.json`
- `v2/DEPENDENCY_MAP.md`
- `v2/planning/PENDING_DECISIONS.md`
- `v2/planning/ACCEPTANCE_STANDARD.md` (legacy pointer; authoritative copy is in `kritva-standard/common/acceptance/ACCEPTANCE_STANDARD.md`)
- `v2/tracking/STATUS_DETAIL.md`
- `v2/tracking/STATUS_VIEW.md`
- `v2/DECISIONS.md`

Primary Community records inspected:
- `AGENTS.md`, `.gitmodules`, `README.md`, `ARCHITECTURE.md`
- `docs/architecture/REPOSITORY_ARCHITECTURE.md`
- `planning/README.md`, `planning/MILESTONE.md`, `planning/MILESTONE_STATUS.md`
- `status/status.json`, `status/program_snapshot.json`, `status/evidence.json`

Capability records inspected:
- Sense `README.md`, `planning/TASKS.md`, `tasks/KOS-SENSE-001/TASK.md`
- Motion `README.md`, `planning/TASKS.md`, `tasks/KOS-MOTION-001/REVIEW.md`
- Mind `README.md`, `planning/TASKS.md`, `COMPLETION_RECORD.md`
- Skill `README.md`, `planning/TASKS.md`, `tasks/KOS-SKILL-001/TASK.md`

## 4. V2-M1 programme exit-condition crosswalk

Programme source: `v2/planning/milestones.json`, milestone `V2-M1`. The target date is 2026-12-31, approved under D-160 / PD-022; V2-M1 depends on V2-M0.

| Programme exit condition | Evidence/status at audit | Assessment |
|---|---|---|
| P0 exit review passed (DEP-001) | `v2/DEPENDENCY_MAP.md` marks DEP-001 Satisfied. D-182 records the Owner's statement that the P0 exit gate passed through V2-M0 closure D-118. | SATISFIED by Owner/program record. Note: D-182 says the V2-M0 completion record itself does not document the DEP-001 review. |
| Contract task 001 of Sense reviewed and tagged v0.1.0 | `KOS-SENSE-001` is ACCEPTED; contract 0.1.0 approved as v0.1.0; central approval A076 and D-081 are recorded. Sense also has a later v0.2.0 pin used by D-201. | SATISFIED for M1 task-001. |
| Contract task 001 of Motion reviewed and tagged v0.1.0 | `KOS-MOTION-001` is ACCEPTED. D-190 records the annotated v0.1.0 PREVIEW tag as the M1-specific disposition. The contract remains a draft: section 16 is PROVISIONAL and the Core identity/role interface remains undefined. | SATISFIED for the M1 tag condition by D-190; NOT a stable/released contract or compatibility promise. |
| Contract task 001 of Mind reviewed and tagged v0.1.0 | `KOS-MIND-001` is owner-accepted with seven criteria WAIVED with conditions. The annotated v0.1.0 PREVIEW tag at `8cc33291919ce5599d60351d0cf181ea19cdf0ff` is explicitly accepted for the M1 tag condition by D-182. The contract remains 0.1.0-draft and the architecture remains PROPOSED. | SATISFIED for the M1 tag condition by D-182; NOT full normative contract approval. |
| Contract task 001 of Skill reviewed and tagged v0.1.0 | `KOS-SKILL-001` is IN_PROGRESS. The eight ADRs are repository-adopted as PROPOSED; normative contract approval is pending upstream review. No manifest/execution schemas, contract tests, dependency pins or v0.1.0 tag are recorded. | **NOT SATISFIED — M1 blocker.** |
| Studio ownership location (repo or component) decided | D-166 places Studio in `KritvaOS/kritva-studio` and registers the STUDIO workstream there. D-200 confirms the applicable pre-merge decision labels as accepted after merge. | SATISFIED. Community must not describe Studio as an in-tree component. |

The programme's current phase-level status reports M1 at 47.5% (19/40 weight; 4/9 tasks) with five open tasks. This is the whole-program M1 view, not Community-only progress. The three Community planning rows below have no baseline credit.

**Important wording issue:** the Community repository-milestone outcome says “Public architecture description matches the approved capability contracts.” The M1-specific Mind and Motion preview dispositions satisfy the programme's tag exit condition but explicitly do not approve stable contracts. Skill is still in progress. Community must therefore describe each contract's actual maturity and must not claim that all four are approved. The programme Owner must decide whether the Community milestone outcome remains a strict “approved contracts” condition or is clarified to require an accurate public description of the reviewed contract revisions and their maturity.

## 5. Community M1 task and milestone traceability

The programme status detail lists these Community plan rows under M1:

| Programme planning row | Description | Estimate | Execution | Baseline/credit |
|---|---|---:|---|---|
| `PROPOSED-NEW-COMMUNITY-002` | Cross-capability architecture documentation | 4 | NOT_STARTED | Planning only; no credit |
| `PROPOSED-NEW-COMMUNITY-018-01` | Capability contract inventory and compatibility matrix | 4 | NOT_STARTED | Planning only; no credit |
| `PROPOSED-NEW-COMMUNITY-018-02` | Automated version and pin compatibility checks | 4 | NOT_STARTED | Planning only; no credit |

Total planning estimate: **12**. These are not frozen baseline weights and do not represent engineering progress.

Traceability discrepancy:
- `v2/planning/milestones.json` has `V2-M1-COMMUNITY-001` with status PROPOSED and `tasks: []`.
- Community `planning/MILESTONE.md` also says PROPOSED and “None yet”.
- The programme's generated `STATUS_DETAIL.md` nevertheless lists the three Community M1 planning rows above.

This may be intentional separation between a programme planning inventory and a repository-milestone task allocation, but it is not explained by the current crosswalk. The Owner/programme must decide whether to map these rows to `V2-M1-COMMUNITY-001`, leave them as unallocated programme plan rows, or change the repository milestone record. Community must not locally populate the milestone task list or invent task IDs/weights.

The detailed task acceptance criteria and their canonical registration location must be confirmed from the programme's structured planning source before implementation is treated as task completion. This audit does not create substitute criteria.

## 6. Capability contract inventory and compatibility posture

| Capability | M1 task-001 status | Contract maturity | M1 tag disposition | Compatibility/consumer posture |
|---|---|---|---|---|
| Sense | ACCEPTED | Contract 0.1.0 approved; synthetic-data software scope only | v0.1.0 accepted; later v0.2.0 pin is used by the harness | Approved Sense contract is a usable software contract within its stated scope. No hardware validation is implied. |
| Motion | ACCEPTED | Draft; section 16 PROVISIONAL; Core identity/role interface undefined | v0.1.0 PREVIEW satisfies M1 under D-190 | Do not describe as a stable/released dependency or claim approved security-authority integration. |
| Mind | ACCEPTED with seven conditional waivers | 0.1.0-draft; architecture PROPOSED | v0.1.0 PREVIEW satisfies M1 under D-182 | Do not describe as a fully approved normative contract; waivers and deferred areas remain visible. |
| Skill | IN_PROGRESS | Architecture package PROPOSED; normative manifest/execution schemas not yet approved | No v0.1.0 tag | No downstream consumer may assume a normative Skill interface. Upstream review and contract work remain open. |

Cross-capability conclusions:
- A compatibility matrix must represent **maturity and approval state**, not merely version strings.
- PREVIEW, DRAFT, PROPOSED, ACCEPTED-with-waivers and stable/approved are distinct states.
- A tag identifies an immutable revision; it does not automatically create a compatibility promise.
- Missing Mind/Skill dependency pins must remain explicitly unavailable/unresolved; do not infer compatibility from a shared version number.
- Sense v0.2.0 and Motion v0.1.0 PREVIEW are the exact pins recorded for the Community Sense-to-Motion harness under D-201 / DEP-009. That is a separate V2-M5 planning item, software/simulation only; it does not complete Community M1 or approve Skill/Mind integration.

## 7. Architecture and repository-boundary findings

### 7.1 Submodule registry after Community PR #51

Community PR #51 merged as `76dcf05d939749243bdb134d76e8a67075be0f51` and registered:
- `sdk` → `KritvaOS/kritva-sdk` (pointer `3c85112a37138fc1f6b639977b1d50938d6702bd`)
- `sim` → `KritvaOS/kritva-sim` (source commit `4df3a9c32dd60479aac37cc09900dfcce73f50d9`)

The Community `.gitmodules` and `AGENTS.md` now list Core plus six registered sibling submodules: Sense, Mind, Motion, Skill, SDK and Sim. All six sibling submodules are registered, **not integrated**: no source/build/runtime link is claimed.

Documentation gaps remaining after PR #51:
- README repository-type property still says “four registered submodules”; it should match the six registered sibling submodules.
- README implementation-state wording says the planned components “none ... exists in this repository today”; the submodule paths now exist as gitlinks. The intended distinction is that the repositories are registered but not integrated or implemented in the Community build.
- README's section 2 and architecture documents still say Sim placement is open. D-206 established the public simulation-interface repository pattern and D-208 registered `kritva-sim` under the existing SIM workstream; PR #51 registered the Community submodule. Sim is still not integrated, and its interface/DEP-008 remains unresolved until the interface draft exists.

### 7.2 SDK and Studio

- SDK is the separate repository `KritvaOS/kritva-sdk` under D-149; Community's `sdk` submodule is registered but not integrated (PR #51).
- Studio is the separate repository `KritvaOS/kritva-studio` under D-166; it is not an in-tree Community component and is not listed as a Community submodule.
- Community architecture text must distinguish repository placement, submodule registration and actual integration. These are three different states.

### 7.3 Control Plane

Community README and architecture text still describe a planned separate repository with proposed name `kritva-control-plane`. D-205 records the Owner's direction that Enterprise/RaaS owns the private Control Plane implementation and the public contract is in `KritvaOS/kritva-control-plane-api`. D-205's formal append-only programme record is still shown as pending PR merge in the decision ledger at this audit snapshot.

Action: do not silently rewrite the public architecture based on a pending formal record. Once D-205 is formally recorded, update Community's Control Plane description to distinguish private implementation ownership from the public API-contract repository. No Control Plane API approval is implied by D-205.

### 7.4 Architecture documents requiring reconciliation

At minimum, review:
- `README.md`: submodule count, “registered vs integrated” wording, Sim placement, Control Plane placement.
- `ARCHITECTURE.md`: section 7 system diagram and text describing Sim/Control Plane placement.
- `docs/architecture/REPOSITORY_ARCHITECTURE.md`: selected submodule map, candidate/selected Sim placement, dependency/ownership statements.
- `planning/MILESTONE.md`: explain the three programme plan rows without locally allocating them or changing the empty task mapping.
- `planning/MILESTONE_STATUS.md` and status views: keep PRE_V2 I2/I3/I4 acceptance separate from V2 M1 progress.

## 8. Status and evidence freshness

### 8.1 Community generated status

Community `status/status.json` reports 21 historical I2/I3/I4 tasks COMPLETE and contains no accepted V2-M1 baseline tasks. Its source commit is `210f312081a86d022f02bb42f517bbb01347c76e`.

Community main is now `76dcf05d939749243bdb134d76e8a67075be0f51`, after merge #50 (`0b85b114d5000030b7b73d335d061c443e7b48bb`) and merge #51. Therefore the generated status file is behind current main. It must be regenerated using the repository's status generator; it must not be hand-edited.

### 8.2 Pinned programme snapshot

Community `status/program_snapshot.json` says baseline version 17 and was generated at `2026-11-29T14:55:35Z`. The current programme status detail reports frozen baseline v18. The pinned snapshot and generated Community status view need refresh from the current programme publisher output; do not manually change the version or generated counts.

### 8.3 Programme source freshness view

The programme's `STATUS_DETAIL.md` reports Community fetched head `0b85b11` at `2026-12-07T02:26:22Z`. Community PR #51 merged later at `2026-12-07T02:38:43Z` as `76dcf05`. The report therefore predates PR #51 even though its age-based freshness label reads FRESH. Refresh the Community source report and regenerate programme views so the gap classification includes the submodule/README/AGENTS changes from #51.

The Community 21-task COMPLETE count is historical/pre-V2 evidence. It must not be interpreted as V2-M1 completion or credit.

## 9. Findings register

| ID | Severity | Finding | Required disposition |
|---|---|---|---|
| CM1-01 | BLOCKER | KOS-SKILL-001 is IN_PROGRESS; normative schemas, upstream review and v0.1.0 tag are outstanding. | Complete/review/tag Skill under its own task and approval process; then re-evaluate M1. |
| CM1-02 | HIGH | Community plan rows 002, 018-01 and 018-02 are not mapped to V2-M1-COMMUNITY-001 (`tasks: []`). | Owner/program decision on task mapping; preserve current IDs, estimates and no-credit state until then. |
| CM1-03 | HIGH | Community milestone outcome says “approved capability contracts” while Mind/Motion are M1 preview-tagged drafts and Skill is incomplete. | Owner/program clarification or retain as a strict closure blocker; public docs must accurately label maturity. |
| CM1-04 | HIGH | README/ARCHITECTURE retain stale Sim placement and Control Plane placement statements. | Reconcile after D-205 is formally recorded; reflect D-206/D-208 and current submodule registration. |
| CM1-05 | MEDIUM | README repository-type row says four sibling submodules; six are registered. | Correct the count and “registered, not integrated” wording. |
| CM1-06 | MEDIUM | Community status source is behind main after PR #51. | Regenerate status.json from current main; preserve generated-file discipline. |
| CM1-07 | MEDIUM | Community program_snapshot is baseline v17 while programme baseline is v18. | Refresh from the programme publisher; do not hand-edit. |
| CM1-08 | MEDIUM | Programme freshness report fetched Community before PR #51. | Refresh workstream source fetch and regenerate STATUS_DETAIL/STATUS_VIEW. |
| CM1-09 | MEDIUM | Mind completion record contains a stale statement that the programme has no Mind status source/baseline task; current programme status detail reports MIND as baselined with a status source. | Mind/program owners should reconcile the historical completion-record note without rewriting the historical approval. |
| CM1-10 | LOW | Repository placement, submodule registration and integration are described inconsistently across README and architecture files. | Use explicit lifecycle labels: separate repo / registered submodule / integrated / implemented / accepted. |

## 10. Recommended execution sequence

1. **Programme traceability decision:** resolve whether the three Community plan rows are to be allocated to `V2-M1-COMMUNITY-001`; confirm the canonical acceptance-criteria source and retain planning-only/no-credit status until separately baselined.
2. **Capability inventory:** record each capability's task ID, contract artifact, contract revision, immutable tag/commit, maturity label, review/approval state, waivers and unresolved dependencies. Use the exact source pins in section 3.
3. **Architecture reconciliation:** update Community's README, `ARCHITECTURE.md` and repository architecture only against recorded decisions; distinguish registered submodules from integration.
4. **Compatibility-check design:** define the machine-readable inputs and failure conditions for missing, stale, mismatched or non-approved pins. Treat PREVIEW/DRAFT as explicit states, not as stable compatibility.
5. **Automated checks:** implement only after the task mapping and acceptance criteria are confirmed; test positive, missing-pin, mismatched-pin and draft/preview cases.
6. **Status refresh:** regenerate Community status and pinned programme snapshot; refresh the programme's Community source fetch and generated status views.
7. **Review and closure:** owner/architecture review against immutable commits and CI evidence. Prepare a programme-compliant completion record only after every applicable exit condition and the Community-specific outcome are satisfied.

## 11. Candidate evidence criteria for the three Community plan rows

The following are **audit recommendations only**, not approved acceptance criteria. They must be reconciled with the canonical programme planning register and approved before being used to accept or credit a task.

### PROPOSED-NEW-COMMUNITY-002 — Cross-capability architecture documentation
- Public architecture accurately represents the responsibilities and dependency direction of Sense, Motion, Mind and Skill.
- Every capability is labelled with its actual maturity and contract status.
- Repository placement, submodule registration and integration state are distinguished.
- No unapproved API, stable compatibility promise or physical validation claim is introduced.
- Architecture links resolve to the exact contract and decision records used.

### PROPOSED-NEW-COMMUNITY-018-01 — Capability contract inventory and compatibility matrix
- Inventory identifies provider repository, task ID, contract artifact, version/revision, immutable tag/commit, task status, approval state and waiver/deferred conditions.
- Compatibility is explicit for each provider/consumer edge; unknown or unapproved edges remain UNKNOWN/UNRESOLVED, not PASS.
- Sense, Motion, Mind and Skill maturity labels match their source repositories.
- SDK, Sim, Studio and Control Plane ownership boundaries are included where they affect the architecture, without claiming that those components are integrated.
- Every row has a source link and an audit pin.

### PROPOSED-NEW-COMMUNITY-018-02 — Automated version and pin compatibility checks
- Checks compare declared manifest pins with actual Git submodule gitlinks or other approved immutable references.
- Missing, moved, mismatched or unreviewed pins produce a non-pass result.
- PREVIEW/DRAFT/PROPOSED states cannot silently satisfy a stable/approved dependency requirement.
- Tests cover valid pins, missing pins, mismatched pins, stale pins and preview/draft dependencies.
- The checker does not update pins, change submodule pointers, accept tasks or grant programme credit automatically.

## 12. Scope exclusions and guardrails

This audit does not:
- implement or modify Sense, Motion, Mind, Skill, SDK, Studio, Sim or Control Plane;
- integrate the SDK or Sim submodules into the Community build/runtime;
- change any submodule pointer;
- approve a capability contract or remove Mind/Motion waivers;
- create task IDs or alter the three planning-row IDs;
- change baseline version, task weights, credit, milestone dates or programme status;
- create a new Community milestone or map tasks without a programme decision;
- approve the public Control Plane API contract;
- perform physical, hardware-in-loop or robot safety validation;
- close V2-M1 or create a completion record.

The Sense-to-Motion harness is a separate Community V2-M5 planning item (D-201/D-203) and is software/simulation evidence only. The SIM workstream's KOS-SIM-001 to KOS-SIM-004 planning inventory belongs to V2-M2 under D-208. Neither is Community M1 credit.

## 13. Separate governance activity: provisional MMR pilot

D-198 approved a provisional Community MMR pilot during the week of 2026-12-07, scoped to programme V2-M1 STUDIO closure and PD-002. It is a governance/readiness pilot with immutable source pins, not an adopted MMR review record. MMR-OI-008 remains OPEN. The pilot must remain separate from this engineering alignment audit and must not be used to close V2-M1, resolve PD-002, change a baseline, award credit or approve engineering acceptance.

PD-002 remains a proposed blocking decision for V2-M6 only; it is not a V2-M1 exit condition.

## 14. Audit disposition

**Overall:** OPEN — remediation and Owner/programme decisions required.

**Community V2-M1:** PROPOSED; no task mapping currently recorded on `V2-M1-COMMUNITY-001`; no completion record.

**Programme V2-M1:** IN_PROGRESS; Skill task-001 remains the outstanding capability exit condition; no programme completion record.

**Owner actions required before implementation is treated as M1 delivery:**
1. Confirm Community M1 task mapping and the authoritative acceptance-criteria source.
2. Confirm the intended interpretation of the Community milestone outcome “approved capability contracts” in light of the M1-specific Mind/Motion preview dispositions.
3. Ensure D-205's Control Plane placement record is formally merged before Community publishes the revised placement statement.
4. Approve any proposed acceptance-criteria or task-register changes through the programme process.

**No acceptance or closure is claimed by this audit.**
