# ERM-054 — Meeting Hermes prototype

Status: draft developer preview, not release acceptance. Builds on PR #39 character assets. Main production root unchanged.

## Scope
Four A1-style beginner turns: informal greeting, self-introduction pattern (names are not graded), how-are-you response, farewell. Original short language examples, pending qualified linguistic review. The engine is deterministic and recognizes only listed phrases/patterns; unsupported answers are not automatically incorrect. Case and punctuation normalization, separate accent differences, retries and skips. Guided mode has English translations/hints and character feedback. Independent mode uses neutral expression, records any nonempty supported or unsupported answer with identical submission UI, and defers classification until review. No score implying general proficiency; review reports fixed-response acceptance and pattern recognition separately.

## Integration
Only independent staging receives the opt-in discovery script; append ?hermes=1 to its URL after the candidate is actually hosted. Default: no discovery card. Standalone prototype uses approved character asset derivatives. No external runtime service, analytics, local storage, backup, or telemetry added. Responses remain in memory and disappear on refresh/exit; upfront UI disclosure. No production deployment authorized.

## Evidence
Local Node tests (11 passed): graph, accepted alternatives, normalization, accent distinction, name pattern, unsupported input, complete guided session, retry, independent uniform advancement, skip recovery, idempotence and mode validation. Static checks: unique IDs, referenced IDs/assets/scripts/styles, seven character images. JS syntax checks passed. Browser rendering and accessibility not yet verified (local Chromium unavailable). Tests committed alongside prototype, runnable with node staging/independent/conversation/meeting.test.mjs.

## Remaining
Browser/device/keyboard/screen-reader review and owner feedback; independent qualified linguistic review; branching based on conversational context, wider scenario variation, pronunciation and targeted feedback, adaptive selection, draft/backup persistence, existing analytics consent/schema verification and real release gates. This is intentionally narrower than FR-C01–C13 and must not be marked done.
