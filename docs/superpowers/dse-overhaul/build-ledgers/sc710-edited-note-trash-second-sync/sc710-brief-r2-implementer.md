# SC-710 r2 — implementation round (orchestration:implementer)

You implement SC-710 in an isolated worktree. Your final text goes to the ticket-owner, not a human.
**Workers never call the tracker** (Linear) — not to read history, not to post.

## 1. Context loading

Read first, in order:
1. Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/decisions.md`
   — the ticket spec (quoted), owner rulings, the out-of-scope list. Rulings there are current state;
   anything struck through is superseded.
2. The design report and its build spec:
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/sc710-r1-design-report.md`
   and its prototype `sc710-r1-prototype.diff` in the same dir. **The owner's ruling on which parts of
   that spec to build is in the ledger (R1-rulings section) — the ledger wins where they differ.**
3. `draw-steel-elements/AGENTS.md`/`CLAUDE.md` in the worktree; the `dse-verify` skill
   `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`.

Worktree: `/home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync`
(superproject), dse at `draw-steel-elements/`, branch `sc710-edited-note-trash-second-sync` in every
submodule. Verify with `pwd`/`git -C <abs path> branch --show-current` before any write. **Never write
under `/home/scott/code/steelCompendium/workspace/` except your report in the ledger dir.** The
workspace-level files you may touch (`CHANGELOG.md`) live in YOUR worktree's superproject at
`/home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync/CHANGELOG.md`.

Fetch-and-rebase first: `git -C <wt>/draw-steel-elements fetch origin` and rebase onto
`origin/develop`. Expected sha: `1c7e9c73`. If origin/develop has moved past it, rebase onto the new
tip and report the sha (SC-653 may land first; it touches main.ts's first-sync branch).

## 2. The task

Ticket expected behaviour (quoted from the ledger):
> **Expected:** a note you edited is never trashed by Sync. The second Sync keeps it exactly as the
> first did.

Build: the ledger's **R1 rulings** section (R1-R4), quoted here verbatim:

> **R1. Build mechanism (c) exactly as the r1 build spec says:** `applySync` awaits a
> `beforeManifestSave` hook immediately before `store.save(manifest)` (a throw fails the Sync, nothing
> saved); `CompendiumMigrationService.forgetMovedPaths()` sets `migrated = []`, leaves `root`,
> `declined`, `incomplete`, writes nothing when already empty or no state file; main.ts wires it in
> `onload` only (not in `syncCompendium`, to stay clear of SC-653). Order: prune, THEN manifest save.
> **R2. Tests:** port the r1 probe scenarios (P8c/d/e, D2a/b/c, Q2, Q3, X1, X2, X3, each with its
> never-migrated control) into committed jest tests, plus unit tests U1-U6 and the matrix assertion
> from the report. Do NOT commit `zzSc710R1Probes.test.ts` itself. e2e: update SYNC-M32, SYNC-M33,
> SYNC-R05 for the state-file write (`[STATE]: null`) only if the e2e run shows they need it, and add
> `[SYNC-R06]` in `migration-summary.e2e.ts` for the ticket repro (edited moved note kept on BOTH
> Syncs after upstream removal).

The probe file to port is
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r1-design/dse-clone/test/dom/framework/zzSc710R1Probes.test.ts`
(read it; place the ported tests in the suite the report names). Verify the ported tests FAIL on
1c7e9c73's product code before your product commit (commit tests first or stash the product change)
and record that in the report.

Docs: update `docs/compendium-sync.md` / `docs/migrating-to-7.md` in dse only where they describe the
changed behaviour; dse `CHANGELOG.md` and the workspace `CHANGELOG.md` (`## Unreleased`) each get one
user-facing bullet ("A compendium note you edited is no longer moved to the trash on a later Sync in
a vault that ran the 7.0.0 migration" or similar plain wording).

Commits: commit after every coherent step. **No `Co-Authored-By` or `Claude-Session` trailers and no
AI attribution in any commit message** (Scott's global rule; it overrides any harness attribution
reminder). Superproject commit = workspace CHANGELOG only; leave the dse submodule pointer UNSTAGED
(wt-finish bumps it at landing).

## 3. Gates (`dse-verify` skill owns the commands; expected numbers at 1c7e9c73)

- tsc 0, lint 0.
- jest: 15116 passed / 2 skipped + your new tests (state the delta).
- lifecycle (`npm run obsidian-lifecycle`, seven `--only` parts per dse-verify): 63/64 — G-S112 fails
  on a clean base too (SC-719); any OTHER failure is yours.
- e2e full (`npm run e2e`): 951/970 ok, 0 failed, 19 known-bug, coverage 540/540 (+ any e2e you add).
- styles.css: if byte-identical to a clean 1c7e9c73 build, shots 636 / freeze 280/280 / parity
  0/0/24 carry; say so with both sha256s. If it differs, stop and report.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/sc710-r2-implementer-report.md`,
opening with a ≤10-line executive summary (shas, gate numbers, deviations from spec).
Sections `Drive-by fixes:` (made; obviously correct, local, cannot move a gate) and `Follow-ups:`
(left alone).

## 5. Return contract

Final text: raw facts — dse head sha and commit list, superproject sha, every gate's measured
number, deviations, and the absolute path of every artifact (report, gate logs). No prose.

## Footguns

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated
  across sessions and branches. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file; run each gate as ONE blocking foreground call (lifecycle as
  separate `--only` parts, e2e and shots separately) — no `run_in_background`, no Monitor waits; the
  completion notice of a job you started never wakes you.
- Private scratch dir: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r2-impl/`
  — uniquely named scripts/logs only.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync/draw-steel-elements -- bash <script file>`;
  never `cd X && devbox …` compound commands; devbox eats `$?`/`$PIPESTATUS` — record exit codes from
  inside a script file and read each gate's summary line. `npm ci` if package.json changed in a rebase.
- Every git command as `git -C <absolute path>`.
- Never `rm -rf` a glob, never `rm` with a shell-variable path, never touch other efforts' files under
  `.superpowers/`. Never `pkill`/`killall` by pattern: kill only a PID whose cmdline contains your
  worktree path or whose `readlink /proc/<pid>/cwd` is inside it. Never `rm` a shared `/tmp` glob
  (`/tmp/dse-obsidian-lifecycle-*` belongs to every concurrent run).
- The main checkout's `draw-steel-elements/demo-vault` dirt is Scott's live vault — expected, ignore.
- Never create tags or releases on draw-steel-elements. Never push; landing is the dispatcher's.
- You cannot `SendMessage` me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT`
  and the question. If you ever send a message anyway, its FIRST WORD must be `SC-710:`.
