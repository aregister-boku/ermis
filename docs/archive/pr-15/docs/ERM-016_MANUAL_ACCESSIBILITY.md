# ERM-016 — manual accessibility acceptance

Status: **not yet accepted**. Automated WCAG A/AA scans are evidence, not certification. Test the candidate revision, with synthetic progress in a separate staging/test profile. Do not import real learner backups into test profiles. Record device/browser/OS, candidate commit, observation, pass/fail/not run and any workaround. Keyboard and screen-reader results must be observed by a human using the actual device; do not mark them passed based on emulation alone.

| ID | Check | Expected result | Status |
|---|---|---|---|
| A11Y-M01 | Desktop keyboard: navigate Home, Practice, Lessons, Progress, Help using Tab/Shift+Tab and Enter | Logical focus order, visible focus, no inaccessible controls or traps | Not run |
| A11Y-M02 | Answer submission and previous-answer dialog using keyboard only | Grade and advance; open review; focus remains inside dialog; Escape closes and restores focus; draft survives | Not run |
| A11Y-M03 | iPhone Safari with VoiceOver: navigate question and answer | Announced labels and status; Greek words pronounced appropriately; clear separation of answer, expected form and explanation | Not run |
| A11Y-M04 | VoiceOver on incorrect verb/noun answers and completed checkpoint | Tables announce headers, Greek form, person/ending and required row; read explanations in logical order; disclosure controls announce expanded/collapsed | Not run |
| A11Y-M05 | Desktop zoom to 200% and 400%, and iPhone large text / portrait | No lost controls or overlapping text; scrollable table contents reachable; dialogs fit; no page-level two-axis scrolling for ordinary content | Not run |
| A11Y-M06 | History and checkpoint tables on mobile and by keyboard | Every column reachable by touch and keyboard; focus visible; no content permanently clipped; any scroll instructions understandable | Not run |
| A11Y-M07 | Review axe indeterminate color-contrast nodes | Inspect actual foreground/background at flagged nodes, including scrolled table cells; meet applicable text contrast thresholds; decorative arrows convey no unique information | Not run |
| A11Y-M08 | Report a problem and Manage my data dialogs/controls | Visible focus and meaningful names; escape/return behavior; error and restoration messages understandable and announced | Not run |
| A11Y-M09 | Greek keyboard and assistive technology together | Greek input, accents, correction and Enter submission usable without accidentally recording an answer | Not run |

Use an actual iPhone/iPad and Mac where available. If a specific screen reader or device is unavailable, record the coverage limitation and obtain explicit product-owner disposition rather than claiming it passed. Triage issues by user impact; unresolved severity-1/2 issues block ERM-016. Link the relevant automated report and reviewed commit in the final acceptance record.

Reviewer: ____________________  Date: ____________________  Candidate commit: ____________________

Disposition: accepted / changes required / incomplete. Findings: ____________________
