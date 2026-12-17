# Ermis v1.11.7 — Backup session recovery candidate

Issue #11 / ERM-004: user reports restore kept 28 answers but displayed 0/20 rather than earlier 4/21. Exact JSON not reviewed. Prior code preferred current session, even an empty one; same-session snapshots could become inconsistent after merging.

Changes: validate both session snapshots against merged history before mutating state; explicit choice between valid divergent snapshots, recover compatible later snapshots, refuse silently invalid merges, report selected session and count, do not reopen already ended sessions. Preserve all recorded events. A backup without the earlier active snapshot cannot recreate it.

Evidence: PASS: 853 item IDs; every accepted answer; grading sample; 44 rotation sets; concept/scoping; backup merge and deduplication. PASS: four resume scenarios, two real-conflict guards; history and draft preserved in simulation. PASS: explicit backup/current choice, idempotent same-session merge, older/newer snapshots, ended-session safeguard and inconsistent snapshot preflight.

Function-level simulations only. Browser retest required; gate remains open. No changes to learner storage key or question bank.
