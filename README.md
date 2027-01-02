# ΕΡΜΗΣ | ERMIS

**[Read the one-page case study](docs/CASE_STUDY.md)** · [Delivery evidence and limits](https://aregister-boku.github.io/ermis/delivery/)

I built Ermis to help adult beginners recall Greek between weekly classes. The case study shows how I used AI, addressed 18 questions that supplied their own answers and kept a class rollout on hold while device testing continues.

**[Open Ermis](https://aregister-boku.github.io/ermis/)** · [Production and staging status](docs/RELEASE_STATUS.md) · [Requirements and backlog](docs/PRD_BACKLOG_v1.20_SCOPE.md)

Ermis helps adult beginners practice Modern Greek between teacher-led classes. Start a short review, type an answer from memory and use the explanation to decide what to try next. No account or subscription is required.

## Start here

1. Choose **Start review** on Home for a mixed set, or pick a topic in **Practice**. Set up a Greek keyboard through **More → Help**.
2. Try a worked example in **Lessons**. Tap dotted Greek for a translation. Shaded examples are for reading. Personal lesson notes stay in your browser. Class recaps are still unpublished.
3. Open **Lessons → Explore phrases** for **Greek in Real Life**. Learn ten informal expressions, match their meanings and try a short reply to Ermis. The tone notes explain when a phrase might sound abrupt.
4. Check **Progress** for questions to revisit, badges and streaks. **Manage my data → Download backup** saves a restorable JSON file. CSV exports answer history only. Before choosing **Reset local progress**, download the JSON backup. Reset clears answers, badges, streaks, drafts, notes and practice settings in this browser. Use **Restore JSON backup** to recover saved work.

The **More** menu also opens Talk to Ermis, Stories and Reference. In Practice, ask for a word beginning or a verb example when you get stuck. **Progress → More about your practice** explains repeat tries and what you remembered after a week.

## What you can practice

| Area | What to expect |
|---|---|
| Practice | 517 core exercises across eight topics. Practice remaining questions from a badge to reach items you still need. Greek stress errors usually receive coaching while meaning-changing contrasts still matter. |
| Talk to Ermis | Four scripted conversations in guided and independent modes — Meeting Ermis, Getting to know you, Body and movement, and At the café. Try natural alternatives. Some valid replies may fall outside the accepted set. Full conversation transcripts are not saved. |
| Stories | The lost key (Starter), Two friends at the café (Beginner) and Hermes and Saint Basil (Challenge). Study vocabulary, read the dialogue and check comprehension. |
| Reference | Search 118 entries or browse by topic, starting with greetings. |
| Pronunciation | Written cues and device speech where available. Audio depends on a Greek voice being available on your device. |

## How progress works

| Measure | What counts |
|---|---|
| Correct without help | The first eligible answer to each question each day. Later same-day revisits keep their history without changing this figure. |
| Eight section badges | Get every core exercise in the topic right without help at least once. A separate revisit counts, including on the same day. Immediate extra review is excluded. |
| Alpha to Omega | Get each of the 517 core exercises right once, with or without a hint. The total equals independent credits plus questions only answered correctly with a hint. Each question counts once. |
| Hermes · Greek in Real Life | Recall all ten different replies in Greek. Matching meanings and revealing the answer give no recall credit. This award is separate from the original Everyday communication Hermes badge. |
| Answer streak | Correct answers with or without hints count across sessions. A wrong, partial or revealed answer breaks the streak. Immediate extra review and supplemental phrases are excluded. |

Earned badges stay yours when exercises are added. New content can change the number left to complete. Remembering a question on several days is measured separately from getting it right once. Practice results do not establish fluency or prove a learning effect.

## Privacy and backups

Use the same browser profile and site to continue learning. There is no cloud sync. Clearing browser data, private browsing or changing devices can make progress unavailable. Use **Restore JSON backup** to merge saved work. Keep your original backup during a transfer.

Optional analytics require consent and can be disabled in Help. Keep learner names, answers, notes and backup files out of public reports. See [Privacy](PRIVACY.md).

## Accuracy and review

AI assisted development. The app runs predefined content and grading rules in the browser without live AI. Check uncertain translations and grading with your teacher. When reporting a problem, include the version, question, expected behavior and a non-identifying example.

## Project maintenance

The static GitHub Pages site serves the repository root. Keep the HTML, `real-life.js`, conversation modules, images, badge assets and notices together. Preserve the published origin, production storage keys and exercise IDs.

Promote only from [independent staging](https://aregister-boku.github.io/ermis/staging/independent/). The separate `/staging/` analytics preview has a different purpose. Use synthetic profiles on staging. Never import a production backup into it.

For every staging and production release, follow the [documentation acceptance checks](docs/RELEASE_STATUS.md) and run `node tests/release-docs.cjs`. Before merging, run the application, conversation, migration and rollback checks. After publication, verify Home and Talk on the live site and record evidence in the [release register](docs/RELEASE_STATUS.md). See the [documentation index](docs/README.md) for the PRD, backlog, instructor review and pilot prerequisites.

## License and content provenance
Ermis is proprietary software, available free for personal noncommercial educational use during the pilot. See [LICENSE](LICENSE), [Content and licensing](CONTENT_LICENSE.md), [Third-party notices](THIRD_PARTY_NOTICES.md), [Privacy](PRIVACY.md), and [Pilot terms](TERMS_OF_USE.md). Rights and provenance review remains open; legacy material and public repository history have not been cleared. The independent curriculum is deployed, but public Pages is not authenticated classroom access; qualified review and broader distribution decisions remain open.
