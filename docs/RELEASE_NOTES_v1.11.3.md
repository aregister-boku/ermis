# Ermis v1.11.3 — Learning effectiveness and welcoming UX

December 10, 2026 | Release candidate; production acceptance pending

## Changes since v1.10.7 (merged PR #3)
- v1.10.8: audited all 103 core alphabet and spelling questions; revised 94 prompts and 9 answer lists. Clear Greek script, letter names, forms and sounds; identify submitted letters and lookalikes. Retain stable IDs and historical grades.
- v1.10.9–12: single accepted answer on success; identify verb subject, person and number; full six-person present-tense reference after missed conjugations, with required row highlighted and redundant instructions removed. Applies to 204 conjugation items across 34 verbs.
- v1.11.0: remove redundant graded forms, hints, status copy and navigation clutter while retaining accessible status, data warnings and educational content. Move pronunciation key to Help.
- v1.11.1: centered wordmark, prominent familiar Greek greeting, four primary typography sizes, detailed device-specific keyboard guide.
- v1.11.2: full noun-phrase pronunciation and matching audio request for all 16 article questions. Broader complete-expression pronunciation is a requirement, not a completed feature.
- v1.11.3: restore useful explanation of daily review, classroom-readiness purpose, lesson descriptions, returning-learner guidance and keyboard context. Design objective is sophisticated, welcoming, educational and intuitive rather than minimalism.

## Evidence and scope
853 assessment IDs retained; 103 alphabet items audited with intentional grading changes, 750 other items unchanged at audit. Subsequent UX updates preserve the audited bank. Prior targeted Chromium checks reported at 320, 390, 768 and 1440px, including feedback, verb tables, responsive layouts, simulated saved-session restore, translation, storage warnings and article pronunciation. Simulated speech does not validate device voice quality. No claim of a complete consolidated regression, WCAG conformance, instructor review, beta adoption or measured learning impact.

## Open gates and next work
- P0 ERM-004: real browser persistence, same-origin upgrade, backup/restore and isolation.
- P0 ERM-016: complete grading, practice, checkpoint, feedback and interruption regression.
- P0 ERM-040: recent-set rotation, scoped fallback and varied same-concept follow-ups.
- P1 ERM-044: qualified review, audit remaining 750 questions, extend complete-expression pronunciation to other exercise types.
- P1 ERM-046: physical-device, assistive technology and student task testing; measure clarity, preparedness and recall rather than text removal.
- P1 ERM-047: broader translation coverage and assisted-answer accounting; no pre-answer lookup until implemented.
- P1 ERM-045: expand small pools with reviewed original exercises; no new questions in this release.
- Classroom beta only after gate closure and owner approval.

## Release procedure
Export learner backup before upgrading; compare event IDs/counts, verify same-origin storage and latest version, run hosted smoke and full regression, then sign off. Roll back compatible code if critical problems emerge; never clear learner storage.

## Documents
- Ermis_PRD_v1.7.docx
- Ermis_Product_Backlog_v1.7.xlsx (47 requirements, 106 tests; 3 open P0 gates)
- DESIGN_SYSTEM_v0.5.md
- ALPHABET_CLARITY_AUDIT.md
- UX_CHANGELOG_v1.11.0.md (historical)
