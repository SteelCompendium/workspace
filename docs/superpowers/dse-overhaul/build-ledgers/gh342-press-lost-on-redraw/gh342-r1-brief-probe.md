# gh342 r1 — measure, then prototype the fix (design round)

Read `gh342-brief-common.md` and the ledger first, then `../gh251-sidebar-prefs-outside-edit/gh251-r7-gs61.md`. Its scripts are at `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r7-gs61-k4/scripts/`: copy what you reuse into your own scratch folder and never run or change them in place.

## Goal
Decide, on measurements in real Obsidian 1.15.1, the smallest design that satisfies ledger D1 to D3, and hand over a working prototype. Another worker makes it production quality, so tests and docs are not your job.

## Candidate, to confirm or refute
A document-level press tracker (main window and popouts):
- on primary `pointerdown` inside a DSE root, remember the pressed control and enough to identify it again (block identity, control path / role / label);
- if a redraw moved or replaced it before the release, and the browser sent no click, deliver one click to the same control of the same block when it is under the pointer at release.
And separately: hold the view's own debounced write (`ElementView.persistTimer`, `src/framework/view.ts`) while a button is down on a card. Tell me whether this second part earns its place once the first exists, by measurement. It has costs: a long press or a release never seen must not hold a write for ever, and forced flushes (unload, `flushPendingWrite`, plugin off) must stay immediate.

You may propose something better if the measurements say so.

## Questions to answer by measurement
1. For Reading view, hover preview, Live Preview plain fence, Live Preview callout, and an embed: at the redraw, is the pressed node moved or replaced; what events arrive (pointerdown/up, mousedown/up, click), on what target; how long is the card out of the document. The card's shield (`armClickShield`, `src/framework/pipeline.ts`) cancels `pointerdown`, which may suppress the compatibility mouse events: say which release event can be relied on.
2. What happens when the release falls while the card is out of the document or the replacement is not drawn yet. How often is that with real timings, and what closes it.
3. How to tell the same block reliably, including two identical counters in one callout and a block whose neighbours were added or removed above it. `replugRemount.ts`, `viewRegistry.ts`, `livePreviewStateCarry.ts` and `livePreviewFocusCarry.ts` already solve parts of this; reuse before inventing. A wrong-block click is worse than a lost one.
4. What kinds of handler run on a synthetic click. Code that reads `MouseEvent.detail === 0` treats it as a keyboard press (sidebar removal, menus, focus handoff), so `el.click()` is probably wrong. Check menus opened from the click, links, checkboxes, modals, the RecoveriesStrip pips and the Obsidian callout widget (`interactive-child`).
5. Does the browser ever still send its own click after a redraw (common ancestor)? The result must never be two.
6. Does the same loss exist for a keyboard press with Space (keydown, redraw, keyup), and for touch? Measure Space once. Only report it; do not widen the prototype unless it falls out for free.

## Prototype
On a throwaway branch `gh342-r1-proto` in the worktree's plugin dir (leave `gh342-press-lost-on-redraw` at the base when done), committed. Show before and after, with the redraw forced between press and release, at least 20 presses per surface; plus G-S61's own stalled-write case (116 to 123 ms) before and after, 192 trials or more each; plus an unforced run where nothing should change. After every trial check the note's text: right block, right value, each press counted exactly once.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh342-press-lost-on-redraw/gh342-r1-probe.md`: the design you recommend and why, a results table, answers 1 to 6, the edge cases the implementer must test, what you did not verify. Keep the body under 200 lines. Bound the round: about 3 hours of wall clock; if it runs over, report what you have.
