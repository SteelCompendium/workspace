# gh370 r4 — fix round, then the full battery

Ledger: `gh370-decisions.md` in this folder, "Owner rulings on r3". Findings: `gh370-r3-review.md`, F1 and F2 (read those two sections in full).

1. On branch `gh370` (head `1742fb23`; rebase onto develop `ebc24649`, see section 6): apply `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r3-rev-k8w/r3-prescribed-fix.patch` and `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r3-rev-k8w/r3-prescribed-tests.patch`. Read them critically first. Test titles: drop the "r3:" prefix.
2. Correct the wording that is now false: the header of `draftBoxes.ts` (lines 8-12, "never later", "No clock is involved"), the row in `.repo-docs/architecture.md:74`, and the test comment that says the same. The rule is: the hand-over ends at once when the card has no place any more (the note left the pane), else at the next timer, which Chromium can hold back until the next frame after a key press or click. Keep it as short as it is now.
3. `G-S370` stays as strict as it is. No sleep, no retry, no changed wait in cell 6.
4. One new commit, subject ending `(#370)`. No attribution trailer.
5. Prove it: `G-S370` alone 10 times on the new head with the machine as idle as you can get it (state the load); report n green of 10. Then the full battery as in r2 (same table), on the final head. Before "the battery is done", check `origin/develop` has not moved.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-r4-fix.md`, 10-line summary, gate table with log paths, both full sha256 of `main.js` and `styles.css`, the 10 `G-S370` runs.

## 6. Rebase onto `ebc24649` (#367, then #200, landed while you worked)
- Conflicts are expected only in the lifecycle files, `pressCarry.test.ts` (#200 edited other parts of it) and the texts with the scenario count: keep both sides. The count is now 68, everywhere it is stated (`grep -rn "67"`), in the commit that adds `G-S370`.
- Any conflict or tsc error in `src/`: stop and return it, do not resolve by judgment.
- After the rebase check that every host member `draftBoxes.ts` reads (`drawnPosition`, `isDrawnFrom`, `renderChildGone`, `lastKnownBody`, `docId`, `registry`, `countByBody`) still means what its header says; list each with one line.
- The 10 `G-S370` runs and the full battery count only on the rebased head. Also run `G-S367` 3 times.
