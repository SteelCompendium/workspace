# gh324 r3 — independent review of `3aa7d9e2` on develop `2ed07425`

## Executive summary
- **Verdict: FIX.** One MEDIUM (small, tested fix below), four LOW. Nothing HIGH.
- The gate is not weakened: every changed harness line is accounted for, and every forced failure gave exit 1 with the same message as develop where I compared (4 pairs).
- Green runs are not changed: 0 pictures and 0 trial re-runs in r2's full lifecycle; my green single run kept no scratch dir.
- MEDIUM: when two phases fail with the SAME words and the phase cleans up itself, the second picture is taken AFTER the cleanup and still named `-FAIL-<n>.png` (breaks D3). Seen in real Obsidian in G-S42; by reading, G-S52 has the same shape.
- Fix tried in a scratch copy: right picture in G-S42, one rule fewer, 15 of 16 jest tests unchanged (the 16th counts captures and needs 1 -> 2).
- Gates (mine): tsc 0, lint 0/1, lint:review 0/42, jest 16434 passed / 4 skipped, check-parts ok, both sha256 as expected.

## Findings

### MEDIUM 1 — a repeated unlabelled failure is pictured after the phase's cleanup
`visual-harness/lifecycle-fail-shots.mjs:99` (`level === 0 && at === 2`).
- **What happens.** Phase 1 fails with text X and pushes X on the scenario's list. Phase 2 fails with X. Line 99 takes this for the final assertion of a one-entry list, so no picture is taken when the check fails. The phase's `finally` then cleans up. The `fails.push(X)` after it is "same words, not one level up", so the picture is taken there.
- **Real case.** G-S42: `park()` waits for `'the embedded tracker is drawn in the host'`, with no phase label, in phases (a) to (d). I forced that wait to fail. `-FAIL-4.png` for phase (d), which runs with a second pane, shows ONE pane: `finally` had already detached the other. With the fix it shows both panes.
- **Where it can happen.** The six lists that push the bare `e.message`: `obsidian-lifecycle.mjs:4301, 4480, 5275, 6066, 8308, 8513` (G-S15, G-S18, G-S42, G-S52, G-S59). It shows only when the repeating phase has its own cleanup: G-S42 (c)/(d), G-S52 (c) by reading (`park('end')` is also used by (a)/(b)).
- `-FAIL.png` (the first failure) is always right. The message and exit code are right.
- **Fix** (`evidence/gh324-r3-fix.diff`): always take the picture for same words that are not one level up, and decide in `pick()`:
  - remove `|| (level === 0 && at === 2)` (line 99) and its comment sentence;
  - remove the `swallowed` splice (lines 119-121);
  - in `pick()`, drop a picture whose only text is a level-0 text that another picture also carries: if that other one was listed, or is a later level-0-only one.
- **Tests:** in "takes no second picture for a final assertion that is just the one listed text" change `captures` to 2 (`picked` stays `['png1']`). Add: two phases, same words, a driven cleanup before each push; expected order `capture 1, cleanup A, open B, capture 2, cleanup B`. On the head the order is `cleanup B, capture 2`.

### LOW 1 — `-FAIL.png` can still be after a cleanup when the error is not a check
A `TypeError` or a rejected direct `t.cdp.call` inside a phase that cleans up in its own `finally` gets its first picture at the list push. Forced in G-S42 (d): `-FAIL.png` shows one pane, with no warning in the FAIL line. `README.md:144` says "before any cleanup" and that such errors give `no shot of the failing state`; both are wrong here. Trials that use `judgeNow` are fine (G-S340 `TypeError`: correct picture).
**Fix:** one sentence in `README.md:144`: for an error that is not a check, the picture is taken when a list receives it, which can be after that cell's own cleanup.

### LOW 2 — `no shot of the failing state` has a second cause the README does not name
`README.md:144` says it "means the error did not come from a check". A picture that failed, took over 5 s, or lost its connection prints the same (forced: rejected, hung, Obsidian killed). **Fix:** add "or the picture itself failed".

