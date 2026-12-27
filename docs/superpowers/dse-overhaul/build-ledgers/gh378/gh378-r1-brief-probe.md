# gh378 r1: confirm the cause, measure the reach, prototype the smallest fix

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/gh378-brief-common.md`, then the ledger `gh378-decisions.md` beside it (issue text, the owner's reading of the cause, decisions D1 to D6). They bind you.

You are a probe with a prototype. The clean version, its tests and the lifecycle scenario come in the next round, by someone else.

## Questions, in this order
1. **Cause.** The owner read it from the code, nobody has run it: a card's `lastWrite` (and maybe `drawn`, `edited`) outlives Obsidian handing the card's element to an identical twin, and `takePinFromSection` prefers it to the section. Confirm or refute with a trace in real Obsidian. A trace of the failing trial exists: `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r3-review/logs/embedsame.jsonl`.
2. **Reach on `fae3f94f`**, at normal save speed, real mouse input, Reading view and Live Preview. For each layout: right / wrong counter / refused with the Notice.
   - embed of the whole note, of one heading, of one block id; hover preview (Reading view and Live Preview); an embed inside an embed. Skip one only if Obsidian does not allow the clicks there, and say so.
   - in each: two identical callouts with one counter; three such callouts; one callout with two identical counters; plain identical counters; a quote or list item if cheap.
   - click orders: the issue's; the same with the upper counter first; both counters brought to the same number in every order, one more click on each.
   - one other element that writes (negotiation or montage), one layout, to show it is not counter-only.
   - controls outside an embed (they were right in r3).
3. **Fix.** Prototype the smallest change that holds. Two shapes to compare, or a better one of yours:
   - (a) at the pin: a card's own record of where it wrote counts only while the card is still drawn on that block (or while the section is behind that write: this is what the record is FOR, SC-584 / SC-594 / SC-607; read those comments before touching the order);
   - (b) at the move: notice that the element now stands on another block than the one the card wrote (even though both read the same) and drop the stale records there, or draw the card again.
   Watch for: a section that is stale right after a click and shows a twin holding the known number; a part of a note, whose text and line numbers are not the note's; outside edits that move, delete or add an identical block between two clicks; the records of `edited` / `undrawn` (#367) going stale the same way.
   Every place that reads `lastWrite`, `drawn`, `lastWriteLine`, `lastLanded` or `edited` is a suspect: list each one, and say whether it can still be wrong after such a move. That includes `winnerLine` in `claim` and the pin of a block edit form (pencil, then Save, on the moved card).
4. **#376.** With your prototype: is it fixed, unchanged or worse? Its steps are in the ledger. Do not add code for it alone. If a few lines more would fix it, say how many and which, and leave them out.
5. **Safety.** With the prototype against `fae3f94f`: outside edits between the clicks (value changed, twin deleted, twin added above, text added above, two callouts swapped), quick clicks inside one debounce, and held saves (150 and 700 ms) in the embed layouts. No case may end with a click in a wrong block or an outside edit undone where the base does not. Run the pin and twin jest suites in `test/dom/framework/` and the shipped scenarios that cover embeds and previews (find them; at least `G-S64`, `G-S92`, `G-S340`, `G-S342`, `G-S367`).

## How
- Scripts and plans: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh367/evidence/` (`r3-scripts/r3_scn.mjs` with surface `rv-embedcall` / `lp-embedcall` and plan `r3-plans/embedsame.json` is the issue's case; `r1_drive.mjs` / `r5_drive.mjs` run a plan). Copy, do not edit in place.
- Work on branch `gh378-r1-proto` in the worktree's plugin dir, commits there, and leave the worktree back on `gh378` at `fae3f94f`, clean.
- Bound: this should be a much smaller round than gh367's. A handful of trials per cell is enough where the result is always the same. If the fix needs more than about 60 source lines, stop and return NEEDS_CONTEXT with the options.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/gh378-r1-probe.md`: summary of at most 10 lines; the event order; reach table base against prototype; the fix with file:line and the rejected shape with its reason; the suspects list; rules the tests must cover; exact steps for the lifecycle scenario `G-S378`; what is not verified; follow-ups. Copy the scripts and plans worth keeping to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/`.
