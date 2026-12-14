# PRD and backlog amendment — textbook-only educational content

Effective 2026-12-12; product owner decision. Applies to ERM-016 and every future curriculum release.

## PRD requirement
The course textbook is the sole authoritative educational source. Vocabulary, translations, accepted answers, alternative forms, grammar, tables, pronunciation guidance and explanations must be directly supported by the textbook or demonstrably derived from its explicit rules. AI may generate original exercises from supported material but may not introduce unsupported educational claims. Preserve question IDs and learner history. Exclude or quarantine unverified material from scored practice; disclose textbook-specific expectations without implying other valid Greek is incorrect. Keep source evidence private where necessary; do not publish textbook scans.

## Backlog amendment (ERM-016, P0)
| Acceptance criterion | Status |
| --- | --- |
| Textbook-only source policy | Approved by product owner |
| Reconcile all 119 flagged answer-variant questions against textbook evidence | Open |
| Add printed translations and resolve ambiguous prompts | Open pending candidate verification |
| Exclude unsupported supplemental content and unresolved source references from scored practice | Open |
| Verify explanations and pronunciation against textbook rules | Open |
| Rerun grading and browser regressions against exact candidate artifact | Open |
| ERM-016-AC04 and final release approval | Pending |

## QA evidence
User confirmed six manual accessibility checks passed on 2026-12-12: keyboard/focus, VoiceOver/Greek pronunciation, magnification/large text, mobile tables/scrolling, dialogs/notifications, decorative Home arrow contrast. Automated regression run 49007997492 passed eight jobs at commit b3f01122d04533c18ab21322d4d931ad745f; this is historical evidence, not certification of a different candidate. Published staging lives at /staging/ on main. No production approval granted.
