# ERM-055 — Asset and provenance audit

2026-12-17. Main staging/independent/index.html blob `26be56a17ef9ca52a414eab0477319cca9ffa885`. Static source inspection only; not legal clearance or a runtime network audit.

| Asset group | Observed evidence | Disposition |
|---|---|---|
| Question inventory | 517 item records in docs/INDEPENDENT_CONTENT_PROVENANCE.csv; inventory snapshot references older candidate blob a2871c13326b5a181e64dec701f9c86945770ac8 in sampled rows | Reconcile all IDs and changed answer/reference data to current candidate; item rights and qualified review remain pending |
| Alphabet reference | Embedded alphabetLetterInfo | Document creation history and original wording; verify linguistic content |
| Translations | Embedded answerTranslations and generated glossary maps | Document provenance and review for copied expression |
| Contrast glossary | Embedded wordContrastGlossary | Compare origin and wording to legacy material; independently rewrite or obtain permission where necessary |
| Pronunciation | Embedded pronunciationCues | Verify origin and accuracy; approximate cues are not certification |
| Visual assets | Five inline SVG tags; no img tags, canvas tags or image/font/audio/video data URIs detected | Review SVG authorship and path origin; no claim of clearance |
| Fonts | System UI and Georgia fallback stacks; no CSS URL references | No bundled font files identified in main tree; browser/device fonts not redistributed by this build |
| Scripts | One inline script; no external script tags or detected dynamic image/script/link/audio/iframe creation patterns | Static inspection only; confirm runtime dependencies separately |
| External services and links | PostHog ingestion and privacy; GitHub policy files; device keyboard help and Speak Greek keyboard link | Links are not permission to copy source material; service terms and privacy review remain separate |
| Legacy exposure | Root and legacy staging HTML; archived Word/Excel masters, textbook amendments, Greek/alphabet audits and tests remain in main tree | Preserve private evidence; review content and history with qualified advice before remediation; no destructive changes authorized |

## Exit evidence still required

Current-candidate item and reference-data reconciliation; source/author records for inline graphics and retained educational wording; disposition of any uncertain third-party expression; qualified legal review of distribution and public-history remediation. Owner decision and Eleni demonstration plan remain separate from rights clearance. ERM-055 remains open. No production promotion or access-control change.
