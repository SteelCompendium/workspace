# gh378 r3: independent review

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/gh378-brief-common.md`, the ledger `gh378-decisions.md`, then the reports `gh378-r1-probe.md` and `gh378-r2-implement.md` in the same folder. You wrote none of this change. The head to review is named in the dispatch message; base develop `ebc24649`.

Execute and probe, do not only read. The code writes into users' notes, so a click in the wrong block is the worst outcome, a refused click the second worst.

1. **Diff.** Is every changed line needed, is every comment true, does each rule have a test that goes red when the rule is broken (break them yourself in your own checkout)?
2. **Real Obsidian, fresh trials of your own design**, not only r1's plan. Head against base: embeds of a whole note, a heading, a block id; hover previews; Reading view and Live Preview; two and three identical callouts; two counters in one callout; two different callouts; mixed elements. Click orders that bring the blocks to the same number again and again. Slow (one click a second) and quick clicks, and held saves.
3. **Integrity.** Outside edits between the clicks (value changed, twin deleted, twin added above, text added, swap, undo). Text above and below the block survives. The pencil on a card that has been moved: which block does it open, where does Save write?
4. **The reverse risk.** The records this change ignores or drops exist for SC-584, SC-594, SC-607 and #340: right after a click the section is behind the write. Try to make the change place a second quick click by a stale section. Same for a refusal that was not there before.
5. **jsdom fuzz.** `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh367/evidence/fuzz/r5-fuzz-stray.test.ts` (or `r3-fuzz.test.ts`), base against head, with embed layouts. Clicks in a wrong block must not go up in any kind.
6. **Lifecycle scenario `G-S378`:** red on the base's plugin code, green on the head three times in a row, follows the authoring rules.

Findings by severity with file:line, a failure scenario, what you ran, and a tried fix where you have one. Say which of them the base has too. Separate measured from inferred. Leave the branch and worktree as you found them: work in your own checkout under your scratch folder.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/gh378-r3-review.md`, summary of at most 10 lines first, verdict PASS or FIX. Plans and scripts worth keeping go to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/`.

## Added after r2 (head `68b0a51a`)
r2 changed the prototype in two ways you must attack: (b) `movedToTwin` runs only in an embed or preview of PART of a note (D8), and `handedOn` / `keepFormOpenOn` keep an open block edit form alive (D9).
- **D8:** in whole-note embeds and whole-note hovers a handed card stays. Is any click there refused, misplaced or lost that base saves, or that the wider (b) (`c16fceae`) saved? Include outside edits after the hand-over, a refused click followed by a deletion of the upper block, and embeds in embeds where the outer or inner link has a `#`.
- **D9:** `reusedBlockBody` now sets a flag, although it is documented as read-only. Who calls it? Can the flag be set on a card that is then NOT released, or released for another reason (note closed, plugin off), and leave a form open that has no block? Where does such a form save?
- **Windows:** a stamina, initiative or montage window open on a card that is then handed on, in a heading embed: base against head, what the user sees, whether typed values are lost, and where base would have saved them.
- **Heading hover preview and block id with the final (b):** r2 did not test them. Reading view and Live Preview.
- The cost numbers in r2's report: spot-check one row.
- `if (!hasPendingEdit(this.entry)) this.noteEdited();`: the entry guard was dropped. Any effect in the app (a pinned sidebar card, a nested read-only block, a host with no registry)?
- CHANGELOG bullets: true for a player who reads them literally?
r1's scratch (`/tmp/claude-1000/s/281410877227/scratchpad/gh378-r1-probe7k/`) and `evidence/` hold the drivers and plans; design your own trials as well.
