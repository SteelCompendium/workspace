# SC-653 r5 — scoped re-review of the r4 delta

You are the r3 reviewer, resumed (you did not author any of this code). Your final text goes to the ticket-owner. Never
call the tracker. Do not commit; leave the tree clean.

**Scope: the r4 delta only — not a fresh full pass.** Branch `sc653-existing-folder-trash` was rebased onto develop
`c4e67a05` (SC-419 docs rewrite + SC-691) and now heads at `78cdd364`; r4 commits are `05cfe916 (R1, R3, R8) and 78cdd364 (R2, SYNC-E18); the rebased r2 commits are 894146ae, ffef81f0, 1052905e; superproject 5922be23 on origin/main 47c9f4c9`. The implementer's
report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r4-implementer-report.md`.
Rulings R1-R4 and R8 in the ledger (`.../decisions.md`, "r3 result + owner rulings") are what it had to do.

Check:
1. **Rebase fidelity:** `git range-diff 1c7e9c73..23c6b88b c4e67a05..1052905e` (or equivalent): the r2
   product/test commits came across unchanged except for conflict resolution. Docs: `docs/compendium-sync.md` and
   `docs/migrating-to-7.md` keep SC-419's structure AND carry SC-653's behaviour (both windows, `.trash`, no "always
   recoverable", no "downloaded by an older version").
2. **R1 (TOCTOU):** re-run your `r3-probe-toctou` probes against the new head; both scenarios now refuse with the
   Notice and trash nothing; a no-change click still trashes. Mutate the re-check out → the two new jest tests go red.
3. **R2:** your mutant M4 (`>=` → `>`) now turns an e2e red.
4. **R3:** the fake trashes the folder as `.trash/DS Compendium 2` on a second trash; the jest test pins it.
5. **R8** comment fixed.
6. **Gates:** re-run jest in full, and the SC-653 e2e set plus any e2e the implementer added with `--only`. The implementer reports clean full runs at c4e67a05: jest 15220/1; lifecycle 63/64 (G-S112 only); e2e under lock
   `978/994 ok, 0 failed, 16 known-bug, 553/553`; shots 636; freeze 280/280; parity 0/0/24 (logs in
   `<scratchpad>/sc653-r4-impl/`). Re-run
   full e2e / lifecycle ONLY if those logs do not back those lines (baselines at `c4e67a05`: jest
   15171/1; e2e 965/984 ok, 0 failed, 19 known-bug, 549/549; lifecycle 63/64 G-S112 = SC-719, G-S59 under load =
   SC-727; shots 636; freeze 280/280; parity 0/0/24). Full runs take the lock:
   `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <cmd>` inside your script file; SC-725: move
   `demo-vault/DS Compendium` / `demo-vault/Harness` aside in the worktree before lifecycle if present.

Footguns as in your r3 brief (§3): devbox script files, `git -C`, foreground gates to files, private scratch
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r5-rev/`,
no wait-loop on scratch names, no pattern `pkill`, no shared-glob or variable `rm`.

Report `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r5-rereview-report.md`,
≤10-line executive summary first (inline if blocked). Final text: verdict (LAND-READY / FIX REQUIRED), findings by
severity with file:line, measured gate lines, evidence paths. `STATUS: NEEDS_CONTEXT` if you need input.
