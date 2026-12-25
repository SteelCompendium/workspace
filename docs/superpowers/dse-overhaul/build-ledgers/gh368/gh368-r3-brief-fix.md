# gh368 r3 — fix round on `e7cba191`

The review (`gh368-r2-review.md`) says LAND with small findings. Three go in; the ledger has the rulings and reasons. Everything else in the review is out of scope.

1. **MEDIUM-1, `pressCarry.ts:29`.** `SIGNATURE` must leave out `aria-controls`: `kit/collapsible.ts` and `kit/tabs.ts` give it a new id at every mount, so a collapse header or tab on a card drawn anew never matches. Reviewer's tried form: `/^(aria-(?!controls)|data-dse-|role$|href$)/`. Say why in the comment. jsdom: a redrawn header with a new `aria-controls` gets one click, for Space and for the mouse; a different header or tab in its place still gets none.
2. **LOW-1, but NOT the reviewer's patch.** When the pressed control is a `summary`, its own `<details>`' `open` must be the same on the redrawn card, else no click: closing must not turn into opening. Compare it for the PRESSED summary only. Do not add every `<details>` of the card to `draftsOf`: that would refuse a press on + whenever another `<details>` had been open, which #342 delivers today. If it goes into `signatureOf`, check that the `focusin` rule, which uses it too, still accepts the focus restore. jsdom: (a) open at the press, closed after the redraw: no click, Space and mouse; (b) same state: one click; (c) + pressed while another `<details>` of the card was open and comes back closed: one click.
3. **LOW-4, `:214`.** Remove `n === target ||` if no wanted case needs it (r2's mutant without it stayed green), and pin `!n.isConnected` with a test: focus restored to the pressed node, the card then drawn anew, nothing focused: one click.

Mutants for each new rule; name the red test.

Real Obsidian, real keys, redraw forced, on the new head: Space on "Malice log", the montage guide and the negotiation "Learn more", both modes, 2 each (r2: 0/6 on `e7cba191`), the mouse on "Malice log" 2; a reader's open `<details>` closed with Space across an outside redraw, 2 per mode: ends closed. r2's probes for these: `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r2-review-q7w2/scripts/` (copy into your own folder, do not run or edit in place).

**The battery now running on `e7cba191`:** its results no longer decide anything, since the code changes. Let the e2e run finish (killing it can leave an Obsidian behind), note its summary line, then stop your own script before shots: only your own PID, after checking its cwd. You can edit and run jest meanwhile only if nothing in that run reads what you change; otherwise wait.

Then: check `origin/develop` (`b16117e2` when this was written; rebase if it moved), commit, and run the FULL battery on the final head. Update CHANGELOG / architecture.md only if a sentence is no longer true.

Report: `gh368-r3-fix.md` in the ledger dir, and fill in "Gates" of `gh368-r1-implement.md` with a pointer to it. Same return contract. Do not end your turn before the battery has finished and its numbers are in the report; poll its own files.
