# gh367 r1 — root cause, reach, and a prototype fix (design round)

Read `gh367-brief-common.md` and `gh367-decisions.md` first. You design and prove; a different worker writes the production version, another one reviews it. Work on branch `gh367-r1-proto` in the worktree (create it from `gh367`); commit there; leave `gh367` where it is.

## What the owner read in the code (check it, it may be wrong)
- `ReadingModeBlockHost.replaceSource` calls `ViewRegistry.flushPendingWrites` (SC-544), so edits already waiting on OTHER cards are written before the writer's own. That covers clicks made BEFORE the first write starts. Clicks made on card 2 while card 1's `Vault.process` is running are not covered: they wait out their own 400 ms.
- When card 1's write lands, Obsidian redraws the identical neighbour. The old view of card 2 is released, its flush queues a write of the clicked value, and the new view is mounted from the note text without it. A click on the new view before that queued write lands and is redrawn starts from the old number and later writes over it. `claim()` cannot help: card 2 has no ticket for that body.

## 1. Root cause, measured in real Obsidian 1.15.1
Reuse the write-holding method of `gh342-r1-probe.md`. Show the event order for one lost run (who is released, when its flush lands, what the new view was mounted from, what the last write contained), in Reading view and Live Preview.

## 2. Reach (a table: surface x layout, lost / trials, base `5c15674e`)
- Reading view, Live Preview; plain blocks, callouts (separate and shared), an embed.
- Identical counters; two DIFFERENT counters in one callout; a counter next to another persisting element (stamina bar, initiative tracker) in one callout.
- Clicks on card 2 spread over: before the write starts, during it, across the redraw, after it. Write held 0, 60, 150, 500 ms, and longer than the 400 ms debounce. Three cards. Clicks alternating between both cards.
- Bound this: the smallest set that settles the reach. Not a full product.

## 3. Prototype
Pick the smallest design that satisfies D1 and D2, and say why the others lose. Candidates, not a limit:
- (a) the redrawn card is MOUNTED from the released view's unsaved body (hand-over keyed by the block, by position in the note after the write, never by body text alone: the blocks are identical);
- (b) the released/pending view itself is adopted into the new section (the SC-340 path) with its pending edit intact;
- (c) the write queue: a persist while another write of the note is in flight joins that write or goes right after it, plus something for the clicks that fall between.
Answer for the chosen design:
- Which block does a hand-over belong to when twins swap elements (SC-481, SC-537: Obsidian gives the old element of one block to its twin)? Prove clicks never land in the wrong one.
- An outside edit of the note between the click and the redraw (value changed, block deleted, a twin inserted above): same result as develop, or better.
- The same note in two panes; the note closed or switched to Source mode in the window; plugin disabled in the window; the other write FAILS or is refused (Notice).
- If the redrawn card was handed an unsaved value, who writes it, exactly once, and what happens when that write is refused?
- Interplay with `ownWriteAwaitingRedraw` (#249), chrome hold (#334), press carry (#342), form editors' `openAfterPendingWrite` (SC-519), undo toasts (`undoIsStale`), the state and focus carries.
- Elements other than counters (initiative tracker, montage, negotiation, stamina): safe with no per-element code?

## 4. Result
Base against prototype on the reach table (0 lost needed), all negatives, plus a check of clean unforced clicking. jest on the prototype branch: no regressions (list any). No full battery.

## Report
`gh367-r1-probe.md` in the ledger dir. After the summary: event order, reach table, the design with the rejected ones in one line each, the rules an implementer must test (numbered, each one falsifiable), exact method for a lifecycle check that holds the write, prototype branch sha, what you did not verify, follow-ups. Say it plainly if the right answer needs a decision by Scott.
