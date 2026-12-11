# SC-419 G gates report

## Executive summary
- Shots 636, freeze 280/280 OK, parity 0 gaps / 0 undeclared / 24 declared: all match expected (run on branch head d5901ce8 + owner's in-flight docs edits; no src/harness/e2e change after).
- Lifecycle (folders aside): 62/64 -> G-S112 fails (SC-719, expected); G-S59 failed once in part 5 under load ("not the geometry under test", scroll to the second tracker) and passed alone (1/1) -> effective 63/64 = expected.
- e2e full: `950/970 ok, 1 failed, 19 known-bug, coverage 540/540 pairs`. The 1 failure is INIT-W10 (30 ms-burst timing test), host load 41-48 during the run; passed alone (1/1). Effective 951/970 = expected. A single clean full run was not obtained.
- G-S97: PRE-EXISTING, not caused by this branch. Fresh develop 1c7e9c73 + docs-shots then G-S97 alone fails with 6 broken expectations; branch fails with 5.
- Cause: lifecycle's scratch vault is a tar copy of `demo-vault/` (obsidian-lifecycle.mjs:9415), which includes the git-ignored `DS Compendium/` docs-shots generates. G-S97 picks the first compendium suggestion and asserts the note holds a `gsprobe-` / `Gsprobe ` marker (obsidian-lifecycle.mjs:2191-2192, assert at :2314). With real entries present the first suggestion is another entity (`rule.combat/turn`, or `monster.goblin.statblock/skitterling`), so the pick lands correctly but the marker is absent.
- Develop's docs-shots exited 1 (initiative-tracker-conditions.gif step 8/8 "Done" button 0 matches); separate flake, folders were still produced.
- All my processes finished; demo-vault `DS Compendium` / `Harness` restored in the branch worktree; develop scratch worktree removed.

## 1. Shots / freeze / parity (branch)
- `npm run shots`: rc 0, 636 files in visual-harness/shots.
- Freeze: `freeze OK (280/280 frozen print PNGs byte-identical — steel-print twin + steel-realprint since SC-170)`.
- Parity: rc 0, `**0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).**`
- Note: branch HEAD moved d5901ce8 -> 14ce5088 -> cabac792 during the run (owner docs commits, plus uncommitted docs edits at the time). `git diff d5901ce8 HEAD -- visual-harness src e2e main.ts styles-source.css` was empty, so entry.ts and everything the gates exercise were unchanged.
- origin/develop stayed at 1c7e9c73.

## 2. e2e
- Start of the full run: load 1.81 1.08 0.97, 1 renderer, waited 0 s (host was quiet at start; my own 4 shards plus other worktrees then pushed load to 41-48). 105 spec files, 4 shards, 18m49s.
- Line: `OBSIDIAN-E2E done: 950/970 ok, 1 failed, 19 known-bug, coverage: 540/540 pairs` (rc 1).
- Failure: `INIT-W10` Live Preview burst of five outside edits 30 ms apart: expect Notice count 1, received 0 (outside-edit-window.e2e.ts:212). Bundle copied to scratch (below).
- Rerun alone `npm run e2e -- --only=INIT-W10` at load ~22: `INIT-W10 ok (3904 ms)`, `1/1 ok, 0 failed`.
- Specs rerun for infra: INIT-W10 only. No Obsidian download/setup timeouts this time.

## 3. G-S97
- Develop (fresh worktree 1c7e9c73, node_modules symlinked, `npm run docs-shots` then G-S97 alone): FAIL, `6 broken expectations: cmd input click | cmd box keys | palette input click | block input click | cmd suggestion | pane input click: the pick did not land in the edited note`.
- Branch (folders present, G-S97 alone): FAIL, `5 broken expectations` (same list minus "block input click"). The branch's `DS Compendium` has 3 files (narrower earlier docs-shots run), develop's has 8 (incl. goblin-stinker/skitterling), which explains 5 vs 6.
- Evidence in the kept vaults: `/tmp/dse-obsidian-lifecycle-TL9e5U/vault/Lifecycle/gs97-1-src.md` holds `ds-scc mcdm.heroes.v1/rule.combat/turn`, gs97-2 holds `ds-sb .../skitterling`: the pick wrote the right note, wrong entity, so the `gsprobe-` marker check fails. The preview stays shown/editing in every trial (product behaviour fine).
- Branch harness changes (entry.ts, docs-shots, camera, manifest) are not involved; `obsidian-lifecycle.mjs` is unchanged by the branch. Fix would be in the harness (make the marker search specific or exclude DS Compendium from the scratch vault copy); not done.

## 4. Lifecycle, full, branch (DS Compendium + Harness moved aside, restored after)
| part | result |
|---|---|
| 1 | 21/21 ok |
| 2 | 16/16 ok |
| 3 | 9/9 ok |
| 4 | 4/4 ok |
| 5 | 6/7 ok: G-S59 FAIL (c) "scroll to the second tracker: not the geometry under test" (host load 14-16); G-S59 alone later: ok, 1/1 |
| 6 | 4/4 ok (G-S97 ok with the folders aside) |
| 7 | 2/3 ok: G-S112 FAIL (CRLF slice not reached; SC-719, fails on clean develop too) |
Union 62/64 as run; 63/64 with G-S59's clean rerun = expected.

## Logs / artifacts (scratch dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-g-305226713/`)
shots.log, freeze.log, parity.log, shots.rc, e2e-full.log (+ .rc), e2e-w10.log, INIT-W10-bundle/, lc-part1.log .. lc-part7.log, lc.progress, lc-gs59-alone.log, dev-docsshots.log, dev-gs97.log, branch-gs97.log, rerun.progress. Kept lifecycle temp dirs: /tmp/dse-obsidian-lifecycle-TL9e5U (develop G-S97), /tmp/dse-obsidian-lifecycle-ssUYHX (branch G-S97).
