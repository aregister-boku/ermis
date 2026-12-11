# Ermis v1.11.5 — P0 gate hardening (candidate)

Base: deployed v1.11.3. Separate from competing grammar-feedback drafts #5/#6. This branch does not ship P1 pronunciation or 30-day interview/assessment features.

## ERM-004
- Read-before-write conflict check and storage-event warning; stale tabs retain in-memory work and can export it instead of knowingly overwriting newer data. LocalStorage is not transactional across tabs; simultaneous writes remain a risk.
- Validate duplicate record IDs; reject malformed backups before changing state; merge exposure/recent sets and keep an eligible unfinished session, with explicit warning when two different unfinished drafts conflict.
- Snapshot active draft on export. Preserve the existing storage key and curriculum; no reset or history rewrite.

## ERM-016
- Block hint/reveal and active-attempt overrides during checkpoints; preserve delayed feedback on exception path; label incomplete assessments and suppress detailed correction tables until a full checkpoint finishes.
- Guard against advancing an ungraded question; record target and completion status without changing prior records; current event version updated.

## ERM-040
- Share mode eligibility between independent practice and reinforcement. Reinforcement only when a distinct fresh eligible item shares a defensible concept key (verb lemma, alphabet letter/combination, article, noun-ending pattern or explicit concept tag). Skip instead of falsely claiming transfer for untagged skills. Record bonus exposure in recent sets.
- Retain six-set rotation, prompt deduplication, scoped small-pool fallback and explicit due/mistake practice.

## Evidence
- JavaScript syntax compilation, exact comparison of all 853 original question records, and extracted-function smoke checks: PASS: 853 item IDs; every accepted answer; grading sample; 44 rotation sets; concept/scoping; backup merge and deduplication.
- Tests execute application functions in a simulated document, not an actual browser. No live same-origin upgrade, actual tab race, physical device, teacher review or full submission/restore UI suite verified. Gate acceptance remains open. No changes deployed.

Run: node tests/gates-smoke.cjs. Complete hosted Chrome/Safari/mobile, persistence/isolation/upgrade, checkpoint and feedback, scope/rotation and qualified Greek review before release. Grammar drafts and v1.10 PRD/backlog must be reconciled separately.


## Documentation reconciliation (PRD/backlog v1.11)

The versioned Word PRD and Excel backlog now incorporate P0 implementation evidence and pending acceptance for PR #8. They consolidate the earlier v1.8–v1.10 planned requirements (typed pronunciation, initial/day-30 interviews, classroom clarification and retention measures, and paired diagnostic assessments). 50 requirements and 128 acceptance tests remain; no new full acceptance passes. All three P0 gates remain open.

- `docs/Ermis_PRD_v1.11.docx`
- `docs/Ermis_Product_Backlog_v1.11.xlsx`

Historical documents remain unchanged. Grammar PR #5 has merged; PR #6's unique changes are consolidated below. The repository main baseline is v1.11.4 after PR #5; hosted deployment was not independently checked in this reconciliation.


## Merge reconciliation

- Merge main at `8fc168341232b15ae22802590c1b524d81a3fb6c` (PR #5) and incorporate PR #6 at `94ca9c6d9730931c7f77295787daeefeec228bec` into PR #8. Retain all 36 already-merged noun-plural explanations; adopt the 62 non-overlapping rule revisions and removal of the generic Remember label from PR #6.
- Preserve the existing P0 implementation, Word PRD v1.11, Excel backlog v1.11 and test harness. Historical v1.11.4 design/audit/addendum/release notes from main are preserved; PR #6 amendment is retained with reconciliation context.
- Combined JavaScript syntax and all 853 bank records checked. PASS: 853 item IDs; every accepted answer; grading sample; 44 rotation sets; concept/scoping; backup merge and deduplication.
- No production merge, full browser suite or independent linguistic review. All three P0 acceptance gates remain open; ERM-048–050 remain planned.
