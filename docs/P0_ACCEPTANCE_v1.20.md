# P0 acceptance workstream — independent curriculum
Decision date: 2026-12-16. No gate closed by this update. No application promotion or repository visibility change.

## Candidate evidence
Branch feature/independent-greek-curriculum; exact tested candidate HTML blob 372d12e35ad478771c2dc23c807a47969949be87. Latest test/workflow commit 6d5c972844e0ef265d2f280a2e4165f2b346a38c.
- 499 items, 8 topics, 181 reused IDs. Initial audit found one lost sigma-context qualification, corrected in e66fe2d53d81716093b7eb4354523cf2b2fb8844. All others matched prior normalized prompt, skill and accepted-answer set; no duplicate normalized prompts found. Exact equivalence is a technical comparison, not independent linguistic review.
- Extracted JS checks executed: all 617 listed answer variants graded correct; final sigma rejected in the medial-sigma question; missing article in neuter genitive graded partial; 32 twenty-item topic sets checked for scope, size, duplicate prompts and unused-first rotation; 6 migration assertions including archive retention, compatible draft, merged snapshot and repeat-import idempotence. These do not prove all valid Greek alternatives are accepted.
- Incompatible legacy modes/items now retained as private archivedPractice snapshots in local state/JSON backup, rather than silently deleting drafts. History remains. Compatible snapshots can resume; original backup should be kept. Retired IDs excluded from current dashboard measures; archived attempts counted separately. Actual browser persistence and same-origin production migration pending.
- Candidate learning and analytics storage isolated from legacy staging/production. Mock analytics checks passed: old consent ignored, explicit opt-in, topic label, no raw answers/notes in payload, staging/version labels and privacy flags, retry stability, opt-out cleanup and no further sends. No live external analytics traffic generated.
- Reproducible tests: tests/independent-curriculum.cjs, tests/independent-analytics.cjs, tests/independent_browser.py. Candidate-only Actions run [49964726128](https://github.com/aregister-boku/ermis/actions/runs/49964726128) completed successfully: candidate logic, desktop Chromium and mobile WebKit (3/3 jobs). Browser checks exercised topic navigation, grading, typed draft reload, archived retired-draft import, no analytics before consent, and axe audit of the topic screen. This is targeted candidate QA, not the full release matrix. Original production regression remains separate; full candidate release matrix remains required.

## P0 status and exit criteria
| ID | Work completed in this increment | Remaining |
|---|---|---|
| ERM-004 | Local migration logic and synthetic backup checks | Actual same-origin upgrade and rollback with real-format synthetic fixtures; owner recovery acceptance |
| ERM-016 | Sigma prompt, neuter article feedback, 617 known variants | Qualified independent Greek review, additional valid variants, coverage gaps, full feedback/grade matrix |
| ERM-040 | 32 topic rotation sets passed extracted checks | Browser rotation, restart/reinforcement, seeded repeatability/full regression |
| ERM-051 | Candidate isolated consent/queue; mocked privacy checks | Live production version and receipts, WebKit regression, QA exclusion and provider settings review; no raw learner data |
| ERM-055 | Preliminary file/content exposure inventory below | Item/asset-level provenance, rights disposition and legal review; address public history and hosted copies |
| ERM-056 | Independent candidate, reference scan, eight modes | Browser/linguistic/rights/accessibility acceptance; A1 gap prioritization |
| ERM-059 | Restricted pilot design below | Actual authenticated deployment, access/revocation test, consent, owner go/no-go |
| ERM-061 | Candidate migration safeguards; targeted CI 3/3 passed | Full regression, live staging, verified original backup/rollback, owner sign-off and authorized promotion |

## Preliminary public exposure and rights inventory
Repository metadata confirmed public, Pages enabled. Current production and legacy staging HTML remain public. Main tree includes historical Word/Excel PRDs/backlogs (root and docs), source-specific audit and amendment Markdown, README, archived PR tests/review documents and original test fixtures. These are **review candidates**, not findings of infringement. Public branches/commit history may retain previous copies. Removing UI labels or deleting latest files is not equivalent to rights clearance or removal of historical copies.
| Content class | Disposition / review |
|---|---|
| Legacy root index.html and staging/index.html | Prior textbook-derived bank and references; inventory, replace or obtain permission before broader distribution |
| Historical documentation and tests | Review for protected prompts, passages, illustrations, source excerpts; keep audit evidence privately if appropriate; don't republish uncertain material |
| Independent 499-item bank | General language facts and original prompts; per-item provenance/linguistic review still required |
| Candidate pronunciation, hover glossary, contrast glossary, alphabet and reference data | Retained/filtered or independently generated; verify origin, accuracy and rights, including font assets if bundled |
| Kypros | Reference only; adaptation license unverified |
| FSI/DLI | Potential government-origin reference; verify exact edition, third-party material and applicable territories |
| Lang Workbooks | Limited noncommercial photocopying per owner-supplied notice, not express digital adaptation permission |
| Classroom notes/photos | Do not publish images or copied exercises; independently teach conventional language facts and expressions |

Record per asset/item group: source/edition, provenance, rights basis, permitted adaptation/distribution, attribution, review decision, reviewer/date. Hold uncertain content out of public releases. Seek qualified legal review for release and remediation strategy. No deletion, history rewrite, visibility change or claim of clearance authorized by this record.

## Restricted pilot acceptance design
Initial participants: existing classmates who bought the textbook and instructor; free and time-limited (proposed 30 days). Use independent rights-reviewed build. An unlisted public URL or client-side password is not access control. Proposed authenticated hosting with email allowlist and a private origin/repository or equivalent access-controlled deployment; compare providers before choosing, and confirm no direct-origin or alternate URL bypass. Verify unauthorized users denied, approved users granted, revoked users denied, and private drafts/backups stay local. Offer clear notice and optional analytics consent; avoid collecting names or raw answers in analytics. Separate synthetic QA from pilot reporting. Record baseline/follow-up using consented results; no inference that browser IDs are people. Owner approves rights, access and release before inviting classmates. Public legacy remediation is separate and requires a reviewed plan to preserve portfolio access and rollback.

## Licensing — owner decision, December 16, 2026
Ermis adopts a proprietary, limited free personal educational use license for rights owned by Andrea Register. [Software license](../LICENSE), [content policy](../CONTENT_LICENSE.md), [third-party notices](../THIRD_PARTY_NOTICES.md), [pilot privacy](../PRIVACY.md) and [terms](../TERMS_OF_USE.md) are published. Independent staging exposes these under Content & licensing; code, question IDs, data keys and consent logic unchanged. ERM-055 remains open for item/asset provenance, legal review and legacy public exposure remediation. No broader distribution or production promotion is authorized. This custom pilot license is not an OSI open-source license or an assertion of rights over general facts, third-party material or noncopyrightable AI output. GitHub public view/fork rights remain.
