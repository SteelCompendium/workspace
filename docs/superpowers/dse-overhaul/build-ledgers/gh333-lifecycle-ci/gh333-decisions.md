# gh333-lifecycle-ci — decisions ledger (GitHub issue SteelCompendium/draw-steel-elements #333)

Worktree `/home/scott/code/steelCompendium/worktrees/gh333-lifecycle-ci`, plugin clone `.../draw-steel-elements`, branch
`gh333-lifecycle-ci`, cut at develop `418bfa1e`. The tracker is GitHub; only the owner comments there, no AI attribution.

## Rulings (verbatim, dated)

### 2026-12-22, task from the dispatcher

> restore the lifecycle jobs in `.github/workflows/plugin-ci.yml`. They were held by commit `26f9e1fa`; `git revert 26f9e1fa` is the starting point, then reconcile with what has changed since (the held-jobs comment still lists G-S7a etc.; the four fixes changed harness start-up and scenarios; lifecycle runs on pinned public Obsidian 1.15.1, seven parts 21/16/9/4/7/4/3 = 64).

> Evidence required before landing: on a probe branch, run every lifecycle part on GitHub runners enough times to judge flakiness (previous baseline was 28 runs / 6 red before fixes; aim for something like 20+ runs of each part, using a matrix to do it in few workflow runs). Report per-part and per-scenario red counts honestly, with what the sample can and cannot rule out. If a scenario is still red at a rate that would make the job a nuisance, do NOT land the job as-is: file an issue for it, and either land with that part held (clearly commented) or stop and report — your judgment, explained. Delete probe branches afterwards.

> Do NOT change repository settings (branch protection, rulesets, required checks) — not authorized. Do not tag or release.

> Also known: #346 (shots-freeze first-screenshot flake) and #342 exist; don't fix them here, just don't duplicate.

The issue itself asks for "A sample of 40 to 60 runs of each part on GitHub".

## Owner decisions

- 2026-12-22: target 40 copies of each part, two waves of 20 (7 x 20 = 140 cells a wave), so the issue's own bar is met.
  Wave 1 is read before wave 2 starts. Every cell is a fresh VM. `max-parallel: 14` leaves runners for contributors' PRs.
- A red cell is counted as red whatever its cause; nothing is re-run and dropped.
- The real workflow file is proven separately, by a draft PR from the landing branch.

## Log

- Wave 1: run 51166776363 (branch `gh333-probe-w1` @ `4a1ae8d5`), 2026-12-22 20:51 to 21:55 UTC: 140 of 140 cells green, 20 per part,
  0 exit-2 errors, 0 missing logs. Wave 2 (same commit, branch `gh333-probe-w2`) started after reading it.
- Wave 2: run 51180180602 (branch `gh333-probe-w2`, same commit): 139 of 140 green, 1 red: part 2 copy 7, job 158072357771.
  `G-S11` failed first (read the sidebar leaf before the plugin had opened it), then `G-S12`, `G-S33`, `G-S40` on the panel
  it left open. Cause read from the code and the FAIL screenshot, not reproduced. Filed as #347.
- Totals: 280 cells, 40 per part; 279 green, 1 red. Per part: 0/40 except part 2, 1/40. No exit-2 error, no missing log.
  The four old flakes and `G-S59` are 0/40 each.
- What it can say: 0 of 40 still allows a true rate up to 7.2% for a part (95% one-sided). Part 2 at 1/40: 0.1% to 13%.
  The whole gate as sampled: 1 red in 40 runs' worth (was 6 in 28); at the old rate, 1 or fewer reds in 40 has probability 0.0008.
- DECISION (owner): land all seven parts, nothing held. Reasons: about 1 red run in 40 is not the 1 in 5 that got the jobs
  held; the one red is one named message with an open issue (#347); holding part 2 would drop 16 scenarios and make the
  aggregate mean less than its name. This is NOT the issue's "clean sample" for part 2, and the outcome comment must say so.
  `lifecycle` is not a required check today, so the residual red blocks nobody. Recommend requiring it after #347.
- Not folded in here: the #347 fix. It is a harness change that needs its own forced-order proof and review.
- Probe branches deleted 2026-12-22. Draft PR #348, head `63ec9cfb`: run 51193256955 all green (seven cells 3.9 to 7.4 min, `lifecycle` done
  7.5 min after start). Local lifecycle/e2e/shots not run: workflow and docs only, and the PR run covers all three on the landed commit.
