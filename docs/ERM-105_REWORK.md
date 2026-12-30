# ERM-105 · Where corrections occurred

[125 PR classifications](ERM-105_REWORK.csv) match the [historical ledger](ERM-105_PR_HISTORY.csv) by PR number, once each, December 9–29 UTC. Manual interpretation of titles and selected descriptions, without a full diff audit or time logs. Categories are judgments. A hidden fix in a feature PR could be missed.

| Primary purpose | PRs | Share |
|---|---:|---:|
| Feature or bundled new capability | 26 | 20.8% |
| Release or promotion | 24 | 19.2% |
| Routine documentation or evidence | 23 | 18.4% |
| Refinement of existing experience | 23 | 18.4% |
| Correction | 20 | 16.0% |
| Mixed corrective and other work | 6 | 4.8% |
| Validation infrastructure | 3 | 2.4% |

Count the fix once at implementation. A promotion such as #67 retains release status even when shipping a hotfix. The 24 promotions include unversioned #16 alongside the 23 selected versioned releases. Routine reconciliation and new preferences stay outside correction. For example, #83 describes an unreproduced hint symptom and #108 changes the accent policy.

## Sensitivity to classification

20/125 primarily corrected earlier work. Including six mixed changes gives 26/125 (20.8%). These are two counting conventions, neither an estimate of hours wasted nor a statistical interval. Restricting to the feature, refinement, correction, mixed and validation entries gives 20/78 (25.6%) or 26/78 (33.3%). This narrower denominator excludes routine documentation and promotions only.

| Primary correction group | PR numbers | Prevention to test |
|---|---|---|
| Conversation and pronunciation (6) | 40, 65, 66, 72, 75, 137 | Exercise greeting, retry, dismissal and early exit before promotion |
| Storage and continuity (3) | 10, 12, 128 | Resume incomplete, conflicting and damaged profiles |
| Accepted language and content (3) | 20, 30, 86 | Pair valid variants with wrong-person and meaning-changing counterexamples |
| Selection and coverage (2) | 51, 102 | Test repetition and final remaining item |
| Scoring feedback (2) | 93, 94 | Compare hinted and repeated responses to hand counts |
| Test baseline or assertion (2) | 18, 23 | Check expected results independently of implementation |
| Footer access and version consistency (2) | 85, 99 | Check undecided consent and candidate labels |

Mixed decisions include weekly practice plus roadmap (#49), alignment plus consent redesign (#84), document repair plus CI (#96), badge preservation plus usability (#116), stress handling plus reset (#125), and prompt leakage plus recovery (#136). Treat these as review candidates. Counting #116 and #125 as refinements instead gives 24/125 (19.2%).

Prioritize conversation transitions by frequency and storage recovery by consequence. Track correction minutes and the originating requirement for the next five changes before estimating effort. No AI causation, escaped-defect rate or savings can be inferred.
