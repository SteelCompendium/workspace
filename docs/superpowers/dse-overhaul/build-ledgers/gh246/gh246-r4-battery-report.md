# gh246 r4: rebase onto develop fa4dc3e2 and full battery

## Executive summary
- Rebased gh246 from 29829577 onto fa4dc3e2 (develop). Clean, no conflict. New head b16117e2.
- range-diff: three commits, all equal (=). package.json and package-lock.json unchanged between bases, so no npm ci.
- Every gate matches the r4 table: tsc, tsc e2e, build exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; lifecycle 66/66; e2e 1040/1047 ok, 0 failed, 7 known-bug, 564/564 pairs; shots strict OK, 656 PNGs, exit 0; freeze 320/320; parity 0 gaps / 0 undeclared / 24 declared; jest 16333 passed, 1 skipped.
- No source edits, no push, no tracker calls. Worktree tree clean after the run.
- Shots ran with the private HOME (/tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/home) holding a copy of obsidian-1.15.1.asar.

## Rebase
```
1:  3fc77d16 = 1:  e3b0d2cd fix(montage): hold hand-typed round values in range (#246)
2:  ccb6d0c1 = 2:  c128dc92 test(montage): a typed current_round 0 stays typed after Reopen (#246)
3:  0328c011 = 3:  b16117e2 test(montage): name the Reopen cases (#246)
```

## Gates (summary lines verbatim)
- tsc: exit 0 (no output); tsc -p e2e: exit 0; build: exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/gate1.log
- lint: `✖ 1 problem (0 errors, 1 warning)` (exit 0). Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/gate1.log
- lint:review: `✖ 42 problems (0 errors, 42 warnings)`, exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/gate1.log
- lifecycle: `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/lifecycle.log
- e2e: `OBSIDIAN-E2E done: 1040/1047 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/e2e.log
- shots: `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`, 656 "ok" lines, exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/shots.log
- freeze: `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`, exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/freeze.log
- parity: `**0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).**`, exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/parity.log
- jest: `Tests:       1 skipped, 16333 passed, 16334 total`, exit 0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/jest.log

## Differences from the table
- None in counts. Jest log contains TypeError stack traces from findDriftedTokens; jest still reports 0 failed and exit 0. Inferred to be expected negative-path output, not verified further.
- Lifecycle and e2e waited on the host lock (other effort held it); no effect on results.

## Measured
- Head: b16117e2 (gh246 branch, plugin repo).
- sha256 main.js: 3b1523722d448cd684579fe047b9ea0de92b17bad39d9130b3155a6b2c806020 (from the gate-1 build)
- sha256 styles.css: 9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a (from the gate-1 build)
- Load: about 20 at start, 1 to 3 during gates.

## Not verified
- Obsidian shots ground truth (step 8) not run, out of scope.
- Main.js and styles.css were deleted by the jest step (per battery order); the sha256 values above are from the build.

Drive-by fixes: none.
Follow-ups: none.

Logs dir: /tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery
