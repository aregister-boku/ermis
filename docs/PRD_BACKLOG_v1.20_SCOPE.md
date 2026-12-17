# Ermis — PRD and backlog v1.20 current scope
Decision date: 2026-12-16. Supersedes textbook-only governance, numbered textbook chapter requirements, the prior STRAT-01/02 identifiers and inconsistent historical release status. Historical documents remain evidence, not current release authorization.

## Product direction
An independent adaptive Modern Greek learning product, supporting classroom reinforcement and independent practice. A1 is a coverage target, not a certification. Preserve the adaptive engine, typed free response, constructive feedback, written pronunciation guidance, accessibility and opt-in privacy-preserving analytics. Owner objective: build demonstrable product leadership and portfolio evidence for interviews. Initial pilot: free, restricted to current classmates who purchased the textbook and instructor; proposed five learners, 30 days, baseline and follow-up. Textbook ownership does not authorize reproduction; access restrictions alone do not clear rights. No general recruitment/App Store release before applicable gates. Pilot targets proposed (not achieved): first practice 100%, completion >=90%, seven-day return >=60%, understand next steps >=80%, zero critical defects, positive paired learning change. Anonymous opt-in browsers are not unique people.

## Release status
- Production code v1.11.9 merged via PR #17, 6dafc9e; pre-merge run 49350954637 six applicable jobs passed; post-merge run 49402461571 seven passed, mobile WebKit browser job cancelled. Hosted recovery targeted staging, not production root. Live root version/recovery, production opt-in receipts, synthetic QA exclusion and owner acceptance still open.
- PRs #13/#15 and issues #9/#11 historically closed, issue #7 closed not planned. Owner recovery/rotation acceptance and six manual accessibility categories retained as historical evidence. No independent linguistic certification or external learner outcomes.
- Independent v1.11.10 candidate on [feature branch](https://github.com/aregister-boku/ermis/tree/feature/independent-greek-curriculum), commit f3f210a3c9f081f84e7ccbe13dc793034bc5f916. Not live staging or production. 499 questions across eight topics; 181 IDs retained. Static checks passed; full language, rights, pronunciation, accessibility, migration and regression review pending. Legacy retired-ID drafts cannot currently resume; fix migration and avoid silent loss before promotion.

## Existing scope revisions
- ERM-016: independently authored, provenance-documented Modern Greek and qualified language review replace textbook-only acceptance. Historical 853-item test evidence does not establish candidate acceptance.
- ERM-045: independent topics replace publisher chapter navigation; Body and movement covers former Lesson 8 objectives.
- ERM-048: written pronunciation guidance only; separate typed phonetic recall/grading and proficiency metrics not planned. Letter sound recognition is distinct.

## Backlog additions (IDs follow ERM-001–052 in v1.18 full backlog)
| ID | Priority | Requirement | Acceptance / dependencies | Status |
|---|---|---|---|---|
| ERM-053 | P1 | App Store feasibility and distribution | Rights gate 055, Apple 5.2 IP and 4.2 functionality, privacy, accessibility, architecture, cost, offline/migration, owner go/no-go before submission. Replaces STRAT-01. | Discovery, rights blocked |
| ERM-054 | P1 | Interactive written conversation practice | Start/join simulated multi-turn original scenarios; typed free-form responses; contextual replies, valid alternatives, separate comprehension/relevance/grammar/vocabulary/spelling and communicative intent rubric; actionable feedback; AI vs branching, costs, secure backend and disclosure/consent if external processing; no raw dialogue analytics, no oral fluency claim. Replaces STRAT-02. | Discovery |
| ERM-055 | P0 | Content rights and provenance | Inventory questions, visuals, explanations, glossary, pronunciation, old public Pages/repo assets and history; origin, license, attribution, territory/use, factual vs protected expression; replace/quarantine uncertain content; appropriate permission or legal review, release sign-off. | Open |
| ERM-056 | P0 | Independent curriculum and navigation | Independent prompts, study references and eight topic modes; remove textbook references, passages, proprietary exercises and publisher-specific verb-group questions; validate all active items and preserve feedback. | Branch candidate; QA pending |
| ERM-057 | P1 | A1 coverage | Competency matrix and gaps for introductions, family, dates/time, prices/numbers, questions, food, directions, shopping, weather, health, articles, pronouns, cases, prepositions, negation and agreement. Modern language and provenance review; measure competencies not raw item count. | Planned |
| ERM-058 | P1 | Alphabet recognition, names and sounds | All 24 letters and cases, names, contextual sounds, combinations, final sigma, accents/punctuation, Latin lookalikes, typeface and authentic handwritten forms/words, independently created or licensed visual assets, accessibility, accepted answers and separate mastery. NO stroke order, tracing, calligraphy, handwriting production or handwriting assessment. | Scope approved; planned |
| ERM-059 | P0 | Restricted classroom pilot | Resolve rights and actual access controls (unlisted link insufficient); current classmates and instructor, free, consent, data minimization, 30-day evaluation. No public recruitment until cleared. | Open |
| ERM-060 | P1 | Product strategy and portfolio evidence | Audience, positioning, competitive alternatives, distribution, costs, possible monetization, risk, go/no-go, decision log, anonymized actual pilot outcomes and case study. Distinguish AI-assisted development from live AI functionality. | Planned |
| ERM-061 | P0 | Migration and release assurance | Map equivalent IDs only, preserve history and backups, explicitly handle retired IDs and unfinished drafts, mastery and rotation, isolated staging, update fixed 853-item tests, exact candidate browser/logic/accessibility/privacy/analytics, live root acceptance, QA exclusion and rollback. | Open |
| ERM-062 | P1 | Culture and everyday expressions | Independently authored common holiday wishes, celebrations, affection, gratitude, apologies, congratulations, get-well expressions and appropriate register; review meanings and variants; written pronunciation where supported. No copied teacher images or worksheets. | Planned |

## Content rights register
- Existing commercial textbook / legacy public repository: rights not established; audit and remediate public exposure. Do not infer rights from student ownership.
- Kypros Learn Greek Online: freely available, adaptation and distribution license unverified; reference only.
- FSI / DLI Greek: potential government-origin materials; verify exact edition, third-party rights and territory; modernize dated usage.
- Lang Workbooks, Master the Greek Alphabet (2019), ISBN 9781089530091: owner-supplied notice permits noncommercial photocopy for personal/student use; further rights reserved. No express digital adaptation/distribution/commercial license. Educational reference only; independently create examples.
- Teacher supplemental material: conventional expressions and letter forms may be independently taught; no reproduction of classroom photos or proprietary assets.
- Independent candidate: provenance review pending; removing references does not establish legal clearance.

## Sequence
1. Rights inventory and public exposure review, independent candidate QA and migration; restore A1 gaps and verify language.
2. Verify live production version, recovery, analytics receipt and synthetic exclusions; restricted access and pilot consent, owner sign-off.
3. Pilot ERM-026/027/049/050, capture actual baseline/follow-up and anonymized usage; prioritize based on observations.
4. A1, culture, alphabet expansion; conversation discovery; App Store feasibility after rights gate; portfolio case study throughout.
No application deployment or new GitHub issue authorized by this documentation commit.

References: [release reconciliation](RELEASE_RECONCILIATION_v1.19.md), [strategic discovery](PRD_BACKLOG_STRATEGIC_ENHANCEMENTS.md), [Apple review](https://developer.apple.com/app-store/review/guidelines/), [US Copyright Office fair use](https://www.copyright.gov/fair-use/). Full v1.20 Word/Excel revisions are separate local artifacts; binary upload to GitHub remains pending.

## P0 workstream update
See [P0 acceptance evidence](P0_ACCEPTANCE_v1.20.md) for the candidate migration fixes, grading/rotation checks, isolated analytics, content inventory and pilot acceptance criteria. All eight independent-release P0 gates remain open pending their applicable acceptance evidence.

## Licensing — owner decision, December 16, 2026
Ermis adopts a proprietary, limited free personal educational use license for rights owned by Andrea Register. [Software license](../LICENSE), [content policy](../CONTENT_LICENSE.md), [third-party notices](../THIRD_PARTY_NOTICES.md), [pilot privacy](../PRIVACY.md) and [terms](../TERMS_OF_USE.md) are published. Independent staging exposes these under Content & licensing; code, question IDs, data keys and consent logic unchanged. ERM-055 remains open for item/asset provenance, legal review and legacy public exposure remediation. No broader distribution or production promotion is authorized. This custom pilot license is not an OSI open-source license or an assertion of rights over general facts, third-party material or noncopyrightable AI output. GitHub public view/fork rights remain.
