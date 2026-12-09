# feat: Ermis v1.9.2 — student experience and adaptive practice

**Base:** `main` (attached v1.7.2 snapshot)  
**Proposed head:** `feature/v1.9.2-student-experience`  
**Status:** Release candidate; not merged or deployed.

## Why
Reduce friction in class-aligned Greek practice, especially on mobile, while preserving learning history and improving question variety. Classmates' use of flashcards is early discovery evidence, not proof of adoption or demand for a separate flashcard mode.

## Changes since v1.7.2
- v1.8.0: compact branded header, device-specific Greek keyboard instructions and typing test, help access during practice, separate app/curriculum version fields.
- v1.8.1–1.8.3: new question set action; remove local HTML notice, organizer recap export controls, displayed question bank, curriculum import UI and portfolio evidence.
- v1.9.0: five primary navigation tabs (Home, Practice, Lessons, My Progress, Help); learner-first homepage, focused practice, layered analytics, prioritized class recaps, simplified labels and mobile reflow; center wordmark, tagline and version.
- v1.9.1: persist unfinished session, answer draft, hints and feedback; improve answer feedback and session summary; keyboard input controls, voluntary local question-report export, active-answer timing.
- v1.9.2: fresh practice is default; explicit continuation available; persistent six-set history and rotation reduce repeated questions while preserving deliberate review; correct application version on new events to 1.9.2.
- Docs: PRD v1.1 and backlog v1.1 (43 items, 71 acceptance tests); discovery, UX, quality gates and roadmap. Separate flashcard mode remains a discovery hypothesis.

## Compatibility and evidence
- [x] Attached baseline matches saved v1.7.2 byte-for-byte.
- [x] Evaluated built-in question bank identical: 853 unique items, IDs and content unchanged (701 core; 152 preview).
- [x] Legacy localStorage key `athena-class-v1` unchanged; JavaScript syntax check passed.
- [x] New assessment events use app version 1.9.2 and retain curriculum version 1.7.1.
- Prior component-level Chromium test reports are retained as evidence; this is not a fresh full regression run on the consolidated candidate. Owner reported that live v1.7.2 progress survived reopening; the v1.9.2 hosted upgrade is not tested.
- Practice timing changed in v1.9.1 to answering time; segment historical comparisons by version. No cloud storage or automatic feedback transmission added.

## Review and release checklist
- [ ] Verify the current main branch still matches the attached baseline; resolve any intervening changes.
- [ ] Review all changed files and run consolidated browser regression in an isolated test profile, including existing records, backup/restore, resume, checkpoints, fresh-set variety and duplicate prevention.
- [ ] Verify real shared recap rendering, Greek language accuracy, keyboard setup, mobile and accessibility behavior.
- [ ] Export production progress backup and record answer IDs/counts before merge.
- [ ] Product owner approves PR; merge only after pre-deployment checks pass.
- [ ] Confirm GitHub Pages serves 1.9.2, then check existing history, answer submission, question rotation, reopening and backup restoration at the same origin.
- [ ] Record results in tracker; hold wider classroom rollout until P0 persistence and practice regression gates pass.

## Rollback
If a critical defect occurs, export a current backup before reverting where possible; revert the release commit to restore the last known good application and verify that data remains readable. Do not clear browser storage. A rollback cannot guarantee recovery of newer in-progress session fields, so preserve the exported backup.

## Files
- `index.html`
- `docs/Ermis_PRD.docx`
- `docs/Ermis_Product_Backlog.xlsx`

Do not upload private learner data, homework photos or textbook scans. Repository and Pages content are public.
