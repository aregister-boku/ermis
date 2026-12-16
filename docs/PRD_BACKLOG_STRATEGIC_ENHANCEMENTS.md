# PRD/backlog amendment — strategic enhancements
Recorded 2026-12-16. Both items are proposed P1 discovery work, not current release gates or approved implementation. Use temporary identifiers STRAT-01 and STRAT-02 until binary backlog reconciliation confirms the next unused ERM IDs. Preserve written pronunciation guidance only; separate phonetic grading remains out of scope.

## STRAT-01 — iOS App Store distribution and rights clearance
Status: discovery; public distribution approval blocked by rights review.
User story: As product owner, I want to distribute Ermis through the App Store if the educational content and application meet legal and platform requirements.
Acceptance:
- Inventory existing and proposed textbook-derived content (including Lesson 8) by source, edition, page, provenance, original expression versus facts, and rights status. Review existing public GitHub Pages distribution as well.
- Confirm exact publisher and edition rights notice; obtain written permission covering digital adaptation, reproduction, distribution, territories, free/paid use and future updates, or document counsel-reviewed alternative clearance and replace unlicensed material with independently authored content. Do not imply publisher endorsement.
- Review Apple guidelines 5.2 IP, 4.2 minimum functionality and privacy requirements. Assess native/hybrid implementation, offline learning, storage migration, accessibility, security, App Store Connect privacy disclosures and support.
- Produce go/no-go decision and cost estimate before implementation. Submission requires owner approval; no claim of clearance or Apple acceptance yet.
References: https://developer.apple.com/app-store/review/guidelines/ ; https://www.copyright.gov/fair-use/ ; https://copyright.gov/help/faq/faq-general.html ; https://www.greek123.com/
## STRAT-02 — Interactive written conversation practice
Status: discovery/backlog. User story: As a learner, I can initiate or join a simulated Greek conversation, type free-form replies, and receive constructive assessment of written conversational ability.
Acceptance:
- Two entry points: start a conversation (learner opens) or join an existing simulated scenario (partner opens). Original curriculum-aligned situations; natural multi-turn progression and context-aware replies.
- Accept multiple valid expressions; assess comprehension, relevance, communicative intent, grammar/agreement, vocabulary and spelling/accents separately; explain corrections and offer natural alternatives without penalizing legitimate variations. Continue or offer retry; end with actionable summary and recommended review.
- Track conversational performance separately from existing independent recall/mastery metrics; no claim of oral fluency. Written pronunciation guidance remains feedback only. No audio or human-to-human chat in proposed MVP.
- Evaluate constrained branching vs server-side AI for open-ended replies; no exposed API keys, no raw conversation text in PostHog, explicit disclosure/consent if external processing, minimize data retention, protect existing local progress. Handle outages and uncertain grades gracefully.
- Review source fidelity and qualified Greek-language quality, test varied valid answers, off-topic responses, ambiguity, conversation continuity, accessibility, persistence, and privacy before release. Pilot evidence and owner approval determine implementation sequence.
