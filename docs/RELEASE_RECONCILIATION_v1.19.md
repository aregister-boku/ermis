# Release reconciliation — v1.11.9 / documentation revision 1.19

Historical decision record: dated statuses below apply to the checkpoint described. See [current release status](RELEASE_STATUS.md) for operative deployment and audience restrictions.

December 14, 2026. Release commit 6dafc9e4c8415ec8e53a05bfa6e1d7744514348d, PR #17 merged. Pre-merge CI run [35](https://github.com/aregister-boku/ermis/actions/runs/49350954637): six applicable jobs passed. Post-merge run [36](https://github.com/aregister-boku/ermis/actions/runs/49402461571): seven passed, mobile WebKit browser regression cancelled; hosted recovery tests target staging, not production. Do not report full production verification.

## GitHub disposition
- PR #13: superseded by current application noun-pattern tables, previous-answer navigation and feedback; current browser regression includes 853-item feedback matrix. Preserve historical release notes and standalone test scripts in archive/pr-13 (not active CI; not rerun).
- PR #15: superseded by current regression workflow and checkpoint constructive feedback tests. Preserve historical review worksheets in archive/pr-15; their pending statuses are historical and not fresh sign-offs.
- Issues #9 and #11: ERM-004 owner acceptance recorded December 12 in PR #15, after hosted recovery and privacy review. Current code includes canonical storage comparison, conflict safeguards, backup preflight, explicit selection of divergent resumable sessions and preservation of history. Pre-merge desktop and mobile browser regression passed, including recovery, concurrent edits, and backup tests. Close historical defects; reopen on recurrence. Exact original user backup not available; no claim it was independently replayed. Fresh production acceptance remains open.
- Issue #7: closed as not planned by product owner. Written pronunciation guidance remains in scope and is implemented in v1.11.9 (answer feedback, supported complete-expression cues, stress notation and reference guide). Separate typed phonetic recall, grading and competency metrics are explicitly out of scope; original recall acceptance criteria are not claimed as completed.

## Release gates
| Requirement | Disposition |
|---|---|
| ERM-004 recovery | Historical owner acceptance retained; technical regression passed before merge; production-specific hosted recovery still to be verified. |
| ERM-016 learning quality/source fidelity | Controlled beta acceptance as recorded; independent linguistic review deferred; no certification. User-confirmed manual accessibility checks December 12 retained; automated accessibility passed in runs 35 and 36. |
| ERM-040 rotation | Historical owner acceptance December 12 retained; pre-merge regression passed. |
| ERM-051 opt-in analytics | Production merge/configuration and 7 production-filtered reports complete. Live production receipt, consent smoke, synthetic QA exclusion and provider retention/deletion review before recruitment remain open. |
| ERM-052 fixed-length practice | 5/10/20 browser regression passed before merge on both engines. |

PostHog dashboard: https://us.posthog.com/project/813211/dashboard/2505113. No confirmed external learner outcomes. Opt-in browser IDs are not unique people. Establish a pilot reporting start date and exclude synthetic QA before interpreting metrics. Preserve athena-class-v1 production storage. No change to curriculum or application code in this reconciliation.

## Documentation authority
At this historical checkpoint, this record and the analytics addendum superseded earlier release-status statements, not the underlying requirements. The current release register now controls deployment facts. The v1.18 Word/Excel library copies are newer than the repository binaries; revised binary publication must be reconciled separately. Archive files are historical evidence only, not runnable release gates.
