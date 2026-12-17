# Ermis — Design system v0.5

**Status:** Working direction for v1.11.3 candidate · December 10, 2026. Not a production accessibility certification or final brand approval.

## Product purpose
Ermis reinforces classroom Greek between lessons. Students should arrive at their next class better prepared, with less time spent relearning homework material. Every design decision must reduce friction or improve learning, comprehension, access, or continuity.

**Name:** Ermis · **Descriptor:** Your Greek class companion · **Headline:** From one Greek class to the next.

## Identity
Contemporary Mediterranean editorial, not tourist souvenir or corporate dashboard. The provisional book-and-wing mark conveys classroom learning traveling with the student; use a compact symbol and serif wordmark. No decorative borders, mascots, illustrative flourishes or mandatory gamification. Keep the wordmark, descriptor and version on a common centerline. Do not use large decorative headers that push review down the screen.

## Tokens
| Role | Value |
|---|---|
| Main action / deep olive | `#344531` |
| Primary ink | `#26362B` |
| Secondary text | `#586456` |
| Muted sage accent | `#788263` |
| Warm cream background | `#F7F5EF` |
| Paper card | `#FDFCF8` |
| Pale sage surface | `#EEF0E7` |
| Border | `#D9DED1` |
| Focus | `#53684B` |
| Correct | `#386348` |
| Error | `#A5493C` |

Use accents for emphasis rather than as the sole indicator of state. Check contrast for every text/background combination (WCAG 2.2 AA target; not yet fully verified).

## Typography and layout
- Editorial headings: Georgia / Times New Roman serif; system sans-serif for controls, body and supporting copy. Ensure Greek letters and accents remain legible. Practice question: 23–31px (22–28px on narrow screens); answer input: 21px; body approximately 16px.
- Use 4, 8, 12, 16, 24 and 32px spacing increments; simple 6–10px corner radii; quiet borders, minimal shadows.
- Desktop: bounded content, 1120px Home; 860px focus practice. Small screens: one column, no unintended horizontal overflow; tables may scroll within a labeled region. Test 320/390/768/1440px and 200% zoom.
- Target 44px interactive controls (48px primary practice actions); clear keyboard focus, real button semantics, labels and pressed/current states. Do not rely on color alone.

## Component and interaction rules
**Home:** purpose and one primary start action; 5/10/20 length choice; direct chapter practice; real missed-topic recommendations; progress secondary. No fictional personalized data, artificial readiness score or unexplained zero metrics. Distinguish textbook chapter and class recap.

**Practice:** collapse setup once active; large prompt and answer; one prominent Check answer or Next action; secondary Hint, I don't know, End, and keyboard support; use explicit resume and default fresh review. Preserve recorded answers and confirm before discarding draft/checkpoint. Avoid autocorrection where supported. Report storage failures visibly.

**Feedback:** show what learner wrote, correct answer, English meaning, specific transferable explanation, applicable morphology and reliable intended-vs-submitted meaning contrast. Use supportive, precise language; don't imply a misconception that cannot be inferred. Show all six persons after missed conjugation; keep optional reference tables secondary for correct answers. Checkpoint answers remain hidden until completion. Offer reporting without grade alteration.

**Lessons:** study references before journal, original source-traceable material, chapter and topic practice. **Progress:** understandable metrics and denominators, expandable advanced analytics; distinguish not measured from failure. **Help:** contextual keyboard guide, data protection, AI accuracy notice and instructor referral. All five primary pages received a copy and layout simplification pass; comprehensive usability review remains pending.

## States and quality gates
Design first-use, no mistakes, no recap, interrupted session, incorrect answer, checkpoint, completion and save failure states. Never imply that practice time alone means a student is ready for class. Test fresh starts, recent-set diversity, scope and reinforcement, grading and no duplicate events, local backup/restore and responsive controls. Test actual phones, keyboard-only, screen reader, contrast and zoom. Observe representative learners without coaching. Keep PRD, backlog, and test evidence aligned. Preserve stable IDs and storage key across releases. No deployment without release gates and owner sign-off.

## v0.2 interaction specifications
**Compact Home:** familiar singular Γεια σου!; retain formal/plural examples in learning material. Reduce marketing-style whitespace; filled olive active navigation; keep start review and chapter actions easy to reach.

**Translation:** dotted underline for supported words; selected word sage background `#DCE3D2`, dark text, no reflow. Tooltip deep olive `#344531`, white 13px text, minimal 5px/9px padding, 5px radius and pointer. Position centered above word, 7px gap, clamp horizontally to viewport; below only when insufficient vertical room. Hover/focus/tap; dismiss on pointer-out, Escape, outside interaction, scroll or navigation. No large translation card. Scope includes selected study and ordinary feedback words; unsupported terms stay plain. No pre-answer or active-checkpoint lookup until assistance accounting is implemented. Real touch and assistive-technology review pending.

**Answer-aware feedback and pronunciation:** show entered and expected Greek forms, known meaning contrast, rule and concise approximate pronunciation below the Greek text. For Greek-to-English prompts, include source pronunciation after submission. Capital letters mark stress; provide short pronunciation key. Do not speculate for unknown spelling; no pre-answer cues or premature checkpoint feedback. Keep audio optional and platform-dependent.

