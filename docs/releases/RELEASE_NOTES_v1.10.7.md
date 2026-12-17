# Ermis v1.10.7 — release notes and handoff
December 10, 2026 | Candidate, not deployed

## Consolidated changes since live v1.10.0
- v1.10.1: compact headline/cards and stronger active navigation.
- v1.10.2: local contextual word lookup.
- v1.10.3: global recent-set avoidance, prompt deduplication and varied reinforcement.
- v1.10.4: recognized spelling/accent alternate-word meaning feedback.
- v1.10.5: approximate written pronunciation in answer feedback.
- v1.10.6: Γεια σου greeting; Greek source pronunciation for Greek-to-English feedback.
- v1.10.7: centered above-word translation, pointer and active highlight; expanded glossary (127 Greek / 142 English lookup forms), scoped bidirectional lookup, Help scope note.

## Candidate evidence
Current targeted Chromium test with simulated localStorage: all 853 bank entries identical to v1.10.6; familiar greeting; desktop βιβλίο → book centered above word, selected state and Escape dismissal; English book → βιβλίο by focus; narrow 390px click/viewport bounds; navigation dismissal; fresh five-question practice, no unanswered-prompt lookup and one correct answer recorded. No page errors in tested paths. Prior candidate test reports are historical evidence, not full consolidated acceptance. No new assessment items added.

## Known limitations
Glossary is limited and needs qualified review; no pre-answer translation until hint accounting is implemented; actual touch, screen reader, zoom, full checkpoint and backup/restore/production regression pending. Approximate pronunciation requires linguistic review. GitHub main remains v1.10.0 as last checked; no repository changes made for this candidate.

## Release gates and procedure
1. ERM-004: export a backup, record existing IDs/counts, verify hosted same-origin restart, upgrade, restore twice and malformed backup handling.
2. ERM-016: run consolidated grading, submission, checkpoint, resume and chapter scope regression.
3. ERM-040: verify fresh rotation (12×20 general, eight Lesson 7 sets and 5/10 lengths), seeded history, reload, small-pool fallback and follow-ups.
4. Review language content and accessibility; obtain owner sign-off. Open PR against main; verify deployed version and history after merge. Roll back compatible code if needed; do not clear storage.

Documentation: PRD v1.6; Backlog v1.6 (47 items, 101 tests); Design System v0.2.
