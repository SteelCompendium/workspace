# gh367 r9: fix for r8's D1, trials and battery

**Summary**
- DONE. Head `fae3f94fb6f732c118ecb36a106c077df281b0c1` on develop `e79bb5b1`, worktree clean, not pushed.
- D1 fixed, and whether a save was refused is now recorded on the save (`UndrawnWrite.refused`), not on the card's host.
- Trials in real Obsidian clean: no dead card, 0 bad slow saves, failed saves as r8's tried fix.
- One click is still lost in `lp-one` of `r8-disk`, on every build including develop (section "Trials").
- Battery all green, one run each: jest 16635 / 1, lifecycle 67/67, e2e 1055/1061 0 failed, shots 656 strict OK, freeze 320/320, parity 0/0/24.

## Commits on `90fa2702`
| sha | what |
|---|---|
| `0bd5581a` | the specified line (`this.reported &&`), comment, docs sentence, the two `P1` tests |
| `fae3f94f` | `refused` on `UndrawnWrite`, set as each write resolves; `twinBehindLostEdit` and `continueFrom` read it; tests for cases C and D |

## Why the second commit
`reported` belongs to the host: every save of the card and the edit form's Save reset and set it.

- **C:** a save refused after the next one began, and that next one failed by the disk: the flag read "refused", and the card was drawn again from a section behind it. The last clicks were lost.
- **D:** a card that took an edit over never had the flag (the refusal is on the other view). Off the page at the refusal, it kept a stale number until a further click was refused.

## Tests
| Red check | Red tests (of 74 in the file) |
|---|---|
| Both new tests on `0bd5581a` | C shows 5, want 8; D shows 7, want 5 |
| Whole clause removed | 3: F3's two, and D |
| Condition removed (`!this.showsKnown(now)` alone) | 3: `P1`'s two, and C |
| `write.refused` not set for the card's own save | 2: F3's two |
| `write.refused` not set for a taken-over save | 2: F3's refused swap, and D |
| `P1` on `90fa2702` | 2, the card shows 5, want 7 |

Added tests per file, the whole branch against `e79bb5b1` (+76):

| File | Added | Of which r7 and r9 |
|---|---|---|
| `test/dom/framework/edit-follows-block.test.ts` (new file) | 74 | 11 (r7: 7; r9: `P1` 2, C 1, D 1) |
| `test/unit/framework/anchor.test.ts` | 2 | 2 (r7) |
| `test/dom/framework/reading-mode-host-form-pin.test.ts` | 0, one assertion changed | |

## Trials in real Obsidian 1.15.1 (`main.js` `3d8d9b94...`)
| Plan | Trials | Result |
|---|---|---|
| `r8-disk0` (failed save at once) | 16 | 16 right: the note ends at 8 in all four layouts (`90fa2702`: 7 in 15 of 16) |
| `r8-disk` (failed save after 100 ms) | 15 | 12 right (the four Reading view layouts end at 8); `lp-one` 3 of 3 ends at 7 |
| `perm` | 48 | 0 dead cards, 0 stale cards; every trial equal to the `90fa2702` run |
| `slowall`, 500 and 700 ms | 60 | 0 bad, 1020 clicks, no Notice |

- **`lp-one`:** one Live Preview card. It was already replaced when its save failed on the disk, with no later edit, so it is drawn again from the note and that click is gone. develop, `00cb6ec0`, `90fa2702` and r8's tried fix all end at 7 too. The existing test "refused by the disk after the card was replaced, with no later edit" states this behavior. I went on to the battery on that reading.

## Battery on `fae3f94f`
Logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r7-fix/battery2/` (`<gate>.log`, `.rc`, `.meta`). Every rc is 0.

| Gate | Result | Load (1 min) start / end |
|---|---|---|
| tsc | clean | 2.9 / 2.7 |
| tsc -p e2e | clean | 2.7 / 2.7 |
| lint | 0 errors, 1 warning | 2.7 / 2.8 |
| lint:review | 0 errors, 42 warnings | 2.8 / 2.8 |
| jest, no shots cache | 16634 passed, 2 skipped (16636); suites 354 passed, 1 skipped (355) | 2.8 / 15.6 |
| build | ok; `styles.css` identical to a build of `e79bb5b1` | 15.6 / 13.6 |
| lifecycle (full, host lock) | 67/67 ok, 0 failed | 13.6 / 0.5 |
| e2e (full, host lock) | 1055/1061 ok, 0 failed, 6 known-bug, coverage 564/564 | 0.5 / 3.0 |
| shots, strict | 656 PNGs; `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` | 3.0 / 4.4 |
| freeze | 320/320; `visual-harness/freeze/` unchanged against `e79bb5b1` | 4.4 |
| jest, with shots cache | 16635 passed, 1 skipped (16636); suites 354 passed, 1 skipped (355) | 4.4 / 14.4 |
| parity (last) | 0 gaps, 0 undeclared, 24 declared | 14.4 / 13.4 |

- known-bug ids: SC-384, SC-355, SC-647, SC-357, SC-696, SC-703.
- e2e waited for the host lock from 10:37 (other efforts' lifecycle runs) and ran 11:12:56 to 11:21:24.
- Lifecycle per part, from the one full run: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 6/6. Seconds: 176, 298, 371, 284, 376, 285, 388.
- **`G-S367` took 56 s**; part 7's six scenarios 388 s, without a part run's start-up. CI allows that step 15 min.

## sha256
- `main.js`: `3d8d9b94277f6657cc37bc1f11d8e38789f27cf5737c2f1ae38e10ea7a1d2f42` (the trials ran on the same bytes)
- `styles.css`: `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25`

## Not verified
- Cases C and D in real Obsidian; jsdom only.
- A refused edit-form Save after a card save the disk failed: covered by reading, no test.
- `continueFrom` still learns "refused" from the other view's host flag (`from.lastWriteReported`). By reading only, C's order on that view would mark a disk failure as refused; the next click would then be refused with the Notice instead of carrying the clicks. Same as `90fa2702`.
- r3's, r5's and r8's fuzz not rerun. No `obsidian-shots`.
- develop was `e79bb5b1` when checked after the battery.

Drive-by fixes: none. Follow-ups: `aliasAtLine` (r7's report).

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r7-fix/`:
- Red runs: `r9-red.log`, `r9b-red.log`, `r9-mut-*.log`.
- Trials: `trials/logs-r9/`, `trials/plans-r9/`, `trials/scripts/r9_disk.py`, `r9_perm.py`.
- Battery: `battery2/` (`progress.log`, `head.sha256`, `times.py`). The stopped battery on `90fa2702` is in `battery/`.
