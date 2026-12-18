# Independent curriculum production cutover plan

2026-12-17. Planning only; no promotion authorized.

## Pinned baseline
- Main documentation baseline: `4ab4d0a6b5f75e37efafdcb78dd5c98b6f0b15e8` (PR36 merged, regression 50187766641 passed).
- Current production root index.html blob `f3e4daf023ae8dc9b6754efcd470033417d0d696`, version 1.11.9, learning key athena-class-v1. Restore exact prior root blob for code rollback without reverting unrelated documentation or feature work.
- Independent staging source blob `e94d67502a6a475c8252867d328a2ab5f395fca9`, version 1.11.10, learning key ermis-independent-staging-v1. PR35 postmerge hosted 50187061952, regression 50187061990 and migration 50187062212 passed.

## Cutover requirements
Do not copy staging HTML unchanged. Prepare a separate production candidate with consistent visible version, attempt applicationVersion (currently 1.11.8 in independent staging), curriculumVersion 2.0.0, production environment and separate production-independent learning and consent keys. Retain original legacy storage untouched; use explicit export/import with original backup retained, test repeat import and archive of retired drafts. Do not silently carry staging consent/analytics queues or experimental diagnostic telemetry into production; preserve only accepted ERM-051 production scope. Verify links, banners, feature isolation, cache and environment labeling. No Hermes feature or email sign-in in this release.

## Before merge
Reconcile Word/Excel masters; confirm exact candidate owner acceptance, qualified linguistic and applicable content rights disposition, curriculum and release gates. Public Pages exposure requires explicit rights decision; personal use does not make a public URL private. Run full candidate regression, migration/rollback, browser/accessibility and analytics privacy checks. Owner explicitly approves root cutover. ERM-059 remains deferred for classroom pilot, not permission for uncontrolled learner recruitment.

## After authorized cutover
Verify deployed root bytes/version, new practice, wrong-answer feedback, refresh/resume, import and backup, old-key preservation, opt-in/opt-out and production analytics tagging. If critical defect, restore pinned root blob in a new commit; preserve both learning stores and export new progress before rollback where possible. Verify Pages deployment and root smoke tests after rollback. No real learner data or backups committed. No gates closed by this plan.


## December 17 — explicit product-owner release decisions
Owner Andrea Register expressly approved:
1. Independent curriculum as the next production baseline.
2. Current linguistic review for product-owner purposes, with teacher feedback tracked separately.
3. Deferral of classroom access and email-based authentication.
4. Hermes and expanded analytics reserved for subsequent releases.
5. Confirmation of source and distribution rights for retained content and graphics.
6. Production promotion after all applicable release checks pass.

Decision applies to v1.12.0 candidate root blob `d1f1d85ec6a0b8131e8a941a7165abed5e2c60bc`, PR37 head at decision `014816fb7c3df713e3db5746a23bc61327310b73` (517 question IDs, 739 listed accepted answers; privacy link accessibility correction). Material changes to curriculum or release scope require renewed acceptance. ERM-016 owner portion accepted; independent qualified review not established. Item-level reviewer fields must not imply independent review. ERM-056 baseline owner-approved; remaining applicable validation and rights evidence required. ERM-059 deferred; no learner invitations. ERM-055 owner confirmation instruction recorded, but specific source/license evidence and public distribution clearance are not established by checkbox approval; verify and document retained assets and historical exposure before closing. ERM-061 conditional deployment authorization recorded; no unconditional merge authorization. Three previously accepted gates (004, 040, 051) retain scoped acceptance. Word/Excel synchronization remains outstanding; do not claim it complete.

Initial candidate migration 50188748353 passed both browser engines; regression 50188748327 found missing axe dependency and undersized privacy link target, corrected in PR37. At decision time regression 50189320589 and migration 50189321175 were still running; exact corrected candidate full results pending. No promotion yet.


## Production acceptance and closure — December 17, 2026
Supersedes earlier pending-state statements above. PR #38 merged Word PRD and Excel backlog v1.22; PR #37 merged release commit `e8e0e8d7b347c34f59dba7f4002fe1cda9867469`, exact root blob `d1f1d85ec6a0b8131e8a941a7165abed5e2c60bc`. Synchronized head regression 50191133498 and migration 50191133438 passed. Post-merge regression 50191563707, migration 50191563667 and hosted independent staging acceptance 50191563706 all passed.

Owner Andrea Register reported PASS for all eight live production smoke checks:
1. Home displays v1.12.0 · Independent curriculum.
2. All independent curriculum topics available.
3. Five-question adaptive practice completed.
4. Incorrect-answer feedback, translation and pronunciation checked.
5. Refresh during practice retained progress.
6. Completed practice displayed in My Progress.
7. Original backup restored and historical progress verified; retain original backup.
8. Analytics preferences available in Help.

These are owner-reported live checks, not independently observed physical-device tests. No real learner data recorded in repository. Exact candidate automated checks and owner live acceptance support ERM-061 closure for v1.12.0 deployment/migration scope; do not imply fresh live PostHog receipt or opt-out tests, legal certification, or qualified linguistic sign-off. Owner accepted scoped content risk (project-created graphic, ordinary Greek words/translations and independent expressions); historical provenance review remains separate. Qualified teacher review deferred until after Christmas. ERM-059 classroom access/authentication deferred; no learner invitations. Retain rollback baseline and both data stores. Next planned feature ERM-054 Hermes, isolated branch; expanded analytics later. Binary masters v1.22 predate live acceptance; next documentation increment should incorporate this closure evidence without rewriting historical tests.
