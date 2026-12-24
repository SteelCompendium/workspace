# SC-745 round 2 report: review findings applied

## Summary

- DONE. All 21 findings (M1 to M9, L1 to L12) applied; M1 and M6 with corrected wording.
- One commit, `12f21e31c3c41dc104bad452398a1a1877a581a3`, amended from `aa742516`, same subject, on develop `480d0381` (not moved). Not pushed.
- `git diff aa742516 --stat`: 10 `.md` files, +46 / -32 (`sc745-r2-diffstat.log`). Against develop: 11 `.md` files.
- Gates at `12f21e31`: tsc rc 0; lint 0 errors / 1 warning; lint:review 0 / 42; build rc 0; jest 15886 passed / 2 skipped, rc 0.
- `main.js` `40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`: both as expected.
- Doc checks: 140 links and anchors, 0 broken; 25 unresolved paths, the same deliberate set as round 1; aliases unchanged.
- `npm version <version> --no-git-tag-version` verified in a throwaway clone: it writes all four files, no commit, no tag.

## Findings

| # | Result |
|---|---|
| M1 | **Changed.** The suggested text gives `reference` to any unresolved reference, but an unresolved whole-block reference is tagged `render`: `RefUnwrapView.errorCard` passes a plain `Error`, and `renderErrorCard` defaults that to `render`. The text now says `reference` is the initiative tracker's `statblock:` (the only `resolveRefs`), and lists the unresolved whole-block reference under `render`. |
| M2 | Applied as written (`pipeline.ts`, `prepareModel`). |
| M3 | Applied, with more detail: besides the manifest row, a new element needs a row in `ELEMENTS` (`e2e/driver/authoringTrips.ts`) and its own `it(...)` scenario in `insert-commands.e2e.ts` (the scenarios are written one per element). Added "unless it is `hidden`", since a hidden element has no insert command. |
| M4 | Applied as written. |
| M5 | **Changed wording** (same point): the camelCase class files are not only under `src/framework/` (`src/data/manifest.ts`, `migrationState.ts`, `src/authoring/suggest.ts`, ...), and `pipeline.ts` itself holds a class, so the sentence says the rule is not strict and names three examples. |
| M6 | **Changed.** "Most" became "Several": `NegotiationData` and the three SDK wrapper configs have no static `parse`, and neither does `PowerRollTiers`. The `parseYaml` sentence is kept, limited to classes that still have one. |
| M7 | Applied: "(recommended)" dropped, the recipe note added with a pointer to the manual step, `index.md` row points at `ci-cd.md#release-process` (anchor checked). Manual step 1 is now the `npm version` command, per your addition, naming the four files. |
| M8 | Applied as written. Also "with stats" became "with optional stats" in the `project.md` inventory and the `integration.md` tag table. |
| M9 | Applied as written. |
| L1 | Applied as written. |
| L2 | Applied as written (`resolveRefs.ts`). |
| L3 | Applied as written. |
| L4 | Applied as written. |
| L5 | Applied as written. |
| L6 | Applied as written. |
| L7 | Applied as written. |
| L8 | Applied as written. |
| L9 | Applied: row removed. |
| L10 | Applied: `src/prefs/*` and `src/utils/*` added. |
| L11 | Applied as written. |
| L12 | Applied: one row for the three host files, from their header comments and `registerFrameworkElements.ts`. |

## The `npm version` check (M7 addition)

Script `sc745-r2-npmversion.sh`, log `sc745-r2-npmversion.log` (node 24.12.0, npm 11.6.2), in a `git clone` under my scratch folder, removed afterwards.

- `npm version 7.0.8 --no-git-tag-version` updated `package.json`, `package-lock.json`, `manifest.json` and added the `versions.json` row `"7.0.8": "1.13.0"`.
- HEAD and the tag list were unchanged. The `version` script leaves `manifest.json` and `versions.json` staged.
- The worktree stayed clean at 7.0.7.
- The doc's warning that npm commits and tags without the flag is npm's documented default. I did not test it, by design.

## Gate logs

In `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-impl/`: `sc745-r2-gates-static.log`, `sc745-r2-tsc.log`, `sc745-r2-lint.log`, `sc745-r2-lintreview.log`, `sc745-r2-build-head.log`, `sc745-r2-gates-jest.log`, `sc745-r2-jest.log`, `sc745-r2-doccheck.log`.

Lifecycle, e2e, shots, freeze and parity were not run, per the brief.

## Still open from round 1

- The decision index still marks reading-mode-only `superseded` (no finding raised).
- Out of scope, unchanged: the stale code comments and dead legacy code, `justfile` `release` (the docs now warn about it), and the font-size allowlist growth (28 entries against 26 recorded).

## Process note

The harness moved both gate runs to the background after 180 s. I waited for each process to end and started no second copy.

## Drive-by fixes:

The two "optional stats" lines listed under M8.

## Follow-ups:

None new.

## Round 3

- N1, N2 and N3 applied with the re-review's replacement text exactly as written. Nothing else changed.
- One commit, `1ca93051d6c7642f6f49a4bbccc9a8528fcec718`, amended from `12f21e31`, same message, on develop `480d0381` (checked after fetch; not moved). Not pushed.
- `git diff 12f21e31 HEAD --stat`: 3 `.md` files, +5 / -3 (`ci-cd.md`, `development.md`, `troubleshooting.md`).
- Doc checks: 140 links and anchors, 0 broken; the same 25 deliberate unresolved paths; aliases unchanged; `.md` only against develop.
- Gates at `1ca93051`: tsc rc 0; lint 0 errors / 1 warning; lint:review 0 / 42; build rc 0. `main.js` `40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`.
- jest was not run at this sha, on your instruction; the last run is at `12f21e31` (15886 passed / 2 skipped).
- Logs: `sc745-r3-gates-static.log`, `sc745-r3-tsc.log`, `sc745-r3-lint.log`, `sc745-r3-lintreview.log`, `sc745-r3-build-head.log`, `sc745-r3-doccheck.log`, `sc745-r3-diffstat.log`, in `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-impl/`.

### One remaining gap, not fixed

N1's text is true but not complete. `resolveInitiativeRefs` also calls `validateSquadCaptains` (`src/elements/initiative/resolveRefs.ts:243`), so a bad `captain_of`, or two captains on one minion squad, shows `(reference)` when a minion's name comes from its `statblock:` (parse defers the check in that case, `squadMinionNamesPending` in `EncounterData.ts`). The page does not mention this. If it should, the clause would end: "... once references are filled in, or a squad's captain assignment is invalid".
