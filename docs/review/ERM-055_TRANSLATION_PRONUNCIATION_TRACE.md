# ERM-055 — Translation and pronunciation trace

2026-12-17. Compared legacy blob `f3e4daf023ae8dc9b6754efcd470033417d0d696`, original independent preview `372d12e35ad478771c2dc23c807a47969949be87`, and post-PR35 independent staging `e94d67502a6a475c8252867d328a2ab5f395fca9`.

| Dictionary | Current | Same legacy key/value | Changed legacy value | New key |
|---|---:|---:|---:|---:|
| answerTranslations | 444 | 17 | 99 | 328 |
| pronunciationCues | 484 | 217 | 1 | 266 |

Relative to the initial independent preview, translations: 127 unchanged, 224 modified, 93 added, zero removed; pronunciation: 199 unchanged, one modified, 284 added, zero removed. All 444 translation keys resolve to current question IDs; 73 alphabet/spelling questions have no meaning record. Twelve additional English display overrides exist and are not counted as separate base translations. Counts compare exact keys and values, not semantic equivalence or independent authorship. New keys do not establish new expression. Conventional linguistic facts should not be arbitrarily rewritten. Qualified linguistic verification and source/rights disposition remain open. PR35 regression and migration checks passed (50186746973, 50186747019); no legal clearance or production promotion asserted.
