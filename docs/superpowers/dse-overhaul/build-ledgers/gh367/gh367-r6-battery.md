# gh367 r6: rebase and landing battery

**Summary**
- DONE_WITH_CONCERNS. Every gate green, one run each, on head `2e6f7cb9` over base `beae1017`. No source change, no push.
- One rebase conflict: `CHANGELOG.md`, both sides kept. 17 of 18 commits identical in range-diff.
- jest 16598/1 skipped; lifecycle 67/67; e2e 1054/1060, 0 failed, 6 known-bug, 564/564; shots 656; freeze 320/320; parity 0/0/24.
- **Concern:** the r6 brief file changed mid-run to name `e79bb5b1`; my dispatch said stay on `beae1017`, so this battery does NOT cover `e79bb5b1`.

## Head and base
- Head: `2e6f7cb9b4ef06c98c50ca9cad139ffd6dfec190` (branch `gh367`, worktree clean).
- New base: `beae1017d19c345848187e4925e7625180157ffb`. Old base `53d5ae53`, old head `c2be4421`.

## Rebase
- Conflict only in `CHANGELOG.md` (at commit `24d02cf1`). The #367 bullet is first under Unreleased, then develop's bullets unchanged.
- range-diff: only commit 10 is not identical, `24d02cf1` -> `075d763b` "docs: an edit follows its block across a redraw (#367)". The difference shown is the CHANGELOG context below the added bullet (develop now has #262 and #377 there).
- `package.json`, `package-lock.json`, `devbox.json`, `devbox.lock`: unchanged `53d5ae53..HEAD`, so no `npm ci`.

## Gates (in the order run)
Logs are in `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r6-battery/`; each gate has `<name>.log`, `<name>.rc` (all 0) and `<name>.meta` (start/end time, load, sha).

| Gate | Log | Result | Load (1 min) at start / end |
|---|---|---|---|
| tsc | `tsc.log` | clean | 1.5 / 7.6 |
| tsc -p e2e | `tsc-e2e.log` | clean | 7.6 / 9.1 |
| lint | `lint.log` | 0 errors, 1 warning | 9.1 / 20.7 |
| lint:review | `lint-review.log` | 0 errors, 42 warnings | 20.7 / 25.4 |
| jest, no shots cache | `jest-nocache.log` | 16597 passed, 2 skipped, 0 failed | 23.3 / 16.6 |
| build | `build.log` | ok | 16.6 / 13.3 |
| lifecycle (full, host lock) | `lifecycle.log` | 67/67 ok, 0 failed; lock acquired 06:13:19, ended 06:50 | polled up to 18.6 |
| e2e (full, host lock) | `e2e.log` | 1054/1060 ok, 0 failed, 6 known-bug, coverage 564/564; lock acquired 07:01:54, ended 07:15 | polled up to 33.5 |
| shots, `DSE_SHOTS_STRICT=1`, ordinary HOME | `shots.log` | 656 PNGs, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` | 8.4 / 3.3 |
| freeze | `freeze.log` | 320/320 byte-identical; `visual-harness/freeze/` has no diff from `beae1017` | 2.7 |
| jest, with shots cache | `jest-cache.log` | 16598 passed, 1 skipped, 0 failed (354 suites passed, 1 skipped) | 2.5 / 21.1 |
| parity (last) | `parity.log` | 0 gaps, 0 undeclared, 24 declared | 20.9 / 21.5 |

- jest matches the expectation: 16535 (develop at `beae1017`, as reported by the #262 owner) + 63 = 16598.
- "No shots cache" was made by moving `visual-harness/dist/obsidian-app.css` into scratch for that one run, then moving it back.
- known-bug ids: SC-384, SC-355, SC-647, SC-357, SC-696, SC-703.
- shots log carries the expected `OBSIDIAN APP.CSS PIN DRIFT` warning (installed 1.16.2, pinned 1.13.7); rc 0.

## Lifecycle per part
Derived from the one full run by mapping each scenario's ok line to the `--check-parts` table (`parts.log`); parts were not run separately.

| Part | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
|---|---|---|---|---|---|---|---|---|
| ok / scenarios | 21/21 | 16/16 | 9/9 | 4/4 | 7/7 | 4/4 | 6/6 | 67/67 |

`G-S367` ok, all nine cells; `G-S61` and `G-S64` ok.

## sha256
| File | Head `2e6f7cb9` | Base `beae1017` |
|---|---|---|
| `main.js` | `4124e83bca918553a8e84724a84c195d9b9de6814420e0e18363ee2ce94a5a87` | `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` |
| `styles.css` | `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` | `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` |

`styles.css` is identical (`cmp` rc 0). The base build is a `git archive beae1017` copy in scratch `base-beae1017/`, built with this worktree's `node_modules` (`base-build.log`, `base.sha256`; head in `head.sha256`).

## develop `e79bb5b1` (read-only look, not rebased, no gate run on it)
- `beae1017..e79bb5b1`: `70351ecd`, `e79bb5b1` (#379, non-finite `recoveries_max`); 11 files: CHANGELOG, one docs page, e2e spec, vault note and README, hero and stamina schema/source, three jest files.
- Trial `git merge-tree` (`merge-tree-e79bb5b1.txt`): one conflict hunk, in `CHANGELOG.md`; no other file is changed on both sides.
- Inferred, not measured: expected jest there is 16559 + 63 = 16622 passed / 1 skipped, e2e 1055/1061.

## Not verified
- Nothing on `e79bb5b1`. No `obsidian-shots`. No separate per-part lifecycle runs. Head `main.js`/`styles.css` hashes come from the `npm run build` gate; later gates rebuild their own.

Drive-by fixes: none. Follow-ups: none.
