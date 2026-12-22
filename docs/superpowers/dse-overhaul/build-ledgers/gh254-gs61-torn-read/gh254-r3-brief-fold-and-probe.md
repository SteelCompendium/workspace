# gh254 r3 — small fold into the fix, then the GitHub probe (implementer)

Read `gh254-brief-common.md` (this folder) and follow it, then the newest entries of `gh254-decisions.md`, and the
first 10 lines of `gh254-r1a-mechanism.md` and `gh254-r1b-fix.md`. Usage is limited: do exactly this, no extra
exploration, no extra runs. Report: `gh254-r3-fold-and-probe.md` in this folder; write it as you go.

## Part A — fold (worktree `/home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements`, branch `gh254-gs61`)

Only the G-S61 block of `visual-harness/obsidian-lifecycle.mjs`. One new commit (no attribution trailer; subject like
`test(lifecycle): G-S61 fails when a write is still in flight at recStop ... (#254)`).

1. `R.finish()` starts with `if (R.inFlight > 0) return;`: a silent skip of the final cross-check. Record it instead
   (e.g. `R.unsettled = R.inFlight`), return it from `recStop`, and make `wrongCards` fail with its own text
   ("a write of the note was still in flight when the recorder stopped, so its final check did not run"), placed
   beside the two #254 texts.
2. `R.wErr` is recorded and never reported. Return it from `recStop` and fail the phase with its own text.
3. The recorder comment says the tear lasts because "each step resumes on this thread" and "the write needs this
   thread". Measured (r1a §2): the note is empty from the truncate inside `open(O_TRUNC)`, and that call waits in the
   filesystem for the write-back the previous write's close started; a busy main thread only adds frames on top.
   Correct those sentences, short.
4. No threshold, cap, sleep, retry or shared helper changes.

Local checks (pinned Obsidian; build the probe trees as in r1b §5, tools `gh254-r1b-tool-mk.sh`, `-tool-probe.sh`):
- W4 (new): the unsettled text. Make it with a scratch-copy one-line fault (e.g. a gap applied only to a write issued
  after the last expected modify, or `R.inFlight` incremented once); say exactly what you did.
- green x1, X1, X2, X5, X6, T, T0, W1, W2, W3 on the new head, one run each. Expected verdicts: the table in r1b §3. Save
  logs as `gh254-r3-<id>.log` here.
- tsc, lint, lint:review, `--check-parts`, `--part=4/7`: expected clean, 0/1, 0/42, `7 parts, 64 scenarios`, 4/4.

A verdict that differs from r1b's table: stop and report, do not tune.

## Part B — the GitHub probe

Spec: `gh254-r2-brief-github-probe.md`, with these changes:
- A clone already exists: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r2-probe/dse` (branch at the revert commit
  `bb093fef` on `fffad471`, untracked probe files). Rebuild `gh254-probe-1` there from YOUR new worktree head +
  `git revert --no-edit 26f9e1fa` + the probe-only commit.
- ONE batch of 60 part-4 copies plus the `w-control` cells (3 old, 3 new). Push it as soon as Part A's green, W1 and
  part 4 pass; the remaining Part A controls can run while GitHub works. At the old rate (2 red in 31) 60 copies would
  show about 4 old-rule reds; a second batch only if ZERO old-rule reds are seen and no G-S61 red.
- Add to the summary: P(0 red in n | 2/31 rate) and the 95 % upper bound on the remaining red rate.
- Return to the owner as soon as the batch is parsed. Do not delete the branch.

If the push is refused or needs a decision, end with `STATUS: NEEDS_CONTEXT`.