### LOW 3 — a cleanup that writes the note with `fs` is not held
Forced in G-S2: `finally { fs.writeFileSync(note, ...) }` right after the failed check. The picture (93 ms) already shows the overwritten note. No scenario cleans up this way today: the `fs.writeFileSync` calls on notes are test steps. **Fix:** in `README.md:145` say to clean up through `t.reset` / `t.ev`, never with `fs`.

### LOW 4 — rules no jest test covers
Of my 21 breaks, 9 were caught and 12 survived (`evidence/gh324-r3-mutations.log` names the catching test for each). Caught: abort keeps the queue; containment reversed; `level >= at`; no final-assertion rule; `also()` records nothing; swallowed match on any shot; `push` drops the item; keep off by one; `pick` reads only the first text. Most survivors are harmless. Worth a test:
- `:53` with two overlapping holds, the first one to finish must not release the commands;
- `:192` a file write error must not escape (D5: it would turn exit 1 into exit 2);
- `:152` and the multi-item `push`: every item must reach the list (this is the gate). No caller uses either today.

### Nits
- `obsidian-lifecycle.mjs:3699-3707`: the body of the adoption-off judge is not indented.
- `.repo-docs/ci-cd.md:68`: one very long line in a wrapped paragraph.

## Is the gate weaker? No
- **Mechanical diff:** I mapped `t.problems()` / `t.cellProblems()` to `[]` and `throw t.fail(` to `throw new Error(`, trimmed indentation and compared line multisets with develop. What is left is only trial signatures and call sites, `judgeNow` / `rethrow` lines, the G-S91 `rerun` flag, the `Cdp` / `t` plumbing and `main()`. No check text or condition differs.
- **Scope:** a parse of all 72 uses of `t.fail` / `t.problems` / `t.cellProblems`: each resolves to the harness `t`, none sits inside page code.
- **Same message and exit 1 on both sides:** G-S1 `expect`; G-S15 three failures; G-S87 a judge that throws a `TypeError`; G-S91 with the gap gate always failing (only measured times differ).

## The 11 moved scenarios
Each judge runs at the end of the trial on the finished record. The only field set later is `modalsLeft` (G-S96, S99, S115), and it is read after the trial. An early `return rec` still passes through `finally`, so it is judged.
- **A judge that throws:** reported after the cleanup and aborts the scenario, as on develop (G-S87).
- **A cleanup that throws:** wins over the judge, as before (by reading).
- **G-S91 retry:** one forced slow gap gives `re-run 1x` and ok, exit 0. Always slow gives `re-run 2x`, then FAIL, exit 1. It cannot pass without having judged.

## Forced failures and what the pictures show
Files are `evidence/gh324-r3-<probe>-<id>-FAIL*.png`, logs `evidence/gh324-r3-p-<probe>.log`.

| Probe | Failure | Picture shows the failing state? |
|---|---|---|
| A, G-S15 | `expect` in (a), split pane | yes: both panes of `tall` |
| A, G-S15 | same words in both (b) phases | FAIL-3 identical to `-end`; no cleanup in between, so no harm |
| B, G-S92 | value pushed in (a) | yes: hover preview, counter at 6 |
| B, G-S92 | hand-written throw in (k), hover open | yes: the "Other" preview |
| C, G-S340 | `TypeError` in the trial | yes: embed with Alpha 2, Beta 3 |
| C, G-S340 | page error in `t.ev` | yes: hover preview with Alpha 2, Beta 3 |
| D, G-S112 | `waitFor`, form over a hover | yes: preview and form with "Edited" typed |
| E, G-S2 | cleanup writes with `fs` | **no** (LOW 3) |
| E, G-S3 | popout added by me | main window only (accepted limit) |
| F, G-S1 | `expect`, modal open | yes |
| G, G-S42 | same `waitFor` in 4 phases | FAIL yes, FAIL-4 **no** (MEDIUM 1); `Gfix` yes |
| H, G-S42 | `TypeError` in (d) | **no** (LOW 1) |
| I2, G-S91 | gap gate | host note without the preview (accepted limit) |

