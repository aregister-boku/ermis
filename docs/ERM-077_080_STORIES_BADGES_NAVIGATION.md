# Staging 13 — adjective feedback, topic badges, illustrated stories, Hermes navigation
2026-12-18 · Product owner requests; candidate only; production remains v1.14.0.

The owner reported valid Greek adjective καλό being described as unknown when καλοί was required, and requested topic badges, illustrated Greek stories with English subtitles, and a top-level Hermes tab. 
- ERM-077 P0: known same-family wrong adjective forms receive meaning and case/gender/number diagnosis, preserving grading and uncertainty for unknown forms.
- ERM-078 P1: local topic completion badge after every current core item in that topic has at least one independent unassisted correct response. Proposed threshold, owner review pending; not mastery. Reuse existing dated evidence; no new storage or tracking.
- ERM-079 P1: Stories tab with four original illustrated panels of Hermes and Saint Basil, beginner Greek, optional English subtitles, vocabulary and navigation. Draft linguistic and illustration review pending. No practice attempts or new data collection.
- ERM-080 P1: Hermes top navigation opens existing conversation preview directly; existing guided and independent paths remain unchanged.
Local logic regression passed; browser regression and owner staging review remain pending at proposal. No production code change, access expansion, pilot enrollment, audio recordings, or analytics configuration changes. The four new acceptance tests are not yet accepted.


## Acceptance checklist
- ERM-077: answer καλό to the nominative masculine plural good question. Mark incorrect, show correct καλοί, retain both pronunciation cues, identify καλό as good and nominative neuter singular in the bank context. Unknown input remains uncertain. Same-family targeted logic test passed locally.
- ERM-078: new profile has no completion badges; a topic badge appears only when all current core IDs have independently succeeded without help. Duplicate, hinted, reinforcement and unknown evidence cannot by themselves qualify. Review old backups and mobile presentation. Synthetic eligibility tests passed locally.
- ERM-079: Stories opens the four panels, Greek and togglable English subtitles; previous/next/restart and vocabulary work, image loads, responsive layout and keyboard controls accessible; progress remains unchanged. Instructor and owner review illustration/script before promotion. Fictional New Year encounter, not a historical account or a religious instruction. Original illustrated art generated for this project from the previously approved cartoon Hermes visual direction, not copied existing media. Asset: [Saint Basil comic](../staging/independent/stories/saint-basil.webp). Prompt summary: Greek midcentury-style four-panel winter village comic, Saint Basil and dark-haired wing-hat Hermes greeting, sharing food/water, distributing books/gifts, farewell; no text in art. Captions are separately editable in HTML. No audio recorded.
- ERM-080: Hermes navigation accessible from Home and other main sections, opens existing preview, return to main app; original conversation options, progress and behavior retained.

## Release boundary
Browser CI and owner on-device smoke pending. Preserve question IDs, grading, storage, backup/restore and analytics schema. No new telemetry, new learner data, pilot authorization, or production cutover in this candidate. Badge rule and story draft are design proposals to review, not owner-accepted mastery or linguistic certification.
