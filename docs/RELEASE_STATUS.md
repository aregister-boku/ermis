# Ermis release status — 2026-12-18

This is the authoritative release snapshot. Dated acceptance records retain historical evidence; neither a proposal nor a merged staging change establishes production readiness.

| Environment | Current version and scope |
|---|---|
| [Production](https://aregister-boku.github.io/ermis/) | v1.16.0 (517 question IDs, 739 listed answers); scoped natural dialogue promotion, prior features unchanged. Live version and conversation smoke verified; owner-device smoke pending. |
| [Independent staging](https://aregister-boku.github.io/ermis/staging/independent/) | Staging 26 contextual reference search/navigation refinement; owner validation pending. Staging 24 dialogue accepted and promoted to v1.16.0. |

## Production acceptance evidence

- Original independent cutover: PR #37; owner reported all eight production smoke checks passed for v1.12.0, including historical progress and original backup restore. See [cutover record](releases/INDEPENDENT_PRODUCTION_CUTOVER_PLAN.md).
- Hermes promotion: [PR #48](https://github.com/aregister-boku/ermis/pull/48), merge `28bf1ce0f5cace5c56dc1d0c9999cb8eddad234a`, production root blob `d9c99f268334950377d8ac96159e9b70077de846`. Owner requested promotion after staged feedback. All three premerge workflow suites passed. Postmerge [regression](https://github.com/aregister-boku/ermis/actions/runs/50245004162) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50245004130) passed.
- Live cloud-browser smoke: v1.13.0 shown, Home → Meet Hermes → Body and movement (12 turns), visible written pronunciation, translated retry/suggestion and return to Home. No real learner data used. Owner physical-device v1.13.0 historical progress/recovery and actual audio quality are not yet verified.
- Hermes is a limited fixed-response preview: three scenarios, seven character expressions, device voice if available, no saved conversation history, no conversation mastery metrics, no recorded assets or runtime AI. ERM-054 is partial.

## Release audience and gates

Public Pages exposure is not authenticated access. Current production scope is owner personal noncommercial use and supervised demonstration; no new classroom invitations or broader distribution authorized. See the [P0 register](P0_ACCEPTANCE_v1.20.md) for gate-by-gate dispositions. Owner scoped risk acceptance of current independent content is not legal certification or blanket rights clearance. Qualified Greek review and historical provenance work remain open; ERM-059 remains deferred before independent learner recruitment. PostHog provider-side receipt/exclusion and consented-browser metric validation remain distinct from technical regression.

## Rollback and next release

If a significant regression is discovered, revert PR #76 via reviewed PR to the exact previous production root `1b42bbb2af92bd092d6385346cd695c0cec7252d` (v1.15.1; commit `1dde1a92e355189e9b4c4fb8352744e2c4a5f7db`) and matching conversation modules/tests. Preserve storage keys, original backup and existing drafts; finish active sessions where possible and reconcile version-specific tests. Verify actual Pages version and historical data after rollback. Next: owner v1.16.0 production smoke and document review, instructor feedback and applicable pilot gates.

## December 18 — v1.14.0 deployment evidence (historical)
- [PR #54](https://github.com/aregister-boku/ermis/pull/54) merged at 2f904936c2eb05f122d101d3e91ecb6098e0fbc7; production root blob `a326962cd94cc98af629bad9ea7d53c32dbd5bd9` matches the proposed candidate. Merge was already complete when inspected; owner subsequently reported all four requested smoke checks passed (see below).
- Premerge regression (50353815087), Hermes (50353815049) and migration (50353815055) passed. Postmerge [regression](https://github.com/aregister-boku/ermis/actions/runs/50355013310), [hosted staging](https://github.com/aregister-boku/ermis/actions/runs/50355013293) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50355013445) passed.
- Live production cloud browser displayed v1.14.0, zero saved answers in the test profile, weekly lesson practice option, My Progress independent accuracy and 7+ day retention empty states, metric definitions and Hermes entry. Read-only navigation only; personal history, actual production session completion, analytics preferences and device voice not reverified in this smoke.
- ERM-069 deployed; owner staging acceptance retained, original-device five-question wrong/hinted behavior and history verified by owner report. ERM-061 live version confirmed; scoped smoke acceptance recorded. ERM-070 metric implementation deployed; pilot outcome baseline remains unavailable. ERM-068 v1.25 Word/Excel snapshots reconcile the latest decisions; owner document review remains pending.

## Instructor discovery and pilot next steps — proposed
Initial instructor review has been reported as encouraging, with additional feedback expected and interest in involving other learners. This is qualitative discovery, not formal linguistic acceptance, enrollment, consent or evidence of learning outcomes.
- ERM-075: collect instructor feedback on wording, alternative answers, pronunciation, and observed usability. Triage confirmed defects separately from enhancement ideas. Avoid identifiable learner information or private correspondence in public GitHub.
- ERM-059: current public Pages is not restricted hosting. Before independently inviting additional adult learners, confirm audience, appropriate access and distribution rights, consent and privacy notice, and owner go/no-go. Teacher preview is not a substitute for these gates.
- ERM-070: after approval, record consented local aggregate independent baseline and matched follow-up with at least seven days between eligible delayed recalls; separate synthetic QA, owner testing, pre-enrollment and unclassified activity. Do not collect raw responses, names or full backups; no new analytics data/configuration authorized.


## December 18 — owner production smoke acceptance
The product owner reported all four requested v1.14.0 checks passed: original historical progress intact; five distinct word families where the available pool permits; incorrect/hinted answers behave correctly; original backup retained. This is owner-reported acceptance of the increment, not an independent inspection of personal history or a new backup restore test. ERM-069 accepted for production; ERM-061 scoped increment verification complete. ERM-070 local metrics are deployed but matched pilot outcome/baseline remains unavailable. Audio, production analytics preference behavior, qualified linguistic review, distribution rights and classroom access were not newly verified by these four checks. ERM-068 documentation owner review remains open.


## December 18 — staging 13 feature scope (v1.25 documents)
The owner reported valid Greek adjective καλό being described as unknown when καλοί was required, and requested topic badges, illustrated Greek stories with English subtitles, and a top-level Hermes tab. [Detailed requirements and story review](ERM-077_080_STORIES_BADGES_NAVIGATION.md).
- ERM-077 P0: known same-family wrong adjective forms receive meaning and case/gender/number diagnosis, preserving grading and uncertainty for unknown forms.
- ERM-078 P1: local topic completion badge after every current core item in that topic has at least one independent unassisted correct response. Proposed threshold, owner review pending; not mastery. Reuse existing dated evidence; no new storage or tracking.
- ERM-079 P1: Stories tab with four original illustrated panels of Hermes and Saint Basil, beginner Greek, optional English subtitles, vocabulary and navigation. Draft linguistic and illustration review pending. No practice attempts or new data collection.
- ERM-080 P1: Hermes top navigation opens existing conversation preview directly; existing guided and independent paths remain unchanged.
Local logic regression passed; browser regression and owner staging review remain pending at proposal. No production code change, access expansion, pilot enrollment, audio recordings, or analytics configuration changes. The four new acceptance tests are not yet accepted.


## December 18 — staging 14 usability refinement
Staging 13 was published through PR #56 (bf18054115ab334c7c61a8eacf9b4be342f596a6), all premerge workflows passed and live story/hover translation verified. Owner reported dialogue speakers hard to distinguish and toolbar wrapping. Staging 14 proposes distinctly colored, text-labelled speaker dialogue blocks (Hermes olive, Saint Basil terracotta, child ochre, mother plum, family blue); colors are not the only cue, and translation remains on demand. Seven top-level buttons stay on one row; narrow screens scroll horizontally without page overflow, preserving readable labels and minimum 44px targets. No production, content, grading, storage, analytics or badge changes. Local logic tests pass; browser/owner review pending.


## December 18 — staging 15 story step navigation
Staging 14 PR #57 merged (b19d1860045524bbb6480e55f43b22334440bfbc); all premerge workflows passed, live colored speaker dialogue and seven-tab single-row toolbar verified. Owner requests clickable numbered story steps. Staging 15 replaces passive step labels with three keyboard-accessible buttons: Vocabulary, Story, Questions. Jump freely between stages, retain current scene/question and first selections within the in-memory lesson, retain completed result when revisiting Questions; explicit Read again resets the lesson. Current step is marked visually and with aria-current. No new storage, event, score, curriculum or production changes. Local regression passed; browser CI and owner testing pending.


## December 18 — staging 16 conversation branding
Staging 15 PR #58 (170d3482d29c72c59ce193381e28d1247eaff7ce) merged, premerge workflows passed, hosted story step clicks verified. Owner requests a conversation entry consistent with the Ermis app name. Rename top-level feature to Talk to Ermis, matching entry heading, call to action, conversation setup and visible English companion label, scenario title and English dialogue descriptions. Greek Ερμής, fictional mythological story, stable scenario IDs, asset paths, answer grading and storage unchanged. Stage only; production remains unchanged. Local regression passed; browser CI and owner review pending.

- **Independent staging 17:** Add hover/tap/focus translations for Greek story headings (title, vocabulary, comprehension questions, completion). Add browser regression coverage. Staging only; production unchanged.

- **Independent staging 18:** Highlight target vocabulary and its taught inflected forms within Saint Basil dialogue; retain speaker styling and line translations. Add five beginner present-tense true/false comprehension items after the existing five multiple-choice questions, with English translation and corrective feedback. Combined 10-item practice score; no graded history or analytics expansion. Automated logic and browser regression coverage added; production unchanged.

- **Independent staging 19:** Show authored, approximate stress-marked pronunciation on hover/tap/keyboard focus for all 14 introductory story vocabulary entries and every scene recap vocabulary entry. Keep visible English meanings and existing dialogue/question translation tooltips. Browser and logic regression coverage added. Recorded audio remains deferred; production unchanged.


## December 18 — v1.15.0 release candidate (owner-approved cutover)
The owner explicitly approved promoting independent staging 19 after review and asked to reconcile PRD/backlog. Candidate production root preserves the existing production storage and consent keys, 517 curriculum IDs, analytics allowlist, and actual v1.14.0 rollback root `a326962cd94cc98af629bad9ea7d53c32dbd5bd9` (merge `2f904936c2eb05f122d101d3e91ecb6098e0fbc7`). Staging 19 premerge and postmerge regression, migration and hosted acceptance passed; production candidate local logic, analytics, and conversation tests passed. Production CI and live verification subsequently passed; see deployment evidence below.
- ERM-077 P0: diagnose known same-family wrong adjective forms without changing correct-answer criteria or confidently assigning meaning to unknown inputs.
- ERM-078 P1: topic completion badge for every current core item independently correct without help; badges indicate coverage, not mastery.
- ERM-079 P1: original four illustrated Saint Basil scenes; 14 introductory words/phrases and recap vocabulary with on-demand approximate written pronunciation and visible English meanings; highlighted words, speaker labels/colors, hover/tap/focus English dialogue/question/heading translations, clickable numbered stages, five multiple-choice plus five true/false questions, English corrective explanations and score/restart. Practice only, no graded history or analytics.
- ERM-080 P1: single-row top-level Talk to Ermis tab, consistent naming, direct conversation access, horizontal scrolling on narrow screens. ERM-054 remains partial (fixed responses, no saved conversation history or recorded audio).
Owner approved this scope for promotion; owner production device smoke and qualified linguistic review remain pending. No authorization of broader classroom access or new telemetry, no new legal clearance. ERM-059, ERM-055, ERM-016 qualified review, ERM-070 pilot outcomes and recorded audio remain open/deferred; ERM-068 Office reconciliation v1.26 complete; owner document review pending.


## December 18 — v1.15.0 production deployment and documentation reconciliation
- [PR #63](https://github.com/aregister-boku/ermis/pull/63) merged at `e541f12971b3effb34ca1deaca408b8546548326`; root blob `bfc614ac62802aa0852132fbf4046c1d4e308b1d`.
- All premerge workflows passed: [regression](https://github.com/aregister-boku/ermis/actions/runs/50392749877) (logic, privacy, Chromium/WebKit browser and accessibility), [conversation](https://github.com/aregister-boku/ermis/actions/runs/50392749836), and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50392749848).
- Live cloud-browser smoke confirmed v1.15.0, Stories with visible English vocabulary and English-letter pronunciation hover (Καλά Χριστούγεννα), clickable Questions and ten-question count, Talk to Ermis direct entry and three conversation choices with no-history notice. Synthetic fresh profile only; owner physical-device smoke, personal history/backup, actual audio and qualified linguistic review remain separate. No wider pilot approval or new tracking.
- Word PRD and Excel backlog v1.26 reconcile ERM-077–080, scoped production promotion and pending owner validation. 80 parent requirements and 185 acceptance tests retained. ERM-068 owner document review remains pending.
- Rollback: exact v1.14.0 root `a326962cd94cc98af629bad9ea7d53c32dbd5bd9` at merge `2f904936c2eb05f122d101d3e91ecb6098e0fbc7`; retain original backup and storage keys.


## December 18 — Staging 20 hotfix candidate (owner production smoke findings)
- ERM-079: recap pronunciation tooltip was constrained to the width of short Greek triggers, causing words to break into letters. Introductory and recap pronunciation tooltips now have a viewport-bounded text-sized width; recap rows are one per line. Add short-word fourth-panel mobile and desktop layout checks.
- ERM-054: owner-entered greeting appears to have transposed ι and α (Γεαι σου! instead of Γεια σου!). Recognize only the explicit supported greeting spelling variants, explain the correct spelling and allow continuation; do not count spelling recognition as an exact independently accepted response. Unknown answers remain unsupported. Review shows spelling distinction. 24 conversation logic tests passed locally, browser checks pending.
- Production stays v1.15.0 until staging acceptance and promotion approval; no storage, curriculum, analytics, access or audio changes.


## December 18 — v1.15.1 production hotfix promotion
- Owner confirmed both Staging 20 fixes and authorized promotion. [PR #67](https://github.com/aregister-boku/ermis/pull/67) merged at `521b20f04d84f7a9ede49f7957de9c571d17489d`; root blob `1b42bbb2af92bd092d6385346cd695c0cec7252d`.
- ERM-079: readable viewport-bounded pronunciation popovers on vocabulary and recap, one recap item per row, dismissal via Escape and focus/pointer handling. Existing English translations stay visible in the vocabulary list.
- ERM-054: recognize the explicit supported transposition Γεαι σου → Γεια σου; explain spelling in guided mode and allow continuation, retain spelling distinction in review. No fuzzy acceptance of arbitrary Greek; parent feature remains partial.
- Premerge CI passed: [regression](https://github.com/aregister-boku/ermis/actions/runs/50425093291), [conversation](https://github.com/aregister-boku/ermis/actions/runs/50425093248), [migration and rollback](https://github.com/aregister-boku/ermis/actions/runs/50425093284). Both viewport checks and same-origin upgrade/rollback from v1.15.0 included. Live Pages smoke confirmed footer v1.15.1 using a fresh synthetic browser profile; owner physical-device and historical-progress smoke remain separate.
- No change to storage, curriculum, consent, classroom permissions or recorded-audio backlog. Rollback target is exact v1.15.0 root `bfc614ac62802aa0852132fbf4046c1d4e308b1d` at merge `e541f12971b3effb34ca1deaca408b8546548326`; revert PR #67 code/tests together, preserve original backup and storage keys. Office masters v1.27, 80 requirements and 185 acceptance tests retained; owner document review (ERM-068) remains open.


## December 18 — ERM-074 Staging 21 candidate
- Guided conversation: static contextual acknowledgments for recognized feelings, languages, interests, food/drink and body exercises; supportive response to feeling tired, rather than generic praise. Opening and short meeting support explicit reciprocal how-are-you questions. Additional authored beginner feeling responses, including first-person masculine/feminine tired and happy forms.
- Guided help offers the primary example and a curated alternative with English, written pronunciation, local device voice, and a register/person explanation where available. Alternative selection is assisted. Unknowns remain unevaluated, and existing exact/accents/spelling/pattern distinctions are retained.
- Optional nickname is a single validated form of address for the guided opening only (maximum 24 characters); ephemeral, not inferred from typed introduction, not sent to speech, not stored or tracked. Restart clears it. Independent responses remain recorded neutrally with no coaching or corrective acknowledgments before review; genuine authored reciprocal replies remain available.
- 28 conversation logic checks passed locally (including the previous 24 regression checks). Browser regression and owner acceptance are required before a production promotion. Staging only; production remains v1.15.1. This is a bounded first increment, not unrestricted dialogue, adaptive scenario selection, runtime AI or full ERM-054 acceptance. Office masters remain v1.27 pending release reconciliation.

- Staging-only promotion: [PR #70](https://github.com/aregister-boku/ermis/pull/70) merged at `db44544e3afb365155cfd3c08cac9793ad148076`. [Conversation](https://github.com/aregister-boku/ermis/actions/runs/50430656156), [regression](https://github.com/aregister-boku/ermis/actions/runs/50430656155) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50430656152) premerge workflows all passed. Chromium and mobile WebKit conversation checks verified nickname privacy, coaching, reciprocal replies and independent neutrality. Production root and conversation modules verified unchanged; owner physical-device acceptance and Office-master release reconciliation pending.


## ERM-074 Staging 22 — owner-reported greeting continuity fixes
- Owner reported that a supplied nickname was used for greeting but Ermis then asked for a name again, and a plain Γεια σου received no conversational reply. Guided opening now treats a valid supplied nickname as already-known context and omits the redundant name turn in both introduction scenarios; body and independent mode retain their original counts. No introduction credit is awarded merely for a nickname. A fresh session forgets it.
- A recognized guided greeting now produces an immediate authored acknowledgment, Χαίρομαι που είσαι εδώ! (I’m glad you’re here!), with English meaning, approximate pronunciation and Listen. An authored reciprocal reply takes precedence to avoid duplication; unsupported responses remain ungraded. The next prompt remains behind Continue for review. No personal text sent to audio or storage.
- 30 conversation logic checks passed locally; browser and regression release gates, hosting verification and owner retest remain separate. Staging only; production v1.15.1 and Office masters v1.27 unchanged.

- Staging 22 [PR #72](https://github.com/aregister-boku/ermis/pull/72) merged at `0e47761c9b0205c68dfb7da321f7a0a2846a0625`. All premerge workflows passed: [conversation](https://github.com/aregister-boku/ermis/actions/runs/50449870722), [regression](https://github.com/aregister-boku/ermis/actions/runs/50449870683), [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50449870681). Both Chromium and WebKit verify the exact nickname/plain-greeting regression. No production promotion; owner acceptance remains pending.


## ERM-074 Staging 23 — reciprocal-question continuity
- Owner transcript showed a four-turn nickname session with no greeting acknowledgment (consistent with earlier staging code; exact loaded version not visible in transcript). Retain and regression-test Staging 22 nickname skip and greeting acknowledgment; version the staging discovery URL and ESM imports to reduce stale-cache confusion.
- Explicit standalone and combined reciprocal questions such as Τι κάνεις;, Τι κάνετε;, Πώς είσαι;, Πώς είστε;, Εσύ; and Εσείς; are supported in context. A standalone question gets an authored answer and leaves the original practice turn open without grading the question; a delayed question at farewell refers to the immediately preceding eligible topic. The learner can still answer, say goodbye, or move on. Guided reciprocal replies include English, approximate pronunciation and Listen; independent mode retains neutral assessment scaffolding. Unsupported unrelated responses stay unevaluated.
- 33 local conversation logic checks passed; browser regression and owner acceptance pending. Staging only; production v1.15.1 and Office masters v1.27 unchanged.


## ERM-074 Staging 24 — conversational coaching continuity
- Owner reported that after asking Εσύ; Ermis suggested asking how he was. Exact turn and loaded version are unknown. Existing Staging 23 reciprocal replies were verified; a reproducible gap is that generic feedback could recommend asking Εσύ; even after a reciprocal question was answered on the same turn. Suppress repeated coaching, clear stale hints, and give a contextual instruction to answer about oneself after Ermis responds.
- Recognize standalone Εσύ; at the opening/name prompts as an inquiry about Ermis’s name, and explicit well-being questions across the introduction flow. Preserve contextual farewell follow-up even if the prior topic was skipped; question-only replies are ungraded and leave the active turn open. Guided replies retain translation, pronunciation and Listen, no data retention. 35 local engine checks passed; browser/CI and owner acceptance pending. Production v1.15.1 unchanged; Office masters v1.27 pending reconciliation.


## v1.16.0 — approved ERM-074 conversation promotion
- Product owner explicitly approved Staging 24 and production promotion. Staging 24 premerge CI passed: [conversation](https://github.com/aregister-boku/ermis/actions/runs/50451537624), [regression](https://github.com/aregister-boku/ermis/actions/runs/50451537617), [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50451537555). Hosted Staging 24 verified lowercase εσύ;, authored reply, follow-up and absence of redundant coaching. 35 engine tests.
- Production candidate v1.16.0 promotes Staging 21–24 conversation functionality only: nickname is ephemeral and skips redundant name prompts in guided introductions; greeting acknowledgment; contextual feedback/alternatives; reciprocal short and explicit questions; question-only replies ungraded, independent mode neutral; nickname never spoken or saved. Three scenarios; no runtime AI, recorded audio, conversation history or new data processing. ERM-074 scoped increment accepted, broader natural dialogue and ERM-054 remain partial. Existing 517-question curriculum, stories, badges, progress storage and consent gates unchanged.
- Rollback target: v1.15.1 root blob `1b42bbb2af92bd092d6385346cd695c0cec7252d` at `1dde1a92e355189e9b4c4fb8352744e2c4a5f7db`; revert release code and tests together; retain original backup and drafts. Production CI, merge and hosted smoke evidence recorded separately. Owner physical-device smoke remains separate; classroom access, rights, qualified review and pilot metrics remain open.

## v1.16.0 — production deployment evidence
- [PR #76](https://github.com/aregister-boku/ermis/pull/76) merged at `7b25840da99301b6aeacd8875dad34d01ad3e331` after all three premerge workflows passed: [regression](https://github.com/aregister-boku/ermis/actions/runs/50453644925), [conversation](https://github.com/aregister-boku/ermis/actions/runs/50453644853), [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50453644878). Earlier runs exposed link expectations; fixed environment-specific assertion, rerun passed. Postmerge migration/rollback passed; regression workflow [50453904761](https://github.com/aregister-boku/ermis/actions/runs/50453904761) tracked separately.
- Live Pages synthetic-browser smoke confirmed root footer v1.16.0, Talk to Ermis versioned link, preview header, guided nickname three-turn flow, greeting acknowledgment, skipped redundant name prompt, and lowercase εσύ; answered with “Εγώ είμαι καλά, ευχαριστώ!” followed by “Εσύ πώς είσαι;” and English guidance rather than redundant suggestion. No real learner data used; owner physical-device and historical-progress smoke remains separate.
- Word PRD and Excel backlog v1.28 merged; testing formula retained, 80 requirements and 185 test cases. Scoped ERM-074 increment deployed; full ERM-054 and pilot access, qualified review, rights, metrics and recorded audio remain open. Owner document review remains open.


## ERM-072 — Staging 25 contextual reference candidate
- New Reference tab: 118 curriculum-derived entries (58 nouns, 18 verbs, five adjective sets, 21 counting numbers, 16 expressions). Greek/English search, accent-insensitive lookup, accepted forms, topic/type filters, original example sentences on selected entries, written pronunciation where existing cues cover the text; explicit missing cue and no-result states. No live translation API, recorded audio, new curriculum items or query storage/analytics.
- Focused practice uses at most five exact existing question IDs, the existing topic mode and persistence mechanism; does not replace existing active practice. Existing curriculum and production v1.16.0 are unchanged. Local pure search tests passed; CI browser, privacy and migration checks and product-owner staging acceptance pending. Qualified language review remains open.

- Staging 25 merged in [PR #77](https://github.com/aregister-boku/ermis/pull/77) at `43c45c2edbd1477b0248250dc35999ec692cbf7d`. All premerge workflows passed: [regression](https://github.com/aregister-boku/ermis/actions/runs/50454692775), [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50454692809), [conversation](https://github.com/aregister-boku/ermis/actions/runs/50454692716). Both Chromium and WebKit reference tests passed (lookup/aliases, exact-ID practice, refresh, active-session protection, no graded lookup events). Hosted staging footer Staging 25 verified; Reference tab and English lookup “drink” displayed πίνω, present-tense conjugation and pronunciation, example and focused practice link. No production promotion; owner staging review and qualified linguistic review pending. Word/Excel masters remain v1.28 pending acceptance.

## ERM-072 — Staging 26 search and navigation refinement
- Product owner reported that “to eat” also returned meat and to breathe, and requested Reference on the right side of the toolbar. Replace arbitrary substring/cross-field matching with contiguous whole-word matching (last word may be a prefix for typing). Exact matches rank first; Greek accents and accepted forms remain searchable. Verified local logic: “to eat”, “eat”, “I eat”, and “to ea” return only τρώω; “meat” returns το κρέας; “to breathe” returns αναπνέω.
- Move Reference after My Progress, before Help, maintaining single-line navigation. Automated browser checks assert exact order and search result counts. Staging-only; no production, curriculum, progress, or analytics change. Owner acceptance pending.
