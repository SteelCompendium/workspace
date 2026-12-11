# SC-694 r9 scoped re-review (dse 1eb38754..dcfc44be)

## Executive summary
1. **Verdict: LAND-READY.** Severity counts: CRITICAL 0, HIGH 0, MEDIUM 0, LOW 1, INFO 2. The LOW is optional.
2. **The output is identical to 1eb38754.** I compared the old function and the new one, each copied verbatim from its commit, under Node:
   - the 11 shapes from r7 plus edge cases (exact duplicates, empty list, extension-less file, case variants, `//` segments): 0 differences;
   - all 3093 shipped md-dse paths: identical, with 0 duplicate names;
   - 5000 fuzz lists (small alphabet, so deep collisions and duplicates are common): 0 differences.
3. **Timing on the 3093 real paths:** old 1249 ms, new 12 ms. Over 20 repeats the new code takes 7-11 ms. A synthetic list of 30000 paths takes 168 ms.
4. **The 300 ms jest guard is not flaky, but its headroom is modest (LOW-1).** Durations of the guard's own body, 15 samples each:

   | run | new code |
   |---|---|
   | alone | 6-16 ms |
   | whole suite pinned to 1 core with 11 workers (`taskset -c 0 npx jest -w 11`, the skill's load repro) | 32-126 ms; the suite passed |

   The quadratic mutant takes 719-890 ms on the same body and is caught ("Received: 890"). That leaves about 2.4x headroom on each side of the 300 ms line.
5. **Exporting `keptNoteNames` leaks nothing.** It is a pure function with no state and no vault access. Only `test/unit/data/compendiumSync.test.ts` imports it, and esbuild bundles it inside main.js. lint and tsc are clean.
6. **Trailers:** none on dcfc44be (`%(trailers)` is empty and the message has no "claude").
7. **Gates (worktree at dcfc44be):**
   - tsc 0, lint 0
   - jest (fresh) 15033 passed / 2 skipped
   - e2e sync element 93/103 ok, 0 failed, 10 known-bug
   - styles.css 50436d6b…37e98 before and after
8. **Tree:** dse is clean before and after. The superproject shows ` M draw-steel-elements` (the unstaged pointer) before and after, as I found it.

## Findings

### LOW-1: the timing guard has only about 2.4x headroom each way
- **Where.** `test/unit/data/compendiumSync.test.ts:463-470` (`toBeLessThan(300)` on 3000 paths).
- **Measured.**

  | case | duration |
  |---|---|
  | new code, worst under the 1-core, 11-worker repro | 126 ms |
  | quadratic, alone | about 720 ms |

  300 ms sits near the geometric middle, so a heavier host could approach it from the passing side. The skill reports load 12-57 on this host. A faster CI box could also let a future quadratic regression slip under.
- **Fix, optional.** Widen the gap rather than move the line. With 6000 paths, the linear code costs about 2x and the quadratic code about 4x. Then set the limit to 500 ms. Or keep it as it is: it did not flake under the documented repro.
- **Note.** dse-verify says "tests whose verdict depends on elapsed time must not read the wall clock". That rule is about timing windows, and the equivalence test is the real correctness pin. Two things make this guard acceptable:
  - `xvfbOwned.test.ts:148` has a wall-clock guard too (5000 ms).
  - The guard does not run under fake timers. If someone wraps it in fake timers later, `Date.now` freezes and the guard becomes vacuous.

### INFO-1: the equivalence test's reference is the old algorithm, written out again
`reference()` in the test is a copy of the 1eb38754 quadratic code. That is the right pin. My independent run confirms it matches the shipped old code on real data and fuzz.

### INFO-2: two extra skips in my scratch clone
The 1-core stress run in the scratch clone shows 4 skipped instead of 2. The clone has no visual-harness caches. This is environmental and does not affect the worktree gates.

## Evidence

All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r9-review/`:
- **Gate logs:** `gates-exits.log`, `head.txt`, `tsc.log`, `lint.log`, `jest-full.log`, `e2e-sync.log`, `styles-before.txt`, `styles-after.txt`
- **Equivalence and timing:** `old.js`, `new.js` (verbatim copies from each commit), `equiv.js`, `equiv.log`, `mddse-paths.txt`
- **Guard stress:**
  - probe: `dse-clone/test/unit/data/zzSc694R9Timing.test.ts`
  - logs: `stress-alone.log`, `stress-1core.log`, `stress-exit.log`
  - durations: `timing-alone.txt`, `timing-1core.txt`
- **Quadratic mutant:** `mutant.py`, `mut-quadratic.log`, `timing-quadratic.txt`
