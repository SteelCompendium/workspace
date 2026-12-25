# gh246 final battery (chore worker)

Read `gh246-brief-common.md` first (rules, baselines). Change no source file. Run on the head named in your prompt, in `/home/scott/code/steelCompendium/worktrees/gh246/draw-steel-elements`. Confirm the head and a clean tree before and after.

Command shapes: `dse-verify` SKILL.md, section "The battery, in order". In this order, each with its own log and exit-code file:
1. tsc, `tsc -p e2e`, lint, `lint:review`, `npm run build` (then sha256 of `main.js` and `styles.css`).
2. Full lifecycle, under the host lock. Expected 66/66. G-S61 is NOT a known flake.
3. Full e2e, under the host lock. Expected `0 failed`, `coverage: Y/Y pairs`, 7 known-bug; ok and total are one higher than the baseline (new `MONT-W12`).
4. `npm run shots` (656 PNGs, no FAIL), then at once `npm run freeze` (320/320).
5. Parity last (0 gaps / 0 undeclared / 24 declared).
6. Remove the built `main.js` and `styles.css` at the plugin root by literal path, then full jest (expected 16349 passed / 1 skipped, plus any tests a fix round added).

A red result: do not rerun, do not fix. Finish the remaining gates and report the failing lines verbatim with the load (`uptime`).

Final text: one line per gate with the summary line verbatim, the head sha, the two sha256 values, log paths. Report: `gh246-battery-report.md` in this directory.
