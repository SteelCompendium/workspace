# gh342 r1: a press whose card is redrawn between button down and up

- **Recommend the press tracker alone; do not hold the write.** Working prototype: branch `gh342-r1-proto`, head `43ac865c`, base `484c31e4`, +289 lines in 3 files under `src/framework/host/`.
- **Forced redraw inside the press, 9 surfaces x 24 presses: base loses 216/216, prototype 0/216.** Right block, right value, one click each.
- **G-S61's stalled write (116 to 123 ms): base loses 9/192, prototype 0/192.** The redraw fell inside the press 9 times on each. The unchanged G-S61 is green 2/2 on the prototype.
- **Unforced: 0 clicks added in 180 presses.** Over 716 checked presses, none produced two clicks on a button.
- **Holding the debounced write does not earn its place.** At natural timing base loses 69/120, hold alone 5/120, tracker alone 0/120, both 0/120.
- **Two traps the candidate did not foresee.** With identical blocks the pressed node can stay in the page on ANOTHER block. And in Reading view the browser then still sends its own click, on a container outside the cards.
- Not covered: Space (lost, same cause), the pinned sidebar card (lost, same cause). Touch loses nothing and must be left alone.
- One separate, older bug found: a quick click on a card redrawn before its own pending edit was saved overwrites that edit (see Follow-ups).

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r1-probe-p7x`. All runs: Obsidian 1.15.1 (the lifecycle pin), real mouse input through CDP unless stated.

## Recommended design

`PressCarry` (`src/framework/host/pressCarry.ts`), owned by `ViewRegistry`, attached to each card's root in `own()`. No document-level listener is needed, so popouts need no extra wiring.

1. **At a primary mouse press** on an owned card, remember: where the block is drawn (section text, fence lines, body), the pane or embed it is in, the path from the root to the pressed node, the control's tag and `aria-*` / `data-dse-*` / `role` / `href`, and what the card shows. Watch the document for the pressed node being removed.
2. **At `pointerup`**, wait one `setTimeout(0)`. If the browser's own click landed inside a card, stop.
3. **Find the block's card again** among the live registry entries: same note, same pane or embed, visible, and drawn from the same block (question 3).
4. **If nothing was redrawn, stop**: the resolved node is the pressed node and it never left the page. The browser's own answer stands.
5. **If the same control is under the release point**, dispatch one click on the nearest common ancestor of the pressed node's successor and the node under the pointer, as the browser does. Otherwise no click.
6. **If the card is not ready**, retry for at most 500 ms after the release, then give up.

## Results

Lost presses / presses. "Prototype" is `43ac865c`.

| Test | Base | Prototype |
|---|---|---|
| Forced, Reading view: plain / callouts / two identical in one callout | 24/24, 24/24, 24/24 | 0/24, 0/24, 0/24 |
| Forced, Live Preview: plain / callouts / two identical in one callout | 24/24, 24/24, 24/24 | 0/24, 0/24, 0/24 |
| Forced, embed in Reading view / in Live Preview | 24/24, 24/24 | 0/24, 0/24 |
| Forced, hover preview | 24/24 | 0/24 |
| Release aimed at the redraw itself (holds of 16 to 46 ms, 5 surfaces) | 68/80 | 0/80 |
| Note with 63 blocks and 60 callouts, forced (earlier build `7a61c11f`) | 38/40 | 0/40 |
| G-S61's stalled second write | 9/192 | 0/192 |
| Natural timing: press 325 to 440 ms after a click, held 90 ms, 5 surfaces | 69/120 | 0/120 |
| Unforced, 9 surfaces x 20 | 0/180 | 0/180, 0 clicks added |
| Two panes on one note, press in B, save from A (4 mode pairs x 2 blocks) | 8/8 | 0/8 |

- Half of the forced presses are on the card being saved, half on its neighbour. The counters in these notes are identical, and every trial checked the note's values by position, so a click in the wrong block would show.
- Delay from release to the added click: at most 24 ms in the forced runs, 44 ms in any run (earlier build).
- In the natural row, 67 of the prototype's 120 presses needed the tracker.
- Cost per press with 67 live cards: median 0.3 ms, 95th percentile 0.4 ms.

**The hold, natural timing** (120 presses each; variant `$S/hold-variant.patch`, at most 1 s, forced flushes immediate):

| | Base | Hold only | Tracker only | Both |
|---|---|---|---|---|
| Lost | 69 | 5 | 0 | 0 |
| Clicks the tracker had to add | n/a | n/a | 67 | 2 |

The hold makes the tracker's work rarer but recovers nothing more. The 5 it loses are writes already on their way (D1). It would also touch every view's save path.

## Answers

**1. Moved or replaced, which events, how long out of the page.** Writer = block 0; its neighbour = block 1, identical text.

| Surface | Pressed the card being saved | Pressed its identical neighbour |
|---|---|---|
| Reading view, embeds | moved: same button, back in the page; no browser click | pressed node still in the page but on block 2; browser clicks the section container |
| Hover preview (2 blocks) | moved; no browser click | node gone; no click |
| Live Preview, plain and callouts | replaced: node gone; no click | pressed node still in the page but on block 2; no click |
| Two identical counters in one callout | Reading view: moved. Live Preview: replaced | node gone; no click |

- Events seen on every mouse press: `pointerdown`, `pointerup`, and `click` if any. **No `mousedown` or `mouseup` ever arrived** at the window for these buttons, so `pointerup` is the release event to rely on.
- The redraw came a median 14 ms after the write settled (4 to 51).

**2. Release while the card is out of the page.** Never seen. A sampler running between tasks found a button under the pointer at every sample, in the 63-block note too. The removal and re-insertion happen inside one task, so the mouse cannot get in between. The 500 ms retry still matters for one case: a card with an unsaved edit is first redrawn WITHOUT that edit, and the tracker waits for the redraw that shows it.

**3. The same block.** Host position plus `mapLineStrict` is not enough: it names a place, not a block. Asked of live cards, it answered "yes" for a different block after an insertion above and after a swap. The prototype (`ReadingModeBlockHost.isDrawnFrom`) also requires:
- the body to be the one pressed, or the one that card has since written, or else no text outside the block to have changed;
- no block of that type added or removed while an identical one exists.

With that, 16 of 17 before/after pairs in both modes gave the right block or none (`$S/logs/ident.jsonl`). The 17th is a block replaced in place by one with another name: it still answers yes, and the click is refused by the comparison of the card's text (measured as "pressed block renamed"). Use `fenceOnElement`, not `ownFence`, for the position: in a callout `ownFence` is null between the write and its redraw, exactly when this is needed.

**4. Handlers on the added click.** Forced redraw, Reading view and Live Preview, each matching the unforced result: Negotiation options menu (opens and stays), checkbox, its label text, RecoveriesStrip pips, stamina bar modal, turn toggle, Advance round, condition modal, title edit, montage quick button and cell modal, internal link (also Ctrl+click: new tab), pencil form, Collapse. Callouts stay drawn as widgets.
- `el.click()` is wrong: it gives `detail` 0, which `isKeyboardClick` and the stepper read as a keyboard press. The prototype sends a `PointerEvent` `click` with `detail` 1.
- The pencil in Live Preview needed one more step: a freshly drawn card has no hover, so its panel is click-through. The hit test sets `data-dse-chrome-hold` for that one lookup.

**5. Does the browser still click?** Yes, as in table 1: on the common ancestor outside the cards. "A click arrived" must therefore mean "inside a card".

**6. Space and touch.** Space: lost on base in both modes (1 press each). Not widened. Touch: not lost, because the browser picks the tap's target at the end; the tracker ignores everything but `pointerType: 'mouse'`, or a tap would count twice.

## What the implementer must test

- **Order of the added and the native click.** My first version could act from the MutationObserver before the browser's click and doubled presses. Nothing may act before the `setTimeout(0)`.
- Pressed node still connected but on another block (3 identical blocks, press the second, save the first).
- Block identity: every row of `$S/scripts/p7x_ident.mjs`, above all "same name, other values, one added above" and "swapped".
- Outside edit during the press: pressed block renamed, deleted or swapped gives no click; only its value edited gives one click.
- Release on another control, or on the same control of another block: no click.
- Card with an unsaved edit: the click must wait for the redraw that shows it (block pressed 3 times across the redraw).
- Disabled control, right button, `pointercancel`, `contextmenu`, plugin turned off mid-press, release never seen.
- Touch: exactly one click.
- The forced check for #342 (D4): hold the write's promise in `fsPromises.writeFile`, release it 15 ms after `pointerdown`, release the button at 70 ms or later. That lost 24/24 on base on every surface.

Prototype state: tsc 0, eslint on `src/framework` 0, full jest 15958 passed / 2 skipped. Eight more lifecycle scenarios green (G-S1, S6g, S9a, S9b, S57, S62, S63, S64). `test/unit/build/ariaPressedWriters.test.ts` fails if the string `'aria-pressed'` appears in the new file.

## Not verified

- Popouts only with scripted pointer events (right result in both modes), not a real mouse.
- Pen input, macOS, Windows, mobile, any Obsidian but 1.15.1.
- Lists, tabs or other controls beyond question 4; encounter, party, project, hero and skills cards.
- A double-click across a redraw gets its clicks but no `dblclick`.
- Part or full lifecycle, e2e, shots, freeze and parity were not run.
- In an outside edit that inserts or deletes an identical twin, both builds can take the browser's own click on whichever twin Obsidian left there (rv and lp, same result on base). The tracker added no click in those trials.
- The stall is injected, and the natural row chose its press times to straddle the save: 69/120 is not a rate of loss in play.

## Follow-ups

1. **Older bug, not #342:** while one card's save is slow, quick clicks on an identical neighbour can be overwritten. The neighbour is redrawn from the note before its own pending edit is saved, and the next real click writes over that edit. Base and prototype alike: 3 clicks counted as 1 or 2 with the write held 60 to 150 ms. All clicks arrive, so the tracker cannot fix it.
2. Pinned sidebar card: an outside edit during the press loses it (1 of 1 on base and prototype). The tracker only watches registry-owned cards.
3. Space key: the same loss.

Drive-by fixes: none.

## Artifacts

- Code: branch `gh342-r1-proto` in the worktree's plugin dir (`8b0ed14f`, `8325cd5c`, `7a61c11f`, `43ac865c`). Branch `gh342-press-lost-on-redraw` is back at `484c31e4`, tree clean, nothing pushed.
- Bundles: `$S/bundle-base` (same `main.js` hash as gh251 r7's head), `$S/bundle-proto5` (= `43ac865c`), `$S/bundle-hold`, `$S/bundle-holdonly`.
- Trials, one JSON line each, in `$S/logs/`: `forced`, `forced5`, `edge`, `edgeunf5`, `unforced`, `big`, `stall0`, `stall1`, `natural`, `outside`, `outside5`, `elem`, `elem5`, `extra`, `extra5`, `ident` (`.jsonl`). The suffix 5 is the final build. Also `gs61-1.log`, `gs61-2.log`, `gs-more.log`, `jest5.log`.
- Harness: `$S/scripts/p7x_scn.mjs`, `p7x_el.mjs`, `p7x_extra.mjs`, `p7x_ident.mjs`; tables: `p7x_an.py`, `p7x_out.py`, `p7x_tab.py`.
