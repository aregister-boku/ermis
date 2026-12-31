# AI delivery field guide

ERM-105 · [Epic #139](https://github.com/aregister-boku/ermis/issues/139) · First draft, December 30, 2026

## Who decides

| Step | AI may prepare | Human decision and evidence |
|---|---|---|
| Discovery | Group anonymized observations and propose competing explanations | Product owner confirms the problem with learners and defines what would change the decision |
| Scope | Draft requirements, exclusions and edge cases | Owner fixes acceptance examples before implementation. Instructor validates Greek where needed |
| Build | Propose alternatives, implement the chosen change on a branch and flag assumptions | Maintainer reviews the diff, dependencies, compatibility and rollback |
| Verify | Run relevant tests and report failures, skipped checks and artifacts | Reviewer compares output with independently defined examples and checks a negative case |
| Release | Prepare staging evidence and reconcile versions | Owner accepts or holds promotion, records exceptions and verifies production. Pilot permission is separate |
| Evaluate | Summarize approved aggregate results | Owner reviews benefits, defects and cost and records keep, revise or stop |

One person may hold several roles. Record that explicitly when describing review independence. Use synthetic profiles on staging. Never paste learner records, private backups, credentials or confidential prompts into public artifacts.

## Change record

Copy into the issue or PR before implementation. Keep effort logs private until approved for aggregate reporting.

- Requirement, user problem, scope exclusions and expected benefit
- Alternatives considered and reason for the decision
- Expected positive and negative results defined by a human
- AI tasks, assumptions challenged and corrections requested
- Test links, actual results, untested paths and rollback
- Human decision, date, deployed version if applicable and follow-up date

## C2 rework · ERM-107 · Closed without release

The owner rejected the practice disclosure in rc.58 because it cluttered the question card. Record the first decision as Revision required and final disposition as Abandoned. The removal, draft compatibility tests and release candidate revision belong to C2. Keep human minutes and cost unknown. This was a usability decision before release, excluded from production defect counts. C3 remains separate. For future changes to the practice card, show a compact mockup before building.

## Using the offline editor and [public summary](https://aregister-boku.github.io/ermis/delivery/register.html)

The public summary contains reviewed C1–C3 milestones only. Export older entries from the original browser using the disclosure at the bottom of the summary. Restore that JSON in the private offline editor. Local file storage varies by browser. An empty log displays “Not recorded”. Keep names, private messages, credentials and learner records out. Use the same device and browser. Save explicitly and download a private JSON backup after each decision. Restore replaces the working view after confirmation. Verify the summary before saving. Never commit backups.

1. C1 covers the five-question default and C2 covers question explanations. Continue through C5 in start order. Exclude dashboard setup and documentation. Keep a rejected first attempt as Revision required even if later accepted. Record abandoned work in its original slot.
2. Record human time while working. All times are UTC to the minute. Update cumulative minutes, evidence and attributable cost at each review. Do not infer missing values from PR timestamps.
3. Add one defect per distinct symptom. Triage reports, link the change where known and record exact version strings. Retain duplicates with a reference to the original. A merged fix stays Fixed until verified on the affected environment. Record verification evidence and time.
4. Review after five decisions. For each release count confirmed production defects detected from publication inclusive through day 14 exclusive. Check coverage before interpreting zero. Recovery uses verified production cases only. The reviewed historical PR evidence stays separate.
5. Run `node tests/register.cjs` and `node tests/delivery.cjs` before changing register calculations.

## Prospective delivery baseline

Start with the next five consecutive product changes entering implementation. Count one independently accepted requirement per row, grouping all its commits and retries. Log abandoned work separately and disclose its effort. Keep documentation-only changes separate. Never reconstruct labor from commit timestamps.

```csv
id,type,started_utc,decision_utc,decision,planning_min,implementation_min,review_min,rework_min,first_pass,ai_cost_usd,release_date,confirmed_defects_14d,evidence
```

Record active human minutes once. After a failed review, count correction and retest time only under rework. Use unknown for missing values and zero only for observed zero. Record attributable AI spend only when available.

| Indicator | Calculation and review |
|---|---|
| Human effort | Sum the four minute fields per accepted change. Report median and count of complete rows |
| Rework share | Total rework minutes divided by total active minutes on the same complete accepted rows |
| First-pass acceptance | Accepted without correction on first review divided by changes with a known first review decision, including rejected attempts once per change |
| Cycle time | Median elapsed hours from start to acceptance for accepted changes |
| Escaped defects | Count unique confirmed production defects linked to each release during its first 14 days. Report immature windows as pending |
| Cost | Sum attributable charges with coverage. Separate subscription cost from incremental charges |

For every ratio show numerator and denominator. Empty denominators are unavailable. Review after five decisions and again after the last observation window. Compare similar work only. This establishes a baseline, with no implied AI savings.

**Synthetic check.** Two accepted changes take 40 and 60 active minutes including 0 and 20 minutes of rework. Only the first passes immediately. Expected median effort is 50 minutes, rework is 20/100 and first-pass acceptance is 1/2. No release dates means defect exposure is unknown.

## Worked oversight example — ending Talk early

[ERM-070 evidence](ERM-070_METRIC_VALIDATION.md) and [release history](RELEASE_STATUS.md) document a submitted greeting omitted when the learner ended before Continue. This could undercount participation. Count submitted replies independently of navigation. Compare sending Γεια σου and ending immediately with advancing first. Both paths should count one answer. Skipping alone should count zero answers. The register records the staging 54 check and v1.26.4 release. AI causation and repair effort are unknown.

[Five corrective decisions and historical delivery metrics](ERM-105_HISTORY.md) are ready for owner review. AI attribution remains unknown.

## Benefits and experiments

Owner reviews delivery at each acceptance and learner outcomes weekly during an approved pilot. Obtain agreement before assigning instructor assessment. Record baseline, target, observed count, missing data, interpretation and decision for each measure. Current learner results are unavailable.

| Benefit | Proposed decision criterion | Action if missed |
|---|---|---|
| Easy onboarding | 4 of 5 finish first practice, median first graded answer under 90 seconds | Observe keyboard setup and compare five versus ten questions |
| Repeat use | 3 of 5 return in week one, 2 of 5 in week four | Interview nonreturners and test class-aligned practice |
| Retention | At least 70% independent success on qualifying seven-day checks | Examine coverage, intervening practice and question difficulty before changing scheduling |
| Application | Most paired participants improve on instructor-approved alternate forms | Review novel contexts and guided versus independent conversation |
| Continuity | Zero unrecovered losses | Pause expansion, diagnose and repeat recovery checks |

For each experiment predeclare one hypothesis, cohort, comparison, measure, guardrail and decision rule. Record counts, observations and resulting backlog changes. Five volunteers support exploratory conclusions only. Exclude QA and old answer-revealing prompts. Keep optional analytics consent distinct from research permission.

## Handoff exercise

Give an authorized operator one bounded change, synthetic data and expected tests. Ask for a staging candidate and rollback plan. Record elapsed time, active minutes, interventions, defects and whether acceptance succeeded without author help. Keep production promotion with the owner.
