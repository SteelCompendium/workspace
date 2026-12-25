# gh366 r5 — fixes from the r4 re-review

Common rules: `gh366-brief-common.md`. Rulings: end of `gh366-decisions.md`. Prototype: `gh366-r4-evidence/r4-prototype.patch` (tested by the reviewer; read it critically, as before).

1. **M1**, `CompendiumMigration.ts:895-896`: claims left by 7.0.7 are still adopted. When the state has NO `pending` field, drop a claim if any old path the map gives for that page still exists. `keepMovedOnly` writes `pending: {}` instead of deleting it, and `load()` keeps an empty one: that marks a record this version wrote. A malformed `pending` counts as absent. `expectRecord` in the new test file then expects `{}`. Check every place that creates or resets a state (`emptyMigrationState`, `forgetMovedPaths`, `markSettled`, `markDeclined`, switch of folder): a state this version writes must not be taken for an old one, and an OLD state touched by `markDeclined` or `markSettled` must still be treated as old.
   Tests from hand-written 7.0.7 states (failed move, stopped run, crash), both spellings, for Sync straight away and for finish-then-Sync: the user's bytes stay and the path is not in the manifest; pages that 7.0.7 really moved are still adopted and updated.
2. **L1**, `:916`: a failed state write inside `reconcile` must not stop the manifest write: catch and warn. Test: state writes fail after the first, the run is stopped, the user edits a moved page, Sync keeps the edit.
3. **L2**, `:818`: test for a rename that throws while neither path holds a file (the "a file is at the target" half of the check).
4. **L3**, `:669-674`: `recordWindow` skips an entry whose old file is already gone. Test with process death right after the record is written.
5. Doc comments and the CHANGELOG entries stay true.

Red first on `93b00453`. Mutate each new guard. Rerun the reviewer's upgrade cases and the fuzz from `gh366-r4-evidence/` (new seeds) in a scratch clone.

Then `fetch`, rebase onto `origin/develop` (report the base sha), and squash everything into two commits, each passing tsc: (a) fix + tests, (b) docs + CHANGELOG. No attribution trailers. The first commit's message must describe the final behaviour. Keep the pre-squash head reachable by writing its sha in the report, and show that the tree is unchanged by the squash.

Gates: tsc and tsc e2e, lint, lint:review, jest, build with sha256, `e2e/specs/sync/`. NOT the full e2e or lifecycle. Remove the built `main.js` and `styles.css` at the plugin root before jest and at the end.
Report: `gh366-r5-fixes.md`, logs with the prefix `gh366-r5-`.
