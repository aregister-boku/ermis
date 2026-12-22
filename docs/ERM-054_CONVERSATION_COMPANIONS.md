# Ermis — Interactive Conversation Companions

## 1. Feature overview

| Attribute | Definition |
|---|---|
| Feature name | Interactive Conversation Companions |
| Greek name | Μίλα με τον Ερμή |
| Proposed priority | P1 |
| Status | Partial production preview, initially released in v1.13.0; full specification remains open. See [release status](RELEASE_STATUS.md) for current version. |
| Target audience | Adult Greek language learners |
| Primary character | Hermes (Ερμής) |
| Platform | Existing Ermis web application |
| Runtime AI dependency | None |
| Backend dependency | None |

## 2. Problem statement

Learners may successfully recognize vocabulary, conjugate verbs and complete individual grammar exercises without being able to apply that knowledge in a natural conversation.

Weekly classroom instruction provides limited opportunities for conversational practice, particularly between lessons. Learners may also lack the confidence or vocabulary necessary to initiate conversations independently.

Ermis currently reinforces individual language competencies. This feature extends the learning experience by helping learners combine those competencies within realistic conversational contexts.

## 3. Product objective

Enable learners to develop written conversational proficiency, confidence and independent language recall through structured, adaptive interactions with Greek mythology-inspired characters.

The experience should simulate natural conversation while maintaining educational accuracy, curriculum alignment and predictable application behavior.

## 4. Character identity and design

### Primary character: Hermes — Ερμής

Hermes serves as the learner's primary conversation companion and recurring guide throughout Ermis.

**Visual identity**

- Minimalist cartoon interpretation of Hermes.
- Recognizable winged hat or other subtle mythological references.
- Consistent character proportions and visual identity.
- Existing olive, sage and cream color palette.
- Suitable for adult learners rather than a predominantly children's audience.
- Original artwork with documented usage rights.

**Personality**

- Intelligent, approachable and patient.
- Encouraging without excessive praise.
- Culturally grounded.
- Occasionally humorous.
- Increasingly communicates in Greek as the learner progresses.
- Never shames learners for mistakes, inactivity or missed practice.

### Future character expansion

| Character | Proposed specialization |
|---|---|
| Hermes — Ερμής | Everyday conversation and general communication |
| Athena — Αθηνά | Grammar, reasoning and structured conversation |
| Apollo — Απόλλων | Music, pronunciation, arts and culture |
| Demeter — Δήμητρα | Food, shopping, cooking and household vocabulary |

The initial release will include Hermes only. Additional characters will use the same underlying conversation framework.

## 5. User stories

- As a beginner, I want to practice simple conversations so that I can communicate using the Greek I have already learned.
- As a learner, I want to type my own responses rather than select predefined answers so that I can develop independent recall.
- As a learner, I want conversations to reflect my current proficiency so that I am challenged without becoming overwhelmed.
- As a learner, I want contextual hints, translations and pronunciation guidance when I need assistance.
- As a learner, I want to understand why my response is incorrect and how to improve it.
- As a learner, I want to review my conversation so that I can identify areas requiring further practice.
- As a learner, I want to practice familiar scenarios with different wording so that I do not simply memorize a dialogue.
- As a product owner, I want to measure conversation engagement, learning outcomes and user satisfaction.

## 6. Functional requirements

### FR-C01 — Conversation discovery

Provide a dedicated conversation section accessible from the Ermis home screen.

Learners can select:

- Conversation companion.
- Conversation scenario.
- Available proficiency level.
- Guided or independent practice mode.

Unavailable scenarios must be clearly identified. The application must not silently expand the selected curriculum scope.

### FR-C02 — Written conversational interaction

Present conversations in a chat-style interface.

The learner must be able to:

- Read messages from Hermes.
- Enter free-text responses in Greek.
- Submit responses.
- Review previous messages.
- Access contextual assistance.
- Exit or resume an unfinished conversation.

Conversation responses must be evaluated using predefined language rules, accepted variants and scenario-specific response criteria.

The learner must not be restricted to one exact scripted response when other supported responses are grammatically and contextually valid.

### FR-C03 — Branching conversation engine

Implement a deterministic conversation engine supporting:

- Multiple accepted responses.
- Alternative conversation paths.
- Context-dependent follow-up questions.
- Variable substitution, including names and familiar vocabulary.
- Targeted remediation.
- Recovery from unsupported responses.
- Multiple valid conversation endings.

Conversation branches must remain coherent with previously submitted responses.

The engine must not generate unrestricted responses or imply that Hermes possesses live AI capabilities.

