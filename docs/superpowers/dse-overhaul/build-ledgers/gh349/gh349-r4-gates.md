# gh349 r4: gates on ee569d82 (report)

## Summary
- Every gate passed on ee569d82 (HEAD at start and end; base 53d5ae53, develop not fetched or rebased as instructed).
- e2e 1050/1057 ok, 0 failed, 7 known-bug, coverage 564/564 pairs (exit 0).
- lifecycle parts 1-7: 21, 16, 9, 4, 7, 4, 5, all ok (66/66), exit 0 each.
- shots strict exit 0, 656 PNGs, 0 FAIL; freeze 320/320 OK.
- tsc, tsc -p e2e clean (exit 0); lint 0 errors 1 warning; lint:review 0 errors 42 warnings.
- jest 16467 passed / 1 skipped (353 passed, 1 skipped suite); parity 0 gaps / 0 undeclared / 24 declared.
- main.js and styles.css sha256 match the expected values after lifecycle and after the full run.
- git status clean at start and end.

## Runs (all exit codes from a script file)
Run dir: /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245
| gate | exit | seconds | load at start | log |
|---|---|---|---|---|
| e2e (under lock) | 0 | 738 | 1.48 (ran after lock) | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/e2e.log |
| lifecycle part 1/7 (lock) | 0 | 978 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-1.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-1.log |
| lifecycle part 2/7 (lock) | 0 | 322 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-2.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-2.log |
| lifecycle part 3/7 (lock) | 0 | 382 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-3.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-3.log |
| lifecycle part 4/7 (lock) | 0 | 2443 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-4.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-4.log |
| lifecycle part 5/7 (lock) | 0 | 1307 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-5.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-5.log |
| lifecycle part 6/7 (lock) | 0 | 310 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-6.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-6.log |
| lifecycle part 7/7 (lock) | 0 | 372 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-7.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lifecycle-7.log |
| shots (DSE_SHOTS_STRICT=1) | 0 | 839 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/shots.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/shots.log |
| freeze | 0 | 0 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/freeze.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/freeze.log |
| tsc | 0 | 17 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/tsc.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/tsc.log |
| tsc -p e2e | 0 | 4 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/tsce.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/tsce.log |
| lint | 0 | 33 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lint.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lint.log |
| lint:review | 0 | 24 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lint-review.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/lint-review.log |
| jest | 0 | 102 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/jest.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/jest.log |
| parity | 0 | 7 | see /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/parity.uptime | /tmp/claude-1000/s/281410877227/scratchpad/gh349-r4-gates-1798260368-3286245/parity.log |

Exact summary lines:
- e2e: `OBSIDIAN-E2E done: 1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`
- lifecycle: `OBSIDIAN-LIFECYCLE done: 21/21`, `16/16`, `9/9`, `4/4`, `7/7`, `4/4`, `5/5` (all 0 failed)
- shots: `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`; host-copy pin OK line present; OBSIDIAN HOST COPY NOTICE present (installed Obsidian 1.16.2 newer than pinned 1.15.1, informational); 656 PNGs newer than run start; 0 FAIL lines
- freeze: `freeze OK (320/320 frozen print PNGs byte-identical ...)`
- lint: `✖ 1 problem (0 errors, 1 warning)`
- lint:review: `✖ 42 problems (0 errors, 42 warnings)`
- jest: `Tests:       1 skipped, 16467 passed, 16468 total`; `Test Suites: 1 skipped, 353 passed, 353 of 354 total`
- parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).`

## Hashes (after lifecycle builds, and after the full run)
- main.js 64c6bf872fe569f921d5c3bd0bb38476a16b77643634c88ad75a91a8e7a057c7
- styles.css 663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37

## Notes
- The first attempt used a run directory that an earlier session had already written into (stale e2e/lc files). Its waiting processes were stopped before e2e began; no gate from that attempt is reported. Only the fresh directory above is evidence.
- Load average was high (up to ~33) during lock waits from other owners; no gate was rerun. No flake suspicion was raised.
- Not verified: develop was not fetched (per instruction), so the base is 53d5ae53 as stated.
