# ΕΡΜΗΣ | ERMIS

**Learn. Retain. Communicate.**

Ermis is an AI-assisted, curriculum-aligned Modern Greek learning platform designed to reinforce classroom instruction between weekly lessons. Named after Ερμής (Hermes), the Greek messenger god, Ermis helps learners move from vocabulary recognition to independent recall and practical communication.

## Purpose

Ermis began as a personal learning project to address a familiar problem: material understood during class can be difficult to recall several days later. The platform provides short, adaptive practice sessions aligned with our Greek class, identifies recurring mistakes, and helps each learner track progress over time.

It is a supplementary study tool, not a replacement for classroom instruction.

## Getting started

1. Open the published Ermis website. No account or ChatGPT subscription is required.
2. Select **Start practice** to begin a mixed practice session, or choose a specific topic in the Practice tab.
3. Enter your answers in Greek when requested. Review the corrections, grammar explanations and English meanings provided after answering.
4. Check your dashboard to identify strengths, gaps and topics due for review.
5. Download a progress backup regularly.

For the best experience, enable the standard Modern Greek keyboard on your device.

## Features

| Feature | Description |
| --- | --- |
| Adaptive practice | Rotates through core competencies, prioritizes learning gaps and provides targeted reinforcement. |
| Curriculum-aligned question bank | Original exercises covering vocabulary, the alphabet, spelling, verb conjugation, articles, noun plurals, possessives, adjectives, numbers, greetings and sentence construction. |
| Structured dialogue exercises | Predefined Greek prompts and accepted answers; interactive branching companions (ERM-054) are planned, not released. |
| Contextual feedback | Corrections, grammar explanations and English translations where applicable. |
| Individual learning dashboard | Independent accuracy, competency coverage, mastery evidence, verb proficiency and alphabet progress. |
| Spaced repetition | Rule-based review scheduling informed by previous answers. |
| 30-day learning calendar | Forward-looking study cycle with assessment checkpoints on days 1, 7, 14, 21 and 30. |
| Weekly lessons | Class recaps, week-over-week topic comparisons, lesson-focused practice and private local notes. |
| Progress portability | CSV event export and JSON progress backup and restoration. |
| Optional preview material | Additional grammar and dialogue exercises kept separate from standard core practice. |

## Learning approach

Ermis emphasizes free-response practice, independent recall, correction and reinforcement. Its progress metrics distinguish first or independent attempts from immediate retries. Delayed retention checks help evaluate whether material is remembered over time.

Mastery is based on repeated independent success across different dates, including delayed recall. Untested items are not considered mastered. Targets are project design choices, not validated educational benchmarks; question-level results do not establish overall Greek fluency or prove that Ermis caused an improvement.

## Privacy and progress

- No sign-in is required. Ermis has no connected learner database or cloud synchronization.
- Progress and personal lesson notes are stored locally in your browser when storage is available.
- Updates to the application at the same website origin normally retain progress when the same browser profile and storage identifiers are used.
- Private browsing, clearing site data, switching devices or browsers, and opening separately downloaded HTML files can make saved progress unavailable.
- Download a JSON backup regularly, particularly before an update or device change. Restore it using the application's backup controls.
- Published class recaps are public. The recap export excludes private notes and learning results, but the organizer should check all public fields before uploading.

Do not include identifiable student work or personal information in public repository files or feedback reports.

## AI accuracy disclaimer

**Ermis is an AI-assisted learning tool and can make mistakes, including in translations, grammar and grading.** It is not a replacement for your teacher. If you have questions or are unsure about an answer, please reach out to our Greek teacher, Eleni.

The browser application uses predefined question banks, accepted answers and deterministic grading and scheduling rules. It does not call a live AI model. Some valid alternative Greek responses may not be recognized automatically. Where available, grading overrides can be used to correct a result.

## Hosting and maintenance

Ermis is a self-contained HTML, CSS and JavaScript application. The branding is embedded in `index.html`; no build step, backend, API key or paid hosting service is required for the core application.

To publish on GitHub Pages:

1. Create a public repository named `ermis`.
2. Upload `index.html` and this `README.md` to the `main` branch at the repository root.
3. Open **Settings → Pages** and choose **Deploy from a branch**.
4. Select `main` and `/ (root)`, then save.
5. After deployment, verify the website and test practice, grading and progress persistence.

For the `aregister-boku/ermis` repository, the expected published address is [aregister-boku.github.io/ermis/](https://aregister-boku.github.io/ermis/).

### Publishing weekly class recaps

Use the Weekly Lessons tab to save a class recap and download the public recap file. Upload `athena-lessons.json` alongside `index.html`. The legacy filename is intentional for compatibility with the current application. Keep earlier published recaps in the file and review the public content before committing it.

### Releasing updates

Replace `index.html` in the same repository and keep the published origin stable. Preserve existing question IDs and learner storage keys. Before sharing a new release, verify that practice starts, answers submit and grade correctly, and previous progress survives reopening the site and upgrading the application.

## Project status

**Production: v1.11.9. Independent curriculum staging: v1.11.10.**

The independent preview remains separate from production; P0 rights, linguistic review, restricted pilot and final release gates remain open. ERM-054 Interactive Conversation Companions is in design, not a released feature.

Ermis is an early-stage classroom learning prototype. Live-site regression testing, independent linguistic review and classroom feedback are important next steps. Features and curriculum will evolve as the class progresses.

Feedback on incorrect answers, missing curriculum topics or usability issues is welcome. Please include the question, expected answer, observed behavior and application version, without sharing private learning records publicly.

## Product documentation

See the [documentation index](docs/README.md) for the current PRD, backlog, acceptance decisions, feature specifications, design references and release history. Superseded masters are archived rather than maintained as parallel sources of truth.

## License and content provenance
Ermis is proprietary software, available free for personal noncommercial educational use during the pilot. See [LICENSE](LICENSE), [Content and licensing](CONTENT_LICENSE.md), [Third-party notices](THIRD_PARTY_NOTICES.md), [Privacy](PRIVACY.md), and [Pilot terms](TERMS_OF_USE.md). Rights and provenance review remains open; legacy material and public repository history have not been cleared. The independent curriculum preview is not an authenticated or final release.
