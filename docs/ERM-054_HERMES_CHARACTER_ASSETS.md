# ERM-054 — Hermes character foundation

Status: design assets prepared, owner approved visual direction; draft integration candidate. No production change.

## Art provenance
The owner selected the original flat geometric Ermis character design and accepted the seven-expression concept sheet in the December 17, 2026 design conversation. The seven individual images were generated with the approved Hermes Expression Sheet.png as the visual reference, one per expression, with transparent backgrounds. AI-assisted regeneration rather than pixel-exact extraction; small proportion/framing differences remain. Project-created artwork; no third-party source images introduced in this export step. Do not treat this record as a legal certification. The 1254×1254 PNG originals are retained in the owner's Hermes_Expression_Assets.zip. The repository derivatives are 512×512 alpha WebP, created solely to reduce transfer size.

## Assets and use
`staging/independent/characters/hermes/character.json` records stable character ID, expression names, paths and default usage. The seven files total 228,282 bytes. Preview is a standalone design review only; not linked into application navigation. 48–56 px chat, 96 px feedback, 160–240 px character selection. Small facial differences can be subtle at 48 px. Use text labels and explicit feedback; do not signal correctness with expressions alone. Independent assessment retains neutral until completion; no premature assistance or correctness clues. No animation or runtime AI added. Other characters remain future expansion.

## Validation
- All seven WebP assets decode with true alpha, are square 512×512, and have exact Git blob hashes matching the checked local files.
- Visual inspection of contact sheet at 96/48/32 px: recognizable silhouettes; neutral and attentive are subtle at small sizes. 32 px not recommended as primary expression size.
- Preview static structure: 7 rows, 23 image elements with alt attributes, all image references exist, 7 manifest entries.
- Actual browser rendering, responsive behavior, screen reader and keyboard checks remain unverified: Chromium executable unavailable in local runner. Do not claim FR-C10 acceptance or deploy.
- Next: browser/owner preview acceptance, then conversation graph and chat interface on independent staging.
