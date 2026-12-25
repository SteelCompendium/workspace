# gh246 final battery report (run 1, head 0328c011)

Executive summary
- Head 0328c0116444d254d93449393037e26bb65872eb, branch gh246, base 29829577 (merge-base). Tree clean before and after.
- Green: tsc, lint, lint:review, build, lifecycle 66/66, e2e 1040/1047 (564/564 pairs), parity 0/0/24, jest 16349 passed / 1 skipped.
- RED: `npm run shots` exited 1 (SHOTS_EXIT=1). Cause: the host-copy drift check in visual-harness/shoot.mjs reports that the Obsidian 1.16.2 app.css no longer matches the copy in the shots harness. Not rerun, not fixed, per brief.
- `npm run freeze` ran right after the red shots and printed 320/320 (exit 0). Its result is reported, but it follows a red shots run, so treat it with that caveat.
- Not done: the battery was not rerun on any rebased head. A peer agent message asked for a rebase onto fa4dc3e2 and a full rerun. I did not do it: it is outside my brief (no branch rewrite), and the message did not come from the user. develop is now at fa4dc3e24dad632093fcc63565ab973c99ea1b94 (was 29829577).

Head and artifacts
- HEAD: 0328c0116444d254d93449393037e26bb65872eb
- origin/develop at run time: fa4dc3e24dad632093fcc63565ab973c99ea1b94 (moved from 29829577 during the run)
- sha256 main.js: 9dc2115695b93c7cbd3ff49960c1b405770a3f4ea96d72d2fe1fd4175eba3b6b
- sha256 styles.css: 9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a
- Both hashes were measured right after the gate 1 build and again at the end of the run; they match.

Gate results (summary lines verbatim)
1. tsc: exit 0, no output. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate1-static.log
   lint: `✖ 1 problem (0 errors, 1 warning)` exit 0 (same log)
   lint:review: `✖ 42 problems (0 errors, 42 warnings)` exit 0 (same log)
   build: exit 0 (same log)
2. Lifecycle: `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`, LIFECYCLE_EXIT=0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate2-lifecycle.log. G-S61 passed. Waited about 30 min on the host lock, held by other efforts.
3. e2e: `OBSIDIAN-E2E done: 1040/1047 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, E2E_EXIT=0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate3-e2e.log. Waited about 50 min on the host lock. The ok and total counts are one higher than the baseline (1039/1046), matching the new MONT-W12.
4. shots: exit 1 (RED). Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate4-shots-freeze.log
   Failing lines, verbatim: `HOST COPY DRIFTED — the host model in visual-harness/shoot.mjs no longer matches the app.css of the Obsidian installed here (/home/scott/.config/obsidian/obsidian-1.16.2.asar, version 1.16.2):` followed by the button rule diff (`button declares` vs `in Obsidian but` vs `in the copy`). The harness asks for a re-extract from this asar, a bump of PINNED_OBSIDIAN, and a rerun.
   freeze: `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`, FREEZE_EXIT=0 (same log). Run after the red shots, see caveat above.
5. parity: `**0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).**`, PARITY_EXIT=0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate5-parity.log
6. jest (after removing main.js and styles.css at the plugin root): `Tests:       1 skipped, 16349 passed, 16350 total`, `Test Suites: 1 skipped, 352 passed, 352 of 353 total`, JEST_EXIT=0. Log: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/gate6-jest.log

Load: 7 to 8 during the run's gates, 24.2 at the end (uptime 09:25).

Measured vs inferred
- Measured: every number above, from the logs.
- Inferred: the shots failure is a harness host-copy drift caused by the newer installed Obsidian 1.16.2. That is what the harness says, but I did not check it.
- Not verified: shots 656 PNG count (the run stopped on the drift check), the 2 obsidian-shots lines, and any rerun on the rebased head.

Drive-by fixes: none.
Follow-ups:
- Shots host-copy drift (Obsidian 1.16.2 vs pinned): needs a harness re-extract and PINNED_OBSIDIAN bump. Owner decision.
- develop moved to fa4dc3e2. A rebase and full battery rerun is still pending and needs the owner's go-ahead.

Logs folder: /tmp/claude-1000/s/281410877227/scratchpad/gh246-battery-final/
