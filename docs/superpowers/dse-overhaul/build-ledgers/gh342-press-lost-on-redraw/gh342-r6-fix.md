# gh342 r6: no carried press on reset boxes

- DONE. Full battery green on the final head.
- Head `29829577` on base develop `2a920d51` (#366, rebased before the battery), branch `gh342-press-lost-on-redraw`, 12 commits, not pushed.
- The r5 patch applied unchanged in code; only its comments were reworded.
- Real Obsidian, counter + project callout, Roll 15 / Points 17: head writes nothing; `cd8548ee` saves `roll: 0, points: 0` (Reading view and Live Preview).
- jest +10 (6 of them fail on `cd8548ee`'s source); each new rule broken once goes red. No CSS change.
- Still confusable: rows named only by a number with no key, and rows that read and are keyed alike.

## Change (`src/framework/host/pressCarry.ts`, the fix commit `29829577`)
`draftsOf`: every `input` and `textarea` outside a `.dse-stepper`, ticked state and value, compared with and without a pending edit. `\p{So}` joins the letter and `#` class.
No card holds a `select`, a `contenteditable` or an Obsidian dropdown (grep of `src/elements`, `src/framework/kit`, `src/drawSteelAdmonition`), so nothing else was added.

Roll bar modifiers are steppers and toggles, so checked with a temporary jsdom test (not committed): banes, edges and characteristic set before a redraw each gave no click (the card's summary words differ); the skill box is an `input` and is compared.

## Red proofs
- jest against `cd8548ee`'s `pressCarry.ts`: 6 failed, 82 passed (`$S/jest-red-cd8548ee.log`): typed award, typed roll and points, ticked box only, ticked box with an edit pending, textarea, "🐉 1" / "🐉 2".
- One click still (green on both): untouched boxes (party, project), a stepper value changed by another pane, pending edit with no box ticked.
- Each rule broken once, all red (`$S/mutations.log`): drafts without a pending edit; drafts with one; ticked state; typed value; textarea; stepper exclusion; `\p{So}`.

## Real Obsidian (before the rebase, `27c1e4ef`)
Throwaway scenario in `$S/probe-tree`: a counter and a project card in one callout, + held, "Add project roll" pressed, write released 15 ms after `pointerdown`; the pressed node left the page in every trial.
| Trial (Reading view and Live Preview alike) | head | `cd8548ee` |
|---|---|---|
| typed 15 / 17 | 0 clicks, no roll row | 1 click, `roll: 0, points: 0` saved |
| boxes untouched | 1 click, 0/0 row (what the button does on empty boxes) | the same |

Logs `$S/x342-head.log`, `$S/x342-base.log`. The typed 15 / 17 are still emptied by the redraw (root cause, filed separately).
Alone, once each: `G-S342`, `G-S61`, `G-S83` all 1/1 (`$S/alone-*.log`).

## Gates on `29829577`
| Gate | Result | Expected |
|---|---|---|
| tsc | clean | clean |
| lint | 0 errors, 1 warning | same |
| `lint:review` | 0 errors, 42 warnings | same |
| jest | 16291 passed, 1 skipped (352 suites + 1 skipped; shots cache present) | 16202/2 + 88 = 16290/2, one moves with the cache |
| build | ok | ok |
| lifecycle (full, host lock) | 66/66 ok, 0 failed | 65 + 1 |
| e2e (full, host lock) | 1039/1046 ok, 0 failed, 7 known-bug, 564/564 pairs | same |
| shots (`DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar) | 656 PNGs, 0 FAIL | 656 |
| freeze | 320/320, baseline file untouched | same |
| parity | 0 gaps, 0 undeclared, 24 declared | same |

- `main.js` sha256 `6ce7fa8bf1bd43fb7783e46324184d105a6cdeded5445f5657d8af301f232bab`
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`, the same as a clean `2a920d51` build.

Logs: `$S/final/g-*.log`, `g-*.rc`, `g-head.txt`, `g-sha.txt`, `g-load.txt`.
`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r6-fix-b3t9`

## Not verified
- The party card in real Obsidian (jsdom only).
- The real-Obsidian callout and the three scenarios alone were run before the rebase onto #366 (Sync and migration code only); the full battery ran after it.
- A box whose typed text happens to equal what a fresh card shows is not told apart (the press then acts on the same value).
