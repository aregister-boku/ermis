# Ermis v1.11.6 — Storage conflict hotfix candidate

Issue #9 / ERM-004: real user reported refresh resumed prior graded answer and screenshot showed false storage conflict. Simulated reproduction showed read-only tab startup could change savedAt, blocking the active tab. Exact browser trigger not independently confirmed.

- Avoid no-op storage writes, compare meaningful payload rather than timestamps, verify actual current storage instead of a queued notification, retain protection against genuine concurrent changes.
- Backup restore tolerates timestamp-only changes; no reset or rewrite of learner history.
- Regression: PASS: 853 item IDs; every accepted answer; grading sample; 44 rotation sets; concept/scoping; backup merge and deduplication. PASS: four resume scenarios, two real-conflict guards; history and draft preserved in simulation.
- Tests simulate browser storage and session UI. Actual browser retest required. ERM-004 remains open. LocalStorage still lacks transactional cross-tab writes; real concurrent conflicts require explicit backup/reload/recovery.
