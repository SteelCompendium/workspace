# GH200 r3 implementer report (fix round)

## Executive summary
- DONE_WITH_CONCERNS: MEDIUM-1, LOW-4, LOW-5 fixed. One departure from the brief: blocks are matched by note position, not `blockKey()`.
- Why: with `blockKey()` the bug stays when text is typed above the block while the other mode is hidden (INIT-S08 red).
- Commits on `94292c43` (not pushed): `6e6c61ec` (fix + tests), `a2cf547d` (LOW-5).
- tsc clean; lint 0/1; lint:review 0/42; jest 16595 passed / 2 skipped (+17).
- `main.js` `3e95543042a3794006624b052c80cb7b61f59ba142adfd4b4301f9ce3d9424fb`; `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (unchanged).
- e2e initiative 138/138, minion-pool 44/44, _census 20/20; lifecycle G-S1, G-S2, G-S342 3/3.

## MEDIUM-1
- `syncSameLeaf` (click, and Reset encounter): other live `InitiativeView`s in the same leaf, same note, same block, take the pick and repaint only the open creature (cells + detail row). No `update()`, so quick-add, collapse and Malice log are not touched; no write, no focus, no Notice.
- Seam: none new. The registry is `(cx.host as Partial<ReadingModeBlockHost>).registry`, already public.
- Leaf: `root.closest('.workspace-leaf')`, remembered. An off-screen tracker in either mode is out of the page (probed), so the last-seen leaf is used; one never seen in a leaf is told too.

## Departures from the brief
1. **Block match.** `blockKey()` holds a line number, and a hidden mode's view can hold the note from before the text above the block changed (probed: visible key `::6`, hidden `::4`). Match instead: note path, language, the fence's place among the note's fences of that language, their count, the body (`drawnPosition()` of each host). Twins differ by place; a tracker added above changes the count, so nothing is told.
2. **Picks are handed over, not re-read from the session:** the stale view's `blockKey()` points at the old session slot. The other view gets its picks plus the clicker's (clicker wins); Reset empties them.

## Tests
- Jest (`initiative-selection.test.ts`, 20 -> 37): leaf table 6 rows, block table 5 rows, follows picks / only repaints, unloaded tracker, tracker outside any leaf, Reset; LOW-4: same-named creatures row, merge-on-save case.
- Mutants, each red: sync removed (6), sync on Reset removed (1), creature ordinal dropped (1), replace instead of merge (1), any leaf (3), match by `blockKey()` (3), no place (2), no count (1), no body (1). Source restored byte for byte (`r3-jest-mutants.log`).
- e2e: new INIT-S06 (Reading start), INIT-S07 (Live Preview start), INIT-S08 (line typed above while Reading view is hidden); driver `dse.toggleMode()` runs `markdown:toggle-preview`; ids added to the manifest.
- Red with sync removed: S06 expected Ogre #2 got #1; S07 expected #3 got #2; S08 expected #2 got #1. Red with a `blockKey()` match: S08 (`r3-e2e-red.log`).

## LOW-5
- POOL-E01 presses `init.group.turn` before the double-click and asserts `has_taken_turn: true`. Probed once: the save was not on disk when the modal was up.
- Six stale comments fixed in `pool-open.e2e.ts` and `statblock-link.e2e.ts`.

## Scratch probes (not committed, real Obsidian)
Correct in both starting modes: tall note with the other mode's tracker off screen; tracker in a callout; twin trackers (picks stay separate); a save before the pick.

## Gates
`r3-gates.log`. Full e2e, full lifecycle, shots, freeze, parity not run.

## Limits left
- A Live Preview callout tracker that is out of the page cannot be placed (`drawnPosition()` null), so it is not told. Not probed.
- A pick made in a hover popover reaches no tracker (no leaf).
- A hidden tracker whose block body is older than the visible one's is not told; it relies on Obsidian redrawing it when shown (the save-then-pick probes pass).
- An off-screen tracker never seen in a leaf is told even if it belongs to another pane.

Drive-by fixes: none.

Evidence: `/tmp/claude-1000/s/281410877227/scratchpad/gh200-r1-impl/` — `r3-gates.log`, `r3-jest-mutants.log`, `r3-e2e-red.log`, `r3-probe-1.log` to `r3-probe-8.log`.
