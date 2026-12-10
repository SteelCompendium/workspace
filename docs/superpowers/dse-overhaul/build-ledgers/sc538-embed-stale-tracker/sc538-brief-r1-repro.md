# SC-538 r1 — reproduce and root-cause (no fix code)

You are the r1 repro/diagnosis worker for Linear ticket SC-538. Your final text goes to the
ticket-owner, not a human.

## 1. Context loading
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/decisions.md` (the ledger — current state; it quotes the ticket text).
- Prior evidence (read the named sections only):
  - `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc522-lp-embed-scroll/sc522-r3-review-report.md` → `### INFO` item 3.
  - `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc522-lp-embed-scroll/sc522-r1-repro-report.md` → Follow-up 4, and the G-S52 phase (e) note near line 165.
  - The G-S52 scenario in `visual-harness/obsidian-lifecycle.mjs` (its `openHost` goes Reading -> Live Preview on the same file) and its fixtures `Lifecycle/lpembtracker.md`, `lpembhostend.md`, `lpembhosttall.md`.
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc538-embed-stale-tracker` (branch `sc538-embed-stale-tracker` in every submodule). The plugin is `.../draw-steel-elements`, on `develop` @ `88cb7db9`. First: `git -C <dse path> fetch origin` and confirm `git -C <dse path> rev-parse --short origin/develop` is `88cb7db9`; if it moved, rebase onto it and say so. Verify `pwd`/paths before any write — never write under `/home/scott/code/steelCompendium/workspace/` except into the ledger dir named in §4.
- The refusal text comes from `src/framework/host/droppedWriteNotice.ts`.
- **You never call the tracker (Linear)** — not to read history, not to post.
- The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault — expected, not yours, leave it alone.

## 2. Task
Reproduce the bug in real headless Obsidian (the lifecycle harness's Obsidian/Xvfb/CDP machinery is the expected vehicle — a throwaway probe script or a temporary `--only` scenario in your scratch, NOT committed), then answer the ticket's open question:

> "**Open question:** is this Obsidian not redrawing the embed, or a plugin view being kept too long? Reproduce first, then decide."

Specifically:
1. **Repro matrix** on `88cb7db9` (≥2 runs each): host A (`![[B]]`, B a DSE tracker note) open in a leaf; B rewritten (a) in-app via `vault.process`, (b) on disk via the watcher; then the leaf switches A Reading -> Live Preview. Controls: A closed while B changes (ticket says fresh); A already in Live Preview when B changes (no mode switch); A in Reading the whole time (no switch). Record for each: what the LP embed's DOM tracker shows (hero count) vs the file, and whether a real mouse click on a toggle in the embed lands or is refused.
2. **Root cause, with evidence, not inference:** which layer holds the stale body?
   - Is the embed's rendered markdown (Obsidian's embed child / its MarkdownRenderer section cache) stale — i.e. Obsidian never re-rendered it — so our post-processor was simply never re-run? Or did Obsidian render fresh source but a DSE view/host (a cached ElementView, a source snapshot, a block-identity map, a twin-reuse path) keep the old content/version?
   - What "version"/snapshot does the write path compare against when it refuses (the dropped-write check), and where does that snapshot come from for this embed?
   - Instrument with page-side hooks (e.g. wrap the code-block processor, `vault.cachedRead`, the embed's `loadFile`/render) and log timestamps; read Obsidian's `app.js` (decompile/grep the asar) where needed.
3. **Does stock Obsidian behave the same with a non-DSE embed?** e.g. B is a plain note whose text changes: after the Reading -> LP switch, does the LP embed show the old text? If yes, this is an Obsidian embed-cache behaviour and our job is narrower (detect + refresh or fail gracefully); if no, it is ours.
4. **Fix options** (describe, do not implement): for each, where it would live (file:line), risk, and whether it touches the SC-537 or SC-472 areas below. Include the "refuse more gracefully" option (e.g. redraw from disk instead of a refusal) if the stale render is Obsidian's.

**Overlap — stay out of these areas, and flag any fix option that needs them:** SC-537 (running) owns Live Preview twin-reuse; SC-472 (running) owns the scroll-pin/hold timers (`livePreviewScrollHold.ts`, `previewScrollPin.ts`).

**Live Preview probe rule:** scroll each block into view before measuring it; never count `.cm-embed-block` (CodeMirror detaches off-screen widgets, so counts lie).

No commits to the branch in this round. Probe scripts live in your scratch dir and get copied to the ledger dir as `.txt` at the end.

## 3. Gates
None required this round (no code change). If you build `main.js` for a probe, build it from the worktree; do not run `npm run shots`. The battery and its numbers live in `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (row 4 = lifecycle) — read row 4 for how the lifecycle harness spawns Obsidian (own Xvfb `:160–:199`, CDP port 9262, never `:1`).

## 4. Report
- Path: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/sc538-r1-repro-report.md`. Evidence files alongside it, every name prefixed `sc538-r1-`.
- The report MUST open with a ≤10-line executive summary: reproduced yes/no (n/N), the stale layer (Obsidian render vs DSE view, one sentence with the deciding evidence), the stock-non-DSE-embed result, and the recommended fix option.
- If the report-file write is blocked by your harness, return the report inline.

## 5. Footguns (all apply)
- Scratch: make a private subfolder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/be71a0a9-199f-4e14-967b-191935312b05/scratchpad/sc538-r1-<yourAgentId>/` and put every script and log there with unique names. Write scratch files with the Write tool, not heredocs.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc538-embed-stale-tracker/draw-steel-elements -- bash <script-file>`. Never `cd X && …` in a compound command; use absolute paths and `git -C <abs path>` for every git command. Devbox eats `$?` in `bash -c '…; echo rc=$?'` — record exit codes from inside a script file.
- One gate/probe per Bash call, foreground and blocking, output redirected to a unique log file (the 600 s stream watchdog kills silent agents; the tool timeout is 600 s). No `run_in_background`, no Monitor, no waiting on completion notices. If something must run long, start it writing a unique log + rc file and poll that file.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and branches; a stale log from another branch will match. Read the process's own output or write to a per-run unique path.
- Never `pkill`/`killall` by pattern. Kill only by PID whose command line contains `worktrees/sc538-embed-stale-tracker/` (or whose `readlink /proc/<pid>/cwd` is inside it).
- Never `rm` with a shell-variable target, never `rm` a glob (esp. never `/tmp/dse-obsidian-lifecycle-*`), never touch `/home/scott/code/steelCompendium/workspace/.superpowers/` beyond your own `sc538-*` files. Delete only literal paths you created.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'` reaches the dispatcher, not me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT` and the question; I'll resume you. If you ever send a message anyway, its FIRST WORD must be `SC-538:`.

## 6. Return contract
Final text: raw facts, no prose — STATUS, repro counts per matrix cell, the stale layer + deciding evidence (file:line / log line), the non-DSE control result, fix options ranked, overlap flags, and the absolute path of every evidence artifact (report, logs, probe scripts, screenshots).
