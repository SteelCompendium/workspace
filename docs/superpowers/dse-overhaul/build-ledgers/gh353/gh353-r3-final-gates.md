# gh353 r3 — L1 fix, rebase, final gates

## Summary
- All gates green on `e612bbf1f35cfa93898e1b4632c7c0d11433afb6` (branch `gh353`, two commits on `origin/develop` `9117187e`). Not pushed. develop was still `9117187e` after the run.
- L1 fixed (docs paragraph and engine header comment). CHANGELOG conflict resolved, both entries kept (#353 above #360).
- tsc and tsc e2e ok on both commits; lint 0 errors / 1 warning; lint:review 0 / 42; jest 15971 passed / 2 skipped; build ok.
- full e2e `1038/1045 ok, 0 failed, 7 known-bug, 564/564`; lifecycle 65/65 (21, 16, 9, 4, 7, 4, 4). No reds, no reruns.
- `styles.css` equals baseline `9209e985...`.

## Commits
- `ab6db9160fbf9fc5f7d949bb17605778b8e2e5a7` fix(sync): a finished migration counts already-moved files instead of listing them as having no 7.0.0 counterpart (#353). Source, unit/dom tests, e2e.
- `e612bbf1f35cfa93898e1b4632c7c0d11433afb6` docs: the migration window and note count files already at their 7.0.0 path (#353). Docs and CHANGELOG.

No attribution trailers.

## L1
- `docs/migrating-to-7.md`: "...every file it left alone because it has no 7.0.0 counterpart. Files already at their 7.0.0 path are only counted."
- `src/data/CompendiumMigration.ts` header: "Files with no mapping are left exactly where they are and listed BY PATH. The exception: those already at a 7.0.0 path (`MigrationPlan.alreadyInPlace`) are only counted."

## Tree checks
- Re-order on the old base: `git diff` from the pre-reorder head `ddf3d5e1` to the two-commit head `8435d9c3` was empty; against `ca1fc7f0` it showed only the L1 lines.
- Rebase onto `9117187e`: `git range-diff` shows commit 1 identical (`=`), commit 2 differing only in CHANGELOG context (`gh353-r3-range-diff.txt`).

## Gates (logs here, prefix `gh353-r3-`; load averages at start in `gh353-r3-uptimes.txt`)
| Gate | Result | Start, 1-min load |
|---|---|---|
| commit (a) `tsc`, `tsc -p e2e` | exit 0, exit 0 | 9.07, 7.65 |
| `tsc`, `tsc -p e2e` on head | exit 0, exit 0 | 7.36, 6.65 |
| lint | 0 errors, 1 warning | 6.65 |
| lint:review | 0 errors, 42 warnings | 5.21 |
| jest | 15971 passed / 2 skipped; 348 suites passed + 1 skipped | 4.56 |
| build | exit 0 | 18.59 |
| full e2e | `1038/1045 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, 111 spec files | 22:24:30, 13.16 |
| lifecycle 1/7 | 21/21 | 22:34:36, 7.44 |
| lifecycle 2/7 | 16/16 | 22:37:35, 1.28 |
| lifecycle 3/7 | 9/9 | 22:42:37, 1.34 |
| lifecycle 4/7 | 4/4 (`G-S61` ok) | 22:48:55, 1.96 |
| lifecycle 5/7 | 7/7 | 22:53:48, 2.24 |
| lifecycle 6/7 | 4/4 | 23:41:23, 1.55 |
| lifecycle 7/7 | 4/4 | 23:56:43, 5.54 |

- `main.js` sha256 `c477d2f53798a65dc347787e554c4df3b6800723e166d96dd9f46397aca31ab0`
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`
- The gaps before parts 6 and 7 were waits for the host lock (other efforts' gates).

## Stopped run on the old base (does not count)
A first run on `8435d9c3` (base `484c31e4`) was stopped when the base moved: stage 1 green, full e2e 1038/1045, lifecycle part 1 21/21, part 2 interrupted. I sent SIGTERM to my PIDs 3476176 (script), 3581233 (lock wrapper) and 3581279 (lifecycle node), each with cwd in the worktree; their children exited. Afterwards no process held `/tmp/dse-full-gate.lock`.

## State left
Worktree clean, no processes left running in it, built `main.js` and `styles.css` removed.

## Not verified
- shots, freeze, parity (D5).
- `migrationCensus.test.ts` is opt-in and skipped.
- No run on a real case-insensitive filesystem.
