# GH358 r6 brief: rebase check + full battery (reviewer)

Context: `decisions.md`, `gh358-r4-review.md`, `gh358-r5-rebase-brief.md`, `gh358-r5-report.md`, all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/`. Rules and footguns of `gh358-r2-review-brief.md` sections 3 to 5 apply, except the G-S61 rule below. Worktree `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, branch `gh358`, base origin/develop `29829577`. Never call a tracker, commit or push.

**CHANGED RULE, overrides the r2 and r4 briefs:** from `29829577` on, lifecycle `G-S61` is NOT a known flake. Any G-S61 red is a real finding, including the lines that used to mean "rerun part 4". Report it with its log; do not explain it away with a rerun.

## 1. Delta (short, before the long gates)
- `range-diff 2a920d51..9030f837 29829577..gh358`: old commits `=`, apart from context lines in `.repo-docs/architecture.md`. Review any new commit.
- `.repo-docs/architecture.md`: #342's text is kept, our removals are kept, and the result is true.
- The files #342 changed: no deleted symbol used or described as existing.
- Behaviour against `29829577`: the same comment-stripped source comparison as in r4.

## 2. Full battery on the branch head. Nothing carries over from an older head.
| gate | expected |
|---|---|
| tsc (with `-p e2e`) | clean |
| lint / lint:review | 0 errors, 1 warning / 0 errors, no more warnings than the base |
| jest | as in the r5 report (16274 passed / 2 skipped without the shots cache, plus any test r5 added) |
| build | `main.js` and `styles.css` sha256 as in the r5 report |
| lifecycle, parts 1/7 to 7/7, each under the lock | 66/66, 0 failed; part 7 has 5 scenarios (new `G-S342`) |
| e2e full, under the lock | `1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` |
| shots strict (private HOME, 1.15.1 asar) | 656, OK |
| freeze | 320/320, no baseline change |
| parity (last, after shots) | 0 / 0 / 24 |
Lock: `flock /tmp/dse-full-gate.lock <command>`; waiting is normal. Finish every gate before you end your turn. If you must stop, end with STATUS: WAITING, the pid and the log path.
Any red outside this diff: rerun that test alone, and also on a base copy of `29829577` if it stays red. Report every result, including the first red.

## 3. Report
`gh358-r6-review.md` in the same folder, executive summary of at most 10 lines first, gate table, log paths; inline if the write is blocked. Leave the tree clean, built artifacts removed by literal path, and no process or poll loop running. Final text to the ticket-owner: raw facts only.
