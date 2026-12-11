# SC-694 r5 scoped re-review (dse 68db1114..614ae1b7, superproject 7c04393a)

## Executive summary
1. **Verdict: LAND-READY.** Counts: CRITICAL 0, HIGH 0, MEDIUM 0, LOW 1, INFO 3. LOW-1 is the owner's call and does not block.
2. **O2 holds.** The trees match the reviewed commits: 50c183a3=68db1114 (460e91a6), a928eb2c=27f1b40a (b8280f20), cbffa6d1=85e91cf7 (5195b090). `%(trailers)` is empty on all 5 dse branch commits and on 7c04393a. No commit message contains "claude".
3. **O4, O6 and the sort drive-by are correct.** Each one's mutant is caught. The record-incoming-hash mutant now fails SYNC-S04 at the second Sync of v2, as O6 intended.
4. **LOW-1: O5 is incomplete for the case that motivated it.** In the real md-dse tree, `perk.md` sits at `feature/<class>/level-N/perk.md`, so two kept Perks at the same level read "(level-2/perk, level-2/perk)". Of the 667 files with a repeated basename, 399 still collide at parent/name.
5. **Docs are true.** One INFO wording nit in `docs/compendium-sync.md` ("since the last sync").
6. **SC-710 is untouched.** The delta has 5 files and none is `CompendiumMigration.ts` or `main.ts`.
7. **Gates on the worktree at 614ae1b7:**
   - tsc 0, lint 0
   - jest (fresh) 15030 passed / 2 skipped
   - e2e full 938/957 ok, 0 failed, 19 known-bug, 540/540
   - e2e sync element 93/103 ok, 0 failed, 10 known-bug
   - styles.css 50436d6b…37e98 before and after
8. **Tree.** dse is clean before and after. The superproject shows ` M draw-steel-elements` (the unstaged pointer) before and after, as I found it. I touched nothing in it.

## Findings

### LOW-1: parent/name still collides in the real compendium (O5)
- **Where.** `src/data/CompendiumSyncService.ts:533-542` (`keptNoteNames`). The doc comment claims "two kept notes never read as the same one". That is false.
- **Scenario.** Probe R2: the user edits `feature/fury/level-2/perk.md` and `feature/summoner/level-2/perk.md`, then a release changes both. The Notice reads "(level-2/perk, level-2/perk)".
- **Size in the shipped md-dse tree.** 667 files share a basename. At parent/name, 131 keys still collide, covering 399 files. `level-2/perk`, `level-4/skill`, `level-10/characteristic-increase` and others each repeat 11 times. The console list has the full paths.
- **Fix, optional.** Use the shortest suffix that is unique within the list: grow from 1 segment until no other kept path shares it. That yields `fury/level-2/perk, summoner/level-2/perk`. Add that pair to the parent/name DOM test. Or keep the current logic and correct the comment.

### INFO-1: nothing tests the console list's sort
Mutant N4 survives jest. It puts the unsorted `report.keptEdited` in the console payload while the Notice stays sorted. Optional fix: in the parent/name test, assert the exact `keptEditedNotes` array (`['kit/panther.md', 'perk/level-1/perk.md', 'perk/level-10/perk.md']`).

### INFO-2: "since the last sync" in docs/compendium-sync.md
The new bullet says "a note that you have edited since the last sync". The code compares against the hash recorded at install. A note kept on an earlier Sync (edited before the last one) is still kept and reported. Optional fix: say "since Sync installed it". Everything else in the bullet is true:
- the summary text
- the second Notice, with up to five names then "and N more"
- the full list in the console
- delete the note and Sync again to get the release text
- undo the edit by hand and Sync updates the note again
- any byte change counts as an edit, including CRLF or a trailing newline

### INFO-3: the probes confirm the edge cases
- Three repeats plus a mixed pair plus a unique name (R1): "(a/skill, b/skill, level-1/perk, level-2/perk, level-3/perk and 1 more)". The truncation and the count are right.
- A repeat at the root plus a case-only difference (R3): "(perk, x/perk, Perk)". Correct, because `Perk` and `perk` are distinct names.
- 7 notes settled out of order (R4): the Notice and the console are sorted by path, the Notice shows "(a, b, c, d, e and 2 more)", and the summary says "7 kept (you edited them)."
- A non-.md file (R5): "(token.png)", and "1 kept (you edited it)."
- The disambiguation counts the whole list, so a name among the first five can show as parent/name because its twin is hidden in "and N more". That is acceptable.
- The changelog lines (dse and workspace) are true. The singular wording was added, and the migration exceptions were dropped per O7.

## Mutants (scratch clone at 614ae1b7)

Jest subset: `test/dom/framework/syncCompendium*` + `test/unit/data/compendiumSync*`, 230 tests. e2e: `--only=SYNC-S04,SYNC-K03`.

| id | mutation | result |
|---|---|---|
| N0 | none | jest 230/230 green |
| N1 | O4 reverted (always "them") | CAUGHT by jest (1) |
| N2 | O5 reverted (basename only) | CAUGHT by jest (1) |
| N3 | sort removed | CAUGHT by jest (1, the parent/name test) |
| N4 | console list unsorted | SURVIVED (INFO-1) |
| N5 | repeat threshold > 2 | CAUGHT by jest (1) |
| N6 | `slice(-2)` → `slice(-1)` | CAUGHT by jest (1) |
| N7 | reverse sort | CAUGHT by jest (3) |
| E0 | none | e2e 2/2 ok |
| E2 | record the incoming hash for a kept note | **CAUGHT by e2e**: SYNC-S04 times out at the second Sync's "0 new, 0 updated, 0 removed, 1 kept (you edited it)." |
| E4 | O4 reverted | CAUGHT by e2e (SYNC-S04) |

## Evidence

All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r5-review/`:
- **Gate logs:** `gates-exits.log`, `head.txt`, `tsc.log`, `lint.log`, `jest-full.log`, `e2e-full.log`, `e2e-sync.log`, `styles-before.txt`, `styles-after.txt`
- **Probes:** `dse-clone/test/dom/framework/zzSc694R5Probes.test.ts`, run in `probe.log`
- **Mutants:** `mutants.py`, `mutants-jest-driver.log`, `mutants-e2e-driver.log`, `mut-*.log`
