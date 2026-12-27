# gh378 r4: fixes and full battery

## Summary
- DONE. Head `86eb9129` on base `b3f6e448` (current `origin/develop`), five commits, not pushed, worktree clean.
- M1 is DROPPED (owner's rule): in 1500 fresh seeds one trial (21104) wrote a click into a block it was not made on, where `68b0a51a` does not. No M1 code, tests or `G-S378` (g).
- L2 (three tests), L3 (CHANGELOG) and the comment are done.
- Full battery green on `86eb9129`, one run each.
- #370 check: a typed value on a handed card stays in its own card, on `b3f6e448` and on the head: 8 trials on each build, 16 in all (`draft-probe.jsonl`).
- To drop (b): revert `5d2d67f7` and `de51aa1e`; applies cleanly, the jest file then 18/18.

## Commits
| sha | what | belongs to |
|---|---|---|
| `6ed4588e` | (a) the record counts only on the block it was written on; CHANGELOG #378 "a click changes the card it was made on" | (a) |
| `de51aa1e` | (b) a handed card is drawn again (part-of-note embeds and previews); open form kept; CHANGELOG #376 "both cards keep saving"; "Read-only" comment corrected | (b) |
| `6360b657` | `G-S378` cells a-d, part 1, 69 scenarios | (a) |
| `5d2d67f7` | `G-S378` cells e, f | (b) |
| `86eb9129` | three L2 tests | neither; they pass with (b) reverted |

Two rebases: onto `647e826d` (#181: CHANGELOG), then onto `b3f6e448` (#370: `lifecycle-parts.mjs`, `obsidian-lifecycle.mjs`, count 68 to 69). `src/framework/host` and the jest file are unchanged by both.

## Why M1 was dropped
M1 = r3's patch (draw a handed card again also after the outline changed).

**Seed 5255** (r3's patch alone): two clicks on block #0 written into an identical block #2 added above, inside the debounce. The owner chose to keep M1 with a guard (no redraw on a changed outline while any edit of the note is not on disk). With the guard, asking `editing` including `leaving`, 5255 behaved as the head. Committed as `b434f6a3` with cell (g) (`6a51e533`); (g) was red on the old `src` and 5/5 green.

**Seed 21104** (patch plus guard, 1500 fresh seeds 20001-21500; `traces/trace-final-21104.txt`, `trace-head-21104.txt`): heading embed, three identical callouts, quick clicks, outside edits.

| ms | event |
|---|---|
| 483 | a line is added under the heading from outside |
| 607 | the card on #2 is handed on; M1 draws it again (nothing unsaved, so the guard allows it). `68b0a51a` keeps the old card |
| 780, 1080 | two clicks on the new card, block #2, unsaved |
| 1475 | outside undo of the line; elements shift: that card now stands on #1 |
| 1575 | one click on it, so on the card drawn on #1 |
| 1975 | it is saved into **#2** (7 to 8) |

`68b0a51a` refused that card's writes, so it has no such write. The guard does not reach this: the redraw at 607 happened with nothing unsaved. Both commits were removed (`m1-dropped.diff`).

**What stays open, for the closing comment:** in an embed or preview of one heading, after a line or block is added around the blocks, a card handed to a twin is not drawn again and its later clicks are refused with a Notice (r3: 120 of 560 clicks after the edit; base 108 refused and 40 wrong).

## Fuzz over 1500 fresh seeds, four heading-embed kinds (`range/range-table.txt`)
Final = patch plus guard. "Wrong" = the judge's WRONG, OVER or STRUCT.

| kind | seeds with a wrong write: base / head / final | clicks lost: base / head / final |
|---|---|---|
| waited-for | 77 / 48 / 48 | 1002 / 198 / 198 |
| quick | 82 / 77 / 77 | 482 / 456 / 456 |
| outside edits, waited-for | 89 / 62 / 70 | 1863 / 979 / 660 |
| outside edits, quick | 110 / 105 / 105 | 2142 / 2033 / 1987 |

- 13 seeds had a wrong write final has and head has not. In 12, every write carried clicks of its own block only (`cross.py`: a refused click saved by a later one). In 21104 it did not.
- Head against base: 39 seeds have a wrong write the head has and base has not. All 39 traced: no write on the head carries a click made on another block that base does not also have.
- **Same on base, left alone:** seed 5255 in a whole-note embed (`seed5255-by-mode.txt`).

## L2 tests and their breaks (`logs/mutations-l2.json`)
| test | break | red |
|---|---|---|
| its own write still counts when a line is added while the section is behind | `?? !showsKnown` becomes `?? false` | that test only |
| outside an embed or preview a handed card stays | embed check removed from `movedToTwin` | that test only |
| a handed card with an unsaved click is not drawn again and keeps showing it | `hasPendingEdit` check removed | that test only |

The third asserts no save: with an identical block and an outside edit that click is refused, on `ebc24649` and `68b0a51a` alike.

## #370: a typed value on a handed card (`logs/draft-probe.jsonl`)
Two identical `ds-party` callouts; + on the lower's Victories, 5 typed in its "Victories to award" box, + on the upper's. Obsidian 1.15.1, two trials each.

| shown through, mode | `b3f6e448`: boxes [upper, lower], old card on upper block | head |
|---|---|---|
| heading embed, Reading view | [1, 5], yes (2/2) | [1, 5], no: drawn again (2/2) |
| heading embed, Live Preview | [1, 5], yes (2/2) | [1, 5], no: drawn again (2/2) |
| whole-note embed, Reading view | [1, 5], yes (2/2) | [1, 5], yes (2/2) |
| whole-note embed, Live Preview | [1, 5], yes (2/2) | [1, 5], yes (2/2) |

In every trial the lower card's element went to the upper block, the note changed only in the two `victories:` lines, no Notice.

## Gates on `86eb9129` (`battery/`)
| gate | result |
|---|---|
| tsc, tsc -p e2e | exit 0 |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| build | exit 0; `main.js` `db3bbc20ecd61e6b3df1d8bc0b10b05e6dec86b101e601e77e50b25b93de8f2f` |
| `styles.css` | `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed`, equal to a build of `b3f6e448` (`main.js` there `77f03cff...`) |
| lifecycle (host lock) | 69/69 ok, 0 failed |
| e2e (host lock) | 1064/1070 ok, 0 failed, 6 known-bug, 564/564 pairs |
| shots, strict | 656 PNGs, `shots strict: OK` |
| freeze | 320/320; baseline file untouched |
| jest, shots cache present | 16735 passed, 1 skipped; 357 suites passed, 1 skipped |
| parity | 0 gaps, 0 undeclared, 24 declared |
| `--check-parts` | 7 parts, 69 scenarios |

Lifecycle per part (from the part table; the full run prints no part headers): 23 / 16 / 9 / 4 / 7 / 4 / 6.

After the second rebase, before the battery: `test/dom/framework` 6596 passed (79 suites); `--part=1/7` 23/23, `G-S378` ok.

**Part 1 time:** 5 min 10 s with its build, load under 1.3. Part 7, the longest measured, took 8 min on `ebc24649` (with `G-S378` in it then, higher load); not re-measured. `G-S378` stays in part 1.

**Superseded runs, for the record:** on `8c2acc9b` (base `647e826d`) lifecycle 68/68 (`battery-647/`); the battery was stopped there for the rebase.

## Not verified
- M2 and L1 (#381), L4: untouched by design.
- Popouts, touch, mobile, other Obsidian versions, canvas.
- A heading or block-id HOVER preview on the final (b).
- Lifecycle parts 2 to 7 were run only inside the full run, so their times are unknown.
- (b) reverted was not re-run in real Obsidian on this base (r2 measured it on `ebc24649`: exactly e and f red).

Evidence: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r4/`. No drive-by fixes.

## r5
- **Head `c3bf15d7`**: one docs commit on `86eb9129`, the #376 CHANGELOG bullet only (`git diff 86eb9129 --stat`: `CHANGELOG.md`, 2 insertions, 2 deletions). Not pushed, worktree clean. No gate rerun.
- No test, build or harness file reads `CHANGELOG.md`: `git grep -i changelog` outside `*.md` and `docs/` finds two code comments only (`src/services/CompendiumIndex.ts:238`, `test/dom/authoring/schemaSuggest.test.ts:246`).
- **#370 count:** corrected above to 8 trials on each build, 16 in all, the lines of `draft-probe.jsonl`. The probe was run twice: `draft-probe-run1.jsonl` holds an earlier run of the same 16 with the same box values (it did not record which card ended on the upper block).

### Does reopening the note end the leftover refusals?
Real Obsidian 1.15.1, `86eb9129` bundle (`main.js` `db3bbc20...`), heading embed, two identical plain counters, real mouse. "Reopen" = the host note's tab closed and the note opened in a new one. Each cell is the note's values [upper, lower]; 2 trials each, both the same (`logs/r5-reopen.jsonl`).

| leftover | mode | clicks before the refusal | the refused click | on reopen | clicks after reopening |
|---|---|---|---|---|---|
| line added under the heading | Reading view | 0, 1, 1 saved; line added; 0 saved [7,7] | 0: note [7,7], card showed 8, Notice (2/2) | cards [7,7] | 0 saved [8,7], 1 saved [8,8] (2/2) |
| line added under the heading | Live Preview | the same | the same (2/2) | cards [7,7] | the same (2/2) |
| upper block deleted from outside (lower clicked first) | Reading view | 1, 0 saved [6,6]; upper deleted | 0: note [6], card showed 7, Notice (2/2) | card [6] | 0 saved [7] (2/2) |
| upper block deleted from outside | Live Preview | the same | the same (2/2) | card [6] | the same (2/2) |

- Yes: closing and reopening ends both refusals, 8 of 8 trials.
- The refused click itself is not saved: on reopening the card shows the note's value.
- Not tried: whether anything short of reopening ends them.

