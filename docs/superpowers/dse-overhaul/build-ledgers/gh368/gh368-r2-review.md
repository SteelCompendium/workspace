# gh368 r2 — independent review of `e7cba191` (on `b16117e2`)

**Executive summary**
- **Verdict: LAND.** No HIGH. I found no press counted twice and no click on a wrong control, block or pane, in about 500 real-key and real-mouse trials in Obsidian 1.15.1.
- Forced redraw, Space: base lost 24/24 presses the browser did not click itself; with the fix 32/32 counted once (16 of them real X11 key presses with the server's own auto-repeat). Hover preview 12/12, popout 8/8.
- One MEDIUM: collapse headers and tabs still lose the press (Space and mouse) whenever the card is drawn anew, because their `aria-controls` id is new each time. Develop loses them too. A one-line fix is tried and works. Not a blocker; owner's call whether it goes in here.
- Four LOW: a user's open `<details>` ends open instead of closed; Tab within about 10 ms of the key up drops the press; a card collapsed then expanded loses one press; two source clauses no test pins.
- The mouse path is unchanged: 32/32 forced presses, 8/8 negatives, 4/4 stalled-write runs, #342's 88 tests unedited.
- My build is byte-identical to r1's final one. tsc, lint, jest green. r1's final lifecycle is 66/66; its final e2e, shots, freeze, parity were still running.
- r1's follow-up 1 is not about Enter: Space does the same. Follow-up 2 is narrower than stated. Exact steps below.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r2-review-q7w2`. Bundles: `$S/bundle-dse` (head), `$S/bundle-base` (`b16117e2`). Trial logs: `$S/logs/<group>-{dse,base}.jsonl`; probe: `$S/scripts/q7w2_scn.mjs` and `q7w2_groups*.mjs`.

## Findings

### MEDIUM-1. Collapse headers and tabs still lose the press when the card is replaced
`src/framework/host/pressCarry.ts:29` (`SIGNATURE` takes every `aria-*`). `kit/collapsible.ts:72-73` and `kit/tabs.ts:72-73` stamp `aria-controls` with a counter that goes up at every mount, so the same header on the new card never "reads the same" and `find` answers 'no'.
- Scenario: tracker, focus on "Malice log", Space down, the card is replaced (any save in Live Preview, an outside edit in Reading view), Space up: nothing happens.
- Measured, fix bundle: Malice log, montage guide and negotiation "Learn more" lost in both modes with Space (6/6). Mouse on Malice log lost in both modes too (2/2), and on the base. The mouse trials on the other two are not valid (the release point was off the control).
- Develop: the same, for both inputs. Not a regression; it is a #342 rule that leaves #368's "the press counts" untrue for this class of buttons.
- Fix, tried: `/^(aria-(?!controls)|data-dse-|role$|href$)/`. With it Space counted once 6/6 and the mouse on Malice log 2/2; all 141 pressCarry tests stay green. Path, other labels, control id, row and shown text still have to match. Add one jsdom case (new `aria-controls` on the redrawn button: one click).
- Evidence: `headers-{base,dse,sig}.jsonl`, `sig-jest.log`.

### LOW-1. An opened `<details>` is opened again instead of closed
`pressCarry.ts`, `draftsOf` / `shownOn`: nothing compares a `<details>`' `open`. A user's `<details>` in a montage description is open; Space goes down on its summary to close it; the card is replaced (closed, the state is not kept); the added click opens it. The user asked for closed and gets open.
- Measured with a full redraw from outside: open at the end 4/4 with the fix, closed 4/4 on the base (press lost, the redraw closed it). The mouse on develop already does this (4/4).
- Needs user HTML in a writable card and an outside or neighbour's redraw inside the press: the card's own save does not cause it (Reading view had already closed it, Live Preview moves focus to the card root and no click is sent).
- Fix: in `draftsOf` also list `Array.from(root.querySelectorAll('details'), (d) => d.open)`. Then no click. Or leave.
- Evidence: `details-{dse,base}.jsonl`, rows with `redraw: rerender`.

### LOW-2. Tab immediately after the key up can still lose the press
`pressCarry.ts:211-215`: focus is read at delivery, one task after the release, not at the release. Natural save timing, 60 trials: Tab 1 to 12 ms after the key up lost 10/20 (Live Preview 7/10, Reading view 3/10); 16 ms or more, 0/40. Overlapping keys (Tab down before Space up) cancel by design. If the card is missing for longer, the window grows with it (forced 350 ms gap: Tab, a click on text, a palette or another note in the gap all give no click). No natural gap was seen: the card was never out of the page across a task in 24 saves.
- Develop loses it too. No fix needed; a hand does not do this.
- Evidence: `tabgap-dse.jsonl`, `gaptime-dse.jsonl`, `late-dse.jsonl`.

### LOW-3. A card that was collapsed and expanded loses the next such press
`shownOn` reads `textContent`, hidden text included. After Collapse then Expand the summary bar keeps its words; the redrawn card has none, so the texts differ until the deadline. Counter, both inputs: lost in 6 of 8 trials (all but Reading view on the card's own save, where the card is moved, not replaced); 0/8 lost without the collapse. The redraw itself clears it, so one press at most. The cause (the leftover summary text) is my reading of the code, not isolated. #342's rule; base not measured. Follow-up at most.
- Evidence: `expanded-dse.jsonl`.

### LOW-4. Clauses no test pins
All green with the clause removed (`$S/logs/mutants.txt`):
- `pressCarry.ts:214` `|| !n.isConnected`, and `n === target ||`. Each covers for the other in the tests, or no test needs it. Wanted: focus restored to the pressed node, card then drawn anew, nothing focused: one click.
- `:192` `later: false` for the mouse, and `:288` drop before the click (its comment gives the reason; no test has a throwing handler). Both are #342 behaviour.

## Owner's suspicions, answered
| Suspicion | Result |
|---|---|
| Late click after the user moved on | No click after Tab, a click on text, focus on the other card, the palette, another note (both modes, card kept out 350 ms). It does still come after Enter, a letter or a second Space on `body`, after Escape in Reading view, and after a mouse press on another card's + (both presses count, 6 and 6). The press was complete by then; I accept it. |
| On top of the browser's click for a second Space | No. Saved card: two presses, two counts, 6/6 (gaps 0, 60, 250 ms). Twin: the second Space does nothing, focus is on `body`, as on develop. |
| `body` accepted; redraw by another card, outside edit | Click delivered to the right block (a line added above 4/4; the block's value changed 4/4, counted on the new value). Block deleted or renamed: 0/8. Focus afterwards is `body` in both builds. |
| `!n.isConnected` hides a real move | Only if script moved the focus: a key or a pointer already cancels. Not reachable by hand. |
| Mouse path vs the refactor | Rule by rule the same: guards, order, listeners, `detail` 1, 16 ms poll, 500 ms deadline. `acted` is constant false; `later` is false. |
| `later: true` starved by page changes | No. Changes every frame, every timeout and about 13000 per second: the click came right after the card was put back (100 ms) in each, as with the mouse. |

## Real Obsidian, fix vs base
| Probe | Base | Fix |
|---|---|---|
| Space, forced redraw; plain and 4 identical counters in one callout; saved card and twin; CDP keys | lost 16/16 | counted once 16/16 |
| Same, real X11 key held 900 ms, 8 server repeats | saved card counted 8/8 by the browser, twin lost 8/8 | 16/16 once (8 browser, 8 added) |
| Hover preview (real hover) | lost 12/12 | 12/12 once |
| Popout: Space, CDP and real X key | lost 6/8 | 8/8 once |
| Popout: focus to -, Tab first, popout closed with Space down | 0 clicks | 0 clicks, nothing left alive |
| Real X window switch with Space down (popout to main) | 0 | 0 clicks, 4/4 |
| Checkbox, seal, toggle chip, tier row, End round, Collapse, Edit Stamina, turn toggle | lost | once each, right value in the note |
| Task box in a montage description | lost | Reading view 2/2 and Live Preview outside redraw 1/1 once; still lost in Live Preview after the card's own save (focus goes to the card root, both builds) |
| `<details>` summary, closed | lost | Reading view, own save: once. Live Preview, own save: lost, as the task box. Outside redraw 0/2, in a card my setup had just expanded (probably LOW-3) |
| Stamina bar, montage cell, tracker name (own key handler) | acted once at key down | the same, nothing added |
| Two panes: Remove condition while the other pane selects Ogre #2 | 0 clicks | 0 clicks, both still Grabbed |
| Two panes, Malice + in both | one lost | both counted (3) |
| Party award with 3 typed, box reset by the redraw | not run | 0 clicks (box untouched: counted once) |
| Tab, Shift+Tab, Tab and back, Escape, Enter, mouse press, palette, other note, plugin off, plugin off and on | 0 added | 0 added |
| Mouse press on the same + while Space is down; mouse down, Space up, mouse up | one count (the mouse) | the same |
| Shift+Space; Ctrl at the release only | lost | counted once. Ctrl+Space and Alt+Space: not carried, though the browser clicks on them without a redraw (D2) |
| Key up never seen, then Space on another button | only the second press counts | the same |

In a popout Obsidian repeats every key and click event as a synthetic copy in the main window, so the logs show two click records per press. The base does it as well and the value changes once.

Focus ring: on the saved card focus and ring stay on the pressed button and a second Space works at once. On the twin nothing is focused before or after, as on develop.

## Mouse (#342)
32/32 forced presses counted once (Reading view and Live Preview, saved card and twin, plain and callout). Released on -: 0/8 clicks. Stalled write, three presses over a held save: 9 from 5 in 4/4 with the mouse and 4/4 with Space. `test/dom/framework/pressCarry.test.ts`: the only removed lines are two of the header comment.

## Tests
39 mutants of my own; 35 red, 4 green (LOW-4). Every rule of D2 to D6 has at least one red. `G-S342` run by me: green on the head; on the base bundle red with exactly the 4 Space positives.

## Gates
| Gate | Mine, at `e7cba191` | r1 final (`gates3`, same head) |
|---|---|---|
| build | `main.js` `786b508f...`, `styles.css` `9209e985...` | identical |
| tsc, incl. e2e | clean | 0 |
| lint / lint:review | 0 errors 1 warning / 0 errors 42 warnings | 0 / 0 |
| jest | 16383 passed, 4 skipped, 16387 total | 16386 passed, 1 skipped, 16387 total |
| lifecycle | G-S342 only | 66/66, G-S61 ok |
| e2e, shots, freeze, parity | not run | **still running or not started when I finished** |

16387 = 16334 of the base + 53. I did not look up my 3 extra skips; the passed + skipped total matches r1's. On the old base `fa4dc3e2` (`gates2`) r1's e2e was 1039/1046 with 0 failed, freeze 320/320, shots strict OK, parity exit 0. `styles.css` is the same as the base's.

The machine was loaded (15 to 26) for part of my probes.

## r1's follow-ups, reproduced on the base
1. **Focus lost after a second change while the first is being saved, Live Preview.** Not special to Enter: held save, Enter 3/3 and Space 3/3 end on `body`; Reading view 0/6. By hand: note with a counter in Live Preview, Tab to +, press Enter, press it again about 0.4 s later. 2 of 15 unforced tries lost the focus. r1's "Space gets it back" holds only when the redraw falls inside the Space press.
2. **A neighbour's save drops the focus.** Only when Obsidian redraws the neighbour: (a) two identical counters, change the upper one, focus on the lower; (b) any two counters in one callout, either way round. Two different counters outside a callout, or changing the lower twin: focus kept. By hand: Space on + of the first, Tab to the second within 0.4 s, wait: nothing is focused. 2/2 per case, both modes.

## Not verified
- macOS, Windows, mobile, IME (keys on a button do not compose; not tried), screen readers.
- r1's final e2e, shots, freeze and parity.
- Embeds with Space (r1 measured them), the pinned sidebar card, canvas.
- A radio input: the plugin draws none, only buttons with that role.
- Enter in a hover preview.
- A menu that covers the button: I opened one by script but did not confirm it was on screen.

The worktree was only read; it is clean at `e7cba191`.
