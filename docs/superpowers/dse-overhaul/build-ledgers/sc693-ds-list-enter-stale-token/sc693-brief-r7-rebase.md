# SC-693 r7 rebase + full battery brief

Context: ledger `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-decisions.md`
→ "Base moved" and O7. Worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token`. Workers never call
the tracker.

1. `git -C <plugin path> fetch origin`; confirm `origin/develop` = `17187e4c`. Rebase branch `sc693-ds-list-enter-stale-token`
   (head `9c057400`, r6 re-review LAND-READY, no changes needed) onto `17187e4c`. Resolve conflicts if any (SC-706 is `src/data` sync code + tests; overlap with
   `src/authoring/*` is not expected; CHANGELOG `## Unreleased` bullets may conflict — keep both). `npm ci` if `package.json`
   changed.
2. Superproject: `git -C <worktree> fetch origin`, rebase the superproject branch onto `origin/main` = `841989ac` (keep the
   workspace CHANGELOG bullet; conflicts there keep both), then point the `draw-steel-elements` submodule at the rebased head and
   commit the pointer bump. Worktree superproject docs then match main (avoids the stale-pin `token-coverage` false red).
3. Full battery on the rebased head, per the `dse-verify` skill: tsc (+ `tsc -p e2e`), lint, jest, lifecycle (all 7 `--only`
   parts), FULL e2e, styles.css sha256 vs a clean `17187e4c` build. Expected (base `17187e4c` CURRENT, from the dispatcher):
   jest 15018 passed / 2 skipped fresh + this branch's new tests (≈ +34 → ≈ 15052 / 2; report the exact delta) · lifecycle 64/64
   · e2e base `936/956 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs` + this branch's 19 new e2e (≈ 955/975 ok, 0 failed,
   20 known-bug, 540/540) · shots 636 / freeze 280/280 / parity 0/0/24 carry if styles.css is byte-identical to the base build.
   SET-X03/X04 are the known SC-657 flake under load; if they fail, re-run `--element=settings` alone and report both.
4. Report: `sc693-r7-rebase-report.md` in the ledger dir, ≤10-line exec summary; `git range-diff` of old vs new commits
   saved to a log.

Return raw facts: new plugin sha, superproject sha, conflicts (files + resolution), measured numbers, every artifact path.

Footguns: same as `sc693-brief-r1-impl.md` §Footguns — foreground gates with output to uniquely named logs, private scratch
`sc693-r7-rebase/`, `devbox run -c <abs path> -- bash <script>`, no variable/glob rm, no pattern pkill, `git -C` always, no push,
no tag, no AI trailers. `STATUS: NEEDS_CONTEXT` if stuck.
