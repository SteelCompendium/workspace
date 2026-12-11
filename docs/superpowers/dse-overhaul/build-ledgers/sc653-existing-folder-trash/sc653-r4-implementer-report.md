# SC-653 r4 implementer report

**Executive summary**
- DONE. Rebased onto dse develop `c4e67a05` (the base moved twice during the round: 48b4c2c5, then c4e67a05) and the superproject onto workspace `origin/main` `47c9f4c9`. No package.json change.
- dse head `78cdd364`; commits `894146ae`, `ffef81f0`, `1052905e`, `05cfe916` (R1/R3/R8), `78cdd364` (R2). Superproject `5922be23` (CHANGELOG bullet only; dse pointer unstaged).
- R1 done: the trash click re-resolves the folder and re-runs `assessFolder`; refuses with a Notice. Four jest tests (files added, renamed, lost files, Keep unaffected).
- R2 done: SYNC-E18 (exactly 19 -> no-trash window, the 20th -> trash window). Mutant M4 (`>=` -> `>`) turns it red.
- R3 done: `HarnessVault.trash` renames the FOLDER (`.trash/DS Compendium 2`) + a jest trash-twice test. R8 done (comment: 3092/3093).
- Gates at c4e67a05: jest 15220/1, e2e 978/994 ok 0 failed 16 known-bug 553/553, lifecycle 63/64 (G-S112 only), shots 636, freeze 280/280, parity 0/0/24.

## Conflicts
- `CHANGELOG.md` (plugin): kept both bullets (SC-653 FIX above develop's SC-419 FEATURE).
- `docs/compendium-sync.md`: took develop's rewritten structure; replaced its "it goes to Obsidian's trash, so it is always recoverable" info-box sentence; carried the per-file removal wording (follows "Deleted files", unmodified compendium files only) into "Sync, and check for updates"; replaced the old single "Anything else" bullet of "First sync into an existing folder" with the two windows (compendium-like with trash to `.trash`; any other folder with files, no trash button, Cancel / Sync into) plus the empty-folder sentence; "Changing the Destination folder" now says "Sync into (or Keep everything)".
- `docs/migrating-to-7.md`: auto-merged cleanly (my "If you keep an old compendium folder instead" text describes both windows; no "always recoverable").
- Superproject `CHANGELOG.md`: rebased clean. Nothing else conflicted at the second rebase (to c4e67a05).

## R1 Notice (verbatim, `FOLDER_CHANGED_NOTICE` in `src/model/CompendiumDestination.ts`, 8 s)
`Draw Steel Elements: the folder changed while that window was open, so nothing was moved or synced. Run Sync again.`
Check (main.ts, trash branch, after the vault-root guard): the lookup at the setting's path must be a `TFolder` at that path, the captured folder's `path` must equal it (Obsidian moves the captured folder in place on a rename), `assessFolder` must still say `looksLikeCompendium`, and other files (`filesInRoot - compendiumFiles`) must not exceed what the window said. Identity is by path, not `===`, because the jest harness vault builds a fresh folder object per lookup. "Keep everything" / "Sync into" are unaffected.

## R2 mutant
`compendiumFiles >= LEGACY_DETECTION_THRESHOLD` -> `>`: `SYNC-E18` FAIL (`timed out waiting for the window "Existing compendium folder found"`), log `e2e-m4.log`; reverted (git checkout). No new coverage pair (E18 drives existing controls).

## Gates (final state c4e67a05 + 5 commits; host load at each start in the logs)
- tsc exit 0; lint exit 0.
- jest: `Tests: 1 skipped, 15220 passed, 15221 total` (baseline 15171/1; +49 = 44 r2 + 4 R1 + 1 R3).
- lifecycle under flock, 7 parts (starts at load 6.1, 2.0, 3.0, 1.3, 1.0, 0.8, 0.1): 21/21, 16/16, 9/9, 4/4, 7/7 (G-S59 ok this time), 4/4, 2/3 (G-S112 = SC-719). Union 63/64. No `demo-vault/DS Compendium` or `Harness` existed in the worktree.
- e2e full under flock (same hold, quiet host): `OBSIDIAN-E2E done: 978/994 ok, 0 failed, 16 known-bug, coverage: 553/553 pairs` (965 + 3 flipped + 9 r2 + 1 E18 = 978; 19 - 3 = 16; 549 + 4 manifest pairs from the r2 controls = 553).
- shots 636 `ok`, exit 0. freeze `freeze OK (280/280 ...)`. parity `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`.
- An earlier gate started at 48b4c2c5 was killed by me when the base moved again (my own pids only, verified by cwd); nothing from it is reported.

## Drive-by fixes
- none beyond the doc wording already in r2.

## Follow-ups
- None new. (INFO-2/3/4/6/7 untouched per the brief.)

## Evidence (scratch `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r4-impl/`)
`f-jest.log`, `f-tsc.log`, `f-lint.log`, `lcA..lcG.log`, `e2e-full.log`, `f-shots.log`, `f-freeze.log`, `f-parity.log`, `e2e-e18.log`, `e2e-m4.log`.

## r6 (test-only fold, R11)
- New dse commit `bcaf10bc` on top of `78cdd364`; no product change. Test: "the folder is renamed away AND another folder is created at the old path while the window is open: the click trashes neither" in `test/dom/framework/syncCompendiumDestination.test.ts` (asserts the newcomer is a different object, that `assessFolder` alone would pass, then no trash, no sync, the changed-folder Notice, vault unchanged).
- Mutant: removing `|| root.path !== now.path` (main.ts) turns exactly that test red (54 passed / 1 failed); file restored with `git checkout`.
- tsc exit 0, lint exit 0, jest `Tests: 1 skipped, 15221 passed, 15222 total`. No e2e or lifecycle, as instructed.
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r6-impl/` (`t1.log`, `t-mutant.log`, `tsc.log`, `lint.log`, `jest.log`).
