# gh367 r6 — rebase and landing battery

Read `gh367-brief-common.md` first. No source changes in this round. If anything needs one, stop and report.

1. Branch `gh367`: `git -C <plugin dir> fetch origin`, rebase onto `origin/develop` (`e79bb5b1` or newer; give the sha). Conflicts: only `CHANGELOG.md` and docs or harness text may be resolved (keep both sides). A conflict in `src/` or `test/`: abort the rebase and report.
2. `git -C <plugin dir> range-diff <old base>..<old head> <new base>..<new head>`: name every commit that is not identical and why.
3. `npm ci` if `package-lock.json` changed since the old base.
4. Re-read the shots and freeze rows of the dse-verify skill in the main checkout (changed by #349: ordinary HOME, strict passes).
5. In this order, each to its own log, one run each: tsc, `tsc -p e2e`, lint, `lint:review`, jest without the shots cache, build with `sha256` of `main.js` and `styles.css`, full lifecycle (host lock), full e2e (host lock), shots, freeze, jest again with the shots cache, parity last.
6. Expected at `e79bb5b1`: jest 16559 passed / 1 skipped plus this branch's own tests; e2e 1055/1061 ok, 0 failed, 6 known-bug, 564/564; lifecycle 67/67 (66 plus `G-S367`); shots 656; freeze 320/320, baseline file untouched; parity 0 / 0 / 24; `styles.css` identical to a build of the base.
7. A red gate: report its lines. Do not rerun it to clear it.
8. Report `gh367-r6-battery.md` in the ledger dir: final head and base, gate table with log paths, per-part lifecycle counts, both sha256.
