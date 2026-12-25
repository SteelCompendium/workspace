# GH358 r4 brief: delta re-review + full battery on the rebased head (reviewer)

Context: `decisions.md`, `gh358-r2-review.md`, `gh358-r3-fix-brief.md`, `gh358-r3-report.md`, all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/`. The rules and footguns in `gh358-r2-review-brief.md` (sections 3 to 5) still apply. Worktree `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, branch `gh358`, base now origin/develop `2a920d51`. Never call any tracker, commit or push.

## 1. Delta only
- `git -C <plugin dir> range-diff bc8497dd..d4499ed6 2a920d51..gh358`: the rebased commits must equal the reviewed ones, apart from the new fix commits. Check `test/fakes/fakeObsidian.ts` keeps #366's change.
- Each r2 finding and follow-up: fixed as prescribed, or a good reason given. Your mutants M22, M25, M26 must now be red. Rerun a sample of about 8 of your other mutants on the new head.
- The files #366 changed: no deleted name described as existing, no new use of a deleted symbol.
- New commits: scope, wording, no AI attribution.
Write the delta verdict to the report file before the long gates.

## 2. Full battery on the rebased head (nothing carries over from `d4499ed6`)
| gate | expected |
|---|---|
| tsc (with `-p e2e`) | clean |
| lint | 0 errors / 1 warning |
| lint:review | 0 errors / at most 42 warnings (if #366 moved it, compare with a base copy) |
| jest | as accounted in the r3 report; base at `2a920d51` as reported by its owner: 16202 passed / 2 skipped |
| build | `main.js` sha256 and size as in the r3 report; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |
| shots strict (private HOME, 1.15.1 asar) | 656, OK |
| freeze | 320/320, no baseline change |
| parity (after shots) | 0 / 0 / 24 |
| lifecycle, parts 1/7 to 7/7, each under the lock | 65/65, 0 failed (`G-S61` may flake, #365: use the rerun rule and report both results) |
| e2e full, under the lock | `1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` |
Lock: `flock /tmp/dse-full-gate.lock <command>`. Waiting for other owners is normal. Every gate as one blocking foreground call; if a call is moved to the background, poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null` and do not end your turn before e2e and lifecycle are finished. If you must stop, end with STATUS: WAITING and the pid.

## 3. Report
`gh358-r4-review.md` in the same folder, executive summary of at most 10 lines first (verdict, findings by severity, gate table), log paths. Inline if the write is blocked. Leave the tree clean on the branch head with no process of yours running, and remove built artifacts by literal path. Final text to the ticket-owner: raw facts only.
