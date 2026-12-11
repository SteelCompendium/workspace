# SC-710 r4 — fix round + rebase (orchestration:implementer, resume of the r2 author)

Your final text goes to the ticket-owner, not a human. **Workers never call the tracker.**

## 1. Context loading

- Ledger `decisions.md` (see R6 and every ruling after it) and the r3 review report
  `sc710-r3-review-report.md`, both in
  `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/`.
- Your own r2 brief and report in the same dir.

Worktree `/home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync`, dse branch
`sc710-edited-note-trash-second-sync` @ 5dc6a399 on 1c7e9c73; superproject 3af2e967 on 3e77ecd2.

## 2. The task

A. **Fixes** — the r3 findings the owner ruled FOLD, quoted verbatim from the ledger:
> **O1. MEDIUM-1 FOLD (regression, must fix):** "Sync without moving" (`syncAnyway`, main.ts:942-961) and
> "Sync the compendium now" (`syncAfter`, main.ts:963-969) sync without a `reconcile` first, so the
> prune forgets moves that were recorded but never adopted (process death mid-run; the run's swallowed
> `adopt()` failure) and they stay legacy, "skipped" forever. Fix as the reviewer prescribed and
> trialled: `await this.migrationService.reconcile(latest.root)` before `markSettled` in syncAnyway;
> reconcile then sync in syncAfter (await sequentially; an error from reconcile must surface the same
> way a sync error does on that path, not be swallowed). Then enumerate EVERY call site in main.ts /
> src that reaches `syncService.sync`/`applySync` and confirm each is preceded by a reconcile; report
> the list. Port the reviewer's probes R1 and R2 as committed tests (red at 5dc6a399, green after).
> Do not touch `syncCompendium` (SC-653's hunk).
> **O2. LOW-1 FOLD:** retitle X3 (it makes the prune fail) and X1 (it covers the crash-after-prune
> window) so each title says what it tests.
> **O3. INFO-1 FOLD (verify only):** after O1, `CompendiumMigration.ts:489-493` and
> `migrationState.ts:9-14` must be true; reword only if not.

The reviewer's probes: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r3-review/probes/zzSc710R3Probes.test.ts` (R1, R2); its trial fix is uncommitted in `.../scratchpad/sc710-r3-review/dse-fix/` (read-only reference; do not copy that clone's tree wholesale). Do the fixes on the current base first (commit), then rebase.

B. **Rebase.** dse: `git -C <wt>/draw-steel-elements fetch origin`, rebase onto `origin/develop`
expected **48b4c2c5** (SC-419: 7.0.0 docs rewrite — docs/*, mkdocs.yml, a docs-examples test,
CHANGELOG). Resolve the dse CHANGELOG conflict by keeping both entries under the right heading. If
SC-419 rewrote `docs/compendium-sync.md` or `docs/migrating-to-7.md`, re-check that what they say
about migrated notes and kept edited notes is still true after SC-710 (r2 found them true at
1c7e9c73); fix only what became false. Superproject: rebase onto `origin/main` expected **102fc581** (0dc852c5 + a docs-only commit)
(CHANGELOG overlap likely); commit stays CHANGELOG-only, dse pointer UNSTAGED. Report `git
range-diff` for both. No trailers / AI attribution in any commit message. If package.json changed,
`npm ci`.

## 3. Gates at the new base 48b4c2c5 (dse-verify skill owns the commands)

- tsc 0, lint 0.
- jest: 15144 passed / 1 skipped (with shots cache) + 25 (yours) + any r4 tests → state exact.
- lifecycle 63/64 (G-S112 = SC-719). **SC-725 footgun:** G-S97 fails in any worktree once
  `npm run docs-shots` has run there — before lifecycle, move `demo-vault/DS Compendium` and
  `demo-vault/Harness` (in YOUR worktree's dse) aside to a path you record, and put them back after.
- e2e full: 950/970 ok baseline (1 failed INIT-W10 is a known load flake that passes alone), 19
  known-bug, 540/540, plus your SYNC-R06 → expect 951/971 ok. **Target 0 failed**; any failure must
  be shown to pass alone AND be named in the baseline as a flake, or it is yours.
- **Every FULL e2e or lifecycle run (each lifecycle `--only` part counts) holds the shared lock:**
  `flock -w 500 /tmp/dse-full-gate.lock <the usual command>` inside your gate script; if flock exits
  1 (timed out waiting) re-run the same foreground call. Single-test reruns don't need it.
- styles.css sha256 vs a clean 48b4c2c5 build: identical → shots 636 / freeze 280/280 / parity
  0/0/24 carry. If different, stop and report.

## 4. Report / return

`sc710-r4-implementer-report.md` in the ledger dir, ≤10-line executive summary first. Final text: raw
facts — new dse head + commit list, superproject sha, range-diff summary, gate numbers, deviations,
`Drive-by fixes:` / `Follow-ups:`, absolute paths of every artifact.

## Footguns

Same as your r2 brief (`sc710-brief-r2-implementer.md` "Footguns"): report inline if the write is
blocked; no wait-loops on scratch names; every gate one blocking foreground call, output to a file,
no background jobs / Monitor; private scratch `.../scratchpad/sc710-r4-impl/`; `devbox run -c <abs>
-- bash <script>`; `git -C <abs>`; no glob/variable `rm`, no pattern `pkill`; demo-vault dirt in the
main checkout is Scott's; no tags/pushes; NEEDS_CONTEXT instead of messaging; any stray message
starts with `SC-710:`.
