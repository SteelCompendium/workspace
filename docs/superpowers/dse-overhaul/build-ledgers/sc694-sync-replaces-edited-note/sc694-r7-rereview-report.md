# SC-694 r7 scoped re-review (dse 614ae1b7..1eb38754)

## Executive summary
1. **Verdict: LAND-READY.** Severity counts: CRITICAL 0, HIGH 0, MEDIUM 0, LOW 1, INFO 1. The LOW is the owner's call and does not block.
2. **O8: the shortest-unique-suffix logic is correct.** I ran the exact function over all 3093 shipped md-dse paths (every one kept): no two names come out the same. All the shapes you asked for come out right:
   - R2 pair: `fury/level-2/perk, summoner/level-2/perk`
   - a root path that is a suffix of another: `perk, x/perk`
   - a whole path that is a suffix of another: `a/b/perk, b/perk`
   - a case-only difference: `Perk` stays distinct from `perk`
   - 3- and 4-deep collisions: `a/b/c/deep, y/c/deep, x/b/c/deep`; `q/w/e/r/deep, x/e/r/deep, z/w/e/r/deep`
3. **The doc comment is now true.**
4. **O9: the console-array assertion kills the unsorted-console mutant.** That mutant survived in r5 and is caught now. Three more mutants of the new logic are caught too (depth capped at 2, self-compare, basename fallback).
5. **O10: the docs wording is right.** "edited since Sync installed it" matches the code, which compares against the hash recorded at install.
6. **Trailers:** none on 1eb38754 (`%(trailers)` is empty and the message has no "claude").
7. **LOW-1: the name logic is quadratic and runs on the UI thread.** With all 3093 notes kept it takes about 2.25 s in Node.
8. **Gates (worktree at 1eb38754):**
   - tsc 0, lint 0
   - jest (fresh) 15031 passed / 2 skipped
   - e2e sync element 93/103 ok, 0 failed, 10 known-bug
   - styles.css 50436d6b…37e98 before and after
9. **Tree:** dse is clean before and after. The superproject shows ` M draw-steel-elements` (the unstaged pointer) before and after, as I found it.

## Findings

### LOW-1: `keptNoteNames` is O(n²) and runs on the UI thread
- **Where.** `src/data/CompendiumSyncService.ts:538-548`. For each path, at each depth, it scans every other path and rebuilds `slice().join()` strings.
- **Measured.** I ran the function copied verbatim from 1eb38754, under Node, over the real md-dse path list:

  | kept notes | time |
  |---|---|
  | 100 | 3 ms |
  | 500 | 51 ms |
  | 1000 | 214 ms |
  | 3093 | 2251 ms |

- **Scenario.** A user runs a whole-vault formatter or search-and-replace, or a plugin that normalises line endings (r3 INFO-1), over the compendium. A release then changes most notes. The Notice code freezes Obsidian for about 2 s at the end of Sync. Only 5 names are ever shown.
- **Fix, optional.** Keep the semantics and make it linear. At each depth, build one `Map<suffix, count>` over all paths, then pick for each path the first depth whose count is 1. `suffix(q, d)` for a shorter `q` is its whole path, the same as today. This is O(n × max depth). A cheaper alternative: compute names only for the first 5 shown, still checking uniqueness against the whole list (O(5n)).

### INFO-1: a path and its extension-less twin get the same name
- **Scenario.** `rule/perk.md` and an extension-less `rule/perk` both show as `rule/perk`, because `.md` is stripped before the comparison.
- **Real data.** The shipped md-dse tree has 0 extension-less files, so this cannot happen there. No action.

## Probes (scratch clone, real plugin through `makeSyncHarness`)
- Q1 (R2 pair), Q2 (`perk.md`, `x/perk.md`, `y/Perk.md` → "(perk, x/perk, Perk)") and Q3 (`a/b/perk.md`, `b/perk.md` → "(a/b/perk, b/perk)") pass.
- Q4 (4-deep): output "(q/w/e/r/deep, x/e/r/deep, z/w/e/r/deep)". The output is correct. My test expected a different order, which was my error: the list is sorted by full path, and `q/w/…` sorts before `q/x/…`.
- Standalone run over the full md-dse list plus contrived shapes: 0 duplicate outputs on real data. The only duplicate in the contrived set is INFO-1's pair.

## Mutants

Jest subset: `test/dom/framework/syncCompendium*` + `test/unit/data/compendiumSync*`, 231 tests.

| id | mutation | result |
|---|---|---|
| R0 | none | 231/231 green |
| R1 | console list unsorted (r5 N4) | CAUGHT (the sorted-console assertion) |
| R2 | suffix depth capped at 2 (the old parent/name) | CAUGHT (2) |
| R3 | drop `j !== i` (compares a path with itself) | CAUGHT (5) |
| R4 | fall back to the basename instead of the full path | CAUGHT (1) |

## Evidence

All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r7-review/`:
- **Gate logs:** `gates-exits.log`, `head.txt`, `tsc.log`, `lint.log`, `jest-full.log`, `e2e-sync.log`, `styles-before.txt`, `styles-after.txt`
- **Probes:** `dse-clone/test/dom/framework/zzSc694R7Probes.test.ts`, output in `probe.log`
- **Timing:** `fn.js` (verbatim copy), `timing.js`, `mddse-paths.txt`
- **Mutants:** `mutants.py`, `mutants-driver.log`, `mut-*.log`
