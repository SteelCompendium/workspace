# gh339 r1 implement

## Executive summary
- Status: DONE. Commits `5e0ace54` (fix + tests) and `beefde5c` (docs), branch `gh339-migration-report-links`, on `76b5d63a`. Not pushed.
- Note and end-of-run Notice claim "links updated" only when the setting was on at the Move click; off/unreadable get the fix text and the old/new list.
- tsc exit 0; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15860 passed / 2 skipped.
- e2e targeted 4/4; full run 2: `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
- Full run 1 was NOT clean (1024/1034, 3 failed: AUTH-G16, INIT-W09, INIT-W10); all three later passed (details below).
- Lifecycle, shots, freeze, parity: not run (per brief).

## Shas and rebase
| | code | docs | base |
|---|---|---|---|
| pre-rebase | `ee37e4c1` | `833c668f` | `e3815d85` |
| post-rebase | `5e0ace54` | `beefde5c` | `76b5d63a` (#288, docs only; no conflict) |

Gate to sha:
- red proof: uncommitted tests with `main.ts` + `src/` reverted, on `e3815d85`.
- tsc, lint, lint:review, jest: `833c668f` (pre-rebase); not re-run, per the owner's instruction.
- targeted e2e: `beefde5c` plus a temporary, uncommitted note-capture line in the spec (reverted with `git checkout`).
- full e2e (both runs) and the single-scenario reruns: `beefde5c`.

## What changed
- `src/data/CompendiumMigration.ts`: exports `LinksSetting` and `linksSentence(false | null)`; `ExecuteOptions.linksAutomatic`, `MigrationReport.linksAutomatic`; the three opening forms; the last section `## Where each file went — N`.
- `src/views/CompendiumMigrationModal.ts`: `run` gets the Move-click reading as third argument; `movedLine` uses `linksSentence` (existing exact-text modal tests unchanged and passing).
- `main.ts`: passes it to `execute`; completed-run Notice per brief. Aborted-run Notice unchanged.
- The note paragraph uses the brief's wording verbatim; read in both cases, no adjustment made.
- `docs/migrating-to-7.md` (3 lines), `CHANGELOG.md` (`## Unreleased`, one `[FIX]`).

## Tests
- New: 8 in `test/unit/data/compendiumMigration.test.ts`, 4 in `test/dom/views/compendium-migration-modal.test.ts`, 6 in new `test/dom/framework/syncCompendiumMigrationLinks.test.ts` (18; 15842 + 18 = 15860).
- Existing tests touched: `linksAutomatic: null` added to three report fixtures; `sync-windows-matrix` expected `run` args now `[fn, fn, null]`; the modal "turned on during the run" case also asserts `run` got `false`.
- e2e: SYNC-L01..L04 now read the report note. No new ids or pairs.
- Red before (final test files, unfixed `main.ts`/`src`): **19 failed, 298 passed, 317 total**, 4 of 5 suites failed (`red2.log`). The plugin "on" case passes unfixed, as expected.
- Green after: full jest 346 suites passed + 1 skipped, 15860 passed / 2 skipped.
- First post-fix jest run had 6 failures, all in my new plugin test (it compared the whole Notice list, which also holds the planning Notice). Assertion fixed before the first commit.

## e2e
- Targeted: `4/4 ok, 0 failed, 0 known-bug, coverage: 4/564 pairs (partial run: gate skipped)`.
- Full run 1 (09:47 to 09:59, load up to 35): `1024/1034 ok, 3 failed, 7 known-bug, coverage: 564/564 pairs`.
  - AUTH-G16 (suggest row wait), INIT-W09, INIT-W10 (30 ms outside-edit burst; dse-verify records W09/W10 as load flakes, SC-654).
  - Rerun of the three alone: AUTH-G16 ok, INIT-W10 ok, INIT-W09 failed (load 26). INIT-W09 alone twice more: ok, ok.
- Full run 2 (10:15 to 10:26, under the host lock): `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, exit 0.

## Evidence
Ledger dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh339-migration-report-links/`:
- `gh339-r1-note-off.md` (SYNC-L02, real Obsidian), `gh339-r1-note-on.md` (SYNC-L01)

Logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh339-r1-impl-k7q2/`:
- `red2.log`, `tsc2.log`, `lint2.log`, `lintr2.log`, `jest2.log`
- `e2e-l.log`, `e2e-full.log`, `e2e-rerun.log`, `e2e-w09-a.log`, `e2e-w09-b.log`, `e2e-full2.log`
- failure bundles: `draw-steel-elements/e2e/.out/20261224-144714-ceb7/{AUTH-G16,INIT-W09,INIT-W10}` in the worktree

## Not verified
- Lifecycle, shots, freeze, parity; CI.
- Unreadable-setting case and a stopped run's note in real Obsidian (jsdom/unit only).
- That following the note's fix instructions repairs a link in Obsidian; how the long list renders in Reading view.
- tsc/lint/jest on the post-rebase sha (docs-only delta).

## Drive-by fixes:
None.

## Follow-ups:
- `docs/getting-started.md:77` and `docs/compendium-sync.md:103` still say Obsidian rewrites the links in your notes, with no mention of the setting (`migrating-to-7.md` does mention it).
- A stopped run's Notice (`announceMigration`, aborted branch) says nothing about links needing a fix; only the note does. Left as the brief scoped it.
- INIT-W09 / INIT-W10 failed under host load in this session (known signature, not touched).
