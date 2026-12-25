# gh368 r1 — implement: a Space press survives a redraw

Read `gh368-brief-common.md`, the ledger `gh368-decisions.md` (D1 to D10 are the spec), then `src/framework/host/pressCarry.ts` and its tests `test/dom/framework/pressCarry.test.ts` in full.

## Task
Make Space on a focused card button count, once, on the same button of the same block, when the card is redrawn between key down and key up. Extend `PressCarry`; reuse `Pressed` and `find`. Keep the mouse path's behaviour byte-for-byte the same in effect: every existing press test passes unmodified.

Suggested shape (yours to improve):
- `watch` also registers a capture `keydown` on the root. Track per D2. Read `down.defaultPrevented` at the RELEASE, not at the capture listener: the control's own handler runs later.
- Share the watcher / timer / drop / attempt machinery of `press` between both kinds instead of copying it. `find` takes "is the release still on this control" as a parameter: the hit test for the mouse, the focus rule (D3) for the key.
- At `keyup` of Space (window, capture): wait one task, as the mouse path does. If the browser sent its own click into a card, stop.
- Focus comes back late: `adoptView.ts` restores it when the section is inserted, `livePreviewFocusCarry.ts` at the next mount. `find` may see the right card before focus is back. D3 accepts focus on `body`, so that must not refuse the click, and must not steal or lose the focus the restore is about to set.
- Deliver with `control.click()` (`detail` 0, does a checkbox's and a summary's own action) unless you measure a reason not to.
- A second Space, or a key repeat on the new button, must not start a second track or give two clicks.

## Measure first, in real Obsidian (before writing the fix)
With the redraw forced while Space is down, using REAL key input (CDP `Input.dispatchKeyEvent`, as the lifecycle and e2e harness do), on `29829577`:
1. Space on a counter's `+`: Reading view, Live Preview, callout, embed. At least 6 presses each. How many are lost?
2. Enter, the same cells. Lost, delivered, or doubled? (D7. If Enter IS lost or doubled, report it; do not fix it without asking.)
3. Where the focus is at key up in each cell, and whether the new button gets it back.
4. Space held long enough for key repeat across the redraw: does the browser click by itself? Does Space reach the editor in Live Preview while focus is off the card (a space typed into the note)? Report that one even though it is not this ticket.
Repeat 1 and 4 with the fix, plus each negative below.

## Tests
- jsdom: one test per rule in D2 to D6, positive and negative: Tab away mid-press, another key, pointer press mid-press, window blur, prevented key down, repeat, modifier, disabled control, other control now in that place, other row, block gone, browser's own click arrives, key up before the card is back, focus on body, focus in another input, plugin unload mid-press.
- Lifecycle G-S342 gets keyboard cells: Reading view and Live Preview with real Space, a redraw forced mid-press, exactly one step; one negative (focus moved to another control before key up: nothing). Prove the positives red with the fix disabled. Update the comments and docs that describe G-S342 where they say mouse only. If the part's runtime becomes a problem, say so.
- Mutation check: break each new rule once, name the test that goes red.

## Docs
`CHANGELOG.md` in the plugin repo (Unreleased), the paragraph "A press across a redraw (#342)" in `.repo-docs/architecture.md`, and any other place that says mouse only. User-facing wording: short, literal. Tag `#368` in comments as the file does for #342.

## Gates
Full battery on the final head, in dse-verify's order: tsc, lint, `lint:review`, jest, lifecycle (all parts), e2e, shots, freeze, parity last. Expected numbers are in the common brief; jest rises by your tests. Commit in coherent steps; do not push.

## Report
`gh368-r1-implement.md` in the ledger dir: summary, measurement tables, the design in a few lines, mutants, gate numbers with log paths, `main.js` and `styles.css` sha256 (and whether `styles.css` equals the base's), what you did not verify.
