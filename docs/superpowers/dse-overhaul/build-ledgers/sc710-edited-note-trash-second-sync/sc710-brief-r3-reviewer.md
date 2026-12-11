# SC-710 r3 — independent adversarial review (orchestration:reviewer)

You review SC-710's implementation. You did not design or build it. Your final text goes to the
ticket-owner, not a human. **Workers never call the tracker** (Linear) — not to read, not to post.

## 1. Context loading

1. Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/decisions.md`
   (ticket spec quoted, owner rulings D1/D2, R1-R4, out-of-scope list).
2. Design report `sc710-r1-design-report.md` and implementer report `sc710-r2-implementer-report.md`
   in the same dir (executive summaries first).
3. Origin finding: `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc694-sync-replaces-edited-note/sc694-r3-review-report.md` → MEDIUM-2.
4. `dse-verify` skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`.

Review target: worktree `/home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync`,
dse branch `sc710-edited-note-trash-second-sync` @ 5dc6a399 on develop 1c7e9c73; superproject @
3af2e967 (on 3e77ecd2). **Do not commit to the worktree.** Probe and mutate in a scratch clone:
`git clone <worktree>/draw-steel-elements <your private dir>/dse-clone`, checkout the branch there.
Private dir: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r3-review/`.

## 2. The task

Ticket expected behaviour (quoted from the ledger):
> **Expected:** a note you edited is never trashed by Sync. The second Sync keeps it exactly as the
> first did.

Execute and probe, do not just read:
- Re-run the gates yourself (tsc, lint, jest fresh, e2e full; lifecycle in its seven `--only` parts
  if the diff touches main.ts wiring — it does). Compare against the implementer's numbers.
- Integrity probes (this code writes and trashes user files): content of unrelated notes survives;
  two edited notes don't cross-talk; a hand-edited note survives any number of later Syncs; a
  user-deleted note at a managed path is re-installed cleanly; a never-migrated vault behaves
  byte-for-byte as at base.
- Ordering and crash windows (prune before manifest save); hook throwing; state file absent /
  already empty / corrupt; a Sync concurrent with a migration run (note SC-357 is out of scope — flag
  only if this change makes it worse).
- Second migration run after a real Sync; SC-706 root change; SC-643 vault-root guard.
- Mutants: at least revert-the-prune, prune-after-save, prune-also-root/incomplete, hook-not-awaited;
  say which jest/e2e tests kill each.
- Commit hygiene: `git log --format=%(trailers)` must be empty on every branch commit; superproject
  commit = workspace CHANGELOG only, dse pointer unstaged.
- Docs/CHANGELOG wording is literal and true.

Out of scope: SC-653, SC-695..SC-703, SC-708, SC-709, SC-714, SC-719, SC-357.

## 3. Expected numbers at base 1c7e9c73

Implementer measured (r2): jest 15141/2 (+25); lifecycle 63/64 with G-S112 (SC-719) plus a G-S59 host-load
flake that was base-identical and passed alone; e2e full 951/971 ok, **1 failed** (INIT-W10, host load
~40, passes alone), 19 known-bug, 540/540. **The e2e gate needs a full run ending `0 failed`.** Check
`uptime` before e2e/lifecycle; if the 1-min load is above ~12, wait (a blocking `sleep 120` loop in
one foreground call, re-checking `uptime`, at most ~10 min) before starting; record the load at start.
A failure that also fails on a clean 1c7e9c73 build, or passes alone at low load, is host noise — say
which, with evidence.

Base numbers:

jest 15116/2 (+ the branch's new tests); lifecycle 63/64 (G-S112 = SC-719, base-identical); e2e full
951/970 ok, 0 failed, 19 known-bug, 540/540 (+ branch e2e); shots 636 / freeze 280/280 / parity
0/0/24 carry only if styles.css is byte-identical to a clean base build.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/sc710-r3-review-report.md`,
opening with a ≤10-line executive summary (verdict LAND-READY / FIX REQUIRED, counts by severity,
gate numbers). Findings by severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, failure
scenario, prescribed fix.

## 5. Return contract

Final text: raw facts — verdict, findings count by severity with one line each, gate numbers,
mutant results, absolute paths of every artifact. No prose.

## Footguns

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated
  across sessions and branches. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file; run each gate as ONE blocking foreground call (lifecycle in
  separate `--only` parts) — no `run_in_background`, no Monitor waits.
- Devbox: `devbox run -c <abs dse dir> -- bash <script file>`; never `cd X && devbox …`; devbox eats
  exit codes — record them inside a script file and read each gate's summary line.
- Every git command as `git -C <absolute path>`.
- Never `rm -rf` a glob, never `rm` with a shell-variable path, never touch other efforts' files under
  `.superpowers/`, never `rm` a shared `/tmp` glob. Never `pkill`/`killall` by pattern; kill only a PID
  whose cmdline contains your own path or whose `readlink /proc/<pid>/cwd` is inside it.
- The main checkout's `draw-steel-elements/demo-vault` dirt is Scott's live vault — expected, ignore.
- You cannot `SendMessage` me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT`
  and the question. If you ever send a message anyway, its FIRST WORD must be `SC-710:`.

## ADDENDUM (2026-12-11, dispatcher rule for every owner, supersedes the uptime-wait rule in §3)

Every FULL e2e or lifecycle run (each lifecycle `--only` part counts) must hold the shared lock:
`flock /tmp/dse-full-gate.lock <the usual full-e2e or lifecycle command>`
(flock is at /home/linuxbrew/.linuxbrew/bin/flock; it blocks until the lock is free). Single-test
reruns don't need it. Because a blocking wait can exceed the 600 s tool limit, use
`flock -w 500 /tmp/dse-full-gate.lock …` inside your gate script and, if flock exits 1 (timed out
waiting), just re-run the same foreground call. Hold the lock only for the run itself.
