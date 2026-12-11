# Ermis v1.11.8 — Noun ending reference tables

User feedback: possessive feedback for η πόρτα failed to recognize the plural πόρτες and did not show textbook-style ending changes. Extend the same standard to plurals.

- 26 direct genitive and 36 direct plural exercises: gender-specific reference tables after incorrect, partial or revealed responses, with the applicable ending row highlighted and actual accepted answer. Correct responses retain construction guidance without adding a full table. Checkpoint tables only appear after completion.
- Diagnose article, accent and alternate grammatical forms when supported by the existing question bank. Do not claim a known plural has no reliable meaning. Remove generic genitive reminder; retain existing plural explanations and examples.
- Match the actual stem transformation, not only the suffix, to distinguish competing patterns. Patterns are from the classroom-derived question bank, not an exhaustive textbook transcription. Original textbook pages were not independently available; qualified linguistic and live browser/mobile review remain pending. No question bank, scoring, or storage schema changes.
- Regression: PASS: 853 item IDs; every accepted answer; grading sample; 44 rotation sets; concept/scoping; backup merge and deduplication. PASS: four resume scenarios, two real-conflict guards; history and draft preserved in simulation. PASS: explicit backup/current choice, idempotent same-session merge, older/newer snapshots, ended-session safeguard and inconsistent snapshot preflight. PASS: 62 noun exercises; correct pattern, highlighted reference, article, accent and cross-form diagnosis; no reference on correct responses.

ERM-016/044/046 remain open; ERM-004 backup restoration requires live acceptance.


UAT revision: remove accent advice for a wrong grammatical form, remove redundant heading and alternate full phrase, use a concise article/noun diagnosis, omit duplicate article construction step when diagnosis is present. Accent guidance remains when the intended form is correct but diacritics are wrong. All four extracted-function suites rerun successfully. Earlier Chromium evidence applies to the prior commit; revised UI requires retest.


UAT enhancement: read-only Previous answer navigation within the active practice session. Browse earlier recorded answers, return to the unchanged current question/draft, pause answering timer while reviewing, and retain complete explanatory feedback. No grade edits or additional answer events. Checkpoints conceal all previous answers until completion. Five extracted-function suites passed. Actual browser/dialog, keyboard, mobile, draft preservation and checkpoint interaction tests pending; not deployed.


UAT visual correction: the previous-answer dialog was outside the Practice CSS scope and inherited legacy blue surfaces. Scope the existing practice feedback, success state, answer comparison, typography and review-action rules to both Practice and the dialog; remove redundant dialog-specific feedback layout overrides. Existing design tokens and application logic unchanged. Browser visual parity retest required. Not deployed.


UAT typography correction: explicitly use the same answer typography token, family, weight, line-height, style and letter spacing for submitted and correct answers, including translation-decorated words. Preserve original capitalization and accents (uppercase Greek glyphs can naturally look different from lowercase); no change to grading or learner input. CSS only; five existing regression suites passed. Visual retest on learner's Mac is still required.
