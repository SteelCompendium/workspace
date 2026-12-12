# SC-11 restage — docs screenshots at 326bc19c

## Executive summary
- STATUS: DONE. Base dse develop `326bc19c` (origin/develop == HEAD after fetch). No commit.
- `npm ci` exit 0; `npm run docs-shots` exit 0 ("all 51 docs image(s) written to docs/Media"; favicon.ico not regenerable by design).
- 3 of 51 images differ byte-wise; 48 byte-identical (incl. every initiative-tracker*, negotiation*.png/.gif).
- Real changes: 0. Capture noise: 3 (2 unseeded dice rolls, 1 top-left tab chrome pixels).
- #83/#84 surfaces: initiative-tracker.png/.gif, initiative-tracker-*.png/.gif, negotiation.png/.gif, negotiation-over.gif all byte-identical to the cc14c530 set (no screenshot shows the Reset menu item or an amount-less creature).
- Decision rule -> no commit: docs/Media restored with git checkout; demo-vault/.obsidian/appearance.json (showRibbon) restored. `git status --porcelain` empty.
- Release ships the cc14c530 screenshot set, valid for 326bc19c.

## Per changed image (old = HEAD, new = regenerated)
1. rolling-modifiers-open.png (2088x1706): roll "4" (2d10 [3,1]) -> "9" ([5,4]); both tier 1. Same layout. Noise (dice).
2. rolling-result-card.png (2088x1300): tier 3 / 17 ([10,7]) -> tier 2 / 12 ([4,8]); highlighted row differs, layout identical. Noise (dice).
3. tutorial-source-mode.png (2240x2168): pixel diff bbox only in top-left tab strip (28,5)-(452,73); body/breadcrumb/code block identical, alpha identical. Noise (tab chrome).
Nothing broken (no blank/cropped/wrong theme/error notice).

## Artifacts
- docs-shots log: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage-docsshots/docsshots.log ; npm ci log: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage-docsshots/npmci.log
- Informational contact sheet (old left, new right, scratch only, not required since no real change): /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage-docsshots/contact.png
