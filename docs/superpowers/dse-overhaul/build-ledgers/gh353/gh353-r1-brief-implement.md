# gh353 r1 — implement

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh353/gh353-brief-common.md` first, then the ledger it names. The ticket text and decisions D1 to D5 are in the ledger; follow them as written.

## Task
In `<plugin dir>`:

1. `src/data/CompendiumMigration.ts`
   - `MigrationPlan` and `MigrationReport` each get `alreadyInPlace: string[]`: files under the root already at a 7.0.0 path the map moves something to (D1, D4). Doc comment says what it is, that it is text only, and why the folder part ignores letter case.
   - `plan()`: such a file goes to `alreadyInPlace`, not `unmapped`. The legacy-key check still comes first (a file at a pre-7.0.0 path is planned exactly as today). The branch `if (toPath === file.path) continue;` pushes to `alreadyInPlace` as well, so every file under the root is in exactly one of renames / blocked / unmapped / alreadyInPlace.
   - `execute()` copies it to the report. `renames`, `blocked`, state, manifest and `reconcile()` do not change.
   - `writeReportNote()`: when the count is above 0, one short paragraph after the "An earlier run stopped" paragraph's position (before "Stopped early"), for example: `**N** file(s) were already at their 7.0.0 path, so this run left them where they are.` It does not count towards `interesting`.
   - `describePlan()`: the matching line.
2. `src/views/CompendiumMigrationModal.ts`: one list item in the preview (next to the blocked / unmapped items) and one in the summary (after the moved line), only when the count is above 0. Suggested: preview `N file(s) are already at their 7.0.0 path — nothing to do for them.`; summary `N file(s) were already at their 7.0.0 path before this run.` Plain words, the file's own style.
3. Tests (write them first, see them red on the old code, say so in the report):
   - unit: stop a run part-way, plan again: the moved files are in `alreadyInPlace` and not in `unmapped`, `unmapped` holds only what belongs; finish it: the report and the written note carry the count and do not list the moved paths under "Left in place"; every file in exactly one bucket; the folder-case case of D4 through a real `execute()` with a pre-existing differently spelled folder; a file whose name differs only in case from a 7.0.0 name stays in `unmapped`; a first run has no such line in the note, `describePlan` or the window.
   - `compendiumMigrationMatrix.test.ts` line about "a user note on a destination": `new/p1.md` moves from `unmapped` to `alreadyInPlace` (D3), with its comment corrected. `migrationCensus.test.ts`: its sum includes the new bucket.
   - dom: preview and summary show the line when above 0 and not when 0. Every fake plan / report in the tests gets the new required field.
   - e2e: extend the existing scenario `[SYNC-M18]` in `e2e/specs/sync/migration-run.e2e.ts` (no new scenario id): the second preview says 4 already in place and 1 with no counterpart (the fixture's `USER_IN` note; check the real number), the final summary's "Left in place" list has only that one, and the second report note says the same. Do not change what the scenario asserts today.
4. Docs in the plugin repo: `docs/migrating-to-7.md` (the bullet list of what the prompt tells you, and one clause where it talks about finishing a stopped run). `CHANGELOG.md`: one `[FIX]` entry under `## Unreleased`, in the Before / Now form of its neighbours, citing `#353`.

Commit in coherent steps (no attribution trailers).

## Gates for this round
tsc and `npx tsc -p e2e`; lint; lint:review; jest; build with sha256 of `main.js` and `styles.css` (`styles.css` must equal the baseline); the two migration e2e specs only (`migration-run.e2e.ts`, `migration-summary.e2e.ts`; see `e2e/README.md` for running one spec; no lock needed). Do NOT run the full e2e or lifecycle now: they run once, after the review, on the final head. Do not rerun a red until green: report each red with its lines.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh353/gh353-r1-implement.md`: summary of at most 10 lines, then head sha, commits, red-first evidence, the verbatim new sentences, the real text of the second report note and of the second preview from the e2e run, gate numbers with log paths, `Drive-by fixes:`, `Follow-ups:`, and what was not verified. Copy the logs you cite into the ledger dir with the prefix `gh353-r1-`.
