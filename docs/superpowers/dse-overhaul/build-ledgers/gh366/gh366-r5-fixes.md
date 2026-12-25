# gh366 r5: fixes from the r4 re-review

## Executive summary
- DONE. Base `e612bbf1` (origin/develop unchanged). Final head `5c132d86`, two commits. Pre-squash head `7b9abfb6`. Not pushed.
- M1, L1, L2, L3 done. Upgrade cases losing user text: 12 of 27 on `93b00453`, 0 of 27 on head (disks from 7.0.7, `e612bbf1`, `ab87d7ce`).
- tsc, tsc e2e clean; lint 0/1; lint:review 0/42; jest 16170 / 2 skipped; sync e2e 112/115, 0 failed, 3 known-bug.
- Fuzz, new seeds, 3000 trials: 6 losing on head (same trials as `93b00453`): 5 accepted residual, 1 fuzz artifact.
- One narrow gap to rule on: downgrade to 7.0.7, migrate, upgrade again.

## Commits and tree
- `245b49d7` fix + tests (tsc and tsc e2e run on it alone: clean).
- `5c132d86` docs + CHANGELOG (`CHANGELOG.md`, `docs/migrating-to-7.md`, `.repo-docs/integration.md` only).
- `git rev-parse <sha>^{tree}` is `182c67d2ba489ca92de423937dfdd939aca93444` for both `7b9abfb6` and `5c132d86`; `git diff 7b9abfb6 5c132d86` is empty.
- `7b9abfb6` is reachable by sha (reflog) only. No attribution lines.

## What changed since `93b00453`
- M1: `keepMovedOnly` and `emptyMigrationState` write `pending: {}`; `forgetMovedPaths` sets `{}`; `load()` keeps an empty one and drops anything that is not a map of texts. With no `pending`, `reconcile` drops a claim while any old path of the page exists (index built only then). `markDeclined` / `markSettled` leave an old state old.
- L1: the state write inside `reconcile` warns instead of throwing.
- L2: test only.
- L3: `recordWindow` skips an entry whose old file is gone. Beyond the brief, needed by it: if that file is back by the time of its move, it is claimed and written first, then moved (otherwise it moved unclaimed).
- Doc comments updated; second CHANGELOG entry gained one sentence on runs made with 7.0.7 or earlier.

## Tests
- Red on `93b00453`: 50 failed / 143 passed of 193 (`gh366-r5-red.log`). 16 of the 50 are `expectRecord` now expecting `{}`.
- Passing there by design (guards, each killed by a mutation): rename throws with a file at neither path, death just before the manifest write, file back by the time of its move.
- Mutation (`gh366-r5-mutation.log`): 14 of 14 killed.
- Hand-written 7.0.7 states: failed move, stopped run, crash; both spellings; Sync straight away, finish then Sync, after `markDeclined` / `markSettled`.
- D5 still holds for a 7.0.7 move into `Movement/`: that page is not adopted (skipped and reported).

## Reviewer's probes
- `zzR4Cases` upgrade (`gh366-r5-upgrade.log`, `-upgrade-new-from-*.json`): disks written by real `7.0.7`, `e612bbf1`, `ab87d7ce` and `93b00453` code.
- Other `zzR4Cases` rows on head (`gh366-r5-cases-new.json`): 50 concurrent-writer cases 0 bad; 40 manifest cases 0 lost; state-write failure keeps the edit.
- `zzR4Exhaust`, `zzR4Conc`, `zzR4Cost` not rerun.
- Fuzz: `zzFuzz`, seeds 90001-91000 per mode, head's fakes (`gh366-r5-fuzz-cmp.log`).

| Mode | Losing base / `ab87d7ce` / `93b00453` / head | Claimed on head |
|---|---|---|
| odd | 142 / 109 / 2 / 2 | 0 |
| plain | 197 / 114 / 3 / 3 | 0 |
| clean | 220 / 136 / 1 / 1 | 0 |

- Each of the 6 was rerun with extra logging (`gh366-r5-fuzz-losses.log`).
  - odd 90708, plain 90014, 90309, 90412, clean 90412: the accepted residual (page moved by a run that died, edited before the first Sync).
  - odd 90419: artifact. The fuzz release spells one folder two ways, Sync throws `File already exists`, and a batch write still in flight lands after the fuzz's "user edit". Same on `ab87d7ce` and `93b00453`.

## Gates on `5c132d86` (load 16-20)
| Gate | Result | Log |
|---|---|---|
| tsc, `tsc -p e2e` | clean | `gh366-r5-tsc.log`, `-tsc-e2e.log`, `-tsc-commit-a.log` |
| lint | 0 errors, 1 warning | `gh366-r5-lint.log` |
| lint:review | 0 errors, 42 warnings | `gh366-r5-lintreview.log` |
| jest | 16170 passed, 2 skipped; 350 suites passed, 1 skipped | `gh366-r5-jest.log` |
| e2e `--element=sync` | `112/115 ok, 0 failed, 3 known-bug, coverage: 63/564 pairs` | `gh366-r5-e2e-sync.log` |
| `main.js` sha256 | `0363e1f3e3cbf928359d4c431976381e7bc240ad074fda3f500830f52cf9f8e9` | `gh366-r5-sha256.log` |
| `styles.css` sha256 | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (= baseline) | same |

Built `main.js` and `styles.css` removed from the plugin root.

## Concerns (by reading, not tested)
- Downgrade, then upgrade: 7.0.7 keeps unknown fields when it saves the state, so after this version has written `pending: {}`, claims a 7.0.7 run adds are read as this version's and are not checked against old paths. It needs a manual downgrade, a migration with a failed or stopped move, then a note at that path.

## Observed, unchanged
- `zzR4Cases` "user takes a moved page away during the run, then writes the path": the note is overwritten, on base, `ab87d7ce`, `93b00453` and head alike.

## Drive-by fixes:
None.

## Follow-ups:
None.

## Not verified
- Full e2e and lifecycle. Shots, freeze, parity.
- A real case-insensitive disk; mobile.
- Speed on a full tree.
- A real 7.0.7 plugin in Obsidian (its code ran against the fakes).
