# gh370 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #370)

Worktree `/home/scott/code/steelCompendium/worktrees/gh370`, plugin dir `<worktree>/draw-steel-elements`, branch `gh370`, base develop `beae1017`.
Only the owner posts on GitHub. No AI attribution anywhere (Scott's global rule). Nobody pushes; the dispatcher lands.

## Issue #370, verbatim core
> A number typed into a party or project card is thrown away when another block's save redraws the card. The next click then saves the reset value to the note, with no message.
> **Example** (Live Preview, a counter and a `ds-project` in one callout)
> 1. In the project card type Roll 15 and Points 17.
> 2. Press `+` on the counter. It saves 0.4 s later, and the project card is redrawn with its boxes back at 0.
> 3. Press "Add project roll". The note gets `roll: 0, points: 0`.
> The party card does the same with "Victories to award": type 5, let another pane or a counter in the same callout save, press the award button, and every hero gets 1 instead of 5.
> **Measured** (Obsidian 1.15.1, develop `bc8497dd`): project 6 of 6 wrong rows when the button was pressed 5 to 40 ms after the redraw. The party award was still wrong 1.5 s after it.
> **Expected:** what you typed is still in the box after the redraw.
> Both cards are only available with the `experimental` switch on. Similar for the initiative tracker's quick-add boxes: #232.

No comments on the issue.

## Scott
- Away. Via dispatcher: "Make sensible calls yourself and list each as a veto point in your final report. If the ticket needs a design decision only Scott can make, stop, post the options plus your recommendation on the issue, and report. Never tag, release, publish or deploy. Do not push anything."

## Owner decisions (2026-12-26)
- D1 (what survives): everything the user typed or ticked in these two cards that no write carries: party "Victories to award"; project Roll, Points, Breakthrough, Characteristic, Skill. Steppers are not drafts (they show a note value) and are out.
- D2 (which redraws): any redraw of the same card in the same pane, whoever caused it: another block, another pane, the card's own save, an outside edit. The issue names "another pane", and the plugin cannot tell that from an outside edit. SC-589's older line for the initiative tracker ("does not need to survive a remount") is a "need not", not a ban. (veto point)
- D3 (the card's own buttons): the card also rebuilds itself on its own buttons. A button that USES boxes resets those boxes, as today (Add project roll: Roll, Points, Breakthrough; Roll: Characteristic, Skill; Award: back to 1). A button that does not use them leaves them alone (Log respite, Convert victories no longer wipe them). (veto point)
- D4 (never wrong): a draft may never appear in a different block, in another pane's copy, or after the note was closed or navigated away and back. Where the block cannot be told for certain (identical cards), the boxes start fresh, as on develop.
- D5: no CSS change, freeze baseline must not move. No CHANGELOG, README or docs/ bullet: both cards are deferred behind `experimental`, and those files describe only the shipped set (SC-407, plugin AGENTS.md).
- D6: #232 (initiative quick-add) stays out. The mechanism should be one it could opt in to later, but `src/elements/initiative` is not touched.
- D7: overlap. #367 (worktree gh367) rewrites parts of `ReadingModeBlockHost.ts`, `viewRegistry.ts`, `remountReused.ts`, `pipeline.ts`, `registerFrameworkElements.ts`, `view.ts`, `stepper.ts`, and lifecycle files (`obsidian-lifecycle.mjs`, `.pin.mjs`, `lifecycle-parts.mjs`). Prefer new files plus party/project files; keep any line in those files to the minimum. #379 touches hero / stamina bar only.

## Round log
- r1 (design/probe with prototype, reviewer role, Opus) dispatched 2026-12-26. Issue labelled `in progress`.
- r1 DONE (gh370-r1-probe.md): prototype branch `gh370-r1-proto` head `136a7950` on `beae1017`, 4 files +135/-1. Forced redraws: base loses 36 of 52 cells (3/3 each), prototype 0 of 52. Held press now delivered once with the typed numbers. Owner read the report and the whole diff.
- **D8 (design): r1's `DraftBoxes`** (new `src/framework/host/draftBoxes.ts`, opt-in per view). No clock: a card hands over only while loaded or until the end of the task it unloaded in. Same block by place, or moved and the only one that reads so. No file #367 rewrites is touched.
- D9: "upper of two identical plain cards deleted from outside, the survivor shows the typed number" stays as on develop: Obsidian gives the plugin no event, the two cards read the same, the number is visible. (veto point)
- D10: a number typed in Reading view waits in that mode's hidden card after a switch to Live Preview, also when a save comes in between. Left so: develop does the same without the save. (veto point)
- D11: focus is not kept on a redraw caused by something else: #256. Consequence: a redraw exactly between "1" and "5" leaves "1" where develop left an empty box. Neither is what was meant; the box shows it. (veto point, named in the closing comment)
- Still lost, never wrong (accepted, no tickets): identical cards that cannot be told apart; one edit changing the block and something outside it; block briefly invalid YAML; card opened as source, or scrolled off the page in Live Preview.
- r2 (implementer, Sonnet) dispatched 2026-12-26: squash, tests, `G-S370`, full battery. r3 = independent review by an identity that is neither r1 nor r2.
- 2026-12-26 dispatcher: #379 landed, develop `e79bb5b1`. Baselines there (from the #379 owner): jest 16559 / 1 skipped, lifecycle 66/66, e2e 1055/1061 0 failed 6 known-bug 564/564 (new `STAM-W01`), shots 656, freeze 320/320, parity 0/0/24; `main.js` changed, `styles.css` unchanged. The dse-verify CURRENT entry is `e79bb5b1`: the paste is written against that. Common brief updated; r2 told to rebase before its full battery.
- r2 DONE (gh370-r2-implement.md): head `1742fb23` on `e79bb5b1`, 3 commits, source = r1's prototype. Full battery there, no reruns: jest 16584 / 1 (+25), lifecycle 67/67 (new G-S370, part 1), e2e 1055/1061 0 failed 6 known-bug 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24, `main.js` `91fc4fa1...`, `styles.css` = base. G-S370 red on `beae1017` (points 1 to 5), green 3/3.
- r3 (independent review, fresh Opus identity) dispatched 2026-12-26 on `1742fb23`.
- r3 verdict FIX on `1742fb23` (gh370-r3-review.md). Core held: 46 real presses across the redraw, 46 right rows (develop 8 right, 31 lost, 7 `0/0`); popout, canvas, embeds, hover, sidebar, undo, off/on held; no write nobody pressed for.
- **Owner rulings on r3 (2026-12-26):**
  - F1 (away and back within one frame brings the number back; `G-S370` cell 6 flaky, 4 red of 10) FIX, reviewer's patch. **D8's "no clock" is corrected:** the hand-over ends at once when the card has no place any more, else at the next timer, which can be a frame late. Cell 6 stays as strict as it is, no sleep.
  - F2 (a vault listener left behind at each plugin off/on) FOLD, same patch.
  - F3a (one outside edit changes the upper identical card and a line outside it: the number shows in the lower one) ACCEPT, develop alike. F3b (three identical cards pressed within 150 ms, Reading view: the number shows in another of them, 7 of 30) ACCEPT, no ticket: the cause is `ViewRegistry.claim` putting whole cards in the wrong identical slot, develop alike, and #367 is rewriting that code. D9 widened to "identical cards" in the closing comment. (veto point)
  - F4 (saving one identical card empties the filled one below it) ACCEPT: empty, never wrong.
- r4 (r2 implementer resumed): the patch, header and doc wording, full battery. r5 = scoped check of the delta by a fresh identity (r3 wrote the patch).
- 2026-12-26 dispatcher: #367 landed, develop `fae3f94f`. Baselines there (from the #367 owner): jest 16635 / 1 skipped, lifecycle 67/67 (new `G-S367`, part 7), e2e 1055/1061 0 failed 6 known-bug 564/564, shots 656, freeze 320/320, parity 0/0/24; `main.js` changed, `styles.css` unchanged. dse-verify CURRENT is `fae3f94f`: the paste is written against that. With `G-S370` the lifecycle count is 68.
- Owner: #367 changes the code `draftBoxes.ts` reads (place, last known body, hand-over of cards), so r1's and r3's real-Obsidian results do not carry over by themselves. r4 rebases, then its battery; r5 is widened from the delta to the combination with #367 (the 52 redraw cells, the attacks, `G-S367` + `G-S370`).
- 2026-12-26 dispatcher: #200 landed, develop `ebc24649`. Baselines there (from the #200 owner): jest 16672 / 1 skipped, lifecycle 67/67, e2e 1062/1068 0 failed 6 known-bug 564/564 (7 new), shots 656, freeze 320/320, parity 0/0/24; `main.js` changed, `styles.css` unchanged; it edited other parts of `obsidian-lifecycle.mjs` and `pressCarry.test.ts`. dse-verify CURRENT is `ebc24649`. Briefs updated; r4 told.
- r5 (fresh Opus identity) dispatched 2026-12-26 on `d06b979b` (= the r4 commits on `fae3f94f`), in parallel with r4's battery on `ebc24649`: #200 touches only the initiative tracker's source, so the review of the combination with #367 carries over if `git range-diff` shows the same commits. Owner checks r4's logs.
- r5 verdict LAND on `d06b979b` (gh370-r5-delta.md): on top of #367, 0 of 532 held-save trials put a number in another card or pane, 303 of 308 presses exactly right (develop 238), the 5 misses are D11 typing. r1's 52 cells 0 lost, all attack verdicts as before. The forced F1 case: `1742fb23` 12 of 12 wrong, head 0 of 12.
- **Owner rulings on r5:** L1 (`visual-harness/README.md:141` says part 1 has 21 scenarios, it is 22) FOLD, a doc commit after the battery; no built byte changes, so the battery carries. N1 (neighbour's slow save, then the disk refuses the card's own: boxes empty) and N2 (card in a list item; outside edit right after a neighbour's save) ACCEPT, no ticket: empty, never wrong. N3: D11 is easiest to meet typing at once after "Add project roll" in Live Preview ("22" can leave "2"); goes into the closing comment. F3b is fixed by #367 (0 of 40, was 7 of 40): the closing comment drops it.
- 2026-12-26 dispatcher: #181 landed, develop `647e826d` (stamina bar, hero sheet; no file in common with this branch). Baselines there (from the #181 owner): jest 16685 / 1 skipped (16684 / 2 fresh), lifecycle 67/67, e2e 1064/1070 0 failed 6 known-bug 564/564, shots 656, freeze 320/320, parity 0/0/24; `main.js` and `styles.css` both changed. dse-verify CURRENT is `647e826d`.
- Owner: r4's battery on `b6059852` / `ebc24649` was nearly done (lifecycle, e2e finished). The one that counts runs again in full on `647e826d`, with the README fix in, since lifecycle and e2e are required on what lands. r5's LAND carries if range-diff shows the same commits plus the README line.
- r4 DONE (gh370-r4-fix.md): head `b3f6e448` on `647e826d`, 5 commits. Full battery there, once, no reruns: jest 16712 / 1 (+27), lifecycle 68/68, e2e 1064/1070 0 failed 6 known-bug 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24, `main.js` `77f03cff...`, `styles.css` = base. Second full battery green on `b6059852` / `ebc24649`. G-S370 alone 10/10 there, and 10/10 at load 0.2 to 2.2 on each of two earlier rebased heads.
- Owner checked: range-diff shows the four commits r5's LAND is on unchanged, plus the README count; src files byte-identical to `d06b979b`; every gate log read; develop still `647e826d`. The gap r4 names (a card #367 releases and redraws in the same element starts with fresh boxes) is r5's N1: ACCEPT, no ticket, empty and never wrong.
- **LAND-READY 2026-12-26: head `b3f6e448` on develop `647e826d`.** After landing: put the landed sha into gh370-closing-comment.md (`LANDED_SHA`), post, close #370, remove `in progress` (owner step). Paste: gh370-dse-verify-paste.md.
- 2026-12-26: LANDED, dse `b3f6e448`, workspace merge `6628eb85`. Closing comment posted, #370 closed, `in progress` removed. Paste applied by the dispatcher. Plugin CI run 52020623143 was still to be confirmed by the dispatcher.
