# SC-746 implementer report

## Executive summary
- DONE. Commit `210cdd4` on `sc746-sdk-stamina-pipe`; origin/v3 still `940f281` (no rebase). Not pushed.
- Build clean. Tests 16/16 suites, 460 passed, 0 failed (448 baseline + 12 new).
- Corpus (527 statblocks, data-unified `9638b880c`): stamina 46 -> 0, free_strike 46 -> 0, stability 18 -> 0, ev 85 -> 0.
- Writer diff: exactly the 46 stamina-pipe records differ, only in table lines (escape and padding).
- Still mismatching before and after, not fixed: `metadata` 527, `features` 160.

## Changes
- `MarkdownStatblockWriter.ts`: escapes `|` as `\|` in every table cell before the widths are computed.
- `MarkdownStatblockReader.ts`: `splitRow` tokenizes, splits only on unescaped pipes, unescapes `\|`, and keeps a
  trailing escaped pipe. No lookbehind (grep of `src/` for `(?<=` / `(?<!` finds nothing). A bare `EV` cell reads as
  `ev: ""`. Class comment added.
- `README.md` (Serialization), `CHANGELOG.md` (Unreleased; the "The writer is unchanged" sentence reworded).
- Tests: 11 in the reader test file, 1 exact-output test in the writer test file.

## Gates
- Baseline at 940f281 before editing: build clean, 16/16 suites, 448 tests.
- After: `npm run build` clean; `npm test` 16/16 suites, 460/460.
- Red check, final statblock tests on 940f281 sources: 7 failed, 88 passed (95). The 5 new tests that pass there pin
  unchanged behaviour (empty and `-` EV cells, three `EV x` forms).

## Corpus check
    statblock records: 527
    BEFORE errors 0, mismatches: features 160, metadata 527, ev 85, stamina 46, free_strike 46, stability 18
    AFTER  errors 0, mismatches: features 160, metadata 527
    writer diff: differing records 46; records with a stamina pipe 46; differs-without-pipe or
    pipe-without-diff 0; changed non-table lines 0; lines changed beyond escape + padding 0

## Fix round r2 (review L1, L2, N1, N2)
- New commit `efeecb5` on top of `210cdd4`: one test (header-cell pipe and lone backslash), README and class-comment
  wording. No source logic change. Not pushed.
- `npm run build` clean; `npm test` 16/16 suites, 461 passed.
- Mutation check on scratch copies: reverting `toRow(allRows[0], …)` to `row0`, or dropping the lone-backslash regex
  alternative, each makes exactly the new test fail (1 failed, 95 passed of 96).

## Drive-by fixes
None.

## Follow-ups
- Statblock sc-md round trip changes `features` in 160 of 527 records. Records affected per feature sub-field:
  usage 97, keywords 97, cost 61, ability_type 61, effects 40, icon 14. Same count before and after this change. It goes
  through `MarkdownFeatureWriter`/`Reader`, which are out of scope. Cause not investigated.
- Statblock sc-md round trip drops `metadata` (keys `scc`, `source`) in 527 of 527: the writer emits no frontmatter and
  the reader skips it.

## Scratch artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc746-impl-r1/`: `corpus-sc746.js`, `corpus-result-sc746.log`,
`features-sc746.js`, `features-result-sc746.log`, `test-base-sc746.log`, `test-red-final-sc746.log`,
`test-final-sc746.log`, `build-after-sc746.log`.
