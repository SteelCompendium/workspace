# gh367 r7 — last fixes, then the battery again

Read the last block of `gh367-decisions.md` (rulings on r5) and sections 1 and 3 of `gh367-r5-rereview.md`. Branch `gh367` as you rebased it. Develop has moved to `e79bb5b1`: `git -C <plugin dir> fetch origin` and rebase onto it first (same conflict rules as r6); state the sha and its expected numbers from the `CURRENT` entry of dse-verify in the MAIN checkout.

1. **F1, F2, F3:** apply `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r5-rereview/r5-fix.diff` (against `c2be4421`; paths need `-p1`). Read every line and be able to say why it is right; if you cannot, stop and say so. Keep the comments short and in the file's style.
2. **Guard against an endless move** (owner's addition): when a card moves by `adoptEdit`, the element it left is redrawn. That redraw may take over any other view's edit, but never the same card back. Pass the entry along (`redraw` -> `mount` -> pipeline -> `adoptEdit`), a few lines, no counters or timers.
3. **Tests, each red without its fix:**
   - F1: a note with such a line above each of three counters, a held save, clicks. Count redraws and fail above a small limit, so a regression fails and does not hang jest. One test with the place fix taken out must still end because of the guard alone (break the place fix in the source once to show it; do not ship a switch).
   - The parser line: a backtick line with a second backtick opens no fence, a `~~~` line with a backtick still does, and the block after it is found, for `listFences` and one sidebar caller.
   - F2: `r5-findings.test.ts` of r5, moved into `edit-follows-block.test.ts`. F3: the clicked block removed, an identical one added above, a click after the redraw is saved.
4. **`G-S367`:** one more cell, `inline`: F1's note in Reading view and Live Preview, gates and no timers, with a time limit that reports a frozen page as a FAIL and lets the run go on or exit cleanly. Red on `c2be4421`'s build, green on yours.
5. **Docs:** L-a and L-b in `ReadingModeBlockHost.ts` and `.repo-docs/architecture.md`.
6. **In real Obsidian on your build**, r5's plans `hang`, `hang2`, `shape`, `perm` and r4's `slowall` at 500 and 700 ms (copy the scripts to your own folder). Expected: no freeze, no copied clicks, no dead card, 0 bad slow saves.
7. **Then the full battery of `gh367-r6-brief-battery.md`** on the final head, one run each.

Commit per finding. Report `gh367-r7-fix.md` in the ledger dir: head and base sha, finding-to-test table with the red proof, trial numbers, battery table, `main.js` and `styles.css` sha256, what you did not verify.

**Report in two steps.** End your turn once after step 6 with STATUS: READY_FOR_REVIEW, the head sha and the numbers so far. You will be resumed for step 7 at once; a reviewer reads the delta meanwhile.
