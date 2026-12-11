# SC-693 r13: rebase onto 48b4c2c5, then the landing battery (one clean full e2e)

The code is LAND-READY (r12 review, `sc693-r12-rereview-report.md`). dse `develop` moved to `48b4c2c5` (SC-419: the DSE 7.0.0 docs
rewrite, 61 commits; mostly `docs/*`, `mkdocs.yml`, a docs-examples test, docs-shots harness lines, CHANGELOG). Workspace main
`0dc852c5`. Rebase first, so the clean full e2e runs on the head that lands. Ledger:
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-decisions.md`. Workers never call the
tracker. No code changes beyond conflict resolution.

1. Plugin (worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/draw-steel-elements`, head must be
   `d767e92a`): fetch; confirm `origin/develop` = `48b4c2c5`; safety branch `sc693-pre-rebase-r13` at `d767e92a`; rebase onto
   `48b4c2c5`. Expected conflicts: plugin `CHANGELOG.md` (keep both, SC-419's text as it is on develop plus the SC-693 bullet under
   `## Unreleased`), maybe `e2e/README.md`. Any conflict in `src/authoring/*`, authoring specs/driver or jsdom authoring suites, or
   any that needs judgment → stop with STATUS: NEEDS_CONTEXT. If SC-419's new docs-examples test or docs describe `/ds` / field-name
   list pick behaviour in a way this branch makes wrong, do NOT edit docs — list it under Follow-ups. `uniq -d` over spec ids (the
   pre-existing CTR-U01/W01/W02 duplicates on develop are known). `npm ci` if `package.json` changed.
2. Superproject: fetch; rebase onto current `origin/main` (`0dc852c5` or later — report the sha); point `draw-steel-elements` at the
   rebased head; commit; CHANGELOG conflicts keep both. Then `git -C <worktree> submodule update -- v2 steelCompendium.github.io` (after
   confirming neither has work of its own) so `git status --short` is empty and `git submodule status` has no `+`/`-`.
3. Battery on the rebased head (`dse-verify` skill): tsc (+ `tsc -p e2e`), lint, jest, styles.css sha256 vs a clean `48b4c2c5` build,
   lifecycle (all 7 parts), FULL e2e.
   - **Shared lock (dispatcher rule, every owner):** every FULL e2e and lifecycle run holds
     `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <the usual command>` (inside your script file, around the
     invocation). Before taking it, `pgrep -af "e2e/run.mjs"`: runs started before the rule don't hold the lock, so if another
     worktree's e2e is running, wait (foreground polls, each call under 500 s) until none is, up to 60 min. If the lock wait plus the
     run can exceed a 600 s tool call, start it as you did in r11 and poll its own log / exit-code file — never wait for a notification.
     Single-test / single-element reruns don't need the lock.
   - **SC-725 footgun:** G-S97 fails in any worktree once `npm run docs-shots` has run there. Before lifecycle, move
     `demo-vault/DS Compendium` and `demo-vault/Harness` aside (`mv` to literal paths in your scratch) and put them back after; report
     that you did, and confirm `git status` is clean afterwards.
   - Expected (base `48b4c2c5`, SC-419 owner): jest 15144 passed / 1 skipped WITH the shots cache (fresh worktree: 2 skipped, one
     fewer passed) + this branch's 35 new tests · lifecycle **63/64, G-S112 the only failure** (SC-719) · e2e base `950/970 ok,
     1 failed (INIT-W10, load flake), 19 known-bug, 540/540` → with this branch's +21 e2e expect about `971/991 ok, 0 failed,
     19 known-bug, coverage: 540/540 pairs` (report exact) · styles.css identical → shots 636 / freeze 280/280 / parity 0/0/24 carry.
   - Full e2e must end `0 failed` with `540/540`. If it fails only on ids outside the authoring area (INIT-W09/W10, SET-X03/X04,
     SYNC-M*, AUTH-C12 load flakes seen before), make ONE more full run with the lock and a quiet host; never more than two. Record
     loadavg before each run.
4. Range-diff vs `d767e92a` saved to a log. Report `sc693-r13-rebase-report.md` in the ledger dir (≤10-line exec summary).

Return raw facts: plugin sha, superproject sha, conflicts + resolutions, submodule status, measured numbers, loadavg, failed ids,
every artifact path.

Footguns: foreground calls only (no `run_in_background`, no `Monitor`, except the r11-style poll-the-log pattern above);
`devbox run -c <abs path> -- bash <script>`; private scratch `sc693-r13/` with unique names; no variable or glob `rm`; never pkill by
pattern — only your own pids by cwd inside this worktree; `git -C` always; no push, no tag, no AI trailers; you cannot message me —
end with `STATUS: NEEDS_CONTEXT` if stuck.
