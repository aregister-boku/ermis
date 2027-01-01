# When a correct answer tells you too little

**January 1, 2027 · Andrea Register · Product owner and delivery lead**  
Adult beginners in a weekly Greek class · Production **v1.26.6** · [rc.62 baseline](https://github.com/aregister-boku/ermis/pull/162) → [rc.63 staging review](https://github.com/aregister-boku/ermis/pull/163) · **Invitations on hold**  

[Try the app](https://aregister-boku.github.io/ermis/) · [Review delivery evidence](https://aregister-boku.github.io/ermis/delivery/) · [Inspect the release decisions](RELEASE_STATUS.md)

I wanted a way to practice Modern Greek between weekly classes. As a beginner, I needed to know what I could recall without a cue. As the product owner, I had to decide when a correct score was trustworthy enough to guide the next review.

Ermis combines adaptive review with searchable reference material. The scope of Lessons 6–8 comes from textbook pages supplied by the owner, with independently written examples and exercises kept in Review.

## How I checked AI-assisted work

I used AI to draft code, tests and documentation and to compare revisions. I set priorities, brought instructor feedback into the requirements and made release decisions. The app uses predefined grading rules in the browser. No live model grades an answer.

A review found a problem that a test of correct answers alone would miss. In the first person, the dictionary form of a Greek verb is also the answer.

| What the learner saw | What it tested |
|---|---|
| Give the present-tense form of **είμαι** for εγώ (subject pronoun optional). | The learner could copy **είμαι**. |
| Write “I am” in Greek using the present tense (subject pronoun optional). | The learner must supply **είμαι** from memory. |

[PR #136](https://github.com/aregister-boku/ermis/pull/136) changed the cues after v1.26.3. [v1.26.4](https://github.com/aregister-boku/ermis/pull/138) shipped the fix. An AI-assisted comparison checked [v1.26.3](https://github.com/aregister-boku/ermis/blob/2f0c08845b0a3039b02d76bf011ab56f005dc39f/index.html) against [v1.26.5](https://github.com/aregister-boku/ermis/blob/40c9d654ccb21a5c0554976cb86c6fc54de4c11d/index.html). **18 of 18 prompts contained an accepted answer before the fix, zero afterward.** All 18 IDs and answer lists matched across versions. A [regression test](../tests/independent_staging_logic.cjs) now checks the cues themselves. The comparison establishes a defect and its correction. It cannot identify who introduced it or tell us whether learners retained more Greek.

## Release decisions

**Grading.** After instructor feedback I chose to coach most stress errors while retaining distinctions that change meaning in recognized pairs, such as ώμος (shoulder) and ωμός (raw). A correct score can still include spelling coaching. [Decision](https://github.com/aregister-boku/ermis/pull/110)

| Release | What I authorized | What remained open |
|---|---|---|
| [Dec 28 · v1.26.4](https://github.com/aregister-boku/ermis/pull/138) | Corrected prompts and backup guidance for existing users | Real iPhone recovery and retention |
| [Dec 30 · v1.26.5](https://github.com/aregister-boku/ermis/pull/151) | Five questions for new profiles, preserving saved choices | Effect on completion |
| [Dec 31 · v1.26.6](https://github.com/aregister-boku/ermis/pull/156) | One primary translation with tone separate. I removed a distracting explanation and kept adaptive selection. | Learners’ understanding of tone |

**January 1 · Scope review.** Eight expanded mini-lessons pushed lookup material down the page. I chose to preserve the three guides, collapse the eight topics and move lookup to Reference. The [rc.63 checks](https://github.com/aregister-boku/ermis/pull/163) compare guide bytes, count 517 questions and measure phone layout. I still need to try the result on a phone.

## Invitation decision · held

Reviewed January 1, 2027. Dates below identify the evidence or review date. No completion deadlines are confirmed.

| Reviewed or opened | Owner and next evidence |
|---|---|
| Dec 28 | Andrea — verify [iPhone installation, backup, restore and multi-day retention](IPHONE_STORAGE.md) |
| Dec 27 | Andrea — reconcile [B1 hosted recovery #129](https://github.com/aregister-boku/ermis/pull/129) with the candidate and confirm both browsers |
| Dec 27 | Andrea — refresh [instructor sheet #132](https://github.com/aregister-boku/ermis/pull/132) against the shipped bank before handoff |
| Jan 1 | Eleni — check the Lesson 6 recap and language. Andrea records corrections and permission before sharing. |
| Dec 27 | Andrea — resolve rights, access and [consent #130](https://github.com/aregister-boku/ermis/pull/130) before invitations |
| Dec 31 | Andrea — [ERM-109](https://github.com/aregister-boku/ermis/issues/158) keyboard review follows device testing as separate work |

I’ll retry missed items unaided after seven days. That will describe one learner’s experience. Class outcomes and labor savings remain unknown.
