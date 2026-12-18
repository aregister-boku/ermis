# ERM-054 — Meeting Hermes prototype

Status: draft developer preview, not release acceptance. Builds on PR #39 character assets. Main production root unchanged.

## Scope
Three or four A1-style beginner turns: informal greeting, self-introduction pattern (names are not graded), how-are-you response, farewell. Original short language examples, pending qualified linguistic review. The engine is deterministic and recognizes only listed phrases/patterns; unsupported answers are not automatically incorrect. Combined greetings and introductions (including Είμαι ο/η) are recognized; if a learner introduces themselves on the opening turn, the name question is skipped in both modes. Name spelling/accents are not graded. Independent mode can respond to conversational context without explicitly grading until review. Case and punctuation normalization, separate accent differences, retries and skips. Guided mode has English translations/hints and character feedback. Independent mode uses neutral expression, records any nonempty supported or unsupported answer with identical submission UI, and defers classification until review. No score implying general proficiency; review reports fixed-response acceptance and pattern recognition separately.

## Integration
Only independent staging receives the opt-in discovery script; append ?hermes=1 to its URL after the candidate is actually hosted. Default: no discovery card. Standalone prototype uses approved character asset derivatives. No external runtime service, analytics, local storage, backup, or telemetry added. Responses remain in memory and disappear on refresh/exit; upfront UI disclosure. No production deployment authorized.

## Evidence
Local Node tests (11 passed): graph, accepted alternatives, normalization, accent distinction, name pattern, unsupported input, complete guided session, retry, independent uniform advancement, skip recovery, idempotence and mode validation. Static checks: unique IDs, referenced IDs/assets/scripts/styles, seven character images. JS syntax checks passed. Browser rendering and accessibility not yet verified (local Chromium unavailable). Tests committed alongside prototype, runnable with node staging/independent/conversation/meeting.test.mjs.

## Remaining
Browser/device/keyboard/screen-reader review and owner feedback; independent qualified linguistic review; wider scenario variation, pronunciation and targeted feedback, adaptive selection, draft/backup persistence, existing analytics consent/schema verification and real release gates. This is intentionally narrower than FR-C01–C13 and must not be marked done.

## Owner acceptance correction
A learner naturally greeted Hermes and introduced herself in one utterance but the original fixed greeting list rejected it. Add finite introduction-pattern recognition, context-aware next prompt, dynamic turn counts and regression tests for both modes. The generic test name is fictional; personal names remain ungraded. No production or data model changes.

## Pronunciation preview
Every authored Hermes utterance and review example has an explicit Listen control, using an available device/browser Greek speech voice at a slightly slower rate. Prefer local Greek voices; the platform may use its own speech service for fixed authored phrases only. Never transmit or synthesize learner answers. Optional approximate stress-marked written cues in guided conversations and post-session review; independent mode can listen to the prompt without revealing written cues or grading feedback. If no Greek voice exists, show a clear fallback rather than selecting an English voice. Automated tests mock the speech API; real device voice availability, pronunciation quality and qualified linguistic review remain owner acceptance items. No microphone or speech grading in this phase.

## Extended introductory variant
Getting to Know You extends Meeting Hermes to eight or nine turns covering origins, residence, languages, hobbies and everyday drinks. Finite accepted answers followed by Εσύ; or a supported reciprocal question trigger an authored answer from Hermes followed by the next prompt. No unrestricted evaluation, persistent learner-data capture, runtime AI, audio recordings, or curriculum mastery gating; owner testing only. Each new prompt, example and reciprocal reply has device speech and approximate written pronunciation. Content and phonetics await qualified review. Preserve the short introduction, independent mode and existing privacy limits.

## Body and movement scenario — owner request
Ten contextual turns use existing independent curriculum vocabulary IDs ind-noun-37–45 and verb families p45-51-verb-vlepo, ind-verb-akouo, ind-verb-trecho, ind-verb-perpatao, ind-verb-anapneo. Practice seeing, hearing, breathing, mouth vocabulary, fingers, walking, running, third-person and first-person plural agreement. Include possessives, accepted alternate spellings and περπατάω/περπατώ; optional reciprocal questions, written pronunciation and device speech. Original text, no textbook reproduction. Preview only; qualified review pending. No personal medical assessment, persistence, audio files, runtime AI or production change. Remaining body nouns and verb forms can be added in further variants.
Targeted feedback on a small allowlist of third-person and plural verb mistakes; other unsupported responses remain ungraded. Independent mode defers corrections to review.
