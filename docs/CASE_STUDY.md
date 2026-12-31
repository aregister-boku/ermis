# When a correct answer tells you too little

**Ermis · Product owner and delivery lead · Andrea Register**  
[Try the app](https://aregister-boku.github.io/ermis/) · [Review delivery evidence](https://aregister-boku.github.io/ermis/delivery/) · [Inspect the release decisions](RELEASE_STATUS.md)

I wanted a way to practice Modern Greek between weekly classes. As a beginner, I needed to know what I could recall without a cue. As the product owner, I had to decide when a correct score was trustworthy enough to guide the next review.

## How I checked AI-assisted work

I used AI to draft code, tests and documentation and to compare revisions. I set priorities, brought instructor feedback into the requirements and made release decisions. The app uses predefined grading rules in the browser. No live model grades an answer.

A review found a problem that a test of correct answers alone would miss. In the first person, the dictionary form of a Greek verb is also the answer.

| What the learner saw | What it tested |
|---|---|
| Give the present-tense form of **είμαι** for εγώ (subject pronoun optional). | The learner could copy **είμαι**. |
| Write “I am” in Greek using the present tense (subject pronoun optional). | The learner must supply **είμαι** from memory. |

An AI-assisted comparison checked [v1.26.3](https://github.com/aregister-boku/ermis/blob/2f0c08845b0a3039b02d76bf011ab56f005dc39f/index.html) against [v1.26.5](https://github.com/aregister-boku/ermis/blob/40c9d654ccb21a5c0554976cb86c6fc54de4c11d/index.html). **18 of 18 prompts contained an accepted answer before the fix, zero afterward.** All 18 IDs and answer lists matched across versions. A [regression test](../tests/independent_staging_logic.cjs) now checks the cues themselves. The comparison establishes a defect and its correction. It cannot identify who introduced it or tell us whether learners retained more Greek.

## Two decisions I owned

**What counts as recall?** After instructor feedback, I chose to coach most stress-mark errors when the rest of the answer matches. Ermis shows the standard spelling. When a different stress pattern changes meaning in a recognized pair, the distinction still counts. For example, Ermis marks **ο ωμός** (raw) as a partial match when the target is **ο ώμος** (the shoulder). A correct score therefore does not establish perfect accent placement. [Grading decision](https://github.com/aregister-boku/ermis/pull/110)

**What could ship safely?** I authorized [v1.26.4](https://github.com/aregister-boku/ermis/pull/138) with backup and recovery improvements while physical iPhone testing remained open. I could make recovery guidance available to current users and still hold class invitations. Browser checks could not establish whether progress would survive inactivity on a phone. I kept installation, restore and multi-day retention on the [device checklist](IPHONE_STORAGE.md).

## What I still need to learn

The five-question start shipped. Its effect on completion is unknown. I’ll record what I miss, retry those items unaided after seven days and report the count as one learner’s experience. Before inviting classmates I need device evidence, a checked [Lesson 6 recap](CLASS_RECAPS.md), permission to share the content and an agreed access plan. **No class outcome is claimed.**
