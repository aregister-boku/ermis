# When a correct answer tells you too little

**January 1, 2027 · Andrea Register · Product owner and delivery lead**  
Adult beginners in a weekly Greek class · Production **v1.26.6** · [Staging at the January 1 review · rc.64](https://github.com/aregister-boku/ermis/pull/166) · **Invitations on hold**  

[Try the app](https://aregister-boku.github.io/ermis/) · [Review delivery evidence](https://aregister-boku.github.io/ermis/delivery/) · [Inspect the release decisions](RELEASE_STATUS.md)

I wanted a way to practice Modern Greek between weekly classes. As a beginner, I needed to know what I could recall without a cue. As the product owner, I had to decide when a correct score was trustworthy enough to guide the next review.

The scope of [Lessons 6–8](https://github.com/aregister-boku/ermis/pull/162) comes from textbook pages supplied by the owner, with independently written examples in the guides. Practice exercises belong in Review.

## How I checked AI-assisted work

I used AI to draft code, tests and documentation and to compare revisions. I set priorities, brought instructor feedback into the requirements and made release decisions. The app uses predefined grading rules in the browser. No live model grades an answer.

Defect authorship and AI causation remain unknown.

## 1 · When does stress change the answer?

**Problem and requirement.** Instructor feedback showed that ordinary stress slips cost learners too much credit. Ignoring every accent would also accept “raw” for “shoulder.”

**Fix and evidence.** Coach spelling when recall is clear. Show “Almost correct” and the intended form for recognized contrasts such as ο ωμός versus ο ώμος. [PR #108](https://github.com/aregister-boku/ermis/pull/108) recorded 468 stress variants accepted and 11 withheld in that release’s tests. Credit can include coaching.

**Gap.** [AI-assisted review on rc.63](https://github.com/aregister-boku/ermis/pull/166) flagged three false positives. I confirmed all three in testing. On staging, rc.64 distinguishes τι κανείς from τι κάνεις, τα κεφαλιά from τα κεφάλια, and the command μίλα from μιλά. Production still accepts these errors. [Further candidates](STRESS_REVIEW_RC64.md) await instructor review.

## 2 · Three places to look up a word

**Problem and requirement.** Each layer was added without deciding what it replaced. Class guides, eight expanded topics with tables and Reference overlapped. Guides should explain class material, Reference should handle lookup and topics should lead into practice.

**Fix and evidence.** [rc.63](https://github.com/aregister-boku/ermis/pull/163) collapsed the topics and removed their tables. The [browser check](../tests/section_badges_browser.py) verifies the guide bytes and 517 questions. With fresh profiles at 390 × 844, [Chromium measured](https://github.com/aregister-boku/ermis/actions/runs/53217783628/job/164801077603) 6,042 CSS pixels in rc.62 and 1,675 in rc.63. [Measurement script](../tests/weekly_lesson_browser.py)

**[rc.64 on staging](https://github.com/aregister-boku/ermis/pull/166)** removed “Try it” and “Show answer” from all eight topics. Each keeps an explanation, an example and a Practice button that opens Review. Phone review remains open.

## 3 · Where AI-assisted delivery missed the requirement

**Answer leakage.** The cue gave away the answer during unaided recall.

| What the learner saw | What it tested |
|---|---|
| Give the present-tense form of **είμαι** for εγώ (subject pronoun optional). | Copy **είμαι**. |
| Write “I am” in Greek using the present tense (subject pronoun optional). | Recall **είμαι**. |

[PR #136](https://github.com/aregister-boku/ermis/pull/136) changed the cues after v1.26.3. [v1.26.4](https://github.com/aregister-boku/ermis/pull/138) shipped the fix. I used AI to compare [v1.26.3](https://github.com/aregister-boku/ermis/blob/2f0c08845b0a3039b02d76bf011ab56f005dc39f/index.html) with [v1.26.5](https://github.com/aregister-boku/ermis/blob/40c9d654ccb21a5c0554976cb86c6fc54de4c11d/index.html). **18 of 18 prompts contained an accepted answer before the fix, zero afterward.** IDs and answer lists matched. A [regression test](../tests/independent_staging_logic.cjs) now checks the cues themselves. Retention remains unknown.

**Talk.** Progress through a script should count separately from replies. An all-skipped run showed every turn as completed. [Metric validation](ERM-070_METRIC_VALIDATION.md) records the failure and the separate answered and skipped counts shipped in [v1.26.3](https://github.com/aregister-boku/ermis/pull/134). Neither establishes conversational proficiency.

**Restore.** Failed reads must preserve progress. [v1.26.2](https://github.com/aregister-boku/ermis/blob/adf1893583603696773dc606dda9c0df25f21579/index.html) could merge a backup into an empty fallback and replace saved records. [#128](https://github.com/aregister-boku/ermis/pull/128) reproduced the risk and blocked restore during recovery. [#134](https://github.com/aregister-boku/ermis/pull/134) shipped the fix. Hosted and device confirmation remain open.

**Instructor sheet.** Reviewers need the shipped wording. Comparing [main](review/ERM-016_LINGUISTIC_REVIEW.csv) with the [#132 refresh](https://github.com/aregister-boku/ermis/pull/132) by question ID showed 501 changed hints and 108 changed prompts across 517 rows. The refresh remains unmerged. Regenerate from current production before review.

## Release decisions

| Release | What I authorized | What remained open |
|---|---|---|
| [Dec 28 · v1.26.4](https://github.com/aregister-boku/ermis/pull/138) | Corrected prompts and backup guidance for existing users | Real iPhone recovery and retention |
| [Dec 30 · v1.26.5](https://github.com/aregister-boku/ermis/pull/151) | Five questions for new profiles, preserving saved choices | Effect on completion |
| [Dec 31 · v1.26.6](https://github.com/aregister-boku/ermis/pull/156) | One primary translation with tone separate. I removed a distracting explanation and kept adaptive selection. | Learners’ understanding of tone |

## Copyright: our working assumption

I treat Greek vocabulary and basic grammar facts as free to use, and the textbook’s exercises and examples as protected. A distinctive selection or arrangement of lists and tables may be protected too. Ermis is meant for students who already own the textbook, as a supplement to it. I removed verbatim textbook examples and exercises ([my own check, January 1, 2027](PRD_BACKLOG_TEXTBOOK_ONLY_AMENDMENT.md)). This is my interpretation, not legal advice or publisher permission. The site is public, so the intended audience does not limit who can read it. Rights and permission remain on the list to resolve before invitations.

## Invitation decision · held

Evidence dates below. Deadlines unconfirmed.

| Reviewed or opened | Owner and next evidence |
|---|---|
| Dec 28 | Andrea — verify [iPhone installation, backup, restore and multi-day retention](IPHONE_STORAGE.md) |
| Dec 27 | Andrea — B1 shipped in [#134](https://github.com/aregister-boku/ermis/pull/134). Complete [hosted recovery #129](https://github.com/aregister-boku/ermis/pull/129) and confirm on device |
| Dec 27 | Andrea — regenerate [instructor sheet #132](https://github.com/aregister-boku/ermis/pull/132) against the shipped bank before handoff |
| Jan 1 | Eleni — check the Lesson 6 recap and language. Andrea records corrections and permission before sharing. |
| Dec 27 | Andrea — resolve rights, access and [consent #130](https://github.com/aregister-boku/ermis/pull/130) before invitations |
| Dec 31 | Andrea — [ERM-109](https://github.com/aregister-boku/ermis/issues/158) keyboard review follows device testing as separate work |

I’ll retry missed items unaided after seven days. That will describe one learner’s experience. Class outcomes and labor savings remain unknown.