### FR-C04 — Curriculum alignment

Each conversation scenario must be mapped to:

- Proficiency level.
- Vocabulary requirements.
- Grammar competencies.
- Learning objectives.
- Prerequisite knowledge.
- Source references and content licensing.
- Applicable lesson or topic, where relevant.

Conversation content must be original or derived from appropriately licensed educational material.

### FR-C05 — Adaptive conversation selection

Use existing learner performance data to select appropriate conversations and response variations.

Selection should consider:

- Mastered vocabulary.
- Recently introduced vocabulary.
- Previously missed words.
- Grammar competencies.
- Review requirements.
- Recent conversation history.

Avoid excessive repetition while intentionally reinforcing material requiring additional practice.

### FR-C06 — Guided conversation mode

Provide optional educational assistance during the conversation:

- Contextual English translations.
- Pronunciation guidance for complete Greek expressions.
- Vocabulary hints.
- Grammar reminders.
- Progressive assistance following unsuccessful attempts.

Assistance must be recorded separately from independent responses.

### FR-C07 — Independent conversation mode

Allow learners to complete conversations without instructional assistance.

- Do not display hints or translations before responses are submitted.
- Defer detailed corrections until the conversation ends.
- Use predefined recovery paths when a response cannot be interpreted.
- Record independent performance separately from guided practice.

### FR-C08 — Response evaluation

Distinguish between:

- Correct and contextually appropriate responses.
- Correct alternative expressions.
- Minor spelling or accent errors.
- Grammatical errors.
- Incorrect vocabulary.
- Contextually inappropriate responses.
- Responses the engine cannot reliably evaluate.

Unsupported responses must not automatically be classified as incorrect.

Where the engine cannot evaluate a response reliably, it should acknowledge the limitation and offer a supported alternative or an opportunity to report the response for review.

### FR-C09 — Conversation feedback and review

At the end of each conversation, provide:

- Conversation transcript.
- Independent response accuracy.
- Assisted response count.
- Vocabulary practiced.
- Grammar competencies practiced.
- Corrections and explanations.
- Pronunciation guidance.
- Recommended reinforcement activities.

Avoid duplicative feedback and unnecessary instructional text.

### FR-C10 — Character integration

Introduce Hermes into selected areas of the existing Ermis experience:

- Welcome screen.
- Conversation selection.
- Conversation interface.
- Session completion.
- Optional feedback prompts.

The character must not obscure learning content or introduce unnecessary animations, interruptions or navigation steps.

### FR-C11 — Persistence and recovery

Preserve conversation progress locally using the existing Ermis persistence architecture.

Saved state must include:

- Conversation and scenario identifiers.
- Conversation content version.
- Current conversation node.
- Submitted responses.
- Assistance usage.
- Current unsubmitted draft.
- Completion status.

Refreshing or closing the application must not result in unexpected progress loss.

Conversation progress must be included in applicable backup and restore functionality.

### FR-C12 — User feedback

Provide a mechanism for learners to:

- Report incorrect or unnatural Greek.
- Flag valid responses that were not accepted.
- Report confusing conversation transitions.
- Suggest additional scenarios.
- Rate conversation usefulness.

Where appropriate, associate feedback with the scenario ID, conversation node and application version.

### FR-C13 — Product analytics

Integrate conversation analytics with the existing PostHog implementation.

Proposed events:

| Event | Purpose |
|---|---|
| conversation_started | Measure feature adoption |
| conversation_response_submitted | Measure participation |
| conversation_hint_used | Measure assistance dependency |
| conversation_response_evaluated | Measure response outcomes |
| conversation_response_unsupported | Identify evaluation coverage gaps |
| conversation_completed | Measure completion |
| conversation_exited | Identify abandonment |
| conversation_resumed | Measure recovery |
| conversation_review_completed | Measure feedback engagement |
| conversation_feedback_submitted | Measure qualitative feedback participation |

Analytics must not transmit raw conversation responses, personal names or other potentially identifying free-text information by default.

## 7. Initial conversation scenarios

| Scenario | Learning objectives |
|---|---|
| Meeting Hermes | Greetings, introductions and names |
| How are you? | Greetings, feelings and simple questions |
| Getting to know each other | Personal introductions and basic descriptions |
| My family | Family vocabulary and possessives |
| In the classroom | Classroom vocabulary and questions |
| At a café | Food, drinks and simple requests |
| My daily routine | Present-tense verbs and everyday activities |
| Describing objects | Colors, nouns and adjective agreement |

Scenario availability must depend on the learner's applicable curriculum and proficiency.

## 8. Technical architecture