## Picture failures, signals, crashes (G-S1 broken)
| Case | Result |
|---|---|
| Capture rejected | same message, `no shot of the failing state` + end shot, exit 1 |
| Capture hangs | released after 5005 ms, same message, exit 1 |
| SIGINT during the hold | exit 2, 1.6 s after the signal, no process left; prints the G-S1 FAIL line, which is true |
| Obsidian killed during the hold | exit 1, about 2 s, no process left, no scratch dir kept |

Both of the last two left an empty-looking `scoped_dir*` folder in TMPDIR. The harness does not create that name; I did not compare with develop.

## Message matching
- I found no scenario whose final message loses the first text: the one cut (`bad.slice(0, 6)`, `:5984`) keeps the first entry, and re-worded errors wrap the original.
- I found no wrong picture chosen through a short text contained in another. Only three waits are swallowed on purpose (`:6325`, `:6489`, `:6673`), and their texts are in no final message.

## Failure sites that still get only the end shot
- A judge that throws a `TypeError` (seen, G-S87).
- A `TypeError` or a rejected `t.cdp.call` in a scenario without a list or `rec.error` (by reading).
Both say `no shot of the failing state`. No change needed.

## Is the rule set more than the job needs?
Slightly. Needed: the wrap / one-level-up match, one picture per one-cell list, the join when no command was sent. Cut: the final-assertion exception and the swallowed splice; the `pick()` rule in MEDIUM 1 replaces both and is easier to reason about, because taking and choosing are then separate.

## G-S1 leaves its modal open: does G-S2 fail?
No. `--only=G-S1,G-S2` with G-S1 broken: G-S1 FAIL, G-S2 ok, `1/2 ok, 1 failed`, exit 1, on the head and on develop alike. No ticket needed for this pair; I did not test other followers.

## Load 18 at the start of r2's lifecycle
It hides nothing I can find: 66 ok lines, 0 failed, 0 G-S91 re-runs, 0 discarded G-S59 attempts, 0 pictures. High load makes false reds likelier, not false greens.

## Gates
| Gate | Result |
|---|---|
| tsc (with e2e) | rc 0 |
| lint / lint:review | 0 errors, 1 warning / 0 errors, 42 warnings |
| jest | 16434 passed, 4 skipped (r2: 16436 / 2, same total 16438). The 2 extra skips fit `token-coverage.test.ts`, which skips when the workspace token map is absent, as in my standalone clone |
| `--check-parts` | rc 0 |
| build | `main.js` `39c8ccaa...a96978`, `styles.css` `663a73e9...dd37`: as expected |
| full lifecycle, full e2e | not repeated. r2's logs: `66/66 ok, 0 failed`; `1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`. The logs hold no exit code; only r2's report states rc 0 |

## Not verified
- MEDIUM 1 in G-S52 (by reading only); the fix in a full lifecycle.
- A real `Page.captureScreenshot` that hangs: I used a page promise that never settles over the same CDP path.
- CI, other platforms, the 1.16 Obsidian slice.
- SIGINT or a crash during a hold in a scenario that has a cleanup.

## Artifacts
In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh324/evidence/`: `gh324-r3-*.png`, `gh324-r3-p-*.log`, `gh324-r3-fix.diff`, `gh324-r3-mutations.log`, `gh324-r3-mkprobes.py` (probes A to F, CapErr, Hang), `gh324-r3-mk3.py` (H, I, J), `gh324-r3-mkfix.py` (G, Gfix), `gh324-r3-sig.sh` (signal and kill), gate logs `gh324-r3-{tsc,lint,lintreview,jest,parts,build}.log`, `gh324-r3-sha.txt`.
My clone: `/tmp/claude-1000/s/281410877227/scratchpad/gh324-r3-rev7k/dse` (only `r3probe/` added). The gh324 worktree is clean and still at `3aa7d9e2`.

Drive-by fixes: none. Follow-ups: none.
