# SC-691 R5 brief — scoped re-review of the R4 delta (fixes + rebase onto the docs rewrite)

You reviewed `7d49e5aa` in round 3 (report `sc691-r3-review-report.md`). The implementer has rebased onto a docs
rewrite and applied the fixes the owner ruled in scope. **Review the delta only — not a fresh full pass.** Execute and
probe; change and commit no source; never push; never call the tracker.

## 1. Context loading

1. Ledger, from "R3 review result" to the end (the owner's ruling per finding, the out-of-scope tickets, the gate rules):
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md`
2. The fix brief and report, same folder: `sc691-brief-r4-fix.md`, `sc691-r4-fix-report.md` (executive summary first; it
   names the range-diff file that separates the rebase from the new commits).
3. Worktree `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes`; plugin submodule
   `…/draw-steel-elements` at **`c4e67a05`** on `48b4c2c5` (`origin/develop`); superproject branch at
   `ab81ddeb` on `102fc581`. Round 3 reviewed `7d49e5aa` on `1c7e9c73`.

## 2. What to establish

1. **Each ruled fix is really fixed, in real Obsidian where it is a behaviour:**
   - MEDIUM-1: a mouse open and a keyboard open both put focus in the Success limit field; no Difficulty button matches
     `:focus-visible` on open; a stray Enter / Space on open changes neither field; tab order is sensible both ways.
     **The kit hook changed nothing for any other window**: read the `DseModal` diff, and drive at least Remove a hero,
     Add a hero, Log an action and one non-montage kit modal to confirm their initial focus is what it was on base.
   - LOW-1: mutations M11 and M14 now go red. LOW-3: M8 now goes red. Re-run them yourself in a scratch copy.
   - LOW-2: typed decimals / negatives / empty / `1e3` — the check always agrees with what Save then writes.
   - INFO-6a: the Difficulty group's `aria-describedby` resolves to the hint, unique when two montage windows have existed in one session.
2. **The rebase lost or bent nothing.** Use the range-diff: any round-2 patch that is not `=` gets read. The SC-691
   source and tests on the new base behave as they did (your round-3 probes that still apply: re-run the cheap ones).
3. **Docs on the rewritten tree** (`docs/gm-trackers.md`, `docs/known-limitations.md`, plugin `CHANGELOG.md`, the
   worktree's workspace `CHANGELOG.md`): true to the behaviour at this head (focus is in the Success limit field; the
   tracker still stores no difficulty); in the shape of the surrounding SC-419 pages; plain words; "Moderate"; no angle
   brackets; no internal names. The docs build / docs-examples test results in the fix report hold when you run them.
4. **Nothing out of scope crept in**: SC-726, SC-723, SC-724, SC-725, SC-719 and review INFO-4 are untouched.
5. **Gates at `c4e67a05`**: re-run tsc, lint, jest. Implementer's numbers: tsc + lint clean; jest 15171 passed / 1 skipped; lifecycle 63/64 (G-S112 only red); shots 636 none changed; freeze 280/280; parity 0 / 0 / 24; mkdocs --strict rc 0, 0 warnings; docs jest 26/26.
   Full e2e: the implementer's line is `OBSIDIAN-E2E done: 965/984 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs (one uninterrupted run under the lock, on c4e67a05)`. Re-run the montage specs and any spec the delta touches; re-run the
   FULL e2e yourself only if the implementer has no single uninterrupted `0 failed` line, or the delta after its run
   touches source. **Any full e2e or lifecycle run holds the host lock**:
   `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>` (blocks until free; log "waiting"/"acquired";
   never delete the lock). Before any lifecycle run move `demo-vault/DS Compendium` and `demo-vault/Harness` aside
   (SC-725) and put them back after. Shots / freeze / parity: re-run only if the delta touches CSS or DOM beyond what the report lists.

## 3. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r5-rereview-report.md`,
opening with an **executive summary of at most 10 lines**: VERDICT (LAND / FIX-THEN-LAND / DO-NOT-LAND), per-finding
status (MEDIUM-1, LOW-1, LOW-2, LOW-3, INFO-6a, INFO-6b, INFO-7: FIXED / NOT FIXED / PARTLY), new findings by severity,
your gate numbers. Then new findings with `file:line`, failure scenario, prescribed fix. If the write is blocked, return it inline.

**Your final text goes to the ticket-owner, not a human**: VERDICT, per-finding status, new findings one line each,
gate numbers, absolute paths of the report and every artifact. No prose.

## 4. Footguns (unchanged from round 3)

- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT
  and the question in your report — I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be `SC-691:`.
- Devbox via `devbox run -c <plugin path> -- bash <script file>`; exit codes recorded inside the script; never pipe a gate.
- One blocking foreground call per gate, output to a log; no background jobs, no monitors.
- `git -C <absolute path>` always. Scratch in
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r5-rereview/`, files made with the Write tool, `sc691`-named.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- No `rm` with a variable or glob; never `rm -rf` under `.superpowers/` or a shared `/tmp` glob. No `pkill` by pattern.
- Mutations only in a scratch copy; leave the worktree exactly as found and confirm with `git -C <plugin path> status --short`.
