# SC-11 r3b — full dse battery at tip cc14c530

## Summary
- Tip tested: dse branch sc11-release-7-0-0 @ cc14c530 (origin/develop still 3a6b97e5, checked at start and end). No commits this round; worktree clean at the end (appearance.json untouched).
- All gates match the expected numbers; no deviation, no re-run needed.
- tsc (incl. tsc -p e2e) exit 0; lint exit 0 (only the .eslintignore warning).
- jest: 333 suites passed + 1 skipped; 15413 passed / 2 skipped (expected 15413 / 2, fresh, no shots cache).
- lifecycle: 63/64 = union of 7 parts (21+16+9+4+7+4+2); the single failure is G-S112 (SC-719, known). SC-725 folders were moved aside for the run and put back.
- e2e: 1006/1022 ok, 0 failed, 16 known-bug, coverage 558/558 pairs (one uninterrupted full run under the gate lock).
- shots 656 (0 FAIL), freeze 280/280, parity 0 gaps / 0 undeclared / 24 declared. Run in full (the skill's CURRENT entry shows carrying them for a bundle-identical change, but the dispatcher asked for them).

## Exact summary lines
- tsc: exit 0 (r3b-tsc.log); lint: exit 0 (r3b-lint.log)
- jest: Test Suites: 1 skipped, 333 passed, 333 of 334 total / Tests: 2 skipped, 15413 passed, 15415 total
- lifecycle part 1 G-S7a..G-S9a: OBSIDIAN-LIFECYCLE done: 21/21 ok, 0 failed (183 s)
- part 2 G-S9b..G-S40: done: 16/16 ok, 0 failed (325 s)
- part 3 G-S45..G-S64: done: 9/9 ok, 0 failed (404 s)
- part 4 G-S57 G-S62 G-S61 G-S56: done: 4/4 ok, 0 failed (295 s)
- part 5 G-S59..G-S91: done: 7/7 ok, 0 failed (391 s)
- part 6 G-S92 G-S96 G-S97 G-S99: done: 4/4 ok, 0 failed (293 s)
- part 7 G-S108 G-S112 G-S115: done: 2/3 ok, 1 failed — G-S112 FAIL (a) Reading view ... "the hover's part does not start with the heading line's LF ("\r\n`"): the CRLF slice was not reached" = SC-719 (Obsidian 1.16.1 no longer writes the line break); kept temp dir /tmp/dse-obsidian-lifecycle-23bTBE holds its FAIL screenshots
- e2e: OBSIDIAN-E2E pointer parked at 0,0 on :200 ... / OBSIDIAN-E2E done: 1006/1022 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs (10:49-10:57, 8 min; load 3-5)
- shots: exit 0, 656 PNGs, 0 FAIL ("all shots written to .../visual-harness/shots")
- freeze: freeze OK (280/280 frozen print PNGs byte-identical — steel-print twin + steel-realprint since SC-170)
- parity: **0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).** exit 0

## Notes
- Lifecycle and e2e ran under flock /tmp/dse-full-gate.lock; host load at start 0.7-11, no contention seen.
- Logs: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-r1-docsshots/r3b-{tsc,lint,jest,lc1..lc7,e2e,shots,freeze,parity}.log with matching .exit/.start/.end files.
