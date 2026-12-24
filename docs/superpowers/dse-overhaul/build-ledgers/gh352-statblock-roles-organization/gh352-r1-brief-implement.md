# gh352 r1: implement

Read `gh352-brief-common.md` and `gh352-decisions.md` in this folder first. They are binding.

- Plugin checkout: `/home/scott/code/steelCompendium/worktrees/gh352-statblock-roles-organization/draw-steel-elements`, branch `gh352-statblock-roles-organization`, at origin/develop `ceb80e08`. Fetch; if origin/develop moved, rebase onto it and say so. Run `npm ci` first.
- Baselines at `ceb80e08`: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15913 passed / 2 skipped (347 suites + 1 skipped); e2e `OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; lifecycle 65/65 (21, 16, 9, 4, 7, 4, 4 per part); `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (must not change).

## Task
The ticket's fix, verbatim: "add `CHAMPION`, `COMPANION` and `RETAINER` to `ORGANIZATIONS` in that file, with a unit test for each."

1. Tests first, in `test/unit/model/statblockConfig.test.ts`; show them red on the unfixed code:
   - One case per name (Champion, Companion, Retainer): alone, `roles: ["X"]` gives organization X and role "".
   - One case per name with a role, in both orders (`["X", "Harrier"]` and `["Harrier", "X"]`): organization X, role Harrier.
   - One case through `StatblockConfig.readYaml` plus `statblockHeaderParts` (`src/elements/statblock/view.ts`): old-key Retainer + Harrier gives `rightPrimary` "Retainer Harrier". Put it wherever that import is already used (`test/unit/model/statblockHeader.test.ts`) if that fits better.
2. `src/model/StatblockConfig.ts`: add the three names to the set. Fix the two comments that become wrong: the set's doc comment calls it "SDK 3.0's" fixed set, and the loop comment cites SDK line numbers that have moved. Say plainly that the set matches the SDK's `MarkdownStatblockReader` `ORGANIZATIONS` as fixed in SC-415, and must cover every organization the compendium data uses. Cite the file, not line numbers. Change the same stale line reference in the test file's comment. No logic change.
3. `CHANGELOG.md`, under the existing `## Unreleased`: one `[FIX]` bullet in the file's Before/Now form, `(#352)`. Claim only what a user sees: in blocks with the old `roles:` key, "Retainer", "Companion" or "Champion" listed next to a role was dropped from the card's header (`Retainer` + `Harrier` showed "Harrier"); now it shows "Retainer Harrier".
4. No docs change: `docs/statblock.md` and `docs/migrating-to-7.md` stay true.

Commit (code + tests + changelog) BEFORE the gates. No push.

## Gates, in order, on the committed head
tsc, lint, lint:review, jest (literal-path delete of a stale `main.js` / `styles.css` first, per dse-verify), build (record sha256 of `main.js` and `styles.css`), then under the host lock the FULL lifecycle one part at a time (1/7 to 7/7, one lock hold per part), then the FULL e2e. Record the head sha and `uptime` with each. The queue is long today: expect to wait for the lock. If you must hand back while they run, start them all from ONE script with nohup (own log and exit-code file per gate) and end your turn with the PID, script path and log paths; the owner watches it and resumes you.
A red under load: report ids and load, rerun those ids alone, do not rerun the full run on your own.

Report: `gh352-r1-implement.md` in this folder. End it with `Drive-by fixes:` and `Follow-ups:`.
