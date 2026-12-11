# SC-693 r11 rebase + battery brief

Context: ledger `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-decisions.md`
→ the last "Base moved again" section, and the r10 review report `sc693-r10-rereview-report.md` (apply nothing from it unless this
brief or a later owner message says so). Worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token`.
Workers never call the tracker.

0. **Fix round first (on `19add5b9`, before rebasing)** — rulings in the ledger section "r10 review … rulings":
   - r10 LOW-1: in `src/authoring/schemaSuggest.ts`, add `if (leftover === 'early' && query === '') return null;` right after
     `const query = nestedKey![3];` (reviewer-measured fix). Pins: a jsdom copy of the r3 early-window test on the hero note, and an
     e2e `m, Enter, Enter` burst in a hero entry (`max_sta`, then `m`, Enter, Enter), LP and Source. Red-first on `19add5b9`.
   - r10 LOW-2: AUTH-S22 and AUTH-S23 accept the token as typed with or without ONE trailing new line (the list may already have
     refreshed to no rows under load, and Obsidian's own Enter then adds the line). Confirm both stay red on `e783b068`/`545a4804` src.
   - Commit (test, fix), bump the superproject pointer. New e2e ids must not collide (`uniq -d`).
1. Plugin: `git -C <plugin> fetch origin`; confirm `origin/develop` = `1c7e9c73` (report it if it moved again). Make a safety
   branch `sc693-pre-rebase-r11` at the current head (`19add5b9`, or later if an r10 fix round changed it), then rebase onto
   `1c7e9c73`. SC-694 is sync code (`src/data`, sync tests); overlap with `src/authoring/*` is not expected. If any conflict needs a
   judgment call, stop with STATUS: NEEDS_CONTEXT. Watch for e2e/jsdom id collisions again (`uniq -d` over all spec ids).
   `npm ci` if `package.json` changed.
2. Superproject: fetch; rebase onto current `origin/main` (`ca49e16e` or later — report the sha); point `draw-steel-elements` at
   the rebased head; commit. CHANGELOG conflicts: keep both bullets.
3. **Bring the worktree's `v2` and `steelCompendium.github.io` submodule checkouts up to the superproject's pins** (dispatcher
   request: they lag after the rebase and `wt-finish` would see them dirty). Use `git -C <worktree> submodule update --
   v2 steelCompendium.github.io` (or an equivalent `git -C <sub> checkout <pinned sha>` after a fetch inside that clone); first
   confirm each has no uncommitted work of its own (`git -C <sub> status --short` empty apart from the pin drift) — if it has
   any, stop and report it. Finish with `git -C <worktree> status --short` and `git -C <worktree> submodule status` both
   showing no drift, and report them.
4. Battery on the rebased head (the `dse-verify` skill): tsc (+ `tsc -p e2e`), lint, jest, lifecycle (all 7 parts), FULL e2e,
   styles.css sha256 vs a clean `1c7e9c73` build. Expected (base `1c7e9c73`): jest 15116/2 + 34 + this round's new jsdom tests (exact delta) ·
   lifecycle **63/64 with G-S112 the only failure** (SC-719, outside any branch; any other failure is real) · e2e base
   `951/970 ok, 0 failed, 19 known-bug, 540/540` + 19 + this round's new e2e (≈ 972/991) ok, 0 failed, 19 known-bug, 540/540 · shots 636 / freeze 280/280
   / parity 0/0/24 carry if styles.css is identical.
5. Range-diff vs the pre-rebase head saved to a log. Report `sc693-r11-rebase-report.md` (≤10-line exec summary).

Return raw facts: plugin sha, superproject sha, conflicts, submodule status output, measured numbers, artifact paths.

Footguns: as `sc693-brief-r1-impl.md` §Footguns — foreground gates, uniquely named logs in private scratch `sc693-r11-rebase/`,
`devbox run -c <abs path> -- bash <script>`, no variable/glob rm, no pattern pkill, `git -C` always, no push, no tag, no AI
trailers.
