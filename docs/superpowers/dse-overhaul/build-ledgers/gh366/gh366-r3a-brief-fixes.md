# gh366 r3a — review fixes

Common rules: `gh366-brief-common.md`. Rulings: end of `gh366-decisions.md`. Evidence and prototype: `gh366-r2-evidence/`.

## B1, verbatim from the review
> BLOCKER: a claim that was never moved is adopted, and the next Sync overwrites the user's file. `src/data/CompendiumMigration.ts:645-653` (claims up to 200 paths ahead), `:746-754`, `:775-781`, `:784-803` (claim kept when nothing moved), `:843-855` (adoption).
> Scenario A: Obsidian refuses to move `Movement/Climb Or Swim.md`; the user renames it by hand to `Movement/climb-or-swim.md` and adds notes; Sync: the page becomes "NEW climb", the notes exist nowhere, the notice says only "2 updated".
> Scenario B: the user stops a run, then writes that page themselves; Sync overwrites it.
> Fix: 1. Take the claim back wherever nothing moved: backup failed, source vanished, rename threw while the source is still at its old path, and every entry not attempted after a stop. 2. At the start of a run, after the first `reconcile`, drop claims that are not in the manifest. 3. For process death, write an optional `pending` map (new path to old path) for the current window; `reconcile` skips a claim whose old file is still there. 4. Remove the exact-path fallback at `:848`: when a landing path is recorded, adopt only from it.
> Do not fix this by comparing content hashes: Obsidian rewrites links inside moved files, so good moves would no longer be adopted.

Start from `prototype.patch`, but do not copy it blindly. The owner found two holes:
- **Manifest of another folder.** `known` is read from whatever manifest is stored. With a manifest for folder A and a run into folder B (the `SYNC-D14` case), A's keys make `withdraw` do nothing, so claims in B survive. Only a manifest whose root is `plan.root` may count.
- **A run that throws part-way** (not an orderly stop) leaves the claims of entries never attempted while `pending` is deleted. The rule wanted: when `execute()` ends for ANY reason, and before each mid-run `adopt()`, the record holds only paths that this or an earlier run really moved. One place that enforces it is better than one withdrawal per exit.
Also check that the `finally` merge with the state on disk cannot bring back a withdrawn claim or its `landed` entry, and that a file that DID move before a process death is still adopted (first, middle and last entry of a window, and across the 200 boundary).

Applies to both spellings: `Movement/x.md` and exact paths such as `career/x.md`.

## The others
- **L2**: add the tests in the review's table: the odd folder appears or disappears between preview and move; a write error while a case twin exists; "already exists" with only an unrelated file in the folder; first Sync into a missing `DS Compendium/` while `ds compendium/` exists; `landed` merged in the `finally`; withdrawal persisted at once; the twin location check. Confirm each by mutation.
- **L3**: `docs/migrating-to-7.md`: qualify the new paragraph for the case where the user later makes a folder with the exact lower-case name. One plain sentence.
- **L5**: `CompendiumSyncService.ts:223`: do not count a separator when the root is `/`; with a test.
- `CHANGELOG.md`: a second `[FIX]` entry citing `#366`, same form as its neighbours, saying that a note of the user's at the new path of a page the migration did not move is no longer overwritten by the next Sync.

## Tests for B1 (red on `ab87d7ce` first)
Every row of the review's table (file appears before the move, between check and rename, move failed, source vanished, stopped run, process death before the move), in both spellings, through a real Sync afterwards: the user's bytes are unchanged and the path is not in the manifest. Plus the two holes above, and the adoption cases that must keep working.

## Gates
As in r1: tsc and tsc e2e, lint, lint:review, jest, build with sha256, `e2e/specs/sync/`. Also rerun the review's fuzz (`zzFuzz.test.ts`, with `cmp.py`) in a scratch clone and report losing trials on base, `ab87d7ce` and the new head, with the reason for each loss that remains. NOT the full e2e or lifecycle.

Commit as fixup-able steps; the squash into two commits happens in r3. Report: `gh366-r3a-fixes.md`, same contract, logs with the prefix `gh366-r3a-`.
