# Independent Modern Greek curriculum — staging candidate

Owner direction: remove textbook dependence and references from the learner-facing app; use general Greek language facts and newly authored exercises. This is a preliminary candidate, not legal clearance or production approval.

- Candidate contains 499 questions, organized into 8 independent themes. 181 IDs match prior IDs; historical progress migration requires explicit acceptance. No textbook-specific verb-group questions, page citations, reading passages or exercise sets included in the new bank.
- Original bank, source mappings, and existing production version are retained for rollback/audit; historical GitHub content remains public until separately remediated. This does not establish independence of all preexisting application code or dictionaries, licensing, or third-party rights.
- Stage uses isolated storage; no existing learner data overwritten. Imports replace bank with candidate seed; legacy events are retained but unfinished sessions containing retired IDs cannot resume. Migration UX and backups require production gate review.
- Body and movement replaces a numbered textbook lesson; independent themes are Everyday communication, Home and surroundings, People and relationships, Food and drink, Travel and places, Body and movement, Study and work, Alphabet and numbers.
- Static JS syntax, unique IDs, nonempty answers and topic membership validated. Browser, grading variants, accessibility, pronunciation coverage, analytics, and full regression suite remain pending. Existing fixed 853-item tests must be revised for the new curriculum before promotion. Independent Greek-language review and legal provenance review required.
- No production or public hosting changes authorized by this branch commit.

Counts: {"daily":74,"home":40,"people":38,"food":52,"travel":44,"body":86,"study":50,"foundations":115}.
