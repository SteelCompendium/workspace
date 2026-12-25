# gh353 r1 — implementation report

## Executive summary
- Status: DONE. Head `ca1fc7f01175344f17c50e35579a9e1b877d7b06` on branch `gh353` (4 commits on `484c31e4`; develop had not moved). Not pushed.
- A finished stopped migration now counts the moved files as "already at their 7.0.0 path" (preview, summary, report note, `describePlan`) instead of listing them as having no counterpart. D1 to D5 followed.
- Green: tsc, tsc e2e, lint (0 errors, 1 warning), lint:review (0 errors, 42 warnings), jest 15966 passed / 2 skipped, build, the two migration e2e specs 33/33. `styles.css` equals the baseline.
- Red-first: unit/dom 8 failed on the old source; SYNC-M18 failed on the old source.
- Not run: full e2e, lifecycle, shots/freeze/parity, the opt-in migration census.

## Commits
- `61cf26a4` fix(sync): a finished migration counts already-moved files instead of listing them as having no 7.0.0 counterpart (#353)
- `7df100dd` docs: the migration window and note count files already at their 7.0.0 path (#353)
- `ddb44c29` test(e2e): a finished stopped migration counts the moved files as already in place (SYNC-M18, #353)
- `ca1fc7f0` test: give the remaining fake migration plans and reports the alreadyInPlace field (#353)

`61cf26a4` and `ddb44c29` alone do not pass tsc: three test fakes were missed until `ca1fc7f0`. Squash at landing if each commit must be green.

## What changed
- `src/data/CompendiumMigration.ts`: `alreadyInPlace: string[]` on `MigrationPlan` and `MigrationReport`; `folderCaseKey()`; `plan()` sorts non-legacy files into `alreadyInPlace` or `unmapped`, and the `toPath === file.path` branch pushes too; `execute()` copies it; note paragraph and `describePlan` line. `renames`, `blocked`, state, manifest, `reconcile()`, `detect()`, `assessFolder()` unchanged.
- `src/views/CompendiumMigrationModal.ts`: preview item (after the unmapped item) and summary item (after the moved line), only above 0.
- `docs/migrating-to-7.md`, `CHANGELOG.md` (`## Unreleased`, one `[FIX]` entry, #353).
- Tests: 5 unit tests (`#353` describe), 3 dom cases (`test.each`), matrix test moves `new/p1.md` to `alreadyInPlace`, census sum includes the bucket, fakes get the field, SYNC-M18 extended (additions only).
- Three existing `#339` tests in `compendiumMigration.test.ts` pinned the finishing run's intro paragraphs exactly. Their expected lists now include the new paragraph (which also pins its position: after "An earlier run stopped", before "Stopped early").

## Verbatim new sentences
- Preview and `describePlan`: `N file(s) are already at their 7.0.0 path — nothing to do for them.`
- Summary: `N file(s) were already at their 7.0.0 path before this run.`
- Report note: `**N** file(s) were already at their 7.0.0 path, so this run left them where they are.`

## Red-first evidence
- Unit/dom, old source, before any `src` edit (`gh353-r1-red-jest.log`): `Tests: 8 failed, 1 skipped, 425 passed, 434 total`. The 8: 5 new unit, 2 new dom (count above 0), 1 changed matrix test. The dom "0 files" case passes on old code by design.
- After the source change (`gh353-r1-green-jest.log`): 3 failed, the `#339` paragraph pins above. After updating them (`gh353-r1-green2-jest.log`): 433 passed, 1 skipped.
- e2e: the assertions were written after the source change, so SYNC-M18 was then run with the two `src` files checked out from `484c31e4` (`gh353-r1-e2e-red-M18.log`): `0/1 ok, 1 failed`, missing `4 file(s) are already at their 7.0.0 path — nothing to do for them.` The files were restored from HEAD; `git status` was clean afterwards.

## Real text from the e2e run
Second preview, the list items (full body in `gh353-r1-e2e-observed.txt`):

```
21 file(s) will be moved inside "DS Compendium".
21 of them do not match the final legacy release — ... listed at the end so you can check them.
1 file(s) have no 7.0.0 counterpart (index pages, book-level pages, anything of your own) — left exactly where they are.
4 file(s) are already at their 7.0.0 path — nothing to do for them.
Before anything moves, 21 file(s) — ... are copied to "DS Compendium backup (pre-7.0.0) (2)", ...
Nothing is deleted. Not now, not later.
```

Second report note, opening and last section (full text in `gh353-r1-e2e-observed.txt`):

```
Moved **21** file(s) in `DS Compendium` to the 7.0.0 layout. Obsidian updated the links in your notes. Nothing was deleted.

**An earlier run stopped before it finished.** The files it moved are not listed in this note. If that run wrote its own report note, look there for them, and for links to them that may need fixing.

**4** file(s) were already at their 7.0.0 path, so this run left them where they are.

**21 file(s) were copied to `DS Compendium backup (pre-7.0.0) (2)` before anything moved** — ...

## Left in place — no 7.0.0 counterpart — 1
- `DS Compendium/My own note.md`
```

The final summary's "Left in place" list was asserted equal to `['DS Compendium/My own note.md']`.

## Gates (at `ca1fc7f0`; logs in this directory)
| Gate | Result | Log |
|---|---|---|
| `tsc --noEmit` | exit 0 | `gh353-r1-tsc.log` |
| `tsc --noEmit -p e2e` | exit 0 | `gh353-r1-tsc-e2e.log` |
| lint | 0 errors, 1 warning | `gh353-r1-lint.log` |
| lint:review | 0 errors, 42 warnings | `gh353-r1-lint-review.log` |
| jest | 15966 passed / 2 skipped; 348 suites passed + 1 skipped | `gh353-r1-jest.log` |
| `npm run build` | exit 0 | `gh353-r1-build.log` |
| e2e, the 33 ids of the two specs (`--only`) | `33/33 ok, 0 failed, 0 known-bug, coverage: 42/564 pairs (partial run: gate skipped)` | `gh353-r1-e2e.log` |

- `main.js` sha256 `a4c1845afe7dd0f8dcc5dce48d82f03cb4883fdd1832c3ded4117dcbb2568918`
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (equals baseline)
- Host load during e2e was 18.95 at start and 23.53 at end (above the 15 flake line); no reds.

Reds seen on the way, not rerun unchanged:
- The first tsc run was exit 2 with three `TS2741 Property 'alreadyInPlace' is missing` errors: `test/dom/e2eCensus.test.ts` (1347, 1357) and `test/unit/data/compendiumDestinationGuard.test.ts` (80). Fixed in `ca1fc7f0`. That log was overwritten by the green rerun.

The built `main.js` and `styles.css` were removed from the plugin root afterwards (the last build was from the old source for the red run).

## Drive-by fixes:
None.

## Follow-ups:
- `detect().newLayoutPaths` and `assessFolder()` still match 7.0.0 paths with exact letter case, so a file in a differently spelled folder is not counted by them. A grep of `src` and `main.ts` found no reader of `newLayoutPaths`. `assessFolder` errs toward not offering the trash.
- When a later plan has nothing to move, no window opens (a Notice does), so the count is not shown there. Unchanged behaviour, within the brief.

## Not verified
- Full e2e and lifecycle (deferred to the final head by the brief); shots, freeze, parity (D5).
- `migrationCensus.test.ts` is opt-in (`SC125_LEGACY_TREE`) and was skipped: its new sum is type-checked only.
- D4's collision claim: I checked only that no pre-7.0.0 map key matches a target under the folder rule (0 found), not the list of unmapped pages in full.
- No check on a real case-insensitive filesystem; the folder-case case runs on the fake vault.
