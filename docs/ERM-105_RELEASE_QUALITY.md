# ERM-105 · Release quality review

December 30, 2026 · [Historical rework cohort](ERM-105_REWORK.csv) · [Release evidence](RELEASE_STATUS.md)

Three of 26 corrective or mixed PRs have evidence of a problem in a released version. Two have explicit production findings (#65 and #137). One relies on owner feedback naming a verified release (#93). Eight have candidate-stage evidence, three concern controls and twelve have uncertain exposure. These are PR counts. A PR may address multiple problems and a defect may span several PRs. This sample cannot establish an escape rate, change failure rate or the absence of earlier exposure.

## Three traceable fixes

UTC, rounded to the nearest minute. Measure from correction PR creation to promotion PR merge, including intermediate work. [Timestamp source](ERM-105_PR_HISTORY.csv).

| Correction | Promotion | Version | Elapsed minutes |
|---|---|---|---:|
| [#65](https://github.com/aregister-boku/ermis/pull/65) | [#67](https://github.com/aregister-boku/ermis/pull/67) | 1.15.1 | 220 |
| [#93](https://github.com/aregister-boku/ermis/pull/93) | [#95](https://github.com/aregister-boku/ermis/pull/95) | 1.22.0 | 91 |
| [#137](https://github.com/aregister-boku/ermis/pull/137) | [#138](https://github.com/aregister-boku/ermis/pull/138) | 1.26.4 | 273 |

Median 220 minutes across three selected paths. Detection may precede PR creation and hosted verification may follow merge. Do not report this as recovery time or engineering effort.

## Evidence by change

Use the linked PR description and dated release register together. Released takes precedence when the evidence spans both environments. Candidate locates an observed test or review before promotion. Unknown includes preventive work without an incident. A staging-only fix by itself establishes no detection environment.

| PR | Evidence | Finding |
|---|---|---|
| [#10](https://github.com/aregister-boku/ermis/pull/10) | Unknown | False tab conflict. [Issue 9](https://github.com/aregister-boku/ermis/issues/9) names v1.11.5 UAT and simulated reproduction. Host unconfirmed. |
| [#12](https://github.com/aregister-boku/ermis/pull/12) | Unknown | [Issue 11](https://github.com/aregister-boku/ermis/issues/11) reports v1.11.6 restore discrepancy. Original file unavailable. |
| [#18](https://github.com/aregister-boku/ermis/pull/18) | Control | Rehearsal took its baseline before export persisted the clock. |
| [#20](https://github.com/aregister-boku/ermis/pull/20) | Candidate | Independent curriculum acceptance corrections before cutover [#37](https://github.com/aregister-boku/ermis/pull/37). |
| [#23](https://github.com/aregister-boku/ermis/pull/23) | Control | Stale gloss assertions failed hosted acceptance. |
| [#30](https://github.com/aregister-boku/ermis/pull/30) | Candidate | Owner review corrected forms in the independent bank before [#37](https://github.com/aregister-boku/ermis/pull/37). |
| [#40](https://github.com/aregister-boku/ermis/pull/40) | Candidate | Combined introduction failed UAT between conversation foundation [#39](https://github.com/aregister-boku/ermis/pull/39) and promotion [#48](https://github.com/aregister-boku/ermis/pull/48). |
| [#49](https://github.com/aregister-boku/ermis/pull/49) | Unknown | Weekly selection plus roadmap changes. No verified affected host. |
| [#51](https://github.com/aregister-boku/ermis/pull/51) | Unknown | Repeated word reported. Staging fix does not identify the original environment. |
| [#65](https://github.com/aregister-boku/ermis/pull/65) | Released | v1.15.0 production smoke found broken tooltip wrapping and greeting handling. Hotfix [#67](https://github.com/aregister-boku/ermis/pull/67). |
| [#66](https://github.com/aregister-boku/ermis/pull/66) | Candidate | Browser regression after [#65](https://github.com/aregister-boku/ermis/pull/65) found Escape plus pointer exit reopened tooltip. Fixed before [#67](https://github.com/aregister-boku/ermis/pull/67). |
| [#72](https://github.com/aregister-boku/ermis/pull/72) | Unknown | Nickname and greeting behavior reported without original version. |
| [#75](https://github.com/aregister-boku/ermis/pull/75) | Unknown | Misleading feedback reproduced without a confirmed affected host. |
| [#84](https://github.com/aregister-boku/ermis/pull/84) | Candidate | Hosted staging 29 resumed-review alignment failure. Fixed in staging 30. |
| [#85](https://github.com/aregister-boku/ermis/pull/85) | Candidate | Hosted staging 30 consent banner obscured footer. Fixed in staging 31 before [#87](https://github.com/aregister-boku/ermis/pull/87). |
| [#86](https://github.com/aregister-boku/ermis/pull/86) | Unknown | Instructor reported pronoun rejection. Production-based fix supports exposure risk but does not identify the tested version. |
| [#93](https://github.com/aregister-boku/ermis/pull/93) | Released | Owner reported hinted successes labeled mistakes on verified release v1.21.0. Promoted via [#95](https://github.com/aregister-boku/ermis/pull/95). |
| [#94](https://github.com/aregister-boku/ermis/pull/94) | Candidate | Owner held staging 36 over same-day scoring and navigation. Revised before [#95](https://github.com/aregister-boku/ermis/pull/95). Earlier exposure unknown. |
| [#96](https://github.com/aregister-boku/ermis/pull/96) | Control | Conflicting release documentation. Single authority and CI guard. |
| [#99](https://github.com/aregister-boku/ermis/pull/99) | Candidate | Reviewer held rc.38 for label and coverage issues before [#100](https://github.com/aregister-boku/ermis/pull/100). |
| [#102](https://github.com/aregister-boku/ermis/pull/102) | Unknown | Old selector reproduced all eight final-item gaps. Affected deployment unspecified. |
| [#116](https://github.com/aregister-boku/ermis/pull/116) | Unknown | Award preservation during hypothetical bank expansion. No observed learner loss established. |
| [#125](https://github.com/aregister-boku/ermis/pull/125) | Unknown | Stress policy and reset improvements. No confirmed incident environment. |
| [#128](https://github.com/aregister-boku/ermis/pull/128) | Unknown | Damaged-profile audit exposed restore risk. No verified production loss. Prioritize by consequence. |
| [#136](https://github.com/aregister-boku/ermis/pull/136) | Unknown | 18 answer-revealing prompts corrected. Prior attempts excluded from baseline. Detection environment unclear. |
| [#137](https://github.com/aregister-boku/ermis/pull/137) | Released | [ERM-070](ERM-070_METRIC_VALIDATION.md) records early exit undercount on production v1.26.3 and rc.53. Corrected via [#138](https://github.com/aregister-boku/ermis/pull/138). |

## Next release controls

1. Pair short-word layout checks with keyboard dismissal and pointer exit. #65 and #66 show why both interactions belong in one test.
2. Run an all-correct set with four hinted answers, then a separate same-day revisit. Check labels, independent credit and badge eligibility separately.
3. Compare End before Continue with advancing first. Require one answer in both paths and zero for a skip.
4. For each new incident record a stable defect ID, first observed UTC, environment, affected version, severity, detection evidence, fix PR and hosted verification UTC. Keep synthetic data separate. Review releases after 14 complete days and mark younger cohorts pending. Report unique confirmed production defects per release and median detection-to-verification time only for complete records.
