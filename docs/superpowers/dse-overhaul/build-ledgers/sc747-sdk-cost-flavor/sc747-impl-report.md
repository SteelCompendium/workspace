# SC-747 implementer report

## Executive summary
- DONE. Commit 4eb6517a092d9f21e4a13651b51b27425149aece on sc747-sdk-cost-flavor, rebased on origin/v3 efeecb5. Not pushed.
- `Statblock` and `StatblockDTO` carry optional `cost` and `flavor`; undefined or "" is not written.
- Build clean at both. Jest: efeecb5 16/16 suites, 461 tests; head 16/16 suites, 466 tests, 0 failed.
- Corpus (527 statblocks): cost/flavor lost 67/53 at efeecb5, 0/0 at head; no other key changed.
- `git diff efeecb5..HEAD`: model, DTO, parity test, changelog only (38 insertions).
- No XML reader/writer found in the SDK, so tests and changelog say JSON and YAML only.

## Changes
- `src/model/Statblock.ts`, `src/dto/StatblockDTO.ts`: `flavor?: string`, `cost?: string`.
- `StatblockDTO.partialFromModel`: `if (model.flavor) ...`, `if (model.cost) ...`. `fromDTO` unchanged.
- `src/__tests__/io/dto-field-parity.test.ts`: 5 tests (DTO round trip; keys absent when unset; keys absent when "";
  JSON writer/reader; YAML writer/reader), one header comment line.
- `CHANGELOG.md`: one bullet under `## Unreleased`, after the SC-746 bullets, which are unchanged.
  The rebase applied without a conflict but placed the bullet first; it was moved and the commit amended.
- No attribution trailer in the commit message.

## Tests first (run on the old base 940f281)
- Tests only: the suite failed to compile (TS2353/TS2339, `cost`/`flavor` unknown).
- Declarations added, no copy: 3 failed, 9 passed of 12 (DTO round trip, JSON, YAML).
  The two omission tests pass in that state, as expected.

## Gates
| | efeecb5 (detached) | head 4eb6517 |
|---|---|---|
| `npm run build` | exit 0 | exit 0 |
| `npx jest` | 16/16 suites, 461 passed | 16/16 suites, 466 passed |
| corpus `cost` lost (of 67) | 67 | 0 |
| corpus `flavor` lost (of 53) | 53 | 0 |

Key comparison of all 527 `toDTO()` outputs, head against efeecb5: the only differing keys are `cost` (67 records)
and `flavor` (53 records).

Old base 940f281, before any change: 16/16 suites, 448 tests (matches the brief).

`node_modules` was missing and `package-lock.json` is gitignored, so dependencies came from `npm install`, not `npm ci`.

## Drive-by fixes
None.

## Follow-ups
- The sc-md statblock reader and writer still do not carry `cost` or `flavor` (out of scope by ruling).
- `Feature` still does not carry `ability` (out of scope by ruling; already noted in the 3.1.1 changelog).
- `fast-xml-parser` is listed in `package.json` dependencies, but a case-insensitive search for "xml" under `src/`
  finds nothing.

## Artifacts
Under /tmp/claude-1000/s/281410877227/scratchpad/sc747-impl/:
- sc747-corpus.js (corpus check)
- sc747-rebased-gates.sh, sc747-rebased-gates.log (the numbers that count)
- sc747-baseline.sh, sc747-baseline.log (940f281)
- sc747-red.sh, sc747-red.log, sc747-red2.log
