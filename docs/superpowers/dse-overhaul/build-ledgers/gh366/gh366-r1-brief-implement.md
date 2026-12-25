# gh366 r1 — implement

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh366/gh366-brief-common.md` first, then the ledger it names. The ticket text and decisions D1 to D10 are in the ledger; follow them as written. If one of them turns out to be wrong or unsafe in the code, stop with NEEDS_CONTEXT rather than improvising.

## Task (in `<plugin dir>`)
1. `src/data/vaultPaths.ts`
   - The folder index holds the actual spellings (several per lowercased path are possible), including EMPTY folders (`vault.getAllLoadedFiles()` where present, else what `getFiles()` implies). Implement D2 once here, as a function that resolves a path to where it lives or would be created without creating anything, and make `ensureParentFolders` (with an index) use it. The candidate for a segment must have the already-resolved parent: today the lowercase lookup can jump from `DS Compendium/` into `ds compendium/`.
   - A way to resolve only BELOW a given root (D3), for Sync.
   - Without an index `ensureParentFolders` stays as it is.
2. `src/data/CompendiumMigration.ts`
   - `plan()`: `toPath` is the real landing path; the `claimed` and occupied checks use it (D6). `newRelative` stays the map's path.
   - `execute()`: same resolution at move time; the occupied check looks at the path that will really be used. Report lists (`migrated`, `blocked`, `failed`) carry real paths.
   - Write-ahead record (D5): when the landing path differs from `newRelative`, `recordWindow` also stores it in the optional state field, BEFORE the move. The `finally` merge, `forgetMovedPaths`, the switch to another root and a resumed run all handle the field. `migrationState.ts`: document it, and a missing or malformed field reads as "none".
   - `reconcile()`: for each recorded path, the recorded landing path if there is one and the file is there, else the exact path as today. The manifest key is always `newRelative`.
   - Reuse `folderCaseKey` where a comparison is needed; do not write a second one.
3. `src/data/CompendiumSyncService.ts` `applySync`
   - Build the index once at the start. Phase 1 looks up, creates and updates at the resolved path; the manifest key stays the release's path. Phase 2 resolves old-manifest paths under the OLD root the same way.
   - Phase 2 must never trash a file phase 1 has just handled (a release that only changes a folder's capital letters gives the same file two keys). For that same case the old manifest's hash is found by `folderCaseKey`, so the file is updated, not skipped.
   - D8: when `createBinary` fails with "already exists" and a file differing only in the letter case of its NAME is there, push to `skippedConflicts` and go on. Any other error still fails the Sync as today.
   - Memory and speed: one index, no per-file scan of the vault (about 3,100 files).
4. Check whether anything else joins a manifest key or a map path to the root with exact case and would now be wrong (search modal, `CompendiumIndex`, settings, `LegacyCompendiumModal`). Report what you checked; change only what breaks.
5. Tests, written first and seen red on the old code (say so in the report)
   - unit: the ticket end to end with real map entries under `Movement/` and `Negotiation/` (migrate, sync, sync again): one copy, updated text, one manifest key, second sync all unchanged; a stopped run then resumed; a process death between record and move, and between move and adopt; user's own file at the landing path (blocked, never adopted, bytes unchanged after sync); an old state file without the new field and a user file at the differently spelled path (not adopted, bytes unchanged); a malformed field; both `DS Compendium/` and `ds compendium/`; both `Movement/` and `movement/`; an empty `Career/`; two odd spellings (both engines pick the same); an edited moved page is kept and reported by Sync; a page the release removed is trashed from `Movement/`; a release that changes only a folder's capitals; the same main cases on the case-insensitive fake (`caseInsensitive` in `test/fakes/syncHarness.ts`), including `Movement/Burrow.md` for D8. A vault with no odd folder behaves byte for byte as before.
   - Fakes: extend them where needed (empty folders in the listing), keep them true to Obsidian.
   - e2e: one new scenario with the next free `SYNC-M` id in `e2e/specs/sync/migration-run.e2e.ts` (follow `e2e/README.md` for registering ids and coverage): a legacy tree with a `Movement/` folder and a user note linking to one of its pages; migrate, sync; exactly one copy, updated text, the note's link opens it, the report note names the real path. Record in the report whether real Obsidian resolves a link written `movement/climb-or-swim` to `Movement/climb-or-swim.md`.
6. Docs: `docs/migrating-to-7.md` and `.repo-docs/` only where they describe folder spelling or this limit; `CHANGELOG.md`: one `[FIX]` entry under `## Unreleased`, Before / Now form like its neighbours, citing `#366`.

Two commits, each passing tsc: (a) fix + tests, (b) docs + CHANGELOG. No attribution trailers of any kind.

## Gates for this round
tsc and `npx tsc -p e2e`; lint; lint:review; jest; build with sha256 of `main.js` and `styles.css` (`styles.css` must equal the baseline); the e2e specs under `e2e/specs/sync/` (no lock needed). NOT the full e2e or lifecycle: they run once, after the review, on the final head. Do not rerun a red until green: report each red with its lines.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh366/gh366-r1-implement.md`: summary of at most 10 lines, then head sha, commits, red-first evidence, the new state field with an example, gate numbers with log paths, what you checked for item 4, `Drive-by fixes:`, `Follow-ups:`, and what was not verified. Copy the logs you cite into the ledger dir with the prefix `gh366-r1-`.
