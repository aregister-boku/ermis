# Ermis v1.11.0 — UX simplification

Candidate based on v1.10.12. Not deployed.

- Practice: hide graded form and stale hints; concise result labels; no repeated accepted-answer label; prominent next action; move support controls below teaching content. Preserve full six-person verb reference for misses, with visually hidden accessible required-row label. Keep pronunciation and known-word explanations.
- Home: shorter purpose, review heading and controls; remove redundant section labels.
- Completion: one completion heading and concise metrics; keep early-end confirmation and missed-review priorities.
- Lessons: simplify headings; move source scope into expandable textbook reference.
- Progress: plain-language metric labels and concise calendar legend; calculations unchanged.
- Help: remove obvious navigation text, shorten translation instructions, move full pronunciation guide into Help with return link.

## Targeted evidence
At 390 × 844 Chromium, identical διψάω miss: feedback begins 466 → 216 CSS px below quiz top; Next action begins 2126 → 1567 px. Identical βιβλίο success: feedback panel 540 → 448 px tall. Measurements are synthetic layout comparisons, not measured learner time or iPhone results.

Passed: 853 question records unchanged; 5 main pages × 4 viewport widths without horizontal overflow; submitted correct/missed/revealed answer, checkpoint delay, saved feedback restore/no duplicate, pronunciation help return, translation tooltip, end session and visible storage failure. Tests used simulated storage.

## Pending
PRD and backlog reconciliation (ERM-046); physical mobile device, keyboard and screen-reader tests; full grading/persistence/rotation release gates; GitHub push and deployment.
