# gh342 r2: production version of the press tracker

- DONE. Full battery green on the final head (table below).
- Head `79e8ccff` on base develop `e612bbf1` (#353), branch `gh342-press-lost-on-redraw`, 5 commits, not pushed.
- New: `src/framework/host/pressCarry.ts`, `test/dom/framework/pressCarry.test.ts` (58 tests), lifecycle `G-S342` (part 7).
- `G-S342` is red on `9117187e` (6 of 6 positive presses lost) and green on the branch. `G-S61` unchanged, 3/3 green alone.
- No write is delayed. No CSS change. Not covered, as decided: Space, the pinned sidebar card, touch (loses nothing).
- For r3: a browser click that lands anywhere inside a card counts as answered, and D7 was not probed (see "Not verified").

## Files
`src/framework/host/pressCarry.ts` (new), `ReadingModeBlockHost.ts` (`drawnPosition`, `isDrawnFrom`), `viewRegistry.ts`; the test file; `visual-harness/obsidian-lifecycle.mjs`, `lifecycle-parts.mjs`, `visual-harness/README.md`; `CHANGELOG.md` (both Unreleased bullets kept in the rebase), `.repo-docs/architecture.md` (table row + paragraph), `.repo-docs/development.md`, `AGENTS.md`, `CONTRIBUTING.md` (65 to 66).

## Changes against the prototype
- `PROTOTYPE` and `stats` removed.
- The root's `pointerdown` listener goes through `view.registerDomEvent`, so it leaves with the view. The `entry.released` check in `press` was then unreachable and is gone.
- New: a `pointermove` with no primary button down ends a press whose `pointerup` never arrived (the prototype kept its observer until the next press).
- The 500 ms deadline is measured with `win.performance.now()` at the release, not from `event.timeStamp`.
- Comment on nesting: the outer root's click shield stops the press, so only the outermost card tracks it (read from `armClickShield`; no nested-card test).
- Second press while the first waits, throwing click handler, plugin off between release and click: already right, now tested.

## Rule to test (each rule broken once in the source; all went red)
| Rule | Red test(s) |
|---|---|
| mouse only | a press with a finger |
| primary button | a press with the right button |
| disabled at press / now | a press with a disabled button / the button there now is disabled |
| nothing before `setTimeout(0)` | the browser's own click; no click after plugin off |
| browser click counts; only trusted; only on a card | the browser's own click; a script's click; container outside every card |
| nothing redrawn: add nothing | nothing redrawn |
| removal of the node is noticed | Reading view, card moved by its own save |
| released on the same control, same block | another control; same control of another block |
| control signature; card text | a toggle someone else flipped; card shows something else |
| numbers masked / exact with own edit | only the value edited / unsaved edit |
| `isDrawnFrom` used in the look-up | pressed node now draws an identical block; second press |
| same pane; hidden cards; two candidates | two panes; hidden card; two visible cards |
| 500 ms give-up; waiting at all | no card yet at the release; never drawn again |
| one release per press | second press while the first waits |
| `pointercancel`, `contextmenu`, move without button, next press, plugin off | the matching "nothing of a press outlives it" rows |
| move with the button down ends nothing | same name |
| listeners removed; observer disconnected; root listener leaves | the "outlives" rows (12 / 15 red); released card no longer listens |
| chrome panel revealed for the hit test | chrome panel control |
| `detail` 1 | Reading view, moved card |
| `isDrawnFrom`: place / body-or-surroundings / twins added or removed | 11 / 6 / 4 rows of the table test (17 pairs from `p7x_ident`) |

Throwing handler: tested for cleanup; `dispatchEvent` swallows the throw, so no mutation of its own.
Log: `$S/mutations.log` (the first "primary button" line is 0 red; the test was fixed and the last lines show it red).

## Lifecycle proof (`G-S342`)
Real mouse, the save's `writeFile` promise held and released 15 ms after `pointerdown`; the button comes up 120 ms after the pressed node has left the page (fails if it never does). Reading view and Live Preview; a plain counter and twin callouts (press on the saved card and on its twin); one release-on-Decrease negative per mode.
- Head: `G-S342 ok`, 8 trials, each "redrawn inside the press", 6 with one tracker click, 2 with none (`$S/lc342-head.log`).
- Final head `79e8ccff`: `G-S342 ok` inside the full run (`$S/final/g-lifecycle.log`).
- `9117187e` bundle: FAIL, all 6 positives "0 click(s) reached a card" with the value short by one; the 2 negatives passed (`$S/lc342-base.log`).

## Gates on `79e8ccff`
| Gate | Result | Expected |
|---|---|---|
| tsc | clean | clean |
| lint | 0 errors, 1 warning | same |
| `lint:review` | 0 errors, 42 warnings | same |
| jest | 16030 passed, 1 skipped (349 suites + 1 skipped; shots cache present) | 15971/2 + 58 = 16029/2, one moves with the cache |
| build | ok | ok |
| lifecycle (full, host lock) | 66/66 ok, 0 failed | 65 + 1 |
| e2e (full, host lock) | 1038/1045 ok, 0 failed, 7 known-bug, 564/564 pairs | same |
| shots (`DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar) | 656 PNGs, 0 FAIL | 656 |
| freeze | 320/320, baseline file untouched | same |
| parity | 0 gaps, 0 undeclared, 24 declared | same |

- `main.js` sha256 `411b2029f70ed9327c68743872b96d99fb7e077f2dee48d3933581b4c87a0d6e`
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`

Logs: `$S/final/g-*.log`, `g-*.rc`, `g-head.txt`, `g-sha.txt`.
An earlier full battery on the pre-rebase head (`5467b688`, base `9117187e`) was green (lifecycle 66/66, e2e 1038/1045, 656 shots, freeze 320/320, parity 0/0/24) except `tsc`, which failed on two type errors in the new test file (fixed, `test(dom): type the press tracker tests`).
`G-S61` alone, three runs, 1/1 each (pre-rebase head, load 2.0 / 1.1 / 0.5): `$S/lc61-{1,2,3}.log`.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r2-impl-n8w3`

## Numbers for `dse-verify`
jest +58 tests, +1 suite; lifecycle 65 to 66 (part 7 now has 5 scenarios); e2e, shots, freeze, parity unchanged.

## Not verified
- D7 (masked numbers): not attacked. A counter's button label carries its name, so "Goblin 1" and "Goblin 2" counters differ by signature; rows inside one tracker card were not checked.
- A redraw of only part of a card during a press: the browser's click would land inside the card, the tracker treats it as answered and the press stays lost (inferred from the code, not reproduced).
- The look-up's answer is final once a matching card is drawn: if the point does not hit the control at that first look, or old and new card are both on screen, there is no click.
- `G-S342` does not cover embeds, hover previews or popouts (r1 measured the first two on the prototype). No real-Obsidian run of a second press while the first waits, or of nested cards.
- Pen, macOS, Windows, mobile, any Obsidian but 1.15.1 (lifecycle) and 1.14.4 (e2e).

Drive-by fixes: none.
Follow-ups: none new beyond the ledger's.
