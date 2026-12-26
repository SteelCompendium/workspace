# gh367 r4: fixes for r3's findings

- **Status: DONE.** Branch `gh367` at `c2be4421`, 5 commits on `e55d1239`, develop `53d5ae53`. Clean, not pushed, not rebased.
- **H1, M1, M2, L1 and L2 are fixed.** L2 was real in Obsidian (6 of 6 in Reading view, on an earlier build of this round), so it was fixed too.
- **Real Obsidian, held saves: 0 bad trials in 676** (216 slow saves, 432 of r1's reach plan, 28 for H1). Develop on the same trials: 332 bad.
- **Outside edits, 160 pairs:** 45 keep more clicks than develop, 3 keep fewer. All 3 have one cause (section 3).
- **M2's limits are met:** 9 more source lines than `e55d1239`; the fuzz's "later click into a wrong block" is 11, develop 11.
- **Gates green:** tsc, e2e tsc, lint, `lint:review`, jest 16514 passed / 1 skipped, build, and the five lifecycle scenarios.
- **Veto point:** if lines or blocks are added or removed from outside during a slow save, a card now behaves as on develop and can lose clicks `e55d1239` kept.
- **For the reviewer:** jsdom and the fuzz missed three regressions of mine that only slow saves in Obsidian showed (section 4).

`$W` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r4-fix`, `$R` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r3-review`

## 1. What changed and why

| Commit | What |
|---|---|
| `5d500dbc` | H1: the claim guard for a save that is still running |
| `abd2a0e8` | M1: a card knows every body of the card it took over from (`takenFrom`) |
| `9c14c965` | `G-S367`: two new cells, `twin` (H1) and `again` (M1) |
| `992b3e7b` | M2, L1, L2, the cleanup and its tests |
| `c2be4421` | one more test, one docs sentence |

**M2: option (b), as a rule about place.** The old code found an edit's block by diffing the note. The diff can take a block added above for the neighbour.

- **New rule:** a block's place is its number among the note's fenced blocks (`placeIn`). It counts only while the note's outline is the one the edits began with: the blocks' languages, and the number of lines before each one that are in no block.
- Block bodies may change freely, so other cards' saves do not matter. A plugin that rewrites one line of the frontmatter does not matter either.
- **When the outline differs:** no hand-over, no refused claim, and the pin is the section's own, all as on develop.
- **Rule 9 still holds.** If a card's last save did not land and its place is not certain, its next click is refused, never written into the twin.

**The pin of where the last save landed** (`landedPinHolds`) is used only when all three are true:
- the outline is unchanged;
- the block is still found there;
- the card has not been drawn again somewhere else. This closes L2, two blocks swapped from outside.

Otherwise the section's pin is used, as on develop.

**L1:** a save taken over from another card counts as landed only when it landed in this card's block.

**Size:** `src` is +118 / -109 against `e55d1239`. The whole ticket is +434 / -19 against develop.

## 2. Findings and their proof

| Finding | `e55d1239` | Now | Develop |
|---|---|---|---|
| H1, forced, Reading view | 8 of 10 wrong block | 0 of 10 | 0 of 10 |
| H1, `G-S367` cell `twin` | red | green | |
| M1, r3's 60 trials with saves of 500 and 700 ms | 16 bad | 0 | 50 bad |
| M1, 96 new trials with saves of 400, 600 and 900 ms | not run | 0 | 85 bad |
| M1, `G-S367` cell `again` | red | green | |
| M2, Reading view | neighbour shows the edit, 2 clicks refused, 4 of 4 | both clicks saved, 4 of 4 | both saved |
| M2, Live Preview | refused, 4 of 4 | both saved, 4 of 4 | refused, 4 of 4 |
| L2, swap, two callouts | not run; an earlier r4 build was wrong 3 of 3 (Reading view) and refused 3 of 3 (Live Preview) | right 6 of 6 | right 6 of 6 |
| L2, swap, two plain counters | not run; the same build was wrong 3 of 3 (Reading view) | click refused with the Notice, 6 of 6 | the same |
| L1 | jsdom only | test red without the fix | not affected |

`G-S367` as a whole is red on develop. I read its first five failing cells in the log, not the two new ones, so their develop column is empty.

The new cells use gates and no timers. `twin` also holds what Obsidian read of the note, so the redraw is drawn while the save runs. Without that the cell passed on the broken build.

## 3. Proof on the final head

**Slow saves,** every save held, 17 clicks per trial (`slowall`, r3's plan). Develop and `e55d1239` are r3's runs.

| Save held | Develop, bad trials | `e55d1239` | Now |
|---|---|---|---|
| 60 ms | 9/30 | 0/30 | 0/30 |
| 150 ms | 16/30 | 0/30 | 0/30 |
| 500 ms | 25/30 | 6/30 | 0/30 |
| 700 ms | 25/30 | 10/30 | 0/30 |

**r1's reach plan,** 24 layouts x 6 click patterns, first save held (or the first two):

| Save held | Develop, bad trials (clicks lost) | Now |
|---|---|---|
| 60 ms | 59/144 (105) | 0/144 |
| 150 ms | 55/144 (160) | 0/144 |
| 500 ms | 58/144 (165) | 0/144 |

**Outside edits,** 160 of r1's 456 pairs, chosen at random: the note ends the same in 111, more clicks kept in 45, fewer in 3, the same number in other blocks in 1. A card that disagrees with the note at the end: 15, develop 26.

**Values in a wrong block:** I could check the 97 pairs whose outside edit leaves the blocks where they are. The outside value ended in the next counter in 2 of them, on both builds alike. Both are text typed in Live Preview during the save, r1's limit 1. In the other 63 (deleted, added or swapped blocks) I compared only the totals and the four pairs below.

**The four pairs to look at.** I repeated each 6 times; the result was the same every time.

| Pair | Now | Develop |
|---|---|---|
| Live Preview, three counters, value set back to 5 | 1 click refused, Notice | both kept |
| Reading view, three, value set to 40 | 1 click refused, Notice | both kept |
| Reading view, three, block deleted | 2 clicks refused, Notice | both land in the block that took its place |
| Reading view, three, identical block added above | one click in each of two blocks | both in one |

- **The cause of the first three:** a card that moves writes its edit at once, and that save was held 120 ms here. Obsidian shows the outside change only after it. A click in that time is made on a card that still shows the old number, and is refused. r1 measured the same (8 of its 455 pairs).
- **The fourth is not a loss.** Each click went to the block whose card was under the pointer.

**Other pairs, against develop:**

| Case | Pairs | More kept | Same | Fewer |
|---|---|---|---|---|
| Failed saves | 24 | 10 | 14 | 0 |
| Two panes | 12 | 12 | 0 | 0 |
| Note closed, Source mode, mode switched, plugin off | 96 | 2 | 94 | 0 |
| Keyboard | 6 | 1 | 5 | 0 |

- **Negotiation and montage,** 24 trials: both edits kept in all; develop lost one in all.
- **Edit form,** 18 trials: 16 open with the current number and save, 2 open nothing (r1's follow-up 3).

**Fuzz,** same 3000 seeds per kind; the 2778 with one pane are counted. Trials with:

| | Develop | `e55d1239` | Now |
|---|---|---|---|
| No outside edit: clicks lost | 565 | 28 | 15 |
| No outside edit: later click into a wrong block | 14 | 4 | 2 |
| Outside edits: wrong value or wrong block written | 220 | 137 | 157 |
| Outside edits: a card differs from the note at the end | 370 | 119 | 98 |
| **Outside edits: later click into a wrong block** | **11** | 15 | **11** |
| Failed saves: wrong value written | 67 | 2 | 2 |
| Failed saves: later click into a wrong block | 31 | 6 | 3 |
| Outside edits and failed saves: wrong value or block | 221 | 123 | 142 |
| The same: later click into a wrong block | 30 | 17 | 13 |

- "Wrong value or wrong block written" rose from 137 to 157, because an uncertain place now gets develop's behaviour. It stays below develop's 220.
- One row is above develop: after a failed save, the next click writes more than one step (173 trials, develop 106, `e55d1239` 172). That is rule 8: the card keeps the unsaved clicks and saves them with the next one.

## 4. The untested lines

Every line I broke now turns a test red: 75 breaks in the last full run, plus one line whose test came after it.

**Removed,** because neither a test nor the fuzz told the difference:
- the callout lookup by place in `findOwnFence`, and the strict copy of a landed pin;
- `adoptEdit` in `mount`;
- the `lostEdit` flag and `lastLanded`'s reset;
- the `claiming` and own-host checks, and the pending-write half of the claim guard;
- several connected / known-place checks.

**Kept, now with a test:** the order in `editing`, `dropLostEdit` in `own`, both other `adoptEdit` calls, the ticket in `own`, the settle at a redraw, and the rest of r3's list.

**Three lines I had dropped and put back.** Please look at these first:

| Line | What dropping it did | What found it |
|---|---|---|
| The claim guard for a running save (H1) | clicks lost with every save slow | real Obsidian; the fuzz showed nothing |
| Hand-over only inside one editor or Reading view (`scopeOf`) | the pane's hidden editor took edits from the Reading view | real Obsidian; jsdom had no hidden editor |
| The skip when the section already shows the edit | a new card would wait up to 3 s for a redraw that never comes (#249) | reading the code |

r3 had listed the third as removable. That was wrong.

A fourth slip was in new code: `landedPinHolds` trusted the element of a card that was already gone. The slow saves in Obsidian found it; it is fixed and has a test.

## 5. Gates

| Gate | Result | Run on |
|---|---|---|
| tsc, `tsc -p e2e` | clean | `c2be4421` |
| lint | 0 errors, 1 warning | `c2be4421` |
| `lint:review` | 0 errors, 42 warnings | `c2be4421` |
| jest | 16514 passed, 1 skipped (+30) | `c2be4421` |
| build, `--check-parts` | ok, 7 parts, 67 scenarios | `c2be4421` |
| `G-S367`, `G-S61`, `G-S64`, `G-S83`, `G-S342` | 5/5 | `992b3e7b` |

`main.js` is the same on both commits: sha256 `e64a4393b3c944636b9a2c0c5de1206c9ff75ef38a083da10fdd9316e59ecd49`. `styles.css` is unchanged, `663a73e9...`. All the Obsidian trials in section 3 ran on that `main.js`.

## 6. Docs

- `.repo-docs/architecture.md`: the paragraph now describes the place rule, where a hand-over may go, and what happens after an outside edit.
- CHANGELOG: unchanged; its bullet is still true.

## 7. Not verified

- Full lifecycle, e2e, shots, freeze and parity, as the brief says.
- The other 296 of r1's outside-edit pairs.
- The unforced clicks at normal speed were not rerun on this head (r3 ran them on `e55d1239`).
- L1 in real Obsidian.
- Redraw cost was not measured again. The diff per card is gone, so I expect it to be lower.
- Open modals, undo toasts, hover previews, press carry: only through jest and the lifecycle scenarios above.
- Popouts, touch, mobile, other Obsidian versions.

Drive-by fixes: none. `listFences` (`sidebar/anchor.ts`) takes `null` for "every language" now; its other callers are unchanged.

Follow-ups: none new.

## Artifacts

- Logs in `$R/logs/`: `r4-slow`, `r4-reach`, `r4-out`, `r4-worse` (the four pairs, with timelines), `r4-neg`, `r4-form`, `r4-swap` (the build that got the swap wrong). Plans of the same names in `$R/plans/`.
- Tables: `python3 $W/r4-an.py`, `python3 $W/r4-tab.py s17`. Fuzz data in `$W/fuzz/`.
- Broken lines: `$W/r4-mut.py`, results in `$W/mut17.log`.
- Gates: `$W/gates/` (`c2be4421`), `$W/gates-992b3e7b/` (with the lifecycle run).
- `G-S367` on `e55d1239`, both new cells red: `$W/logs/gs367b-e55.log`.
