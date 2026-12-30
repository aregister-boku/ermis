# ERM-070 — Learning metrics validation (P0)
## December 30 · Measurement decision for issue #50

Use three distinct measures. Never pool them or reconstruct seven-day outcomes from provider events.

| Name for reporting | Population and calculation |
|---|---|
| Legacy 1+ day unaided return | Existing question_answered.delayed_recall marks a recorded gap of at least one day without help outside reinforcement. Correctness is separate. Keep the original field unchanged and label it explicitly in analysis. No question identity or exact delay can be recovered from this boolean. |
| Seven-day question checks | Local dated history only. Count correct unaided checks over eligible independent or completed checkpoint checks after at least seven calendar days since the last recorded encounter with that exact current ID. A hint or reveal on an eligible check contributes to the denominator only. Intervening reinforcement resets the interval. |
| Questions remembered this week | Distinct IDs with successful eligible checks over distinct IDs tested on eligible checks today and the previous six dates. Counts describe questions, not concepts or people. |

A zero denominator means unavailable. Ignore future, invalid and retired records for current credit. Same-day retries cannot rescue the first eligible result. Ambiguous same-day ordering suppresses delayed credit. Three-day mastery also requires a successful delayed check and a qualifying latest result.

**Reproduction.** Run `node tests/erm070_contract.cjs` at repository root. Passed on both production and independent staging sources. The offline test evaluates source expressions with synthetic histories and stubs for analytics storage and transport. A appeared 14, 7 and 0 days ago, all unaided correct. B appeared 7 and 0 days ago with a final hint. Expected and observed all-time 2/3 and weekly 1/2. Also checks missing data, gaps, retry, ambiguous ordering, mastery and consent absent, declined, accepted and withdrawn. No live events generated. This checks dashboard expressions, not a fresh browser rendering.

**Provider audit.** December 9–29 inclusive UTC. Read-only question_answered totals grouped by environment and synthetic_qa, repeated with delayed_recall true. Explicit QA receipts exist in both environments. Unmarked events cannot establish non-QA provenance or individual consent. Exclude staging, synthetic and unverified traffic from pilot outcomes. Verify the approved cohort and QA exclusions independently before reporting. No telemetry changes.

**Still open.** Owner-approved pre-practice baseline, cohort and consent evidence, and owner acceptance. Exclude old answer-revealing prompts. Targets remain hypotheses.


## December 27, 2026 · Talk and delayed recall

Production v1.26.3 and independent staging rc.53 separate skips from answered turns on the review screen. The engine field `completed` counts turns advanced. Subtract `skipped` to get answered turns. Count first unaided accepted fixed replies separately. A recognized introduction can shorten the script and has its own count. An unsupported independent submission is an answer without credit. Never combine Talk turns with Practice answers.

**Early exit defect in both builds.** Start Meeting Ermis, send Γεια σου and choose End conversation before Continue. The transcript includes the greeting but the summary reads 0 of 4. The rc.54 review released in v1.26.4 applies the same transition as Continue to a temporary session. Expect 1 of 4 answered, 0 skipped and 1 independently accepted. A guided retry still pending appears in the transcript without an answered turn. No turn is stored or advanced twice.

- [Talk engine](../staging/independent/conversation/meeting.test.mjs) checks 4, 9, 12 and 5 skipped turns respectively in guided and independent mode. Each run yields zero replies and zero independent successes. [Browser tests](../tests/hermes_browser.py) cover End before Continue.
- [Practice checks](../tests/independent_staging_logic.cjs) use synthetic dated histories. Six days, a missing prior date, an intervening review less than a week ago, or reinforcement alone give zero eligible checks. Seven days and a completed checkpoint after seven days each give 1/1. A miss or hint at day seven followed by same-day unaided success gives 0/1. The mixed history remains 4/7 across all eligible checks and 1/3 distinct questions recalled in the last seven days.
- Use the local dated history for delayed recall. The existing analytics flag `delayed_recall` uses a one-day threshold and excludes help. It cannot supply the seven-day denominator. Never pool QA with pilot results.

