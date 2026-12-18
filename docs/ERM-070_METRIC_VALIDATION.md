# ERM-070 — Learning metrics validation (P0)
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
- Browser fixture verifies the displayed summary and full dashboard using synthetic records, with external traffic denied. Requires CI browser execution; not claimed passed locally.
- PostHog project inspection: practice, question and app event types exist; question_answered schema exposes environment, phase, assisted, correct, seconds, delayed_recall and synthetic_qa. Staging and production environment labels exist. Schema deliberately has no question or session ID; provider delayed_recall flag is not the above seven-day metric. Event presence is not proof of real learner behavior, exact completion pairing, consent compliance or learning efficacy. Do not equate opt-in browser identities with people. Missing synthetic_qa on older events is not proof of real usage. No new data collection.
- P0 remains open pending CI/hosted checks, owner verification and consented pilot baseline/provider exclusions; no production authorization or outcome claim. Office masters still require reconciliation of this candidate decision after acceptance.
