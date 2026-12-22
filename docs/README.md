# Ermis documentation

Start here. This index distinguishes current product requirements, acceptance decisions, design and historical material. Document revisions are not application versions.

## Current product control

**Start with [authoritative release status](RELEASE_STATUS.md)** for current production/staging, release evidence, audience restrictions and rollback.

| Document | Purpose |
|---|---|
| [Word PRD](Ermis_PRD.docx) | Product requirements master, document revision v1.30; latest Office snapshot reflects v1.18.0. Current Markdown release and scope decisions supersede stale sections. |
| [Excel product backlog](Ermis_Product_Backlog.xlsx) | Master requirement and acceptance register, document revision v1.30; 80 requirements and 185 acceptance tests in that snapshot (not a current-scope count). Reconciliation pending. |
| [Current scope and backlog decisions](PRD_BACKLOG_v1.20_SCOPE.md) | Controlling Markdown decisions, including ERM-051–100. Read latest dated sections. |
| [P0 acceptance evidence](P0_ACCEPTANCE_v1.20.md) | Dated test evidence and current scoped gate dispositions; distinguish release acceptance from qualified review and pilot readiness. |
| [ERM-054 conversation companions](ERM-054_CONVERSATION_COMPANIONS.md) | Hermes feature requirements and work-package traceability; partial production preview, not full acceptance. |
| [ERM-077–080 stories, badges and navigation](ERM-077_080_STORIES_BADGES_NAVIGATION.md) | Feature specification and historical review checklist; original v1.15.0 deployment and v1.15.1 refinements. |
| [Independent staging preview](INDEPENDENT_STAGING_PREVIEW.md) | Earlier staging increments; see latest acceptance evidence for current disposition. |
| [Content provenance inventory](INDEPENDENT_CONTENT_PROVENANCE.csv) | 517-ID inventory; rights and linguistic review remain open. |

The authoritative application release record is [RELEASE_STATUS.md](RELEASE_STATUS.md). The latest dated Markdown scope and acceptance decisions control where the Office masters disagree. The Word PRD and Excel backlog at document revision v1.30 reflect the v1.18.0 release scope and remain pending reconciliation under ERM-068 with the current production release. Owner document review remains open. Document revisions and application release versions are separate. See [ERM-070 metric validation](ERM-070_METRIC_VALIDATION.md).

## Design and learning quality

- [Latest numbered design-system reference](design/DESIGN_SYSTEM_v0.6.md) — filename v0.6, internal heading v0.5; preserve the original reference; confirm design version on future revision. ERM-054 specifies the scoped Hermes character exception to earlier no-mascot guidance.
- [Alphabet clarity audit](qa/ALPHABET_CLARITY_AUDIT.md) — historical audit, not proof of current independent-curriculum accuracy.
- [Grammar feedback audit](qa/GRAMMAR_FEEDBACK_AUDIT.md) — supporting historical evidence.
- [Older design revisions](archive/design/).

## Release history and historical decisions

