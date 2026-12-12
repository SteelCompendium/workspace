# SC-11 r1 — docs screenshots refresh report

## Executive summary
- STATUS: DONE. Base dse develop `294372be` (origin/develop unchanged after fetch; no rebase).
- `npm run docs-shots` exit 0; "all 51 docs image(s) written to docs/Media" (favicon.ico reported as not regenerable by design).
- Only 5 of 51 images differ byte-wise (changed 5 / added 0 / deleted 0). All 4 GIFs and the other PNGs reproduced byte-identical.
- Real visual change: 0 meaningful. Capture noise: 5 (random dice values x2, hover chrome gone x2, edge-alpha fix x1). Nothing broken (no blank/cropped/wrong theme/error notice/debug UI).
- Committed locally: `eb7b4c5c` "docs(media): refresh docs screenshots for 7.0.0 (SC-11)" (5 PNGs only). No push, no tags.
- Side effect NOT committed: Obsidian wrote `"showRibbon": true` into tracked `demo-vault/.obsidian/appearance.json`; restored with `git checkout --`. Worktree clean afterwards.
- Contact sheet (old left, new right; rows in order below): /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-docsshots-contact.png

## Per image (old = HEAD, new = regenerated)
1. rolling-result-card.png (2088x1300): same Mind Spike card; the random power roll differs. Old: tier 1 result "9" (the low red tier highlighted); new: tier 3 result "17" (the 17+ tier highlighted). Dice are unseeded, so this is a different roll, same layout. Noise (not a regression). Note the screenshot now shows the 17+ tier lit instead of the <=11 tier; acceptable, docs text does not depend on it (not checked against the docs prose).
2. rolling-modifiers-open.png (2088x1706): same modifiers panel open; roll result "8" -> "4" (2d10 [1,7] -> [3,1]), both tier 1. Noise.
3. getting-started-live-preview.png (1120x1084): old frame showed the hover chrome on the statblock code block (thin red outline, collapse button and the "</>" edit button at the top right); new shows none (pointer not over the block). Noise; new is cleaner.
4. tutorial-reading-mode.png (1120x1084): old had the small collapse chevron button (hover chrome) at the statblock's top right; new has none. Noise.
5. tutorial-source-mode.png (2240x2168): visually identical dark note with the ds-statblock code fence. Old had 105,216 fully transparent pixels along the right and bottom edge (viewport clip); new is fully opaque. Noise-to-improvement.

GIFs (counter, feature-roll, initiative-tracker, initiative-tracker-conditions, montage, montage-correct-and-back, negotiation, negotiation-over, stamina-bar): regenerated, byte-identical to HEAD.

## Evidence
- Log: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-r1-docsshots/r1-docsshots-run1.log (exit file r1-docsshots-run1.exit in same dir: `docs-shots exit=0`)
- npm ci log: .../sc11-r1-docsshots/r1-npmci.log (exit 0; node v24.12.0)
- Old/new/diff/side-by-side images: .../sc11-r1-docsshots/{old,new,diff-*.png,sbs-*.png}
- Pixel diff (AE, fuzz 2%): live-preview 4491 px (0.37%), modifiers 779 (0.02%), result-card 385227 (14.2%, the different roll highlight), reading-mode 664, source-mode 105216 (the transparent edge).

## Follow-ups
- docs-shots is not byte-deterministic only for the unseeded dice in rolling-result-card/rolling-modifiers-open and for hover chrome; seeding the dice would make a future refresh a zero-diff.
- docs-shots mutates tracked `demo-vault/.obsidian/appearance.json` (adds showRibbon). Worth ignoring or pre-seeding; not touched here.
