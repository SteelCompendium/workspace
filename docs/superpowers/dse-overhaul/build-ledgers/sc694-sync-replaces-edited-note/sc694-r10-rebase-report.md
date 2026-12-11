# SC-694 r10 rebase report

## Executive summary
- STATUS: DONE_WITH_CONCERNS (one lifecycle scenario fails on the clean bases too; see below).
- dse: rebased 7 commits onto origin/develop `545a4804` -> head `1c7e9c73`. Only conflict: dse CHANGELOG.md (kept SC-692/SC-707 bullets, ours after them, before SC-706's). `range-diff 17187e4c..dcfc44be origin/develop..HEAD`: 6 of 7 `=`, commit 3 (changelog) `!` with only CHANGELOG context lines differing.
- Superproject: rebased onto origin/main `a94537f8` (it had moved past the expected a8e7976d to 0c9b2c21 and then a94537f8; a fresh fetch confirmed a94537f8) -> head `26771cdd` (CHANGELOG commit only; range-diff `=`). Pointer left unstaged (` M draw-steel-elements`, also ` M v2` / ` M steelCompendium.github.io`, which are this worktree's submodule checkouts lagging the new pins; not staged).
- Trailers: `%(trailers)` empty on all 7 dse and the 1 superproject commit; 0 "claude"/"co-authored".
- Gates: tsc 0, lint 0, jest 15116 passed / 2 skipped / 0 failed (as expected), e2e full 951/970 ok, 0 failed, 19 known-bug, 540/540 (third run), sync element 93/103 ok, 10 known-bug, styles.css identical to a clean 545a4804 build.
- Concerns: lifecycle 63/64: G-S112 fails (same message) alone, on this branch, on a clean 545a4804 build AND on a clean 17187e4c build today, so it is host/environment, not our delta (it passed on 17187e4c on 2026-11-27). Two earlier full e2e runs each had one different authoring failure (AUTH-C12, then AUTH-S14); both pass alone (authoring element 129/129) at host loadavg ~9 on 12 cores.

## Details
- package.json unchanged between 17187e4c and 545a4804 (no npm ci). No CSS/token files touched by either side.
- jest: 324 suites passed; 15116 = 15101 + 15.
- e2e full runs: #1 950/970 1 failed (AUTH-C12), #2 950/970 1 failed (AUTH-S14), #3 951/970 0 failed. AUTH-C12 alone 1/1 ok; authoring element 129/129 ok. Sync element 93/103 ok, 0 failed, 10 known-bug.
- lifecycle parts: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, and part 7 (G-S108,G-S112,G-S115) 2/3: union 63/64. G-S112 re-run alone: fail; clean 545a4804 (scratch git worktree, since removed): fail, same text ("the hover's part does not start with the heading line's LF ... the CRLF slice was not reached"); clean 17187e4c: fail.
- styles.css sha256 50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98 on this branch's builds and on a clean 545a4804 build (also equals 17187e4c): shots 636 / freeze 280/280 / parity 0/0/24 carry (not re-run).
- Drive-by fixes: none. Follow-ups: G-S112 fails on this host today at both 17187e4c and 545a4804 (environment; maybe worth a look by whoever owns SC-619's CRLF hover scenario). Authoring e2e flakes under load.

Scratch: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r10-rebase/ (range-diff-dse.txt, jest-full-r10.out, e2e-full-r10.out, e2e-full2-r10.out, e2e-full3-r10.out, e2e-sync-r10.out, e2e-auth-r10.out, lifecycle-r10-part1..7.log, lifecycle-clean-gs112.log, lifecycle-17187e4c-gs112.log, gates*-exits.log)
