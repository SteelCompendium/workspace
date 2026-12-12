# SC-11 restage #2 — docs screenshots at 2822d4ab

## Executive summary
- STATUS: DONE. Base dse develop `2822d4ab4666b396d322fd228ab8deab06ee3670` (origin/develop == HEAD after fetch). No commit.
- `npm ci` exit 0; `npm run docs-shots` exit 0 ("all 51 docs image(s) written to docs/Media"; favicon.ico not regenerable by design).
- 3 of 51 images differ byte-wise (the same 3 as the 326bc19c round); 48 byte-identical, including every initiative-tracker*.png/.gif (5 files) and negotiation*.png/.gif (3 files).
- Real changes: 0. Capture noise: 3 (2 unseeded dice rolls, 1 top-left tab-strip pixels).
- SC-733 surfaces: no initiative-tracker image shows a summoner minion or the changed refusal text; all byte-identical to HEAD.
- Decision rule -> no commit: docs/Media and demo-vault/.obsidian/appearance.json restored with git checkout; `git status --porcelain` empty; no leftover processes with cwd in the worktree.
- The committed screenshot set stays valid for 2822d4ab.

## Per changed image (old = HEAD, new = regenerated)
1. rolling-modifiers-open.png (2088x1706): roll "4" (2d10 [3,1], tier 1) -> "15" ([8,7], tier 2); highlighted row differs, layout identical (diff bbox 76,613-2012,1543). Noise (dice).
2. rolling-result-card.png (2088x1300): tier 3 / 17 ([10,7]) -> tier 2 / 14 ([8,6]); highlighted row differs, layout identical. Noise (dice).
3. tutorial-source-mode.png (2240x2168): pixel diff bbox only in top-left tab strip (28,5)-(452,73); body, breadcrumb, code block identical; alpha identical. Noise (tab chrome).
Nothing broken (no blank/cropped/wrong theme/error notice).

## Artifacts
- docs-shots log: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage2-docsshots/docsshots.log ; npm ci log: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage2-docsshots/npmci.log
- Contact sheet (old left, new right; scratch only, not committed since no real change): /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage2-docsshots/contact.png
- Old/new copies of changed images: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage2-docsshots/old/ and /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-restage2-docsshots/new/
