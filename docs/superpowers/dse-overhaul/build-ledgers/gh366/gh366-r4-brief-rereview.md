# gh366 r4 — scoped re-review of the fix round

Read `gh366-brief-common.md`, `gh366-decisions.md`, `gh366-r3a-brief-fixes.md` and `gh366-r3a-fixes.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh366/` first. You wrote neither the code nor the prototype it is based on. Review only the delta `ab87d7ce..gh366` in the worktree's plugin dir, with the whole of `CompendiumMigration.execute()` / `reconcile()` and `migrationState.ts` as context. Execute and probe. Leave the worktree unchanged: probes and mutations go in your own scratch clone.

The invariant to attack: after `execute()` ends for any reason, and at every `reconcile()`, the plugin adopts only files it really moved. A user's file at a destination path is never adopted, so never overwritten or trashed by a later Sync.

## Check
1. Every exit of `execute()`: finished, stopped in the backup phase, stopped in the move phase, a throw anywhere (state write, manifest write, backup, rename, progress callback), process death at each await. Both spellings (`Movement/x.md`, `career/x.md`), and entries at positions 0, 199, 200, 201 and last.
2. The opposite failure: a file that really moved must still be adopted and updated by the next Sync, in all the same cases. A lost adoption freezes the page at its old text.
3. A manifest that belongs to another folder: absent, same root, different root, same root with other letter case or a trailing slash; with and without a stopped run recorded.
4. State file: written by 7.0.7 and by `ab87d7ce`, malformed `pending`, a leftover `pending` with no run under way, `forgetMovedPaths`, `markSettled`, `markDeclined` during a run.
5. The `finally` merge with the state on disk cannot bring a withdrawn claim or landing path back.
6. L2, L3, L5 and the second CHANGELOG entry: done, true, plain English. Mutate each new guard; survivors are findings.
7. Rerun the fuzz from `gh366-r2-evidence/` with new seeds on base, `ab87d7ce` and head. Explain every losing trial left on head. The accepted residual is only: the process dies after a move, and the user edits the moved page before the next Sync.
8. Cost: number and size of state writes for a 2,000-file run, base and head.

Run jest, tsc, lint. Do not run the full e2e or lifecycle.

## Report
Return it as your final text: verdict (LAND / FIX), findings by severity with file:line, failure scenario and prescribed fix, measured numbers, what you did not verify, artifact paths. Copy evidence to `gh366-r4-evidence/` in the ledger dir.

## Added after r3a
- Head: `93b00453`. The accepted residual now also covers: process death before a move, then the user renames the old page onto its new path by hand and edits it before any Sync.
- `reconcile` now DROPS a claim whose old file is still there. Can that drop a page that really moved (a file restored or synced back to its old path, a second source for one destination, a disk that ignores letter case where old and new path name one file)?
- A throw inside the move loop clears `incomplete`, so the migration is not offered again. Can anything there really throw outside the inner `try`? If so, prescribe the smallest fix.