**Question diversity:** prefer distinct recent prompts and vary same-concept exercises across sessions; preserve scoped practice and intentional spaced review. Avoid forcing small skill pools to repeat merely to fill coverage.

## v0.3 — Concise learner-first UX (ERM-046)
- Remove duplicate headings, obvious instructions and repeated status messages. Use clear English result labels: Correct, Almost correct, Incorrect, Not recalled. Indicate hint use separately.
- Once graded, hide the answer form and used hint; display one accepted answer on success or entered/expected comparison on errors. Maintain the accessible recording announcement and show storage warnings visibly. Checkpoints hide results until completion.
- Retain specific explanations, known meaning contrasts, approximate pronunciation, subject/person and number, and alternative answers. Place secondary actions after teaching content. On missed conjugations, show the complete six-person table with the required row highlighted and its descriptive label available to assistive technology.
- Use a full-width Next question or Finish practice action. Preserve End session and reporting. Focus the feedback heading so the student reads the result rather than being moved past it.
- Keep the pronunciation key in Help with a contextual link and return-to-practice action. Keep textbook scope and source limitations available in an expandable reference.
- Home: Daily review, short session-length labels, concise state and next-step copy. Completion: one heading, accurate metrics and review priorities. Progress: plain-language labels with precise definitions. Do not alter metric calculations.
- Never reduce pedagogical value or remove meaningful data-loss warnings solely for compactness. Test mobile-first, keyboard and screen reader accessibility.

**Validation:** Candidate passed targeted Chromium checks at 320, 390, 768 and 1440px for primary-page overflow; correct, incorrect, reveal, checkpoint and restore flows; translation, pronunciation-help round trip and storage failure visibility. All 853 question records matched the v1.10.12 baseline. Physical devices, full accessibility and consolidated release gates remain pending.

## v0.4 — Typography and brand alignment (v1.11.1)
- Center the Ermis wordmark and descriptor on the page axis; retain the symbol to its left. Keep the version visible in the footer.
- Give Γεια σου! primary visual prominence (32px serif at default browser settings); use the existing tagline as a 22px supporting heading. Keep hover/tap translation.
- Four primary size tokens: 32px page/greeting, 22px section/question, 16px body/actions, 13px supporting text. Logo and compact narrow-screen navigation are exceptions; do not force specialist data or accessibility labels into a fixed size. Use rem units for user font preferences.
- Keep complete device-specific keyboard instructions, accent and final-sigma help, official links and keyboard practice. Retain the prominent Home keyboard shortcut and explanatory copy.
- Avoid repeating empty states: hide the separate mistakes card before the first recorded answer; hide unpublished recap links on Home, not in Lessons. Keep progress-saving and uncertainty notices.
- This pass normalizes primary typography; the historical CSS is not yet comprehensively refactored. Validate mobile navigation, text zoom, translation and keyboard flow before production.


## v0.5 — UX quality and learning effectiveness (v1.11.3)
- Supersedes minimalism as the design objective. Ermis is sophisticated, welcoming, educational and intuitive. Remove duplication and jargon; retain useful explanations, encouragement and decision context.
- Home: keep centered branding and prominent familiar Γεια σου!; restore the classroom-readiness promise, a concise explanation of personalized daily review, and descriptive lesson and keyboard shortcuts. Returning learners see actual missed-topic counts, progress and resume state. First-use progress is a meaningful single empty state. No fabricated statistics or unpublished recap placeholder.
- Retain the compact correct/incorrect feedback layouts, full six-person table after verb mistakes, translation hover/tap, and detailed keyboard help. Completion copy should guide the next review rather than restate completion.
- Complete-expression pronunciation (ERM-044): after submission, supply a reliable cue and matching audio for the full target expression even when the question tests only one component. Article phrases implemented in v1.11.2; full curriculum coverage remains an open requirement, not a completed feature. Never guess unsupported readings or reveal answers before independent submission.
- Success criteria: unassisted task completion, understandable feedback, student-rated confidence and clarity, delayed recall, and effective use of review. Layout density and word count are diagnostic measures only. Maintain accessible states and meaningful data warnings.
- Validate with real students on actual phones and desktops; do not interpret simulated browser checks as learner outcomes.


## v0.6 — Constructive grammar feedback (v1.11.4 candidate)
- Teach the learner how to produce the answer independently. A generic reminder is not sufficient. Explain the rule applicable to the actual prompt, the starting form and target form, the changed article, stem, ending or agreement, and meaningful stress changes or irregularities.
- Include one or two comparable examples when useful for transfer; choose examples that actually follow the same pattern. Use qualified language for rules with exceptions. Do not repeat the correct answer without explaining its formation.
- Keep examples concise, use the existing typography and feedback structure, preserve complete-expression pronunciation and six-person verb references, and do not expose explanations before independent submission or before checkpoint completion.
- Do not alter grading or accepted answers in a feedback-only change. If an audit identifies a questionable accepted answer, record it for qualified review separately.
- ERM-016 acceptance: all grammatical feedback paths (including fallback rules) must be inventoried and reviewed for correctness, constructive explanation, appropriate examples, and clarity; representative correct, incorrect, partial, revealed and resumed feedback must pass regression. No gate closure until review and testing are documented.