The feature will operate within the existing Ermis client-side architecture.

### Conversation content structure

Each conversation scenario should contain:

- Stable scenario identifier.
- Content version.
- Character identifier.
- Learning objectives and prerequisites.
- Starting conversation node.
- Conversation nodes and transitions.
- Accepted response variants.
- Response evaluation rules.
- Contextual hints and explanations.
- Pronunciation and translation references.
- Recovery paths.
- Completion conditions.
- Content source and review metadata.

### Technical constraints

- No live AI backend.
- No runtime LLM calls.
- No API credentials embedded in the application.
- No additional server infrastructure required.
- No mandatory user accounts.
- Conversation logic and content must be independently testable.
- Existing learner progress must remain compatible with application upgrades.
- Staging and production must remain isolated.

AI-assisted content development is permitted, subject to educational review and release validation.

## 9. Non-functional requirements

**Accessibility**

- Full keyboard navigation.
- Visible keyboard focus.
- Screen-reader-compatible conversation messages.
- Accessible announcements of new messages and feedback.
- Support for text enlargement and mobile layouts.
- No reliance on color or character expressions alone to communicate correctness.

**Performance**

- Responsive message submission and evaluation.
- No artificial typing delays that unnecessarily interrupt learning.
- Efficient conversation content loading.

**Privacy**

- Conversation transcripts stored locally by default.
- Clear disclosure of analytics and optional feedback collection.
- No transmission of raw learner responses through routine analytics.
- No collection of unnecessary personal information.

**Maintainability**

- Conversation content separated logically from interface and evaluation logic.
- Reusable character and scenario configuration.
- Stable identifiers and version-controlled content.
- Automated validation of conversation paths and response rules.

## 10. Success metrics

| Metric | Measurement objective |
|---|---|
| Conversation adoption | Percentage of active learners initiating conversations |
| Completion rate | Percentage of started conversations completed |
| Independent accuracy | Correct responses without assistance |
| Assistance dependency | Percentage of responses requiring hints |
| Unsupported response rate | Percentage of responses the engine cannot evaluate |
| Conversation satisfaction | Learner-reported usefulness |
| Knowledge transfer | Performance on unfamiliar scenario variations |
| Error recurrence | Repetition of previously corrected mistakes |
| Retention | Independent performance on previously practiced competencies after seven or more days |

Establish baseline results during the initial pilot before setting formal performance targets.

Conversation completion and engagement must not be treated as substitutes for demonstrated learning effectiveness.

## 11. Acceptance criteria

The initial release must demonstrate that:

- Hermes is visually consistent with the approved Ermis design.
- Learners can initiate, complete, exit and resume conversations.
- Multiple supported valid responses are accepted.
- Conversation branches remain contextually coherent.
- Unsupported responses are handled without misleading grading.
- Guided and independent responses are distinguished.
- Hints do not compromise independent assessment.
- Conversation review accurately reflects learner performance.
- Progress survives refresh, restart and applicable backup restoration.
- Scenario content is educationally accurate and appropriately licensed.
- Analytics events are correctly recorded without transmitting raw conversation responses.
- Keyboard, screen reader and mobile accessibility checks pass.
- Automated conversation path and regression tests pass.
- Existing Ermis learning functionality remains unaffected.
- No runtime AI service or backend is required.

## 12. Implementation phases

### Phase 1 — Character and conversation foundation

- Approve original Hermes character design.
- Establish reusable character configuration.
- Develop conversation content schema.
- Implement deterministic conversation engine.
- Implement chat interface.
- Build initial greeting and introduction scenarios.

### Phase 2 — Educational functionality

- Implement response evaluation and accepted variants.
- Add contextual hints, translations and pronunciation.
- Implement guided and independent modes.
- Add conversation review and remediation.
- Integrate persistence and recovery.

### Phase 3 — Validation and measurement

- Implement PostHog conversation events.
- Add user feedback mechanisms.
- Conduct educational content review.
- Execute automated and manual acceptance testing.
- Conduct learner usability testing.
- Release through staging and production gates.

### Phase 4 — Expansion

- Introduce additional conversation scenarios.
- Expand adaptive selection and knowledge-transfer assessments.
- Introduce additional mythology-inspired characters.
- Refine conversation content based on learner feedback and observed performance.

## 13. Out of scope

- Live AI-generated conversations.
- Runtime large language model integration.
- Voice recognition or microphone-based assessment.
- Unrestricted chatbot functionality.
- Server-side conversation storage.
- Multi-user live chat.
- Mandatory account creation.
- Automated claims of spoken-language proficiency.

---

