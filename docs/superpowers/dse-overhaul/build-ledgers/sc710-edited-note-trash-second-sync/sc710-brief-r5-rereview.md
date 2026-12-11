# SC-710 r5 — scoped re-review (orchestration:reviewer, resume of the r3 reviewer)

Your final text goes to the ticket-owner. **Workers never call the tracker.**

Read: ledger `decisions.md` (owner rulings O1-O4 on your r3 review, and R6), the r4 report
`sc710-r4-implementer-report.md`, both in
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/`.

Scope — the DELTA only, not a fresh full pass:
1. The O1 fix (reconcile before Sync on `syncAnyway` / `syncAfter`) and the implementer's list of
   every call site reaching `syncService.sync` / `applySync`: verify the list is complete and each is
   preceded by a reconcile. Re-run your probes R1, R2 against the new head (should pass) and confirm
   the committed ports are red without the fix (mutant: drop each reconcile). Error handling: a
   reconcile failure on those paths must surface like a sync failure, not be swallowed.
2. O2 retitles; O3 doc comments true.
3. The rebase: `git range-diff 1c7e9c73..5dc6a399 a6dc9321..<new head>` (dse) and the superproject
   equivalent onto e2651431-or-later (current origin/main). Every pre-existing commit should be `=` or a CHANGELOG/docs-context `!`;
   read each `!`. If SC-419 rewrote `docs/compendium-sync.md` / `docs/migrating-to-7.md`, check the
   lines about migrated and kept edited notes are true.
4. Gates at the new head on a6dc9321: tsc/lint 0; jest (baseline 15255/2 (no shots cache), + branch
   tests); e2e full (baseline 999/1015 ok, 0 failed, 16 known-bug, 553/553; G-S59 under load = SC-727; the
   branch adds SYNC-R06) — target 0 failed; lifecycle 63/64 only if main.ts changed beyond O1
   (otherwise say why it carries; O1 does touch main.ts, so re-run the parts covering migration/sync
   at minimum, or all seven); styles.css vs a clean a6dc9321 build.
   **Every FULL e2e / lifecycle run holds `flock -w 500 /tmp/dse-full-gate.lock <cmd>`** (retry the
   same foreground call if flock exits 1). **SC-725:** move `demo-vault/DS Compendium` and
   `demo-vault/Harness` aside in the dse tree you run lifecycle in, restore after.
5. Hygiene: no trailers on any branch commit; superproject commit CHANGELOG only, pointer unstaged.

Report `sc710-r5-rereview-report.md` in the ledger dir, ≤10-line executive summary first (LAND-READY /
FIX REQUIRED, severity counts, gate numbers). Final text: raw facts + absolute artifact paths.

Footguns as in your r3 brief (`sc710-brief-r3-reviewer.md` incl. its ADDENDUM): scratch clone only,
never commit to the worktree; private scratch `.../scratchpad/sc710-r5-rereview/`; blocking
foreground gates, output to files; `devbox run -c <abs> -- bash <script>`; `git -C <abs>`; no
glob/variable `rm`, no pattern `pkill`; NEEDS_CONTEXT instead of messaging; stray messages start with
`SC-710:`.

## ADDENDUM (2026-12-11): SC-653 landed in the same sync code

Base is dse a6dc9321 / workspace e2651431-or-later (current origin/main). SC-653 changed main.ts's first-sync branch and
LegacyCompendiumModal. Read every conflict resolution the r4 report lists **in full** (the merged
hunks, not just range-diff markers): both SC-653's behaviour (its tests green) and SC-710's must hold.
Verify the implementer's call-site list against the NEW main.ts yourself, including any sync entry
reached from SC-653's "Existing compendium folder found" window.

## ADDENDUM 2 (2026-12-11): r4 landed on a6dc9321 — review target

dse `sc710-edited-note-trash-second-sync` @ 8947a18e on develop a6dc9321 (5 commits); superproject
53832ebb on origin/main f67b19c3. r4 reports no source conflicts (CHANGELOGs only) and renamed our e2e
test [SYNC-R06] -> [SYNC-R07] because SC-653 added its own [SYNC-R06]. Range-diff:
`git range-diff 1c7e9c73..5dc6a399 a6dc9321..8947a18e` (the r3 fixes are the 2 new commits).
r4's measured gates at a6dc9321: jest 15283/2; e2e full 1000/1016 ok, 0 failed, 16 known-bug,
553/553; lifecycle 63/64 (G-S112 only); styles.css = clean a6dc9321. Since r4 ran all gates on the
final base, you need NOT re-run full e2e / lifecycle unless your review of the delta gives a reason;
DO re-run tsc, lint, jest, and the targeted e2e `--only=SYNC-R07,SYNC-M32,SYNC-M33,SYNC-R05` plus
SC-653's sync e2e ids (single-test reruns need no lock).
Also judge (owner ruling O6): is test X2 vacuous (its injected state-write failure never fires
because the first Sync already emptied the list)? If yes, prescribe the exact fix (make it fire, or
remove it as redundant with X3).
