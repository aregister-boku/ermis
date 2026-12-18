# Ermis release status — 2026-12-18

This is the authoritative release snapshot. Dated acceptance records retain historical evidence; neither a proposal nor a merged staging change establishes production readiness.

| Environment | Current version and scope |
|---|---|
| [Production](https://aregister-boku.github.io/ermis/) | v1.13.0, independent curriculum (517 question IDs, 739 listed answers); optional Hermes conversation preview. |
| [Independent staging](https://aregister-boku.github.io/ermis/staging/independent/) | v1.11.10 independent curriculum staging 10 hosted; PR #49 merged and hosted topic selection, draft recovery and sample grading verified. Owner reported repeat after a wrong or assisted response; staging 11 short-set variety candidate pending hosted verification and owner retest. |

## Production acceptance evidence

- Original independent cutover: PR #37; owner reported all eight production smoke checks passed for v1.12.0, including historical progress and original backup restore. See [cutover record](releases/INDEPENDENT_PRODUCTION_CUTOVER_PLAN.md).
- Hermes promotion: [PR #48](https://github.com/aregister-boku/ermis/pull/48), merge `28bf1ce0f5cace5c56dc1d0c9999cb8eddad234a`, production root blob `d9c99f268334950377d8ac96159e9b70077de846`. Owner requested promotion after staged feedback. All three premerge workflow suites passed. Postmerge [regression](https://github.com/aregister-boku/ermis/actions/runs/50245004162) and [migration/rollback](https://github.com/aregister-boku/ermis/actions/runs/50245004130) passed.
- Live cloud-browser smoke: v1.13.0 shown, Home → Meet Hermes → Body and movement (12 turns), visible written pronunciation, translated retry/suggestion and return to Home. No real learner data used. Owner physical-device v1.13.0 historical progress/recovery and actual audio quality are not yet verified.
- Hermes is a limited fixed-response preview: three scenarios, seven character expressions, device voice if available, no saved conversation history, no conversation mastery metrics, no recorded assets or runtime AI. ERM-054 is partial.

## Release audience and gates

Public Pages exposure is not authenticated access. Current production scope is owner personal noncommercial use and supervised demonstration; no new classroom invitations or broader distribution authorized. See the [P0 register](P0_ACCEPTANCE_v1.20.md) for gate-by-gate dispositions. Owner scoped risk acceptance of current independent content is not legal certification or blanket rights clearance. Qualified Greek review and historical provenance work remain open; ERM-059 remains deferred before independent learner recruitment. PostHog provider-side receipt/exclusion and consented-browser metric validation remain distinct from technical regression.

## Rollback and next release

If a production defect is discovered, revert the scoped release commit or restore the exact accepted prior production root blob `d1f1d85ec6a0b8131e8a941a7165abed5e2c60bc` (v1.12.0) via reviewed PR; preserve production and staging keys and original user backups. Re-run regression, migration/rollback, live smoke and record the actual deployed version. Next candidate: ERM-069 first-use weekly practice, staged only until owner acceptance and applicable gates. ERM-068 v1.23 Word/Excel revisions are included in PR #49; merged; owner review remains open; no new release authorization from documentation alone.

## ERM-069 / ERM-070 follow-up — 2026-12-18
Owner accepted staging 11 short-set behavior (PR #51); production root remains v1.13.0. Staging 12 learning metrics candidate is proposed, not yet accepted. See [ERM-070 validation](ERM-070_METRIC_VALIDATION.md). No production deployment authorized.
