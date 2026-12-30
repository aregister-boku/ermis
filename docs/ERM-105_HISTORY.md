# Ermis delivery history and five corrective decisions

[ERM-105](https://github.com/aregister-boku/ermis/issues/139) · December 9–29, 2026 inclusive, UTC · Reconstructed December 30

## Delivery baseline

GitHub returned **372 unique commit SHAs across 17 active dates** and **125 merged PRs**. December 17–18 accounted for 201 commits (54%). A daily average would conceal this concentration. Use weekly comparisons and separate maintenance from learner-facing work in future samples.

The median PR was open **3m 46s**. The 90th percentile was **31m 51s** and the maximum **16h 24m 58s**. Of 125 merges, 75 occurred in under five minutes and 124 on the opening UTC date. Inspect whether acceptance evidence existed before opening a PR when auditing short intervals. Timestamps alone establish neither adequate review nor inadequate review.

The [PR ledger](ERM-105_PR_HISTORY.csv) identifies **23 versioned release PRs** from v1.11.9 through v1.26.4. These are selected merged promotions with an explicit version in the title, including the v1.14.0 cutover. Exclude unversioned promotions, staging-only work and verification records. Check the [release register](RELEASE_STATUS.md) separately for hosted deployment. A PR merge is not a deployment timestamp.

| UTC date | Commits | Opened in merged cohort | Merged | Selected releases |
|---|---:|---:|---:|---:|
| 2026-12-09 | 8 | 1 | 1 | 0 |
| 2026-12-10 | 7 | 2 | 2 | 0 |
| 2026-12-11 | 18 | 5 | 5 | 0 |
| 2026-12-12 | 10 | 2 | 2 | 0 |
| 2026-12-13 | 5 | 0 | 0 | 0 |
| 2026-12-14 | 9 | 1 | 1 | 1 |
| 2026-12-15 | 0 | 0 | 0 | 0 |
| 2026-12-16 | 1 | 0 | 0 | 0 |
| 2026-12-17 | 105 | 19 | 19 | 0 |
| 2026-12-18 | 96 | 27 | 27 | 4 |
| 2026-12-19 | 34 | 16 | 16 | 4 |
| 2026-12-20 | 25 | 10 | 9 | 2 |
| 2026-12-21 | 8 | 3 | 4 | 2 |
| 2026-12-22 | 6 | 6 | 6 | 1 |
| 2026-12-23 | 9 | 9 | 9 | 2 |
| 2026-12-24 | 0 | 0 | 0 | 0 |
| 2026-12-25 | 0 | 0 | 0 | 0 |
| 2026-12-26 | 11 | 11 | 11 | 3 |
| 2026-12-27 | 17 | 10 | 10 | 3 |
| 2026-12-28 | 3 | 3 | 3 | 1 |
| 2026-12-29 | 0 | 0 | 0 | 0 |
| Total | 372 | 125 | 125 | 23 |

### Reproduction and limits

- Search aregister-boku/ermis commits by committer-date for each UTC day. Split December 17 into six four-hour UTC windows to avoid the 100-result cap. The largest final query returned 96. Deduplicate by SHA and reconcile the [commit ledger](ERM-105_COMMITS.csv). Search coverage depends on the indexed default branch. Merge commits may be present.
- Search merged PRs created through December 29 and separately before December 18 to cover the capped first page. Union by PR number and check both timestamps within the window. Eight additional PRs created in the window were unmerged at extraction and excluded from duration calculations. They cannot be classified as failures from status alone.
- Sort merge minus open seconds. Median is observation 63 and nearest-rank P90 is observation 113. Both ledgers describe overlapping activity. Do not sum them as delivered features.
- Human hours, first-pass acceptance, rework, AI cost, defect rates, recovery time and learning gains remain unknown. Use the [prospective log](AI_DELIVERY.md). No productivity multiplier or AI causation follows from these records.

## Five cases for oversight review

Evidence below comes from historical PR descriptions and release records. Regression checks are recommended acceptance criteria unless explicitly reported. None of the five records establishes that AI introduced the problem.

### 1. Optional pronouns — valid answer rejected

Instructor feedback exposed a mismatch between bare conjugations and natural answers containing a subject. Rejecting an agreeing pronoun could teach an incorrect restriction. [#86](https://github.com/aregister-boku/ermis/pull/86) extended acceptance to matching nominative subjects while preserving bare forms and historical attempts. [#87](https://github.com/aregister-boku/ermis/pull/87) retained the change in v1.19.0.

**Guardrail.** For a first-person singular prompt accept πίνω and εγώ πίνω. Reject εσύ πίνω. Repeat across persons and verify old grades are unchanged. Have the instructor review disputed variants.

### 2. Accent policy — spelling feedback obscured recall

Instructor feedback indicated that ordinary stress errors were penalized too heavily. Simply stripping all accents would also collapse meaningful contrasts. [#108](https://github.com/aregister-boku/ermis/pull/108) reported 468 stress variants accepted and 11 sensitive variants withheld from full credit. [#110](https://github.com/aregister-boku/ermis/pull/110) promoted coaching in v1.24.0.

**Guardrail.** Accept ο κηπος with a correction to ο κήπος. Preserve the distinction between μάτια and ματιά. Verify hint credit separately. These fixtures test policy consistency. Qualified review still determines linguistic validity.

### 3. Answer leakage — prompts compromised the baseline

Some first-person cues included accepted responses. A learner could copy the answer and receive apparent recall credit. [#136](https://github.com/aregister-boku/ermis/pull/136) revised 18 prompts while preserving 517 identifiers and accepted forms. [#138](https://github.com/aregister-boku/ermis/pull/138) shipped English cues in v1.26.4.

**Guardrail.** Check every affected initial prompt against its accepted answers before any hint. Confirm optional pronouns still grade correctly. Preserve achievements and exclude earlier affected attempts from pilot baselines. Stable IDs alone cannot establish comparability.

### 4. Release documentation — conflicting version claims

Maintaining live version labels in multiple documents created conflicting release signals. A reviewer could test or approve the wrong build. [#96](https://github.com/aregister-boku/ermis/pull/96) designated one release register and reported seven guard tests. [#97](https://github.com/aregister-boku/ermis/pull/97) addressed dated Office documentation separately.

**Guardrail.** Run the existing guard against a deliberately mismatched production label, a duplicate README claim and a valid staging candidate. Verify the first two fail and the candidate passes. Extend coverage only for demonstrated gaps.

### 5. Talk early exit — submitted work omitted

[ERM-070](ERM-070_METRIC_VALIDATION.md) documented a visible submitted greeting with zero answers when ending before Continue. The summary depended on navigation state. [#137](https://github.com/aregister-boku/ermis/pull/137) counted pending submissions and [#138](https://github.com/aregister-boku/ermis/pull/138) promoted the correction.

**Guardrail.** Send Γεια σου in Meeting Ermis. End immediately or advance once before ending. Both paths should show one answer and one independent success without duplicate history. A skip alone yields zero answers. Keep Talk separate from Practice.

## Review decision

For the next five changes, require an independently specified negative example before implementation. For any scoring change record the prompt version, preserve historical grades and state which attempts remain comparable. Review the five cases with the owner before external use.
