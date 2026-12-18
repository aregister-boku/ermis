# Ermis release status — 2026-12-18

This is the authoritative release snapshot. Dated acceptance records retain historical evidence; neither a proposal nor a merged staging change establishes production readiness.

| Environment | Current version and scope |
|---|---|
| [Production](https://aregister-boku.github.io/ermis/) | v1.14.0, independent curriculum (517 question IDs, 739 listed answers); weekly topic selection, short-set variety, revised learning metrics, optional Hermes preview. Live version observed. |
| [Independent staging](https://aregister-boku.github.io/ermis/staging/independent/) | Staging 12 learning metrics candidate, PR #52 merged, hosted/regression/migration passed and owner UX accepted. Includes Staging 11 short-set variety (PR #51), owner accepted. Promoted to production via PR #54; staging remains separate. |

## Production acceptance evidence

- Original independent cutover: PR #37; owner reported all eight production smoke checks passed for v1.12.0, including historical progress and original backup restore. See [cutover record](releases/INDEPENDENT_PRODUCTION_CUTOVER_PLAN.md).
- Hermes promotion: [PR #48](https://github.com/aregister-boku/ermis/pull/48), merge `28bf1ce0f5cace5c56dc1d0c9999cb8eddad234a`, production root blob `d9c99f268334950377d8ac96159e9b70077de846`. Owner requested promotion after staged feedback. All three premerge workflow suites passed. Postmerge [regression](https://github.com/aregister-boku/ermis/actions/runs/50245004162) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50245004130) passed.
- Live cloud-browser smoke: v1.13.0 shown, Home → Meet Hermes → Body and movement (12 turns), visible written pronunciation, translated retry/suggestion and return to Home. No real learner data used. Owner physical-device v1.13.0 historical progress/recovery and actual audio quality are not yet verified.
- Hermes is a limited fixed-response preview: three scenarios, seven character expressions, device voice if available, no saved conversation history, no conversation mastery metrics, no recorded assets or runtime AI. ERM-054 is partial.

## Release audience and gates

Public Pages exposure is not authenticated access. Current production scope is owner personal noncommercial use and supervised demonstration; no new classroom invitations or broader distribution authorized. See the [P0 register](P0_ACCEPTANCE_v1.20.md) for gate-by-gate dispositions. Owner scoped risk acceptance of current independent content is not legal certification or blanket rights clearance. Qualified Greek review and historical provenance work remain open; ERM-059 remains deferred before independent learner recruitment. PostHog provider-side receipt/exclusion and consented-browser metric validation remain distinct from technical regression.

## Rollback and next release

If a significant regression is discovered, restore the exact previous production root blob `d9c99f268334950377d8ac96159e9b70077de846` (v1.13.0) via reviewed PR. Preserve storage keys, original backup and existing drafts; finish active sessions where possible and reconcile version-specific tests. Verify actual Pages version and historical data after rollback. Next: owner release smoke and document reconciliation, then instructor feedback and applicable pilot gates.

## December 18 — v1.14.0 deployment evidence (current)
- [PR #54](https://github.com/aregister-boku/ermis/pull/54) merged at 2f904936c2eb05f122d101d3e91ecb6098e0fbc7; production root blob `a326962cd94cc98af629bad9ea7d53c32dbd5bd9` matches the proposed candidate. Merge was already complete when inspected; explicit owner approval and backup retention for this cutover have not been separately recorded.
- Premerge regression (50353815087), Hermes (50353815049) and migration (50353815055) passed. Postmerge [regression](https://github.com/aregister-boku/ermis/actions/runs/50355013310), [hosted staging](https://github.com/aregister-boku/ermis/actions/runs/50355013293) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50355013445) passed.
- Live production cloud browser displayed v1.14.0, zero saved answers in the test profile, weekly lesson practice option, My Progress independent accuracy and 7+ day retention empty states, metric definitions and Hermes entry. Read-only navigation only; personal history, actual production session completion, analytics preferences and device voice not reverified in this smoke.
- ERM-069 deployed; owner staging acceptance retained, original-device five-question wrong/hinted behavior and history verification pending. ERM-061 live version confirmed; backup and personal-device checks pending. ERM-070 metric implementation deployed; pilot outcome baseline remains unavailable. ERM-068 v1.24 Word/Excel snapshots await owner review and post-cutover reconciliation.

## Instructor discovery and pilot next steps — proposed
Initial instructor review has been reported as encouraging, with additional feedback expected and interest in involving other learners. This is qualitative discovery, not formal linguistic acceptance, enrollment, consent or evidence of learning outcomes.
- ERM-075: collect instructor feedback on wording, alternative answers, pronunciation, and observed usability. Triage confirmed defects separately from enhancement ideas. Avoid identifiable learner information or private correspondence in public GitHub.
- ERM-059: current public Pages is not restricted hosting. Before independently inviting additional adult learners, confirm audience, appropriate access and distribution rights, consent and privacy notice, and owner go/no-go. Teacher preview is not a substitute for these gates.
- ERM-070: after approval, record consented local aggregate independent baseline and matched follow-up with at least seven days between eligible delayed recalls; separate synthetic QA, owner testing, pre-enrollment and unclassified activity. Do not collect raw responses, names or full backups; no new analytics data/configuration authorized.