[Issue #50](https://github.com/aregister-boku/ermis/issues/50) stays open. Confirm the consented cohort, test exclusions, baseline before practice, and owner approval before outcome claims. Exclude records from the 18 earlier first-person prompts that displayed answers. Review the new cues before baseline use. No participant evidence was collected.

## Historical v1.26.0 review · December 26, 2026

[Issue #50](https://github.com/aregister-boku/ermis/issues/50) remains open. The [production release](RELEASE_STATUS.md) passed functional tests. A consented pilot baseline is still unavailable.

### Talk counts skipped turns as completed

Using the [released engine](https://github.com/aregister-boku/ermis/blob/eaddbbcd5e23e799de863bfdb356004ec660b01d/conversation/meeting.mjs), create a session with no nickname. Advance every turn with `skip: true` until finished and inspect `summary`. Guided and independent modes produced the same results in all four scenarios. The [review screen](../conversation/ui.mjs) uses the completed count for “turns completed”.

| Scenario | Reported completed | Skipped | Independently accepted |
|---|---:|---:|---:|
| Meeting Ermis | 4 of 4 | 4 | 0 |
| Getting to know you | 9 of 9 | 9 | 0 |
| Body and movement | 12 of 12 | 12 | 0 |
| At the café | 5 of 5 | 5 | 0 |

The completed count measures progression through the script. It cannot establish successful conversation practice. The independent count correctly stayed at zero. These checks used synthetic sessions and did not inspect or modify personal data.

**Retest** — Label progression separately from answers. For an all-skip run, show the skipped count and zero replies and successes. For mixed turns, check unsupported replies, a retry, help, an accent correction, a recognized introduction and early exit. Count each turn once for progression. Verify a Talk-only visit leaves Practice history, streaks and badges unchanged. Keep supplemental phrase recall separate.

### Practice evidence and limits

The [controlled fixture](../tests/independent_staging_logic.cjs) expects four unaided successes in seven eligible delayed checks. The eligible group includes assisted attempts, which never count in the numerator. Recheck six versus seven days, intervening exposure, missing dates and same-day repeats against matched histories before interpreting pilot outcomes. The first daily answer shown on Home is a different measure from all eligible delayed attempts. Confirm test traffic exclusion, consent, denominator rules and owner approval before publishing outcomes.

## Earlier checkpoints

Historical decision record: dated statuses below apply to the checkpoint described. See [current release status](RELEASE_STATUS.md) for operative deployment and audience restrictions.
2026-12-18 · Staging 12 candidate; not a production cutover.

## Measurement contract
Read-only calculations over dated local practice records. Exact current question IDs are the unit, not generalized linguistic concepts. Retired items remain in backups and historical attempts, but not current curriculum measures. Exclude invalid/future dates and the active checkpoint. Unknown phase/help cannot establish learning evidence; retain records and show exclusions. A zero denominator displays —, not 0%.

| Metric | Numerator / denominator or rule |
|---|---|
| Independent accuracy | Correct without help / classified independent or checkpoint attempts. Partial, incorrect, hint and reveal are not full successes. |
| Reinforcement | Unassisted correct / classified reinforcement attempts; not independent mastery. |
| 7+ day retention | Unassisted correct / eligible independent or checkpoint attempts, with at least seven local calendar days since prior dated exposure to the same ID. Any intervening exposure resets spacing; assisted checks are failures. Ignore persisted gap flags; ambiguous same-day ordering cannot establish a delayed check. |
| Recalled items this week | Distinct exact IDs successfully recalled on eligible delayed checks / distinct IDs delayed-tested over today plus the previous six calendar days. Local proxy for proposed North Star, not demonstrated distinct concepts or causal learning gain. |
| Mastery | Three distinct dates with unassisted independent correct answers, at least one successful delayed check, and latest independent and latest classified exposure correct without help. Ambiguous latest-day ordering cannot establish mastery. Core mastery denominator = core bank size. |
| Curriculum coverage | Distinct current core IDs with a valid dated attempt / core bank size. |
| Unseen checkpoint | Unassisted correct / checkpoint attempts that are the first dated exposure of an ID in available history; not guaranteed lifetime novelty or transfer to a new context. |
| Mistakes corrected | Distinct IDs with a missed/assisted classified attempt and a subsequent later-day unassisted independent correct attempt / distinct missed IDs. |
| Mistakes repeated | Non-full post-correction independent attempts / all such attempts. |
| Time & mastered/hour | Valid dated logged session minutes; current mastered IDs per logged hour. Descriptive lifetime ratio, not learning efficacy. |

The home and progress summary consume the same assessment as the detailed dashboard. Stored events, question bank, grading, scheduling, backups, consent preferences and production root are unchanged.

## Evidence and open gates
- Local deterministic fixture: hand-calculated dated attempts, stale gap/unseen flags, reinforcement, assisted failures, chronological ordering, future/invalid dates, retired IDs, active checkpoint, ambiguous timestamps, blank denominator and no mutation. Existing logic regression passed (517 questions, 739 accepted answers, 330 seeded short-set selections).
- Browser fixture verifies the displayed summary and full dashboard using synthetic records, with external traffic denied. Passed in Chromium and WebKit CI; hosted acceptance passed postmerge.
- PostHog project inspection: practice, question and app event types exist; question_answered schema exposes environment, phase, assisted, correct, seconds, delayed_recall and synthetic_qa. Staging and production environment labels exist. Schema deliberately has no question or session ID; provider delayed_recall flag is not the above seven-day metric. Event presence is not proof of real learner behavior, exact completion pairing, consent compliance or learning efficacy. Do not equate opt-in browser identities with people. Missing synthetic_qa on older events is not proof of real usage. No new data collection.
- P0 remains open pending consented pilot baseline and approved cohort definition. Owner UX acceptance does not establish numerical outcome validation or efficacy; no production authorization.

## Hosted and owner acceptance — December 18
PR #52 merged at 5a06020511c7efdf6baf05d42bfe4125e266bef9. [Hosted staging](https://github.com/aregister-boku/ermis/actions/runs/50347271908), [regression](https://github.com/aregister-boku/ermis/actions/runs/50347272001), and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50347271780) passed. Owner responded “looks good” after requested staging review; UX acceptance only, not independently observed numeric history. Production remains v1.13.0.

## Provider receipt and QA segmentation — December 18
Read-only PostHog project 813211 trends query, period December 1–18, 2026 (through query time; partial final day), total events, broken down by environment and synthetic_qa. Counts are event receipts, not distinct sessions, people or pilot participants.

| Event | Production marked QA | Production unclassified | Staging marked QA | Staging unclassified |
|---|---:|---:|---:|---:|
| question_answered | 10 | 18 | 10 | 33 |
| practice_started | 2 | 2 | 2 | 8 |
| practice_completed | 2 | 0 | 2 | 2 |
| practice_ended_early | 0 | 2 | 0 | 6 |

No explicit false QA label returned for these categories; absence of a label is not proof of authentic learner behavior. Prior seven saved insights exclude production QA=true and staging, retaining unclassified production traffic; appropriate for receipt debugging, not a validated pilot cohort. Do not backfill guesses or discard history. No data/settings modified. Provider query: [PostHog receipt breakdown](https://us.posthog.com/project/813211/insights/new#q=%7B%22kind%22%3A%22InsightVizNode%22%2C%22source%22%3A%7B%22breakdownFilter%22%3A%7B%22breakdown_limit%22%3A25%2C%22breakdowns%22%3A%5B%7B%22property%22%3A%22environment%22%2C%22type%22%3A%22event%22%7D%2C%7B%22property%22%3A%22synthetic_qa%22%2C%22type%22%3A%22event%22%7D%5D%7D%2C%22dateRange%22%3A%7B%22date_from%22%3A%222026-12-01%22%2C%22date_to%22%3A%222026-12-18%22%7D%2C%22interval%22%3A%22day%22%2C%22kind%22%3A%22TrendsQuery%22%2C%22properties%22%3A%5B%5D%2C%22series%22%3A%5B%7B%22event%22%3A%22question_answered%22%2C%22kind%22%3A%22EventsNode%22%2C%22math%22%3A%22total%22%7D%2C%7B%22event%22%3A%22practice_started%22%2C%22kind%22%3A%22EventsNode%22%2C%22math%22%3A%22total%22%7D%2C%7B%22event%22%3A%22practice_completed%22%2C%22kind%22%3A%22EventsNode%22%2C%22math%22%3A%22total%22%7D%2C%7B%22event%22%3A%22practice_ended_early%22%2C%22kind%22%3A%22EventsNode%22%2C%22math%22%3A%22total%22%7D%5D%7D%7D).

## Pilot baseline exit protocol (proposed; no invitations authorized)
1. Owner approves audience, access/rights decision and consented measurement protocol before learner recruitment (ERM-059).
2. Define positively identified pilot opt-in browser cohort and enrollment date/window using a privacy-reviewed approach; synthetic=true, staging, owner testing, pre-enrollment and ambiguous traffic excluded. Do not treat browser IDs as people. No new labels or identifiers transmitted without separate approval.
3. Record initial independent checkpoint as baseline (date, eligible item count, correct/attempted, coverage), and later matched assessment plus eligible delayed recall. Local exact-ID aggregate only; approved consented reporting with no raw answers, typed names or full backups. Missing denominator is not zero; report sample sizes and attrition. A minimum seven-day spacing is necessary for the delayed metric. Initial 30-day follow-up proposed, not a commitment or an efficacy proof.
4. Reconcile local counts from controlled practice history and consented aggregate records; compare matched items and windows, report uncertainty and limitations. Provider usage is a separate opt-in-browser engagement signal and cannot measure exact item retention or pair sessions under current payload.
5. Owner accepts the measurement baseline and exclusions, independently of production promotion or wider classroom distribution. Until then report “pilot baseline unavailable,” not a zero percent result or learning improvement claim.

## December 18 — production deployment update
v1.14.0 is live via PR #54; the live progress summary and measurement definitions were observed in a zero-answer test profile. See [release status](RELEASE_STATUS.md) for current release checks. This does not validate real learner outcomes, personal history or a consented cohort. Baseline protocol and exclusions remain unchanged.


## December 18 — owner production smoke acceptance
The product owner reported all four requested v1.14.0 checks passed: original historical progress intact; five distinct word families where the available pool permits; incorrect/hinted answers behave correctly; original backup retained. This is owner-reported acceptance of the increment, not an independent inspection of personal history or a new backup restore test. ERM-069 accepted for production; ERM-061 scoped increment verification complete. ERM-070 local metrics are deployed but matched pilot outcome/baseline remains unavailable. Audio, production analytics preference behavior, qualified linguistic review, distribution rights and classroom access were not newly verified by these four checks. ERM-068 documentation owner review remains open.
