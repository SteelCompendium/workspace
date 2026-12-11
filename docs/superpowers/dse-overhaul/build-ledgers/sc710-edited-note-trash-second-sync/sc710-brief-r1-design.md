# SC-710 r1 — design + probe round (orchestration:reviewer)

You are a design/probe worker for ticket SC-710. Your final text goes to the ticket-owner, not a
human. **Workers never call the tracker** (Linear) — not to read history, not to post.

## 1. Context loading

Read first:
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/decisions.md`
  (the ticket spec is quoted there, plus owner rulings D1/D2 and the out-of-scope list).
- The finding this ticket came from: `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc694-sync-replaces-edited-note/sc694-r3-review-report.md`
  → "MEDIUM-2" (probes P8c / P8d). The SC-694 ledger (same dir, `decisions.md`) explains the
  keptEdited/keptModified behaviour that just landed.
- `draw-steel-elements/AGENTS.md` (or CLAUDE.md) in the worktree, and `docs/compendium-sync.md`,
  `docs/migrating-to-7.md` there.

Worktree (read-only for you this round): `/home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync`,
dse submodule at `draw-steel-elements/`, branch `sc710-edited-note-trash-second-sync`, head
`1c7e9c73` (= origin/develop). **Do not commit to the worktree.** Run probes in a scratch clone:
`git clone /home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync/draw-steel-elements <your private dir>/dse-clone`
then `npm ci` there (or symlink the worktree's node_modules if present).

Private scratch dir (footgun: the session scratchpad is shared by every agent):
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r1-design/`.
Use uniquely named files inside it.

## 2. The task

Ticket expected behaviour (quoted from the ledger):
> **Expected:** a note you edited is never trashed by Sync. The second Sync keeps it exactly as the
> first did.

Owner rulings D1 and D2 in the ledger define the target: after the first real Sync, a migrated vault
behaves exactly like a never-migrated vault; `reconcile` never re-adopts a path a real Sync has
stopped managing, including a user's own note later created at a once-migrated path.

Pick the mechanism. Candidates (from the SC-694 review) — evaluate each, or propose better:
(a) record in the migration state the paths a Sync dropped; (b) the sync-start reconcile adopts only
while the manifest `releaseTag` starts with `migrated:`; (c) prune / consume `state.migrated` once a
real Sync has saved its manifest; (d) anything else.

Questions you must answer with evidence (code read + jest probes, not reading alone):
1. Every reader of the migration state (`state.migrated`, `state.root`, the state file's existence)
   in src/ and main.ts: what breaks if `migrated` is emptied/pruned after a real Sync? (migration
   detection, resume of an interrupted migration, SC-706 rekey, the report note, backups, Settings UI.)
2. A second migration run AFTER a real Sync (e.g. legacy files reappear; note SC-698 is out of scope
   but the path exists): does the candidate still adopt that run's moved files, and does it avoid
   re-adopting the first run's dropped paths (the run's own `reconcile(plan.root, true)` at start and
   at checkpoints, `CompendiumMigration.ts:509,541`)?
3. Interrupted migration (aborted, `remaining > 0`) followed by a Sync: what happens today and with
   the candidate?
4. Crash windows: manifest saved but the state update not (or vice versa). Which order is safe?
5. Root changes between syncs (SC-706) and the vault-root guard (SC-643): unaffected?
6. Where should the hook live (sync service vs main.ts after a successful sync vs reconcile itself)?
   Keep coupling minimal; note main.ts's Sync flow is also being touched by SC-653 (first-sync
   branch / LegacyCompendiumModal) in parallel — prefer a change that does not conflict there.

Probes (jest, in your scratch clone): reproduce P8c and P8d at 1c7e9c73 (both should fail today:
the note is trashed). Add: D2 case (user deletes a moved note, upstream later removes the path, user
creates their own note at that path, two Syncs → must survive); a never-migrated-vault control for
the same sequences (behaviour the migrated vault must match); second-migration-after-sync. Then
prototype your recommended mechanism in the scratch clone and show the probes pass and the existing
jest suites for migration/sync stay green (`npx jest test/unit/data test/dom/framework` or the
relevant subset; name what you ran).

Out of scope (do not design for): SC-653, SC-695..SC-703, SC-708, SC-709, SC-714, SC-719, SC-357.

## 3. Gates

None for this round beyond your probes plus the existing migration/sync jest subsets staying green in
your scratch clone. The full battery runs in the implementation round (`dse-verify` skill,
`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`; baselines at
1c7e9c73: jest 15116/2, lifecycle 63/64 with G-S112 = SC-719, e2e 951/970 ok 0 failed 19 known-bug
540/540).

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/sc710-r1-design-report.md`.
It must open with a ≤10-line executive summary: recommended mechanism, one line why, probe results
before/after, risks. Then: a **build spec** an implementer (Sonnet) can follow without judgment —
files, functions, exact behaviour, the order of writes, and the list of jest tests to add (with the
scenario of each) plus whether an e2e test in the sync element suite is warranted (the e2e harness
is `npm run e2e`; sync tests live in `test/e2e/**/sync*.e2e.ts` — check), and which existing
markers/tests (if any) reference this bug. Keep the report tight: summary + spec + evidence pointers.
Save your prototype diff as `sc710-r1-prototype.diff` in the ledger dir.

## 5. Return contract

Final text: raw facts — verdict/recommendation, probe pass/fail counts before and after, the jest
subsets you ran with counts, and the absolute path of every artifact (report, diff, probe logs).
No prose beyond that.

## Footguns

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated
  across sessions and branches. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600 s stream watchdog kills
  silent agents. Run jest as one blocking foreground call; no background jobs, no Monitor waits.
- Devbox: Node is not on PATH. Use `devbox run -c /home/scott/code/steelCompendium/workspace/draw-steel-elements -- bash -c 'cd <your clone> && npx jest ... > <log> 2>&1'`
  — never `cd X && devbox …` as a compound command; devbox eats exit codes, so read jest's summary
  line from the log.
- Every git command as `git -C <absolute path>` — never `cd X; git …` (a failed cd once put git
  commands in the shared main checkout).
- Never `rm -rf` a glob or anything under `.superpowers/` other than files you created; no `rm` with
  a shell-variable path. Never `pkill`/`killall` by pattern.
- The main checkout's `draw-steel-elements/demo-vault` dirt is Scott's live vault — expected, ignore it.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: "main"` goes to
  the dispatcher. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT` and the
  question. If you ever send a message anyway, its FIRST WORD must be `SC-710:`.
