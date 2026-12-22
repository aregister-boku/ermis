# Independent curriculum — hosted staging preview

Historical decision record: dated statuses below apply to the checkpoint described. See [current release status](RELEASE_STATUS.md) for operative deployment and audience restrictions.
Version v1.11.10. Exact candidate HTML blob 372d12e35ad478771c2dc23c807a47969949be87, targeted regression run 49964726128 (3/3 successful). Separate public testing path: https://aregister-boku.github.io/ermis/staging/independent/ . Existing root production and legacy staging paths unchanged. Learning storage key ermis-independent-staging-v1; independent analytics consent/ID/queue, staging environment only. Use synthetic data or a copy of a backup for migration tests. Do not recruit classmates or treat this preview as rights-cleared or access restricted. Full P0 acceptance remains outstanding. Publication initiated; verify Pages deployment and exact hosted version separately.

## Staging 3 — owner UX findings, 2026-12-16
- Initial hosted acceptance run [49966041261](https://github.com/aregister-boku/ermis/actions/runs/49966041261) passed all three jobs on the previous candidate.
- Owner found excessive empty space in Body and movement and singular English meaning displayed after a correct plural answer. Fixed card spacing and populated it with a concise topic overview; translated all 58 plural and 58 singular genitive targets according to their grammatical forms; improved form-specific explanations and added cues for μάτι, μάτια, ματιού. Same 499 question IDs, prompts and accepted answers; no learning reset.
- Revised candidate blob c054c16e1978f2cc9a5e82fa4b2b387b80a1337f published on main and synchronized to independent development branch (3b11348ae09fad653face04ac801fc887f96ca0c). Added assertions for the 116 meanings, actual eye plural feedback and topic-card spacing. [Updated hosted acceptance run](https://github.com/aregister-boku/ermis/actions/runs/49968220744); verify results and owner visual acceptance before closing. Production unchanged.


## Staging 7 — greeting translation and social expressions
Home now shows Γεια σου! Τι κάνεις; with full English translation Hello! How are you? Added eight independently authored daily communication items (informal and polite questions, comprehension, response and greeting variants), a study reference table and pronunciation/glossary entries. Total bank 507, daily topic 82; previous 499 prompts and accepted answers unchanged. Updated count and social-register regression checks; hosted verification pending. ERM-057/062 partial progress; not A1 acceptance or rights clearance.


## Staging 8 — everyday requests and reactions
Owner supplied a Greek Talk Club social-media example as a needs-discovery reference, not as a licensed content source. Independently authored ten contextual prompts, accepted responses, explanations and a practical expression study table; selected conventional Greek expressions plus additional common alternatives. No post image, captions, full selection/order, or branding incorporated. Reference only; reuse license unverified. 517 total items, 92 everyday communication; original 507 items unchanged. Improved full-phrase pronunciation for contextual comprehension. Updated tests; live verification pending. ERM-057/062 partial progress.