- [Release notes and UX changelogs](releases/) — chronological evidence, not current release approval.
- [Release reconciliation v1.19](RELEASE_RECONCILIATION_v1.19.md) — retained at established path because current scope links to it.
- [Analytics addendum](PRD_BACKLOG_ANALYTICS_ADDENDUM.md) — historical technical requirements and evidence; later P0 acceptance controls.
- [Strategic discovery amendment](PRD_BACKLOG_STRATEGIC_ENHANCEMENTS.md) — superseded temporary IDs STRAT-01/02, retained for traceability.
- [Textbook-only amendment](PRD_BACKLOG_TEXTBOOK_ONLY_AMENDMENT.md) — historical, superseded by independent curriculum; retained at established path for historical references.
- [Other superseded amendments](archive/amendments/).
- [Archived PR #13](archive/pr-13/) and [archived PR #15](archive/pr-15/) — preserved review records and tests, not active CI.

## License and privacy

[Software license](../LICENSE) · [Content license](../CONTENT_LICENSE.md) · [Third-party notices](../THIRD_PARTY_NOTICES.md) · [Privacy](../PRIVACY.md) · [Pilot terms](../TERMS_OF_USE.md).

The archive is public wherever the repository is public. Moving historical files is not rights clearance, removal of previously exposed content or remediation of Git history. Do not commit private learner data or copy third-party content. Rights and legacy exposure review remain open under ERM-055.

## Maintenance rules

1. Maintain only one active Word PRD and Excel backlog at their stable paths in `docs/`.
2. Record current scope and acceptance decisions in the controlling Markdown files; reconcile the binary masters before approving a documentation baseline.
3. Add a new feature specification only when detailed requirements warrant it; retain the parent backlog ID and link from the controlling scope.
4. Put release notes and UX changelogs under `releases/`, design references under `design/`, and supporting audits under `qa/`. Archive superseded documents without changing their content; record their disposition here.
5. Keep historical links at their established locations where known active references require them. Use the [pre-cleanup snapshot](https://github.com/aregister-boku/ermis/tree/767889c7ea0577b7c682775d1ac651aafadae275) for other old paths.
6. Keep product releases separate from document revisions. No acceptance status changes without evidence and applicable owner approval.
7. Keep live release status in `RELEASE_STATUS.md` only; do not hardcode a second current release in the root README. After an authorized deployment, reconcile the register and latest scope with the verified production version. The CI documentation check verifies that the README links to the register and detects version drift on documentation-only changes.

## Relocation inventory

The following historical files were relocated with their original Git blob content unchanged. The pre-cleanup snapshot remains available in Git history.

| Former path | New location |
|---|---|
| `Ermis_PRD.docx` | [archive/legacy-masters/root/Ermis_PRD.docx](archive/legacy-masters/root/Ermis_PRD.docx) |
| `Ermis_PRD_v1.1.docx` | [archive/legacy-masters/root/Ermis_PRD_v1.1.docx](archive/legacy-masters/root/Ermis_PRD_v1.1.docx) |
| `Ermis_Product_Backlog.xlsx` | [archive/legacy-masters/root/Ermis_Product_Backlog.xlsx](archive/legacy-masters/root/Ermis_Product_Backlog.xlsx) |
| `Ermis_Product_Backlog_v1.1.xlsx` | [archive/legacy-masters/root/Ermis_Product_Backlog_v1.1.xlsx](archive/legacy-masters/root/Ermis_Product_Backlog_v1.1.xlsx) |
| `Ermis_v1.9.2_PR.md` | [archive/release-notes/Ermis_v1.9.2_PR.md](archive/release-notes/Ermis_v1.9.2_PR.md) |
| `docs/ALPHABET_CLARITY_AUDIT.md` | [qa/ALPHABET_CLARITY_AUDIT.md](qa/ALPHABET_CLARITY_AUDIT.md) |
| `docs/BETA_RELEASE_CANDIDATE.md` | [archive/amendments/BETA_RELEASE_CANDIDATE.md](archive/amendments/BETA_RELEASE_CANDIDATE.md) |
| `docs/DESIGN_SYSTEM.md` | [archive/design/DESIGN_SYSTEM.md](archive/design/DESIGN_SYSTEM.md) |
| `docs/DESIGN_SYSTEM_v0.2.md` | [archive/design/DESIGN_SYSTEM_v0.2.md](archive/design/DESIGN_SYSTEM_v0.2.md) |
| `docs/DESIGN_SYSTEM_v0.5.md` | [archive/design/DESIGN_SYSTEM_v0.5.md](archive/design/DESIGN_SYSTEM_v0.5.md) |
| `docs/DESIGN_SYSTEM_v0.6.md` | [design/DESIGN_SYSTEM_v0.6.md](design/DESIGN_SYSTEM_v0.6.md) |
| `docs/Ermis_PRD_v1.11.docx` | [archive/legacy-masters/Ermis_PRD_v1.11.docx](archive/legacy-masters/Ermis_PRD_v1.11.docx) |
| `docs/Ermis_PRD_v1.7.docx` | [archive/legacy-masters/Ermis_PRD_v1.7.docx](archive/legacy-masters/Ermis_PRD_v1.7.docx) |
| `docs/Ermis_Product_Backlog_v1.11.xlsx` | [archive/legacy-masters/Ermis_Product_Backlog_v1.11.xlsx](archive/legacy-masters/Ermis_Product_Backlog_v1.11.xlsx) |
| `docs/Ermis_Product_Backlog_v1.7.xlsx` | [archive/legacy-masters/Ermis_Product_Backlog_v1.7.xlsx](archive/legacy-masters/Ermis_Product_Backlog_v1.7.xlsx) |
| `docs/GRAMMAR_FEEDBACK_AUDIT.md` | [qa/GRAMMAR_FEEDBACK_AUDIT.md](qa/GRAMMAR_FEEDBACK_AUDIT.md) |
| `docs/PRD_BACKLOG_AMENDMENT_v1.11.4.md` | [archive/amendments/PRD_BACKLOG_AMENDMENT_v1.11.4.md](archive/amendments/PRD_BACKLOG_AMENDMENT_v1.11.4.md) |
| `docs/PRD_BACKLOG_GRAMMAR_FEEDBACK_ADDENDUM.md` | [archive/amendments/PRD_BACKLOG_GRAMMAR_FEEDBACK_ADDENDUM.md](archive/amendments/PRD_BACKLOG_GRAMMAR_FEEDBACK_ADDENDUM.md) |
| `docs/RELEASE_NOTES_v1.10.7.md` | [releases/RELEASE_NOTES_v1.10.7.md](releases/RELEASE_NOTES_v1.10.7.md) |
| `docs/RELEASE_NOTES_v1.11.3.md` | [releases/RELEASE_NOTES_v1.11.3.md](releases/RELEASE_NOTES_v1.11.3.md) |
| `docs/RELEASE_NOTES_v1.11.4.md` | [releases/RELEASE_NOTES_v1.11.4.md](releases/RELEASE_NOTES_v1.11.4.md) |
| `docs/RELEASE_NOTES_v1.11.5.md` | [releases/RELEASE_NOTES_v1.11.5.md](releases/RELEASE_NOTES_v1.11.5.md) |
| `docs/RELEASE_NOTES_v1.11.6.md` | [releases/RELEASE_NOTES_v1.11.6.md](releases/RELEASE_NOTES_v1.11.6.md) |
| `docs/RELEASE_NOTES_v1.11.7.md` | [releases/RELEASE_NOTES_v1.11.7.md](releases/RELEASE_NOTES_v1.11.7.md) |
| `docs/UX_CHANGELOG_v1.11.0.md` | [releases/UX_CHANGELOG_v1.11.0.md](releases/UX_CHANGELOG_v1.11.0.md) |

## December 17 — documentation reconciliation (historical checkpoint)
PR #22 was merged; the Word/Excel masters still require reconciliation to the latest dated scope and acceptance decisions. The current Markdown scope and gate records control the owner decision to defer email sign-in, post-Christmas teacher demonstration, and PR33–35 reference changes. Binary master revision and verification remain outstanding. See [current scope](PRD_BACKLOG_v1.20_SCOPE.md), [acceptance evidence](P0_ACCEPTANCE_v1.20.md), and [teacher validation decision](review/ERM-016_OWNER_DECISION_AND_TEACHER_PILOT.md).
