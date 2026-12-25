# gh342 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #342, with #365)

Worktree `/home/scott/code/steelCompendium/worktrees/gh342-press-lost-on-redraw`, plugin dir `<worktree>/draw-steel-elements`, branch `gh342-press-lost-on-redraw`, base develop `484c31e4`.
Tracker is GitHub: only the owner posts (`gh issue comment`), no AI attribution anywhere (Scott's global rule). Workers never touch it.

## Issue #342, verbatim core
> A mouse press on a card's button does nothing if the card is redrawn by its own save between button down and button up. No click arrives, so the press is silently lost.
> Pressing `+` or `-` on a counter saves the note 0.4 s after the last press. In a hover preview and in Reading view, Obsidian then redraws the section and the plugin moves the live card into it.
> If the mouse button is down at that moment, the press is lost. The window is about the length of one press (around 0.1 s), once per save.
> Likely cause (not confirmed): Chromium sends `click` only if the element that got the button down is still in place at button up. `adoptView.ts` takes the card out of the document and puts it back, which breaks that.
> Possible fix: Do not move or save a card while a mouse button is down on it. For example, hold the debounced write until the button is released.

Comment 2026-12-25 (Scott's account, written by gh251's owner): in Live Preview with counters in callouts, 19 of 20 presses on `+` lost with the redraw forced between down and up; "in Live Preview the card does not have to be moved for this to happen; there Obsidian replaces it".

## Issue #365, verbatim core
> The lifecycle check `G-S61` can fail when nothing is wrong with the change under test.
> The lost click is a real plugin bug, #342 [...] `G-S61` makes quick clicks, so it hits that window when a write of the note is slow.
> Expected: until #342 is fixed, `G-S61` names a click lost this way and carries on. Any other missing click still fails.

Evidence: `../gh251-sidebar-prefs-outside-edit/gh251-r7-gs61.md` (trace of 124 lost clicks). In those the write had STARTED before the press (settled a median 4.5 ms before it) and the redraw came a median 9.5 ms after the press.

## Scott
- Unavailable this session (via dispatcher): "make sensible calls yourself, record them in the ledger and issue, and flag anything he may want to veto."

## Owner decisions (2026-12-24)
- D1: holding the debounced write while a button is down (the issue's suggestion) is NOT enough alone. In #365's trace the write was already on its way at the press, so there is nothing left to hold; writes by another card, another pane, sync or typing also redraw. The fix must deliver the click when the pressed control was moved or replaced by a redraw.
- D2 (what counts as a click): same control of the same block, still under the pointer at release, primary button. Released elsewhere, control gone, or a different control there now: no click, as the browser does it. A press must NEVER act on a different control or a different block. When in doubt: no click.
- D3: exactly one click per press. Where the browser does send its own click, nothing is added.
- D4: if #342 is truly fixed, #365 is closed by the same fix with G-S61 UNCHANGED in strictness (gh251's "click once more" patch is not taken; it would hide a regression of #342). #342 gets its own check that forces the redraw between down and up.
- D5: no CSS change expected; freeze baseline must not move. User-facing fix, so a CHANGELOG bullet under Unreleased in the plugin's own convention.

## Round log
- r1 (design/probe with prototype, reviewer role, Opus) dispatched 2026-12-24.
- 2026-12-24 dispatcher: #360 landed, develop `9117187e` (statblock labels). Baselines: jest 15963 / 2 skipped, e2e 1038/1045, lifecycle 65/65. Common brief updated. r1 (throwaway prototype) is not interrupted; r2 starts with the rebase, and the full battery runs on the rebased head before land-ready.
- r1 DONE (gh342-r1-probe.md), prototype branch `gh342-r1-proto` head `43ac865c` on `484c31e4`. Owner read the report and the whole diff.
- **D6 (design): the press tracker alone; the debounced write is NOT held.** Forced redraw: base loses 216/216, prototype 0/216; G-S61's stalled write 9/192 vs 0/192; natural timing 69/120 vs 0/120. Hold alone still loses 5/120, and with the tracker it adds nothing while touching every save.
- D7 (numbers masked when the pressed card has no edit of its own pending): kept, because a + in one pane followed by a press in the other loses the press otherwise (8/8 on base). The r3 reviewer must try to make it act on the wrong row (names that differ only by a number, "Goblin 1" / "Goblin 2").
- D8 (scope): mouse only. Touch loses nothing. Space and the pinned sidebar card are out.
- Follow-up rulings: identical neighbour's unsaved clicks overwritten while another card's save is slow -> FILE (loses a value). Space press lost on a redraw -> FILE. Pinned sidebar card: DROP as a ticket, named in the closing comment (experimental, and it needs a change of the note inside the 0.1 s of the press).
- r2 (implementer, Sonnet) dispatched 2026-12-24. r3 = independent review by an identity that is neither r1 nor r2 (r1 designed the code).
- Filed #367 (identical neighbour's clicks overwritten during a slow save) and #368 (Space press lost on a redraw). Both out of scope here. #342 and #365 labelled `in progress`.
- 2026-12-25 dispatcher: #353 landed, develop `e612bbf1` (migration). Baselines: jest 15971 / 2 skipped, e2e 1038/1045, lifecycle 65/65. Common brief updated; r2 told to rebase before its final battery.
- r2 DONE: head `79e8ccff` on `e612bbf1`. jest 16030 / 1 (+58), lifecycle 66/66 (new G-S342), e2e 1038/1045 0 failed, shots 656, freeze 320/320, parity 0/0/24. G-S342 red on `9117187e` (6 of 6 positives lost). G-S61 unchanged, 3/3.
- r3 (reviewer, fresh Opus identity) dispatched 2026-12-25 on `79e8ccff`. Owner decision: the reviewer does not repeat the full lifecycle / e2e / shots / parity (same head, r2's logs are checked); they run again after any code change.
- Closing comments drafted: gh342-closing-comment.md, gh365-closing-comment.md (fill in the sha after landing; re-check every claim against r3 first).
- r3 verdict FIX on `79e8ccff` (gh342-r3-review.md): HIGH-1, the added click removed a condition from the wrong creature when the other pane's selection redrew the tracker mid-press.
- **~~D7 as written (every number masked)~~ superseded by D7b (2026-12-25): only a text run that is nothing but a number may differ (no letter, no `#`), and the row keys around the pressed node must be the same.** Reviewer's patch taken.
- Owner rulings: HIGH-1 FIX. LOW-1 (throws on an already detached node) FOLD. LOW-3 (five test gaps) FOLD. LOW-2 (embed next to a counter in one callout, Live Preview, still lost) DROP as a ticket: safe, same as before, rare; name it in the closing comment. Remaining gap (hero rows named only "1", "2"): ACCEPT, stated in the code comment and flagged on the issue.
- r4 (fix round, r2 implementer resumed) dispatched 2026-12-25. r5 = scoped re-review by a FRESH identity (r3 wrote the patch).
- 2026-12-25 dispatcher: #334 landed, develop `bc8497dd` (SAME AREA: `adoptView.ts` holds, new `livePreviewChromeHold.ts`, pipeline, one CSS comment, G-S83 extended). Baselines: jest 15997 / 2 skipped, e2e 1038/1045, lifecycle 65/65. Owner read the whole src diff. Meeting points with `pressCarry.ts`: (a) `underRevealed` sets and clears `data-dse-chrome-hold` itself, while a real #334 hold may be running on the same root: it must never end or outlive one; (b) `underRevealed` is still needed, #334 only holds for the card's OWN save, a neighbour's redraw has none; (c) a press on the pencil redrawn mid-press must open the form once and leave the hold's own rules intact. Full battery on the rebased head; r5 also covers (a) to (c).
- r4 DONE (gh342-r4-fix.md): head `cd8548ee` on `bc8497dd`. Full battery there: jest 16076 / 1 (+78), lifecycle 66/66, e2e 1038/1045 0 failed, shots 656, freeze 320/320, parity 0/0/24. `main.js` `99f22982...`, `styles.css` unchanged. Two-pane trials red on `79e8ccff`. Pencil press with #334: 12/12 delivered (clean `bc8497dd` loses 12/12).
- r5 (scoped re-review, fresh Opus identity) dispatched 2026-12-25 on `cd8548ee`.
- r5 verdict LAND on `cd8548ee` (returned inline), with one new MEDIUM: the added click can press a button whose typed boxes the redraw has just reset (project: a `roll: 0, points: 0` row is saved, 6/6; party: 1 instead of 5, 12/12). On develop that press writes nothing. HIGH-1 closed: 0 wrong rows in every case. Forced redraws 192/192, stalled write 0/96 (develop 12/96), pencil with #334 24/24.
- **Owner decision: do NOT land `cd8548ee`; take the r5 patch.** Reason: turning a lost press into a wrong write is worse than the bug being fixed, and D2 says in doubt no click. Cost: one more battery. LOW-1 (symbol + number names, "🐉 1") is in the same patch. LOW-2 (the same condition twice on one row) ACCEPT: the two read alike and either removal leaves one fewer.
- Root cause filed as a separate issue (party / project cards lose typed text on a redraw), number in the next line.
- r6 (r2 implementer resumed): patch, two tests, full battery. r7 = delta check by the r3 identity (r5 wrote this patch).
- Filed #370 (party / project cards: a typed number is lost on a redraw).
- 2026-12-25 dispatcher: #366 landed, develop `2a920d51` (Sync / migration). Baselines: jest 16202 / 2 skipped, e2e 1039/1046, 0 failed, 7 known-bug, 564/564, lifecycle 65/65. r6 told to rebase before its battery.
- r6 DONE (gh342-r6-fix.md): head `29829577` on `2a920d51`. Full battery: jest 16291 / 1 (+88), lifecycle 66/66, e2e 1039/1046 0 failed, shots 656, freeze 320/320, parity 0/0/24, `main.js` `6ce7fa8b...`, `styles.css` = base. Typed boxes: 0 clicks (`cd8548ee` saved a 0/0 row).
- r7 (delta check, r3 identity resumed) dispatched 2026-12-25 on `29829577`.
- r7 verdict LAND on `29829577`, no findings. Party typed award in real Obsidian: 0 clicks, nothing written (`cd8548ee` awarded 1 instead of 5, 6/6). Counters 48/48. Safe refusals noted (party with a typed award refuses presses on its other buttons mid-redraw; project's own save in Live Preview): ACCEPT, no ticket, develop loses them too.
- **LAND-READY 2026-12-25: head `29829577` on develop `2a920d51`.** After landing: fill the landed sha into gh342-closing-comment.md and gh365-closing-comment.md, post, close #342 and #365, remove `in progress` (owner's step; the dispatcher reports the sha).
- 2026-12-25: LANDED, dse `29829577`, workspace merge `30719d81`. Comments posted, #342 and #365 closed, `in progress` removed. dse-verify paste: gh342-dse-verify-paste.md (six replacements, uniqueness checked).
