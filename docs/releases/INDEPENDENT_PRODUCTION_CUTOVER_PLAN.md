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
