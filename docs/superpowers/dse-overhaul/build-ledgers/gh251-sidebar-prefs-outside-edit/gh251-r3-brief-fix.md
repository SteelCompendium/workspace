# gh251 r3 — fix round

Common rules: `gh251-brief-common.md`. Spec and rulings: `gh251-decisions.md`. Findings verbatim: `gh251-r2-review.md` (all in this dir).

1. **Rebase first**: `git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop` (expected `480d0381`, #266 landed: `registration.ts`, `integration.md`, new e2e and jest files). In `.repo-docs/integration.md` keep both sides' text. Check e2e ids stay unique.
2. **F1**: add RX1 (red first, record it), then the fix. `gh251-r2-f1-fix.patch` is the reviewer's tested proposal; check it line by line, do not apply it blindly. A changed collapse key must reach the chrome exactly once per refresh, whether or not the view rebuilt itself; an unchanged key must not rebuild the chrome; `prefs:` behaviour stays. Cover montage AND initiative, `collapsed: true` and `collapsible: false`, and that the open window stays open and still saves. Say in the doc comment who calls the finisher and why.
3. **e2e**: one case for a pinned montage with its Log window open when `collapsed: true` arrives (`SIDE-OE17`): folds at once, the window still saves, both the action and the line are in the note.
4. **F2**: add RX2, RX3, RX4 from `gh251-r2-proposed-tests.test.ts.txt`, with the file's RK numbering and style. Re-run mutants M5, M8, M9, M18 (and F1 reverted): each must be red; name the killing test.
5. `.repo-docs/integration.md`: make the sentence at the old line 236 true, and update the test / e2e ids.
6. Do not touch: `printMedia.ts` (ruled keep as is), focus behaviour on fold (ruled no change), #356 (statblock width, filed separately), `registration.ts`, `anchor.ts`, CSS, CHANGELOG.
7. **Gates on the final rebased commit, all of them**: tsc, lint, `lint:review`, jest, build, lifecycle seven parts, full e2e, shots (private HOME with the 1.15.1 asar, as in r1), freeze, parity. Baseline at `480d0381`: jest 15886 / 2 skipped, e2e 1031/1038 with 0 failed and 7 known-bug, 564/564, lifecycle 65/65. Record the commit sha in the gate log folder before the first gate and after the last.

Append progress lines to `gh251-r3-progress.md` in this dir. Report: `gh251-r3-fix.md` in this dir (exec summary of at most 10 lines first).
