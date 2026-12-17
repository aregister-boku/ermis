# Ermis — Design system v0.2

**Status:** Working direction for v1.10.7 candidate · December 10, 2026. Not a production accessibility certification or final brand approval.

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
- Editorial headings: Georgia / Times New Roman serif; system sans-serif for controls, body and supporting copy. Ensure Greek letters and accents remain legible. Practice question: 25–34px; answer input: 21px; body approximately 16px.
- Use 4, 8, 12, 16, 24 and 32px spacing increments; simple 6–10px corner radii; quiet borders, minimal shadows.
- Desktop: bounded content, 1120px Home; 860px focus practice. Small screens: one column, no unintended horizontal overflow; tables may scroll within a labeled region. Test 320/390/768/1440px and 200% zoom.
- Target 44px interactive controls (48px primary practice actions); clear keyboard focus, real button semantics, labels and pressed/current states. Do not rely on color alone.

## Component and interaction rules
**Home:** purpose and one primary start action; 5/10/20 length choice; direct chapter practice; real missed-topic recommendations; progress secondary. No fictional personalized data, artificial readiness score or unexplained zero metrics. Distinguish textbook chapter and class recap.

**Practice:** collapse setup once active; large prompt and answer; one prominent Check answer or Next action; secondary Hint, I don't know, End, and keyboard support; use explicit resume and default fresh review. Preserve recorded answers and confirm before discarding draft/checkpoint. Avoid autocorrection where supported. Report storage failures visibly.

**Feedback:** show what learner wrote, correct answer, English meaning, specific transferable explanation, applicable morphology and reliable intended-vs-submitted meaning contrast. Use supportive, precise language; don't imply a misconception that cannot be inferred. Keep optional reference tables secondary. Checkpoint answers remain hidden until completion. Offer reporting without grade alteration.

**Lessons:** study references before journal, original source-traceable material, chapter and topic practice. **Progress:** understandable metrics and denominators, expandable advanced analytics; distinguish not measured from failure. **Help:** contextual keyboard guide, data protection, AI accuracy notice and instructor referral. Remaining pages need comprehensive design and usability review.

## States and quality gates
Design first-use, no mistakes, no recap, interrupted session, incorrect answer, checkpoint, completion and save failure states. Never imply that practice time alone means a student is ready for class. Test fresh starts, recent-set diversity, scope and reinforcement, grading and no duplicate events, local backup/restore and responsive controls. Test actual phones, keyboard-only, screen reader, contrast and zoom. Observe representative learners without coaching. Keep PRD, backlog, and test evidence aligned. Preserve stable IDs and storage key across releases. No deployment without release gates and owner sign-off.

## v0.2 interaction specifications
**Compact Home:** familiar singular Γεια σου!; retain formal/plural examples in learning material. Reduce marketing-style whitespace; filled olive active navigation; keep start review and chapter actions easy to reach.

**Translation:** dotted underline for supported words; selected word sage background `#DCE3D2`, dark text, no reflow. Tooltip deep olive `#344531`, white 13px text, minimal 5px/9px padding, 5px radius and pointer. Position centered above word, 7px gap, clamp horizontally to viewport; below only when insufficient vertical room. Hover/focus/tap; dismiss on pointer-out, Escape, outside interaction, scroll or navigation. No large translation card. Scope includes selected study and ordinary feedback words; unsupported terms stay plain. No pre-answer or active-checkpoint lookup until assistance accounting is implemented. Real touch and assistive-technology review pending.

**Answer-aware feedback and pronunciation:** show entered and expected Greek forms, known meaning contrast, rule and concise approximate pronunciation below the Greek text. For Greek-to-English prompts, include source pronunciation after submission. Capital letters mark stress; provide short pronunciation key. Do not speculate for unknown spelling; no pre-answer cues or premature checkpoint feedback. Keep audio optional and platform-dependent.

**Question diversity:** prefer distinct recent prompts and vary same-concept exercises across sessions; preserve scoped practice and intentional spaced review. Avoid forcing small skill pools to repeat merely to fill coverage.
