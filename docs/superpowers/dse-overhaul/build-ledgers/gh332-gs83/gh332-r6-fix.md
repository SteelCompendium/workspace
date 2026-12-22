# gh332 r6: review fix M1, confirmation probe, final battery

**Summary. STATUS: DONE_WITH_CONCERNS.**
1. M1 fixed in `0cbf6d4a` on `gh332-gs83` (not pushed); develop still `16d204f3`, no rebase.
2. Reviewer's wheel probe on the new build: the first card's panel is hidden after the wheel.
3. Probe run 51126414618: F1 0/30, F2 0/30, U1 5/5 red, U2 5/5 red, part5 14/15.
4. Concern: the one part5 red is G-S59 (not G-S83/87/91/112). Alone locally 1/1 ok; ok in the full local run. Cause not established.
5. Battery all green: jest 15772/1 skipped, lifecycle 64/64, e2e 1026/1033 (0 failed, 564/564), freeze 320/320, parity 0/0/24.
6. Follow-up: superproject `docs/handoffs/HANDOFF.md` line 22 still says "until the pointer next moves".

## The fix
- `src/framework/host/adoptView.ts`: the existing `onMove` is also registered for `mouseover` (capture, on `doc`) and removed in `end`. Comments updated, with the one sentence on why.
- `styles-source.css` comment and the `.repo-docs/architecture.md` adoptView row updated.
- `test/dom/framework/view-adoption.test.ts`: one new test (mouseover while detached keeps the hold, while connected ends it); the renew test now counts `mouseover` listeners too.
- Red without the listener: 2 failed / 83 passed (`logs/jest-red.log`); with it 85/85 (`logs/jest-green.log`).
- CHANGELOG bullet: read again, still true, unchanged.
- No lifecycle scenario added.

## Wheel probe (reviewer's `patch.py` on a scratch clone at `0cbf6d4a`, `R4=wheel`)
- Before: card 1 `hov:true hold:false op:1 pe:auto`; card 2 `op:0`.
- Wheel 82 px, at +500/+2000/+4000 ms: card 1 `hov:false hold:false op:0 pe:none`; card 2 `hov:true op:1 pe:auto`.

## Probe run 51126414618 (branch `gh332-probe-confirm` @ `37c740aa`, attempt 1, 29/29 jobs, not re-run)

| arm | harness | product | delay | cells | runs | red runs |
|---|---|---|---|---|---|---|
| F1 | old + lever | new | 100 | 2 | 10 | 0 |
| F1 | old + lever | new | 150 | 2 | 10 | 0 |
| F1 | old + lever | new | 200 | 2 | 10 | 0 |
| U1 | old + lever | old | 150 | 1 | 5 | 5 |
| U2 | new | old | - | 1 | 5 | 5 |
| F2 | new | new | - | 6 | 30 | 0 |
| part5 | new | new | - | 15 | 15 | 1 (G-S59; G-S83 ok 15/15) |

- U1: "the pointer never hits": rv 5, lp 5.
- U2: "the pencil vanished": lp 5, pane rv 5, rv 4; the fifth rv (iteration 1) is the known #331 `link to the previewed note is drawn` timeout.
- sha256 (first 8): harness old+lever `63089db3`, new `c44f93da`; adoptView.ts old `3b6f0b40`, new `5f738ced`; styles-source.css old `763b8355`, new `df36413d`. Every cell matches its arm. The old files are byte-identical to develop `16d204f3`.
- The old-lever harness was rebuilt from develop `16d204f3`'s harness with r3's lever edits.

### The part5 red (`part5 c=6`, job 157885294763)
`G-S59 FAIL: page eval failed: TypeError: Cannot read properties of undefined (reading 'getBoundingClientRect')`, twice. It was the job's first scenario. Phase (a) reports one write latency of three, (b) and (c) report all of theirs, so the two errors are very likely (a) writes 2 and 3, in `parkReading`, finding no tracker in the Reading pane (inferred, not observed). Phase (a) sends no pointer input, and the hold only sets an attribute on a root the pointer is on. Its screenshot is the end-of-scenario one and shows the `other` note only. Alone on `0cbf6d4a`: `done: 1/1 ok, 0 failed` (`logs/gs59-alone.log`). Full local run: G-S59 ok.

## Battery at `0cbf6d4a` (all rc 0, `logs/gates.txt`)
| gate | result |
|---|---|
| tsc (incl. `e2e`), build | clean |
| check-parts | 7 parts, 64 scenarios, each in exactly one part |
| lint / lint:review | 0 errors (1 warning) / 0 errors, 42 warnings |
| jest | 15772 passed, 1 skipped (344 suites passed, 1 skipped) |
| lifecycle (flock) | `done: 64/64 ok, 0 failed` |
| e2e (flock) | `done: 1026/1033 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` |
| strict shots | `shots strict: OK`, 656 PNGs (private HOME, 1.15.1 asar) |
| freeze | `320/320` |
| parity (private HOME) | 0 gaps, 0 undeclared, 24 declared |

Worktree clean after the battery.

## Left on origin / local
`gh332-probe-confirm` is still on origin (with `gh332-probe-arms`, `gh332-probe-diag`): to delete at the end of the effort. `gh332-gs83` not pushed.

## Not verified
- The cause of the G-S59 red.
- Popout windows and touch devices in a real Obsidian.
- A Live Preview pane (not covered by this fix, #334).

Drive-by fixes: none.

## Evidence (`/tmp/claude-1000/s/064837149387/scratchpad/gh332-r6-impl/`)
- `logs/`: all gate logs, `wheel.log`, `jest-red.log`, `jest-green.log`, `gs59-alone.log`.
- `probe-logs/tally.txt`, `probe-logs/all/`: tally and all 29 job logs.
- `evidence/arm-part5-none-6/`: the G-S59 artifact. `arms/`: the arm inputs.