## 14. Implementation baseline and decision log — 2026-12-17

Owner authorized proceeding with the supplied specification and Hermes design direction. Original requirements above are preserved verbatim as supplied, including the original proposed status. Current delivery status: P1, design in progress; no application implementation or release acceptance yet. This document supersedes the preliminary ERM-054 discovery scope; do not allocate a duplicate parent ID. Initial phase implements greetings and introductions; all eight scenarios remain the planned catalog, gated by curriculum and proficiency. No formal outcome targets before pilot baselines.

### Visual direction and assets
Reference: owner-provided Ermis Character Design Sheet.webp and AI-assisted Hermes concept sheet produced in the design conversation on December 17, 2026. Classical editorial illustration, winged hat, dark hair, olive cloak, warm cream and muted gold, subtle texture; preserve existing Ermis typography and navigation. Proposed assets: hero portrait, small circular neutral avatar, encouraging, attentive and explaining variants. Use minimal placements; no unnecessary animation or color/expression-only grading. Other companions remain future work. Artwork files are not yet committed; source/rights records, individual exports, accessibility and owner approval are required before use. Concept screen scenarios do not supersede section 7.

### Integration boundaries
- Existing P0 release gates remain independent; implement in independent staging, not legacy staging or production.
- ERM-065 feature flags may control discovery, default off when configuration unavailable; conversation execution remains local and does not require a remote service. Disabling discovery must preserve drafts and allow a safe exit/export.
- ERM-063 surveys may collect optional structured feedback; explicit review and consent for any separately submitted text. No raw responses, names or transcripts in analytics.
- ERM-064 replay remains separately consented and must block the entire conversation transcript, drafts, review and report UI. No replay enablement before stored-redaction validation.
- ERM-066 technical diagnostics use only fixed categories; no raw errors or conversation text. ERM-067 governs environment, synthetic QA, retention and costs.
- No audio or voice assessment in this release. Written pronunciation only. Public PostHog project ingestion identifiers are distinct from secret credentials; no new secret or runtime AI dependency.

### Work packages and acceptance traceability
All statuses below are planned/design, not test results.

| Work package | Requirement | Required evidence |
|---|---|---|
| C-W01 Discovery | FR-C01 | All available levels/scenarios/modes selectable, unavailable scenarios identified, prerequisite filtering tested |
| C-W02 Chat UX | FR-C02 | Typed Greek, submission, accessible transcript, assistance, exit/resume tested |
| C-W03 Engine | FR-C03 | Versioned graph validator checks reachability, valid edges, termination/recovery, coherent context and multiple endings; every reachable branch exercised |
| C-W04 Curriculum | FR-C04 | Each scenario mapped to competencies, prerequisites, topic, original/authorized content and qualified review |
| C-W05 Adaptation | FR-C05 | Fixtures for mastery, missed words, recent history, rotation and deterministic selection |
| C-W06 Guided | FR-C06 | Complete-expression cues, translations, progressive hints and assistance recording |
| C-W07 Independent | FR-C07 | No premature hints/translations or detailed corrections; neutral recovery and separate independent scoring |
| C-W08 Evaluation | FR-C08 | Accepted alternatives, accent/spelling, grammar, vocabulary, context and unsupported cases tested; unsupported never automatically wrong |
| C-W09 Review | FR-C09 | Accurate local transcript, counts, corrections, cues and reinforcement; first attempts retained; coverage shown separately |
| C-W10 Character | FR-C10 | Owner-approved assets, provenance, accessibility, existing layout preserved |
| C-W11 Persistence | FR-C11 | Refresh, close/reopen, draft, repeated backup restore, migration and version mismatch without silent data loss |
| C-W12 Feedback | FR-C12 | Local issue report with scenario/node/version; optional survey, consent and private-text protection |
| C-W13 Measurement | FR-C13 | Ten proposed events reviewed for allowlisted schema, consent, QA/environment isolation, receipt, no raw text; pilot baselines before formal targets |

Release requires content review, privacy, accessibility (keyboard, screen reader, mobile), full regression and owner staging acceptance. No new application deployment authorized by this documentation change.


## December 18 — actual released scope and next backlog
[PR #48](https://github.com/aregister-boku/ermis/pull/48) promoted three fixed-response scenarios, seven expressions, written/device pronunciation, guided translated alternatives and independent review. This does not satisfy all FR-C01–C13. No adaptive conversation selection, saved history or conversation analytics. ERM-074 targets deterministic contextual acknowledgments and learner-friendly feedback; ERM-054 audio issue #42 remains deferred. [Authoritative release status](RELEASE_STATUS.md).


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
