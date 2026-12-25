# gh249 r6 battery report

## Executive summary
- Head 5c15674e24d09212b73239f9dd5a62ffbe28288b on branch gh249, clean tree before and after. origin/develop = b16117e2 (unchanged, no rebase done).
- All 7 gates match the expected table. No source change, commit, rebase, push or tracker touch.
- Gate 2 and 3 waited on the host lock behind other efforts (gh356 lifecycle parts, gh356 e2e); waiting was not bypassed.
- Load peaked at 17.2 (shots and jest). Load above 15 makes results flake suspects per brief; all results still matched expected numbers.
- Gate 3 coverage driven: 577 (control, kind) pairs; coverage score 564/564.
- Not verified: obsidian-shots (gate 8, skipped by brief table, needs display).

## Gates
| # | Gate | Exit | Summary (verbatim) |
|---|---|---|---|
| 1 | npm run tsc | 0 | clean (no output besides npm banner) |
| 1 | npm run build | 0 | esbuild checks OK |
| 1 | npm run lint | 0 | "1 problem (0 errors, 1 warning)" |
| 1 | npm run lint:review | 0 | "42 problems (0 errors, 42 warnings)" |
| 2 | obsidian-lifecycle (host lock) | 0 | "OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed" |
| 3 | e2e (host lock) | 0 | "OBSIDIAN-E2E done: 1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs" |
| 4 | shots (HOME private, DSE_SHOTS_STRICT=1) | 0 | "shots strict: OK (0 skipped gates; app.css pinned-fetch; emoji font pinned-fetch; host-copy pin OK)"; 656 PNGs |
| 5 | freeze | 0 | "freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)" |
| 6 | parity | 0 | "0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)." |
| 7 | jest (after removing main.js, styles.css) | 0 | "Tests: 1 skipped, 16348 passed, 16349 total"; "Test Suites: 1 skipped, 351 passed, 351 of 352 total" |

## Hashes (gate 1, after build)
- main.js 0d732a7f1b3189bb9d2d84099ce9faec5fe9a89139e858521c49f18481a5100e (matches expected)
- styles.css 9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a (matches expected)

## Differences from table
- None in result values. Notes only: gate 3 reports 577 driven pairs against 564/564 coverage; gate 2 and 3 were queued on the host lock; main.js and styles.css exist again after gate 7 (gitignored artifacts).

## Measured vs inferred
- Measured: every number above, from the run logs.
- Inferred: none.

## Evidence (absolute paths)
- Logs and exit files: /tmp/claude-1000/s/281410877227/scratchpad/gh249-r6-battery/
  - g1-tsc.log, g1-build.log, g1-lint.log, g1-lint-review.log, g1-sha256.txt (+ .exit)
  - g2-lifecycle.log, g3-e2e.log, g4-shots.log, g5-freeze.log, g6-parity.log, g7-jest.log (+ .exit each)
  - Parity report: /home/scott/code/steelCompendium/worktrees/gh249/draw-steel-elements/visual-harness/parity/parity-report.md
  - Coverage: /home/scott/code/steelCompendium/worktrees/gh249/draw-steel-elements/e2e/.out/coverage.json
  - Private HOME for shots: /tmp/claude-1000/s/281410877227/scratchpad/gh249-r6-battery/home/.config/obsidian/

## Drive-by fixes
- None.

## Follow-ups
- None.
