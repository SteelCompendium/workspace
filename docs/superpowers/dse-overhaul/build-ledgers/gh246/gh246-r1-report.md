# gh246 r1 report (implementer)

## Executive summary
- Status: DONE. Head `0328c0116444d254d93449393037e26bb65872eb`, base `29829577` (origin/develop did not move), 3 commits, tree clean, not pushed.
- D1 to D6 implemented; the logic is in `src/elements/montage/model.ts`. No view, CSS or baseline file touched.
- tsc (+ `-p e2e`) clean; lint 0 errors / 1 warning; `lint:review` 0 errors / 42 warnings; build exit 0.
- jest 16348 passed / 2 skipped / 0 failed; e2e `--element=montage` 156/156 ok (partial run, coverage gate skipped).
- Red proof (old `model.ts`): 50 failed, 276 passed of 326 in the two wrong-types suites.
- Visible consequence: after Reopen on `rounds: 0` / `current_round: 0` the note keeps `current_round: 0` (it reads as round 1).
- NOT run: full e2e, lifecycle, shots, freeze, parity.

## What changed (`model.ts`)
- `readAs(key, raw, rounds)` (new): the read rule, including D2 for `rounds` / `current_round`. Other four number keys read as before.
- `readNumber` remembers the raw value whenever it is not the value it reads as (`Object.is`); `TypedValues.numbers` now holds raw values only.
- `typedNumber` re-reads the raw value against the CURRENT `rounds` and writes it only if that equals the model's number.
- `endMontageRound` is capped at `rounds + 1`. No UI path reaches the cap (End round is not drawn on a complete montage); it is there so the D3 invariant holds for every mutator.
- Consumers (`OutcomeBandView.buildTop`, `HeadView`, `BoardView`, `LogActionModal`, `view.ts`, `definition.ts`): read, not edited. `montagePreviousRound` keeps its `Math.min(..., rounds)`.

## Consequence of the write-back rule
A typed value that still reads as the card's number stays in the note as typed. So Reopen on `rounds: 0` / `current_round: 0` writes `rounds: 1` and leaves `current_round: 0`; the card and a re-read both say Round 1 / 1. My first DOM test expected `1` there and failed; I changed the expectation (commit `ccb6d0c1`). `rounds: 2` / `current_round: 99` writes 3 / 3, as D3 says.

## Tests
- `test/unit/model/montage-wrong-types.test.ts`: read-value tables, write-back both ways, Reopen cases, grid of 289 typed pairs x 10 mutators (each followed by Add a round), Reopen-always-live over the grid.
- `test/dom/elements/montage-wrong-types.test.ts`: the three issue cases plus lowered `rounds`.
- `e2e/specs/montage/wrong-values.e2e.ts`: `[MONT-W12]`, fixture `e2e/vaults/shipped/Montage/past-end.md`, README row. It redraws the Reading view (`previewMode.rerender(true)`) after the write.
- Existing tests changed: one table in the unit file ("a quoted number in a number key"). The `"0"`, `"3.5"`, `"-1"` rows no longer include `rounds` / `current_round`, because they pinned reads of 3.5 and -1 as rounds, and 0 / 3.5 / -1 as the round in play. Those inputs are now in the range table. No other existing assertion changed.

## Docs
- `CHANGELOG.md` Unreleased: one `[FIX]` bullet (#246).
- `docs/gm-trackers.md`: the `rounds` and `current_round` table rows.

## Gates (measured)
| Gate | Result |
|---|---|
| `npm run tsc` | exit 0 (repeated at head: both exit 0) |
| `npm run lint` | 0 errors, 1 warning (at head) |
| `npm run lint:review` | 0 errors, 42 warnings (at head) |
| `npx jest` | 16348 passed, 2 skipped, 16350 total; 352 suites passed, 1 skipped (test content as at head) |
| `npm run build` | exit 0 (at `3fc77d16`; `src/` unchanged since) |
| `npm run e2e -- --element=montage` | 156/156 ok, 0 failed, 0 known-bug, 81/564 pairs (gate skipped) |

Load average was 15 to 22 during the second jest run and the e2e run; nothing failed. The e2e log has two `stale element - terminating request` webdriver warnings in worker 0-5; every test passed.

## Not verified
- Full e2e, lifecycle, shots, freeze, parity (per brief).
- That freeze does not move is inferred: all montage fixtures under `src/elements/montage/*.yaml` have in-range round values.
- `[MONT-W12]` was not run against the old `model.ts`; the red proof is jest only.
- No look at the card by eye.

## Drive-by fixes
None.

## Follow-ups (not changed)
- A huge finite `rounds` (e.g. `1000000000`) still draws that many columns; no upper bound was specified.
- The folded summary line reads `round 3` on a finished 2-round montage (`definition.ts` prints `current_round`, which is `rounds + 1` when the rounds ran out). This predates the change.
- Tallies and limits (`successes: -1`, `failure_limit: 2.5`) are still shown as typed (D5).

## Artifacts
Logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh246-r1-impl9k/`: `tsc.log`, `tsc2.log`, `lint2.log`, `lintreview2.log`, `jest.log` (first run, 1 failed), `jest2.log`, `build.log`, `e2e.log`, `red.log`.
