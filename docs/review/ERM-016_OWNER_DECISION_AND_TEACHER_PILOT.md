# ERM-016 — Owner decision and teacher validation plan

Historical decision record: dated statuses below apply to the checkpoint described. See [current release status](../RELEASE_STATUS.md) for operative deployment and audience restrictions.

Decision recorded 2026-12-17. Andrea Register stated her intention to accept the linguistic review and demonstrate Ermis to Eleni after Christmas 2026. This records owner intent, not item-level sign-off or qualified independent linguistic acceptance. The review guide identifies 517 questions and 736 listed answers in its PR #27 snapshot; final candidate identity and completion of corrections must be reconciled before formal closure.

## Gate disposition

- ERM-016 remains open under the existing qualified-review exit criteria. Do not mark unreviewed rows accepted. Record owner acceptance against the exact final candidate when confirmed.
- Eleni's independent teacher feedback is a separate validation milestone; no appointment, participation or endorsement is confirmed.
- Rights/provenance, curriculum, restricted access, analytics and remaining release gates retain their existing criteria. No production promotion authorized.

## Proposed teacher demonstration (after December 25, 2026)

Use the validated staging candidate and a clean demonstration profile without real learner data. Show beginner topic selection, adaptive practice, a correct answer, an incorrect answer with explanation and pronunciation guidance, review of missed questions, and progress tracking. Explain the intended between-class reinforcement use case. Ask Eleni to assess linguistic accuracy, natural usage, beginner suitability, curriculum coverage and classroom fit. Invite optional review of the item-level register; a demonstration alone does not satisfy full qualified review.

## Proposed follow-up

Record feedback by stable question ID or feature, severity, reviewer, date and candidate version. Correct and retest material defects before acceptance. Obtain explicit teacher feedback on classroom pilot suitability; do not treat silence as approval. Confirm privacy, rights and restricted-access requirements before inviting learners. Reconcile this decision into the Word PRD and Excel backlog at the next documentation update.

<a id="accent-feedback"></a>

## December 20, 2026 · Instructor feedback on accents

**Source.** Andrea Register’s December 27 account of her Sunday conversation with Eleni, paraphrased here for ERM-075.

**Instructor feedback.** Eleni reported difficulty placing Greek accent marks correctly.

**Owner experience and decision.** When Andrea began working toward section badges, she drew on Eleni’s feedback and her own practice to change the grading rule in Practice so a learner who recalls the right word can earn credit and see the correct stress. For example, **της πατατας** earns credit with a tip showing **της πατάτας**. A listed distinction such as **μάτια** (eyes) versus **ματιά** (glance) can change the intended word and still affects the grade. The change shipped in [v1.24.0](https://github.com/aregister-boku/ermis/pull/110) and applies to newly graded answers.

**Review status.** The conversation identifies a usability problem. Eleni’s assessment of the revised feedback and individual exceptions remains open under ERM-016. Use the [stress review worksheet](../INSTRUCTOR_REVIEW.md#stress-review) to record her recommendations.
