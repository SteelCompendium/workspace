# gh324 r1 — implement: the FAIL screenshot shows the failing state

## Executive summary
- STATUS: DONE_WITH_CONCERNS. Head `f9aae276` on branch `gh324`, base `22a84995` (develop unchanged at fetch time). Not pushed.
- A failed check now takes the picture at once and holds later CDP commands, so cleanup cannot reach the page first.
- CONCERN: 8 scenarios (G-S83, S87, S91, S92, S96, S99, S115, S340) record a trial, clean up, then judge it. A wrong VALUE there pictures the page after cleanup (`evidence/gh324-6-after-2.png`). Waits and throws inside the trial picture correctly.
- Gates: tsc, lint 0/1, lint:review 0/42, jest 16433 passed / 2 skipped, check-parts, lifecycle 66/66; e2e 1045/1052 (7 known-bug), 564/564; sha256 of both bundles unchanged.
- Green full lifecycle: 0 pictures taken by swallowed checks, no scratch dir kept.

## Commits
- `8d8db6f3` test(lifecycle): take the FAIL screenshot when the check fails, not after cleanup (#324)
- `f9aae276` docs(lifecycle): which FAIL screenshot shows what, and how to write a scenario for it (#324)

## Files changed
- `visual-harness/lifecycle-fail-shots.mjs` (new): command gate, recorder, failure list, file writer.
- `test/unit/build/lifecycleFailShots.test.ts` (new, 13 tests).
- `visual-harness/obsidian-lifecycle.mjs`: `Cdp.call`/`send`/gate, `t.fail`, `t.problems`, `t.cellProblems`, `t.ev`/`waitFor`/`expect`, main loop, header comment, lists and throws below.
- `.repo-docs/ci-cd.md`, `.github/workflows/plugin-ci.yml` (comment only), `visual-harness/README.md`.

## Design as built
- `Cdp.call` = closed check, then `gate.pass(() => send(...))`. No hold: `send` runs in the same tick. Held: queued, sent in call order, timeout starts at send. Socket close rejects queued calls (`gate.abort`). `Cdp.send` bypasses the gate (the picture).
- Picture: `Page.captureScreenshot`, 5 s limit in both `send` and the recorder; failure or hang gives null and releases the gate.
- A text that quotes an earlier one (as is, or JSON-escaped) takes no second picture.
- A further failure with NO command sent since the last picture joins that picture (not in the brief; stops two identical PNGs from two synchronous pushes).
- The very same words from a new non-list check, after the page was driven again, and never put on a list: the old picture is treated as swallowed, dropped and retaken (not in the brief; without it an earlier swallowed wait's picture could stand for the real failure).
- `t.cellProblems()`: the whole list is one failing cell (the `bad` lists); only its first push takes a picture. `t.problems()`: each push is one cell.
- Memory rule: the first 40 pictures per scenario are kept; once full, later failures take none (and hold nothing). Files: 5 failure pictures at most, plus `-end`.
- FAIL line: `[shot A] [shot B] [shot at the end C]`; `[no shot of the failing state]`; `[no shot of the first failure]` when picture 1 failed but a later one exists. Nothing in `scripts/`, `.github/`, `test/` parses the line (grep).
- `DSE_LIFECYCLE_SHOT_LOG=1` (kept, documented): one line per picture taken, with its time.

## Lists and throws
| Item | Count | What |
|---|---|---|
| `const problems/fails/failures/heightFails = t.problems()` | 30 | 21 / 6 / 1 / 2 |
| `const bad/vac = t.cellProblems()` | 18 | 17 / 1 |
| Left `[]` on purpose | 1 | G-S91 `bad`: read back (`bad.length === 1`) and the trial re-run; the scenario's `problems` takes the picture |
| Left `[]`, not failure lists | rest | `outcomes`, `out`, `notes`, `facts`, `diag`, `gaps`, `envRetries`, `lat`, page-code arrays |
| `throw new Error` -> `throw t.fail` | 21 | every hand-written one in scenarios and trial helpers |
| Left | 2 | page code (trust-dialog observer, `no setViewData`): inside evaluated strings, reach `t.ev` as "page eval failed" (the observer one is start-up) |
| Left | - | `envFail`, pin/version parsing, `Cdp`, rethrows |

Audited with an acorn parse: no `t.fail`/`t.problems`/`t.cellProblems` inside any string or template.
`gs83Kit`'s `pointer-FAIL-*` shots: unchanged.

## Break each rule once (jest, `lifecycleFailShots.test.ts`)
16 breaks, each turned at least one test red. Full list: `evidence/gh324-r1-break-rules.log`.

| Break | Red tests |
|---|---|
| picture deferred, not started before the throw | 6 |
| no hold | 2 |
| send not in the same tick | 1 |
| queued calls reversed | 1 |
| re-reported text takes a second picture | 3 |
| `oneCell` ignored / no join on an untouched page | 1 / 1 |
| `pick` returns swallowed pictures / no retake of same words | 1 / 1 |
| no JSON-quoted match | 1 |
| no time limit / `abort` does nothing | 1 / 1 |
| cap keeps the latest | 1 |
| wrong file names / no write cap / missing picture unsaid | 1 / 1 / 1 |

Closed socket in the harness's real `Cdp` class (fake socket, scratch script): held and later calls reject in 1 ms, nothing sent, picture null (`evidence/gh324-r1-cdp-check.log`).

## Proof in real Obsidian (scratch copies, same break in develop's and the new harness)
Folder: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh324/evidence/` (logs `p<n>-<side>.log`).

| n | Break | before (`gh324-n-before.png`) | after |
|---|---|---|---|
| 1 | G-S52 (a) | note `other`, "Just another note." | `-1-after.png`: host note `lpembhostend` parked at its end, embedded tracker (Malice 2), E-END lines |
| 2 | G-S62 (a) | `other` + stray "Increase Twin" tooltip | `-2-after.png`: Live Preview `callout-click`, the callout card at 6, plain counter at 5 |
| 3 | G-S62 (b) wait times out | `other` + tooltip | `-3-after.png`: the "EDIT COUNTER" form open over the dimmed note |
| 4 | G-S1 check, modal open | conditions modal (G-S1 has no cleanup, so before = after = end, byte-identical size) | `-4-after.png`: "ALICE ALPHA - CONDITIONS" modal open |
| 5 | G-S62 (a) + (e) | `other` + tooltip | `-5-after.png`: card at 6 (a); `-5-after-2.png`: card at 5 (e) |
| 6 | G-S83 form rv: wait inside trial; form lp: judged value | `other` | `-6-after.png`: hover preview with the edit form open (correct); `-6-after-2.png`: `gs83-host` with NO preview or form (after the trial's cleanup: the limit) |

`-after-end.png` of each is the end-of-scenario shot (same view as develop's single shot).
Picture times in these runs: 95 to 162 ms.
Green single run (G-S62, private TMPDIR): exit 0, no `temp dir kept`, TMPDIR empty (`evidence/gh324-r1-green-single.log`).
SIGINT mid-scenario: exit 2 after 1.3 s (`evidence/gh324-r1-sigint.log`).

## Swallowed captures over the full green lifecycle
0 pictures (0 `shot-log` lines with `DSE_LIFECYCLE_SHOT_LOG=1`), so no time cost in this run. No "temp dir kept".

## Gates (on `f9aae276`)
| Gate | Result | Log in `evidence/` |
|---|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | rc 0 | `gh324-r1-tsc.log` |
| `lint` | 0 errors, 1 warning | `gh324-r1-lint.log` |
| `lint:review` | 0 errors, 42 warnings | `gh324-r1-lintreview.log` |
| jest (fresh worktree, no shots cache) | 16433 passed, 2 skipped; 352 suites + 1 skipped | `gh324-r1-jest.log` |
| `--check-parts` | ok, 7 parts, 66 scenarios | `gh324-r1-parts.log` |
| build | `main.js` 39c8ccaa...a96978, `styles.css` 9209e985...c09a (both equal to baseline, also after lifecycle and e2e) | `gh324-r1-sha.txt` |
| full lifecycle (flock) | `done: 66/66 ok, 0 failed`, rc 0, 16:55:46 to 17:31:18, load 4.1 to 2.4 | `gh324-r1-lifecycle.log` |
| full e2e (flock) | `1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, 112/112 specs, rc 0, 17:36:21 to 17:45:02 | `gh324-r1-e2e.log` |

## Not verified
- No CI run; the workflow change is a comment.
- A real failed/hung `Page.captureScreenshot` in Obsidian (jest and the fake socket only).
- Popout windows (accepted limit).
- A failure from a direct `t.cdp.call` rejection (Input.*) or a plain `TypeError` takes no picture; it says `no shot of the failing state` (jest only for the wording).
- The cleanup-then-judge list comes from reading the trial helpers, not from an exhaustive audit of all 66 scenarios.
- Shots, freeze, parity not run (D10).

## dse-verify text that becomes wrong or incomplete (owner's file)
- "Lifecycle gate (SC-343 + SC-340 ...)" paragraph: `a failure prints … FAIL: <assertion> [shot <path>]`. Now `[shot A] [shot at the end B]` or `[no shot of the failing state] [shot at the end B]`.
- "it keeps ... that temp dir only when a run leaves a FAIL screenshot behind": still true (`-end` counts).
- CURRENT expected numbers: jest +13 (16434 / 1 with shots cache, 16433 / 2 fresh, the first inferred), head sha.

## Drive-by fixes
None.

## Follow-ups
- Cleanup-then-judge trials (the 8 scenarios above): judge inside the trial before its cleanup, or have the trial return its cleanup for the caller to run after judging. That is a change to each helper's flow, so it was not done here (D1: no edits to what scenarios check).
- G-S1-style scenarios leave a modal open for the next scenario when they fail (seen: no cleanup). Pre-existing.
