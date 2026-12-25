# gh342 r4: fix round for HIGH-1, LOW-1, LOW-3

- DONE. Full battery green on the final head (table below).
- Head `cd8548ee` on base develop `bc8497dd` (#334, rebased mid-round), branch `gh342-press-lost-on-redraw`, 11 commits, not pushed.
- HIGH-1 fixed: the reviewer's patch plus two more row keys (`data-captain-for`, `data-dse-focus-at`).
- Red on `79e8ccff`: the new two-pane `G-S342` trials (Grabbed removed from Ogre #2, Reading view and Live Preview) and 5 jest tests.
- LOW-1 and LOW-3 done. jest +20 tests this round; `G-S61` unchanged; no CSS change.
- #334: `underRevealed` leaves a running hold alone (jest); real Obsidian 12/12 one click, one form (base loses 12/12).
- Still confusable (accepted): rows named only by a number with no key, and rows that read and are keyed alike.

## Finding to commit
| Finding | Commit |
|---|---|
| HIGH-1 fix + jest | `afccf333` |
| LOW-1 fix + jest | `f1307fbd` |
| LOW-3 five test rows | `6b62a1e9` |
| HIGH-1 lifecycle trials | `5a2b6da3` |
| `.repo-docs/architecture.md` wording | `633fc9eb` |
| #334 running-hold test and comment | `cd8548ee` |

## Red proofs
- jest, new tests against `79e8ccff`'s `pressCarry.ts`: 5 failed, 65 passed (`$S/jest-red-79e8ccff.log`): Ogre #1/#2, Hero 1/2, same text keyed apart (with and without a pending edit), the detached-node test.
- LOW-1 test before its fix: 1 failed, 70 passed (`$S/jest-red-low1.log`).
- Lifecycle (before the rebase), `79e8ccff` bundle (`main.js` `411b2029...`): `rv` and `lp` two-pane trials FAIL, Grabbed left `[true,false]`, 1 tracker click; the 8 counter trials pass (`$S/lc342-base.log`).
- Each rule broken once, all red (`$S/mutations-high.log`, `$S/mutations-low.log`): every digit masked again; `#` run masked; bare number not masked; row keys not compared; compared only without a pending edit; each of the six key names removed; detached node; modifier keys; `sourcePath`; `under === target`; `written` body; button check at release.
- The five LOW-3 rules were already right in the code; their tests are green on the head and red only by mutation.

## Rebase onto #334
Conflicts in `CHANGELOG.md` and `.repo-docs/architecture.md` only; both sides kept (my bullet first; #334's `adoptView` row, then my `pressCarry` row). `obsidian-lifecycle.mjs` merged by itself. No #334 code touched.

`underRevealed` removes the attribute only when it added it, so a running hold stays and its own listeners still end it. One code comment added. Jest: hold running / no hold; mutations (remove always, never remove, never set) each red (`$S/mutations-chrome.log`).

Real Obsidian, throwaway scenario in a copy of the tree (`$S/probe-tree`), 3 reps each of Reading view and Live Preview, redraw by the card's own save and by a neighbour's (two counters in one callout), pencil pressed with the write released 15 ms after `pointerdown`:
| Build | Press taken out of the page | Added clicks | Forms opened | Holds left |
|---|---|---|---|---|
| head | 12/12 | 1 each | 1 each, on the pressed block | 0 |
| clean `bc8497dd` | 12/12 | 0 | 0 | 0 |

Own save: #334's / `adoptView`'s hold is set 20 to 35 ms after `pointerdown` and ended 8 to 16 ms later by Chromium's `mouseover`, with the button still down; the tracker's own set and remove at the release leave nothing. Neighbour's save: #334 sets no hold. So no real run had a hold still running at the hit test; only jest covers that. Logs: `$S/x342-head.log`, `$S/x342-base.log`.

Alone, once each, on `cd8548ee`: `G-S83`, `G-S342`, `G-S61` all 1/1 (`$S/alone-*.log`).

## Row-key survey (`src/elements/**`, `src/framework/kit/**`, and the negotiation sub-views)
In `ROW_KEY` (names a row or cell):
| Attribute | Where |
|---|---|
| `data-detail-key`, `data-instance-key` | tracker detail row, roster cell (`<creature>-<instance>`) |
| `data-captain-for` (added) | tracker captain badge (creature name) |
| `data-hero`, `data-round` | montage board cells, names, totals, round heads |
| `data-dse-focus-at` (added) | montage name cell and result cells (`<round>:<hero>`); limits modal chips |

Left out:
- Roles and group state, shared by several rows: `data-squad`, `data-squads`, `data-squad-role`, `data-role`, `data-captain`, `data-captain-bonus`.
- A column or slot inside one row, named by the control's label or by position: `data-slot`, `data-col`, `data-value` (track slot), `data-grp`, `data-edge`.
- A value or category, some of which change with the write: `data-kind`, `data-tier`, `data-level`, `data-band`, `data-dse-role`, `data-dse-act`.
- State: `data-state`, `data-pressed`, `data-taken`, `data-selected`, `data-current`, `data-fill`, `data-on`, `data-open`, `data-down`, `data-zone`, `data-temp`, `data-pool`.
- Not on a control's row: `data-field`, `data-code` (hero notices), `data-dse-hero-region` (a region of one card), `data-dse-control` (already in the control's signature).

Repeated rows that carry no key at all, so only the text and the control's label tell them apart:
- Tracker hero rows: "Add Condition" reads the same in every row. Heroes named only by numbers can be confused (accepted gap).
- Tracker enemy groups: `data-detail-key` restarts in each group, so two groups that read alike are indistinguishable.
- Negotiation motivation and pitfall rows: name and reason text.
- Party members: each stepper label carries the member's name.
- Project log, encounter and skills rows: display only.

## Behaviour note
A worded value another pane changes during the press ("Round 2", "3 successes") now refuses the press instead of carrying it. That is D7b (when in doubt, no click).

## Gates on `cd8548ee`
| Gate | Result | Expected |
|---|---|---|
| tsc | clean | clean |
| lint | 0 errors, 1 warning | same |
| `lint:review` | 0 errors, 42 warnings | same |
| jest | 16076 passed, 1 skipped (350 suites + 1 skipped; shots cache present) | 15997/2 + 78 = 16075/2, one moves with the cache |
| build | ok | ok |
| lifecycle (full, host lock) | 66/66 ok, 0 failed | 65 + 1 |
| e2e (full, host lock) | 1038/1045 ok, 0 failed, 7 known-bug, 564/564 pairs | same |
| shots (`DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar) | 656 PNGs, 0 FAIL | 656 |
| freeze | 320/320, baseline file untouched | same |
| parity | 0 gaps, 0 undeclared, 24 declared | same |

- `main.js` sha256 `99f2298206bf7e3a982fba377f234dc5d5e104a6913438906dd23dfc2f967aa6`
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`, the same as a clean `bc8497dd` build (#334's `styles-source.css` change is a comment).
- Load was 14 to 30 (1 min) from tsc to lifecycle; nothing failed, so no rerun.

Logs: `$S/final2/g-*.log`, `g-*.rc`, `g-head.txt`, `g-sha.txt`, `g-load.txt`.
The battery started on the pre-rebase head `d695b006` was stopped after its lifecycle gate (66/66, `$S/final/`); nothing from it is carried over.
`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r4-fix-h6d2`

## Not verified
- Party, encounter, project and hero cards: surveyed by reading the source, no press test on them.
- The montage and captain keys are tested by setting the attribute on a counter card, not on a montage or squad card.
- Hero rows and two creature entries of one name in real Obsidian (jest only here; r3 measured both on the reviewed patch).
- A third two-pane control (action toggle, Add Condition) in real Obsidian.
- LOW-2, #367, #368, the sidebar: out of scope, untouched.
