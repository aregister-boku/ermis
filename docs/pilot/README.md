# B2 · Classroom access and consent

**Closed · December 27, 2026.** No provider selected. Permission evidence, qualified review and a tested private withdrawal channel are pending from the owner. No invitations, participant tracking, new publication of course materials or redirects. A supervised demonstration may use synthetic data and examples cleared for that purpose. Public Pages remains accessible. It cannot enforce enrollment or withdrawal.

## What is under review

[Independent rc.50 at 047a056](https://github.com/aregister-boku/ermis/tree/047a056bef857c2194504bf10b2ae5cfcdf60693/staging/independent) is the public review baseline. The proposed audience is Eleni and up to five consenting adult beginners currently in her class, practicing between classes for four teaching weeks within 30 days. No public recruitment, charge, grade impact or learning-effectiveness claims.

- [16 runtime files](bundle.csv) include the web pages, code, and seven images. Bundle manifest SHA-256 is `128eaf872b33b38144020e538b092b4b390279825bbff0e9bd955c3db5622c29`.
- [517 item fingerprints](exercises.csv) reconcile IDs, topics and 739 listed answer forms with the [provenance register](../INDEPENDENT_CONTENT_PROVENANCE.csv). Counts alone cannot establish matching text. All 517 register entries still await rights and qualified language review. Whole-file hashes also cover generated hints, programmatic alternatives and text outside the seed.
- Run `python tests/pilot_inventory.py` against this revision to reproduce the snapshot. Before a private build, review the actual file list and all external requests, update its allowlist and regenerate with `--write` on a review branch. Recheck changes and bind evidence to the new manifest. Never automatically carry approvals forward. Exclude tests, legacy content, repository history, unapproved recaps, recordings and private records from the delivery package.

## Evidence to obtain privately

| Decision | Evidence required to proceed |
|---|---|
| ERM-055 and 056 · Permission | Owner records exact IDs or paths, version hashes, source, author or rights holder, permission basis, allowed adaptations, audience, distribution channel, territory, dates, attribution, reviewer and evidence reference. A group decision must enumerate covered IDs and exclusions. Replace or omit uncertain content. |
| Language and level · ERM-016 | Qualified reviewer records date, version, reviewed scope, corrections, exclusions and accepted revisions. Include prompts, accepted variants, explanations, stress coaching, pronunciation, all four Talk scenarios, stories, Reference and real-life replies. Track the [first assignment](../INSTRUCTOR_REVIEW.md) separately. |
| Supplemental material | Verify the ten Greek Talk Club expressions and adaptation history independently. Check the badge sheet, story image and five character images for provenance. Document browser speech handling and review any future recordings separately. |
| Existing exposure | Review prior textbook-derived material, earlier Pages paths, public commits, raw files, cached assets and downloads separately. Record actions and residual exposure. Moving hosts cannot reclaim existing copies. See [third-party notices](../../THIRD_PARTY_NOTICES.md). |
| ERM-059 · Access | Provider and operator pending. Use an approved identity service with an explicit class allowlist, expiry and server-side enforcement on every request. Disable public storage origins and bypass URLs. Never place a class roster or credentials in client code. |
| ERM-051, 067 and 093 · Decisions | Owner supplies the private contact and confirms who can see what, retention, deletion and applicable review. Complete the [private rehearsal](consent.md) with synthetic identities. No invitations until separate measurement and assignment gates also pass. |

Keep evidence outside the public repository. Record only non-sensitive decision references and scope here after review.

## How to verify access once a provider exists

Run on an authorized test deployment with synthetic accounts. Generate a blank CSV outside the checkout with `python tests/pilot_access.py --template` redirected to a private file. Complete one matrix per alternate origin, recording the origin pair, date and browser in a separate private test log. Check the two directory URLs and all 16 direct file paths. Include normal and cache-busted requests, fresh sessions, a warm cache, linked assets and a previously active session after revocation. Record the worst result for each row.

- **matched** requires an admitted account receiving the exact approved bytes from the class origin. Compare directory routes with the corresponding index files. Verify normal practice and backup still work without telemetry.
- **denied** requires no protected bytes or cached replay. Check the response body and redirects. A login screen over downloaded content fails. Test signed-out, unrelated signed-in and revoked accounts. Alternate origins must never directly deliver the class bundle. Include public Pages, storage aliases and public source copies in review. Identical public content cannot be claimed as restricted.
- Enter a private evidence reference for each result. Run `python tests/pilot_access.py < /private/path/checks.csv`. A blank, duplicate, stale, missing or wrong result fails. The checker validates reported results only. An independent reviewer must inspect the actual evidence. The four synthetic unit tests in `tests/test_pilot_access.py` exercise validation, not provider access.

## Protect existing learners

Before any migration, use disposable profiles. Export at the old origin, restore at the proposed origin, restore twice and verify the same answer IDs, dates, grades, sessions, lessons, notes, drafts, streak, all nine core awards and Hermes. Include an archived recovery original and a damaged profile. Check private backup download before revocation. Repeat in reverse with additional synthetic work, confirming exact IDs and retained awards. Stop on mismatches, blocked storage, quota failures or signs of cross-user data. Keep the old profile intact. Different origins have separate storage. No learner backup goes to the operator.
