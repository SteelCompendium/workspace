# gh367 r8 — delta check of the last fix round

You know this code (r3, r4). You did not write this delta: it is r5's patch for F1, F2 and F3, a guard the owner added, and tests, applied by another worker. Read `gh367-r5-rereview.md` section 1, the last blocks of the ledger, and `gh367-r7-fix.md` as far as it exists. The range is in your dispatch message. Review the sha in your own checkout; the branch worktree is running the battery.

1. **F1:** no freeze. Break the place fix alone and the parser line alone: does the guard still end it? Then try to build another endless move: three or four blocks, blocks outside the list in other ways (a fence in a list, an unclosed fence, an HTML comment, `~~~`), two panes, an embed of the same note. Limit every run so that a freeze is reported and not waited for.
2. **The guard:** does it refuse a move that is right? Your slow-save and reach plans, a sample: 0 bad expected.
3. **F2 and F3:** no copied clicks, no dead card. Does the new redraw in `twinBehindLostEdit` ever throw away a card with clicks that could still be saved, or an open window or draft?
4. **Failed saves** (your 24 pairs) and **rule 8:** the next click still saves both changes, also when the card was taken over.
5. **The parser line:** any caller of `iterateFences` (sidebar pins, `findFenceByBody`, writes) that now finds a different block than Obsidian draws?
6. Fuzz, your four kinds plus r5's `STRAY` and outline-keeping kinds, new seeds, develop beside it.
7. New tests red without their fix; the new `G-S367` cell red on `c2be4421`.

Keep it to the delta. No full lifecycle, e2e, shots or parity.
Report: `gh367-r8-delta.md` in the ledger dir. Verdict LAND or FIX, findings by severity with file:line and a run scenario, numbers, what you did not verify.
