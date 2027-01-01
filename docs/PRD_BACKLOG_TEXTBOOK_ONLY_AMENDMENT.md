# Course companion content policy

## January 1, 2027 · Owner’s working rule

A companion for students who have the course textbook. Not affiliated with or endorsed by its author or publisher.

The owner treats basic Greek grammar facts and vocabulary as available for use. Write fresh explanations and examples. Do not copy or closely paraphrase textbook exercises or examples. Do not recreate distinctive word selections, tables or lesson sequences item for item. Use independent contexts, groupings and presentation. Ermis supplements the learner’s own book.

The owner reports removing verbatim textbook examples and exercises on January 1, 2027. This is an owner check only. It does not establish independent verification, legal clearance or publisher permission. Public access is not restricted to book owners. Rights, permission, access and consent remain unresolved before invitations.

## Superseded · December 12 textbook-only amendment

The entire record below, including references to future releases, is historical. Its sole-source rule no longer applies.


Historical decision record, superseded by the independent curriculum: dated statuses below apply to the checkpoint described. See [current release status](RELEASE_STATUS.md) for operative deployment and audience restrictions.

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

## Superseding product-owner decision — December 12, 2026
Approved sources now include the course textbook and assigned homework, plus original exercises applying their vocabulary and grammar. Retain all 853 existing question IDs and questions for the controlled classroom beta; do not blanket-quarantine the 172 previously flagged questions. Owner accepts residual source and linguistic uncertainty for beta use; this is risk acceptance, not independent verification or a passed full-fidelity test. Invite students and potentially Eleni to flag issues; teacher participation and approval are not confirmed. Triage reported errors by stable question ID, correct confirmed defects, preserve historic grades, and rerun affected regression tests. ERM-016-AC07 remains open for full fidelity verification; record the beta exception separately. Production promotion still requires exact-candidate technical regression and release approval. This amendment supersedes conflicting textbook-only and quarantine language in v1.17 binary documents; reconcile those documents in the next revision.
