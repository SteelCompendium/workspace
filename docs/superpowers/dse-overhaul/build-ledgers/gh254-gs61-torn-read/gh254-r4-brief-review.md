# gh254 r4 — independent review of the G-S61 recorder fix (reviewer, Opus)

You did not write this code. Read `gh254-brief-common.md` (this folder), the ledger `gh254-decisions.md`, the first
11 lines + §4-§5 of `gh254-r1a-mechanism.md`, and the diff:
`git -C /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements diff 5eca7d82..gh254-gs61`.
Do not edit the worktree; work in a scratch copy (`gh254-r4-reviewer/`). Never call a tracker, never push.
Be economical: read critically first, then at most about 6 harness runs, each chosen to attack a specific doubt.
Do not repeat the control table (r1b/r3 logs are here: check a few of the saved logs against the claims instead).

Judge, with evidence:
1. **Did the scenario get weaker?** Name any wrong-card, wrong-write or blind-recorder situation the old recorder
   failed and the new one passes. In particular: a wrong card visible only during a tear; a write that carries a WRONG
   value (the product writes the wrong block) so that `last` itself is wrong; a tear that never ends; a tear with a
   write of a different note in flight; two queued writes; a write in flight whose value count differs.
2. **Can the new checks create a new flake?** The missed-write, no-write, unsettled and wErr failures: any ordering on
   a slow runner (write settles between the read and the check, a write in flight when `recStart` wraps, the editor's
   own save, Obsidian's `append`/`writeBinary`/`rename` route, two panes, cell (e)) where a correct product fails.
3. **Can the wrapper change the product under test?** Return value, rejection, `this`, timing, restore on every path
   (error in a cell, (e), scenario end), leak into later scenarios of part 4.
4. Is the cause claim ("harness artefact, not a product frame") supported by r1a's evidence, and is any claim in the
   code comments wrong?
5. Diff scope: only the G-S61 block; no threshold, cap, sleep, retry or shared helper moved.

T's verdict text changed: all 9 phases still fail, but 5 by counted-stale; T0 is the new torn-run control. Say
whether you accept that or not, and why.

Report `gh254-r4-review.md` here: executive summary of at most 10 lines, a verdict (APPROVE / FIX FIRST), findings by
severity with file:line, failure scenario and prescribed fix, then what you ran and the log paths. Final text: raw facts.
If the report-file write is blocked, return it inline.
