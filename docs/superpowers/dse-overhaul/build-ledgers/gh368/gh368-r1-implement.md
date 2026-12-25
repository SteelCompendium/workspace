# gh368 r1 — a Space press survives a redraw

**Executive summary**
- Measured on `29829577` (all tables below), real Obsidian 1.15.1: Space lost 36/36 with the redraw forced; Enter counted once 36/36 (no code for Enter).
- Fix: `PressCarry` now tracks Space too (focus stands in for the hit test). With it: 36/36 counted once; unforced natural timing 0/64 lost (base 37/64).
- Negatives in real Obsidian: 0 clicks in every one. Never two clicks in any trial.
- G-S342 extended (6 keyboard cells); its 4 Space positives are red on base, green with the fix.
- Gate numbers: see "Gates" below.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3`

## Measurements (CDP `Input.dispatchKeyEvent`, real key input)

Every table in this section was measured with builds on base `29829577` (before develop moved to `fa4dc3e2`, #358, which touches none of `pressCarry.ts`, its tests or `visual-harness/`). Not repeated on the new base; the lifecycle G-S342 cells run again in the final battery.

Method: two identical counters; a first Space on card 0's + makes a write whose `writeFile` promise is held; the press under test is Space/Enter on card 0 (the saved card) or card 1 (its twin); the held write is released 15 ms after key down; the key comes up 120 ms after the pressed node has left the page. 6 presses per surface and key, 3 per card. Surfaces: Reading view, Live Preview, callouts in both, embed in both.

| Cell (6 surfaces x 6) | Base | Fix |
|---|---|---|
| Space, lost | 36/36 | 0/36 (36 added clicks, `detail` 0) |
| Enter, lost / doubled | 0 / 0 | 0 / 0 (browser's click at key down) |

Focus at key up, Space (the same in base and fix):

| Pressed | Node | Focus at key up |
|---|---|---|
| the saved card (rv, rv callout: node moved; lp: node replaced) | moved or replaced | on the same button of the card (restored), all 6 surfaces |
| its twin | replaced | `body`, all 6 surfaces; stays on `body` after the press |

Enter: same, except that in `lp` and `lpco` focus was `body` for the saved card too (12/12 presses, base and fix).

Key repeat (8 `autoRepeat` key downs after the redraw, 4 presses per surface):

| | Base | Fix |
|---|---|---|
| saved card (focus restored): counted | 12/12, once, by the browser's own click | 12/12, once, by the browser's click (nothing added) |
| twin (focus on `body`): counted | 0/12 | 12/12, once, added |

Space reaching the editor: no `beforeinput` event and no change to the note's text outside the counter blocks in any trial, base or fix.

Unforced (no held write): Space, then a second Space 150 / 300 / 320 / 340 / 360 / 380 / 400 / 600 ms later, held 90 ms; rv, lp, rvco, lpco, both cards. Base: 37/64 lost. Fix: 0/64 lost, 37 added clicks, 27 by the browser, none doubled. The times were chosen to straddle the 400 ms save; this is not a rate of loss in play.

Negatives with the fix (rv and lp; the step happens after the redraw, before key up), note unchanged and 0 clicks in each: focus to the - button; focus to the other card's +; real Tab; another key (card 0 and card 1); Escape (in lp Obsidian moved focus to `.cm-content`); a real mouse press elsewhere; a window `blur` event (synthetic); focus away and back. Shift pressed during the hold: still counted once.

Logs: `$S/logs/{m1,m4}-{base,fix}.jsonl`, `neg-fix.jsonl`, `nat-{base,fix}.jsonl` (`nat-*-invalid.jsonl` are a broken first run of my probe, which left the write held; ignore). Probe: `$S/scripts/k9d3_scn.mjs`, `k9d3_probe.py`, `k9d3_tab.py`. Probe bundles: `$S/bundle-base` (`main.js` `6ce7fa8b...`, the #342 head), `$S/bundle-fix` (`b93ca344...`, commit `233d2199`; differs from the head in a dead `e !== down` condition and comments).

## Design

- `watch` also takes capture `keydown` on the card root. Tracked: Space, not a repeat, no Ctrl/Alt/Meta, on `button, summary, input[type=checkbox|radio]`; a card nested in another card leaves it to the outer one.
- `press` and `keyPress` each hand a small `Gesture` to one shared `track` (watcher, timer, drop, attempt). `find` takes `aim`: the hit test (moved verbatim into `press`) or the focus rule.
- Release: window `keyup` of Space; `down.defaultPrevented` is read there. One task later, a trusted click in a card ends it.
- Focus rule: at delivery the found control has focus, or `body`/nothing. Also no click if a `focusin` went to anything that is neither the pressed node nor that control; a differently labelled control cancels at once.
- Cancels before release: another key down (modifiers and Space repeats excepted), a second Space (starts over), pointer down, window blur.
- A redraw seen after release is looked at in a task of its own, so `adoptView`'s focus restore runs first. The click is `control.click()`.

## Tests

- jsdom: `test/dom/framework/pressCarry.test.ts`, 88 -> 141 (+53). The 88 existing ones pass unmodified.
- Lifecycle G-S342 (red/green and mutants measured on `29829577`): per mode (rv, lp) Space on the saved card, Space on the twin, and the negative (focus moved to - before key up). On `29829577`'s bundle: FAIL, exactly the 4 Space positives (`0 click(s) reached a card`), everything else passed (`$S/logs/gs342-base.log`). With the fix: 1/1, 16 cells (`$S/logs/gs342-fix.log`). Scenario count stays 66.
- Mutants (25, all red): `$S/logs/mutants.txt`, `mutants2.txt`.

| Mutant | Red test (first) |
|---|---|
| repeat / Ctrl / Alt / Meta / Enter tracked | `not tracked: ...` of that name |
| any element tracked | `not tracked: a text box`, `a control with a role of its own` |
| nested card watched too | `a card nested in a card is watched once` |
| summary / checkbox / radio dropped | `... is clicked by the browser at key up too` of that name |
| `defaultPrevented` ignored | `a key handler of the control ... prevented` |
| focus on another control allowed at delivery | `the pressed node has the focus again, on the other block` (survived the first run; test added) |
| focus history ignored | `moved to the same button of another block and gone again` |
| other-signature focus only remembered; no `focusin` listener | `moved to another button of the card that was then redrawn` |
| other key does not cancel | `Tab during the press` |
| modifiers cancel; any key up releases; any blur cancels | `a modifier key, the key up of another key, or a blur of the button ends nothing` |
| Space repeat cancels | `a key repeat on the new button ... still one click` |
| pointer press / window blur does not cancel | the test of that name |
| click delivered from the observer | `the key comes up before the card is back ... focus restore` |
| click with `detail` 1 | `Reading view ... with detail 0` |
| keyboard never watched | 22 tests |

## Docs

`CHANGELOG.md` (the #342 bullet extended), `.repo-docs/architecture.md` (host table row and "A press across a redraw"), `pressCarry.ts` header, `viewRegistry.ts` comment, lifecycle header and scenario comments.

## Gates

See `gh368-r3-fix.md` (same folder): the final battery runs on the head after the r3 fix round (`c6fbec4b` on `b16117e2`), which adds the three review rulings to this work. Earlier complete battery: `6d4d7263` on `fa4dc3e2`, all green (`$S/gates2/`); on `e7cba191` lifecycle 66/66 and e2e 1040/1047, stopped before shots (`$S/gates3/`).

## Choices the owner may veto

- Focus is never moved by the fix. On the twin case it stays on `body` after the counted press (the redraw dropped it, as before), so a further Space does nothing until the user tabs back.
- A second, non-repeat Space while the first is not released drops the first.
- Shift+Space is carried; the added click has no `shiftKey` (no handler reads it).
- The CHANGELOG bullet of #342 is extended rather than a second one added.

## Not verified

- Window blur by a real window switch (synthetic event only).
- Checkbox, radio and summary in real Obsidian (jsdom only; jsdom does no key activation, so the browser's side of those is from Chromium's behaviour, not measured).
- Hover preview and popout windows with Space; macOS, Windows, mobile; IME; a real OS key repeat (CDP `autoRepeat` only).
- Pinned sidebar card (out of scope).

## Drive-by fixes

None.

## Follow-ups

1. Live Preview: after Enter on a counter's + while that card's save is in flight, focus ends on `body` (12/12 in lp and lp callouts, base and fix); the Space press on the same card gets focus back. Not investigated.
2. A redraw caused by another card's write drops the focus of the card next to it (`body`), with keyboard users having to tab back. Older behaviour, seen in every twin trial.
