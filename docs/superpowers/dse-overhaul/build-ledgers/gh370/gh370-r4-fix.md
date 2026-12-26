# gh370 r4 — fix round, three rebases, full battery

## Summary
1. DONE. Head `b3f6e448ae666ea8bc269f80769e4c454e51a7bd` on develop `647e826d` (#181), 5 commits, not pushed. `origin/develop` had not moved after the battery.
2. r3's F1 + F2 patch applied as written; its two tests fail without it and pass with it. Header and `architecture.md` wording corrected.
3. Full battery on the head: 20 of 20 steps exit 0, none rerun. jest 16712 / 1 skipped, lifecycle 68/68, e2e 1064/1070 (0 failed, 6 known-bug, 564/564), shots 656, freeze 320/320, parity 0/0/24.
4. `main.js` `77f03cff20321ea233272cd9e6401d58e079859faf2ed1db4aa6f77281717018`; `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (equal to the base built at `647e826d`).
5. `G-S370`: 10 of 10 green on `b6059852` (`ebc24649`); `G-S367` 3 of 3. No conflict or tsc error in `src/` at any rebase.
6. One gap with #367 (empty boxes, nothing wrong written), same as r5's N1: not changed.

## Commits (base `647e826d`)
| sha | subject |
|---|---|
| `e70e3b90` | fix(party, project): keep what is typed in the boxes when the card is drawn again (#370) |
| `823a6e11` | test(lifecycle): G-S370, typed boxes over a redraw in a real Obsidian; 68 scenarios (#370) |
| `91d582e5` | docs: draftBoxes.ts in the host helper table (#370) |
| `d2d175f6` | fix(party, project): a card that is gone hands nothing over and leaves no vault listener (#370) |
| `b3f6e448` | docs: part 1 of the lifecycle gate has 22 scenarios (#370) |

No attribution line in any of them.

## The fix
- Source and tests: r3's two patches. Test titles lost the "r3:" prefix.
- Wording: `draftBoxes.ts` header and the `holders` comment, the `architecture.md` row, one jest test title ("a card built after a timer has run since ...").
- Tests without the source patch: 2 failed of 244 (the two new ones). With it: 244 passed.
- Mutations of the two changed lines (4 jest files, `mutate4.log`): never let go after the timer 2 red; always at once 8 red; no at-once branch 1 red (the pane test); no registry check 1 red (the listener test).
- `G-S370` cell 6 is unchanged.

## Gates on `b3f6e448` (base `647e826d`)
Logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r4-fix-7q2/bat-647/<name>.log` and `.exit`; end times in `status.txt`. Every log is headed with the sha.

| gate | result | log |
|---|---|---|
| tsc (incl. `-p e2e`) | clean | `tsc` |
| lint | 0 errors, 1 warning | `lint` |
| lint:review | 0 errors, 42 warnings | `lintreview` |
| base build at `647e826d` | `main.js` `dcd36e6110c861ea62e56945f3b97bcd93602f9818d1a517ea6410836aac38ea`; `styles.css` `264d5aa6...` | `basebuild` |
| build, sha256 | the two in the summary | `build`, `sha` |
| `--check-parts` | 7 parts, 68 scenarios | `checkparts` |
| lifecycle, 7 parts, each behind the lock | 22/22, 16/16, 9/9, 4/4, 7/7, 4/4, 6/6 = **68/68** | `lifecycle1`..`lifecycle7` |
| e2e (behind the lock) | `1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs` | `e2e` |
| shots, strict | 656 PNGs, `shots strict: OK` | `shots` |
| freeze | 320/320 | `freeze` |
| jest (no root `main.js` / `styles.css`; shots cache present) | 356 suites passed + 1 skipped; 16712 passed / 1 skipped (16685 + 27) | `jest` |
| parity | 0 gaps, 0 undeclared warnings, 24 declared deferrals | `parity` |
| `git status --short` | empty | `gitstatus` |

Highest 1-minute load seen in these logs: 14.4. Built `main.js` / `styles.css` removed from the plugin root afterwards.

### Second pass, on `b6059852` (base `ebc24649`), `.../bat-ebc/`
21 of 21 exit 0 (it includes one `G-S367` run): jest 16699 / 1, lifecycle 68/68, e2e 1062/1068 (0 failed, 6 known-bug), shots strict OK, freeze 320/320, parity 0/0/24, `main.js` `25e449de698d6774f98553485d0a59e2d84c4139594f3f39c8b5b67a7f8e4f89`, `styles.css` `9c205eba...`.

## `G-S370`, 10 runs on `b6059852` (base `ebc24649`)
Logs `.../gh370-r4-fix-7q2/idle-s370-run01.log` to `run10.log`. Load is 1 / 5 / 15 minutes at the start of the run. The machine had been saturated (load 30 to 44, other sessions) just before, so the long averages are high.

| run | result | load at start |
|---|---|---|
| 01 | green | 7.29 / 23.19 / 29.27 |
| 02 | green | 4.63 / 20.02 / 27.87 |
| 03 | green | 7.95 / 18.37 / 26.85 |
| 04 | green | 6.97 / 14.60 / 24.32 |
| 05 | green | 4.68 / 12.80 / 23.20 |
| 06 | green | 4.06 / 11.42 / 22.18 |
| 07 | green | 4.00 / 10.36 / 21.26 |
| 08 | green | 3.96 / 9.40 / 20.36 |
| 09 | green | 3.65 / 8.44 / 19.41 |
| 10 | green | 3.61 / 7.66 / 18.56 |

`G-S367`: 3 of 3 green on the same sha, at 1-minute load 4.4, 4.3 (`idle-s367-run1.log`, `run2.log`) and 29.6 (`bat-ebc/s367-run3.log`).

Quieter sets on earlier heads, same fix and same scenario:
- `b9e55127` (base `e79bb5b1`): 10 of 10, 1-minute load 0.20 to 1.16 (`s370-run01.log` to `run10.log`).
- `d06b979b` (base `fae3f94f`): 10 of 10, 1-minute load 0.58 to 2.16 (`fae-s370-run*.log`); `G-S367` 3 of 3 (`fae-s367-run*.log`).

## Rebases
`e79bb5b1` -> `fae3f94f` (#367) -> `ebc24649` (#200) -> `647e826d` (#181).
- Conflicts only at the first: `obsidian-lifecycle.mjs` (header, fixtures and scenario blocks) and `visual-harness/README.md`. Both sides kept; `git diff fae3f94f` of the harness then held only our additions. The later two applied cleanly, `pressCarry.test.ts` included.
- Counts are 68 everywhere they are stated. The two "66/67 scenarios in all" header lines of #342 and #367 are history and stay.
- r2 had missed "(66/66 for a full run)" further along the long README line; #367 rewrote that line, and it now says 68/68.
- Not changed: the measured seconds in the `lifecycle-parts.mjs` comment (part 1 "183", from before `G-S370`).

## Host members `draftBoxes.ts` reads, after #367
Function bodies compared between `e79bb5b1` and `fae3f94f`; #200 and #181 touch nothing in `src/framework/host`.

| member | still means what the header says |
|---|---|
| `drawnPosition` | yes, unchanged: the section and the fence on the element, or null |
| `isDrawnFrom` | yes, unchanged |
| `renderChildGone` | unchanged: the current render child has unloaded. `registry.release` alone does not set it (see below) |
| `lastKnownBody` | getter unchanged; the value can now be a body taken over from another card's unsaved edit, and goes back on a failed write. Still "what this card wrote or is writing" |
| `docId` | yes, unchanged |
| `registry` | yes: the same `Component` with `_loaded`; it gained `redraw`, `adoptEdit`, `takeOverEdit` |
| `countByBody` | yes, unchanged (also `normalizeBody`, `sourcePath`, `containerEl`) |

### The gap (same as r5's N1)
#367 can release a card and draw a new one in the SAME element (`registry.release` then `registry.redraw`: `leaveTwin`, `dropLostEdit`, the reconcile pass). The old host's render child is still loaded, so the "old card still stands on the block" line takes the new card for a second copy, and the typed boxes start fresh.
- Measured in jest only, by calling `release` + `redraw` by hand (`zzgh370probe.test.ts.kept`, `probe.log`): fresh boxes; a Live Preview redraw as the control keeps all five. The probe file was removed from the worktree.
- r5 met it in real Obsidian after a disk failure (4 of 4 at 150 ms). Nothing wrong is written.

## Gate runs that were stopped
The batteries on `e79bb5b1` (after `b9e55127`) and `fae3f94f` were stopped by their own PIDs when develop moved; neither had a failure (lifecycle parts passed: 1 and 2 on `e79bb5b1`, 1 on `fae3f94f`).

## Not verified
Popout, mobile, hover, embeds and sidebar (r1, r3, r5 covered them); GitHub CI; `G-S370` red on a `647e826d` bundle (red was shown on `beae1017` in r2 and on `e79bb5b1` in r3); the lifecycle as one invocation (7 parts, as CI runs it).

Drive-by fixes: none.
Follow-ups: the gap above, if the owner wants it (r5 proposes noting the release in `DraftBoxes`); #256 (focus).
