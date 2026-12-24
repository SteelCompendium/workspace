# SC-740 implementation report (round 1 and fix round)

## Executive summary
- Final base `ceb80e08` (dse develop), final head `24f96596`, branch `sc740-roll-two-trailing-numbers`, not pushed.
- `flatBonus` now sums the signed run at the end of a roll line (R1-R3); a flat negative bonus shows "1d6-2" (R4).
- Static gates at `24f96596`: tsc clean, lint 0/1, lint:review 0/42, jest 15923 passed / 2 skipped, build clean, styles.css sha256 unchanged.
- Review findings L1, L2, L3 fixed (tests and changelog only); each new test fails under its mutation.
- At `24f96596`: lifecycle 65/65, 0 failed; e2e 1031/1038 ok, 0 failed, 7 known-bug, coverage 564/564.

## Commits (final, on ceb80e08)
- `9a20b165` fix(roll): add up every signed number at the end of a roll line (SC-740)
- `e70c1b53` docs: rolling guide and changelog for signed numbers on a roll line (SC-740)
- `f530323d` fix(roll): type check for the flat dice text (SC-740)
- `24f96596` test(roll): no-bonus flat text and a negative card bonus; changelog names only shipped features (SC-740)

Earlier shas of the same three round-1 commits: on `76b5d63a` `bc5bc446`, `d3601ba2`, `c411ac5b`; on `480d0381` `ef52fe4a`, `87c74c8d`, `f929f76c` (the reviewed head).

## Round 1
- `src/framework/roll/parse.ts`: signed numbers are peeled off the end of the line one at a time and summed; minus is "-", U+2212 or U+2013; "+ -1" is -1. No lookbehind. Doc comments updated.
- `src/elements/roll/model.ts`: flat text is "1d6-2" for a negative bonus, unchanged for positive and zero.
- `docs/rolling.md`: one sentence, all numbers at the end are added or subtracted. No `ds-roll` user docs make the same claim.
- `CHANGELOG.md`: [FIX] entry under `## Unreleased`.
- No other consumer assumes a non-negative bonus (engine total and breakdown already handle negatives).
- Red first: 7 new tests failed, 47 passed, before the fix.
- The first gate run (at `d3601ba2`) failed tsc and build (TS2532, `FlatDice.bonus` optional); fixed in the third commit.

## Fix round
- L1: `roll.test.ts`, `dice: "1d6"` and `"1d6+2-2"` show "1d6".
- L2: `feature-roll.test.ts`, [6, 6] with "Power Roll + Reason - 1" gives "Tier 1 · 11" and "-1 bonus".
- L3: the SC-740 changelog entry no longer mentions `ds-roll`, `bonus:` or `dice:`.
- Mutations (45 tests in the two files, clean and restored both 45/45):
  - `||` to `??` in model.ts: 2 failed (received "1d60").
  - `> 0` to `>= 0` in model.ts: 2 failed (received "1d6+").
  - card bonus clamped at 0 in rollController.ts: 1 failed (received "Tier 2 · 12").
- All mutations reverted; no `src/` change in `24f96596`.
- Rebase onto `ceb80e08`: one conflict in CHANGELOG.md, both entries kept under one `## Unreleased`.

## Gates at 24f96596
| Gate | Result |
|---|---|
| tsc | exit 0 |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| jest | 15923 passed, 2 skipped; 347 suites passed, 1 skipped (15913 base + 10 new) |
| build | exit 0 |
| styles.css sha256 | 9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a |
| main.js sha256 | 8a4b4845d45650404e9832f3bc4c6be598ca20c2c857cc320fdeba1f2ec2dc44 |
| lifecycle | 65/65 ok, 0 failed (parts 1-7: 21, 16, 9, 4, 7, 4, 4) |
| full e2e | exit 0, 1031/1038 ok, 0 failed, 7 known-bug, coverage 564/564 pairs |

`main.js` and `styles.css` have the same sha256 after `npm run build` and at e2e start. Shots, freeze and parity not run (R6).

## Runs on earlier heads (do not count)
- `76b5d63a` base: lifecycle parts 1-3 passed, then I stopped lifecycle and a part-way e2e for the rebase.
- `f929f76c`: lifecycle parts 1-5 passed (57/57), stopped before part 6 (waiting for the lock); e2e never started. Static gates there: jest 15893 passed / 2 skipped.

## Drive-by fixes:
none

## Follow-ups:
- The released #305 changelog entry also names `ds-roll` and `bonus:`; left as released.
- `src/framework/kit/rollBar.ts` prints negative numbers with U+2212, the result card breakdown and the flat dice text with a hyphen (predates this change).

## Logs
All under `/tmp/claude-1000/s/281410877227/scratchpad/sc740-r1-impl/`:
- `red.log`, `green.log` (round 1)
- `fix-round/{clean,mut1-nullish,mut2-gte,mut3-clamp,restored}.log`, `fix-round/mut{1,2,3}.diff`
- `head-24f96596/{tsc,lint,lintreview,jest,build}.log`, `lc1.log` to `lc7.log`, `e2e.log`
- `old-base-76b5d63a/`, `head-f929f76c/` (earlier heads)
