# SC-538 r2 — how rare is it? + validate the Obsidian bug-report repro (no fix code)

You are the r2 probe worker for Linear ticket SC-538. Your final text goes to the ticket-owner, not a human.

## 1. Context loading
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/decisions.md` (ledger; it quotes Scott's ruling).
- Then the r1 report's executive summary and its matrix table: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/sc538-r1-repro-report.md`. r1's probe harness is reusable — `sc538-r1-probe-s538.mjs.txt`, `sc538-r1-mkharness.cjs.txt`, `sc538-r1-run.sh.txt`, `sc538-r1-mkbundle.sh.txt` in the same dir (copy into YOUR scratch, rename, adapt; do not edit the r1 files).
- Root cause (r1, Obsidian 1.15.0): Obsidian's markdown-embed component reloads only when the new file text `!== this.data`; `this.data` is set on first load and on the embed's own `save()`, never on reload. So an open embed goes stale when its note returns to the exact bytes the embed first loaded.
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc538-embed-stale-tracker`, dse at `.../draw-steel-elements` (branch `sc538-embed-stale-tracker`, currently `88cb7db9`, clean). First: `git -C <dse path> fetch origin`, then `git -C <dse path> rebase origin/develop` — expected target **`d689b719`**; if `origin/develop` is elsewhere, use it and say so. No commits of your own on the branch this round. Run `npm ci` after the rebase (via devbox) if `package.json`/lockfile changed.
- **You never call the tracker (Linear)** — not to read, not to post.
- The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault — expected, leave it alone. Never write under `/home/scott/code/steelCompendium/workspace/` except your `sc538-r2-*` files in the ledger dir.

## 2. Task
Scott's ruling (verbatim, 2026-11-05):
> Can you give me the text for the obsidian team so I can report it.  Doesnt need to be fancy.  Just a summary and simple, minimal steps to reproduce.
>
> If this is rare, I dont think I want to bloat the plugin with this workaround.  Obsidian team will likely fix it relatively quickly if its reproducible.
>
> If this is not rare, let me know

So you produce two things, both measured in real headless Obsidian (stock DSE bundle built from the rebased worktree; default settings unless a row says otherwise — note `viewAdoption` is absent = ON by default, `src/model/Settings.ts:23-25`):

### Part A — validate the plain-note repro for Obsidian's team (no DSE involved)
Run these exact steps with the DSE plugin DISABLED (or a vault with no community plugins), ≥3 runs each, driving REAL input where it says type/press (CDP `Input.insertText` / `Input.dispatchKeyEvent` for Ctrl+Z into the focused editor, not `editor.undo()` / `vault.modify`):
1. Note `B.md` contains `Hello`. Note `A.md` contains `![[B]]`.
2. Open A in a tab (Reading view). Open B in a split pane (Live Preview / editing).
3. In B, type ` world` at the end. Wait 3 s (autosave). A's embed shows `Hello world`.
4. Press Ctrl+Z in B until it reads `Hello` again. Wait 3 s.
5. Expected: A's embed shows `Hello`. Actual (bug): it still shows `Hello world`.
Variants (≥3 runs each): A in Live Preview instead of Reading; step 4 done quickly — type then Ctrl+Z within ~0.5 s, before autosave (we expect NO bug, since the intermediate text never reaches disk — confirm); step 3 replaced by an external disk edit and step 4 by restoring the file on disk (models sync/git checkout). Record the Obsidian version string (`app.getVersion?.()` / `electron` + `apiVersion`) and record whether reopening A (or switching away and back) clears it. Capture ONE screenshot of the stale state for the default case (step 5): name it `sc538-r2-plain-undo-stale.png`.

### Part B — rarity in realistic DSE use
Fixture: a tracker note B with a few heroes (reuse r1's `lpembtracker` or smaller); host A = a session note that embeds it (`![[B]]`) plus some prose. Default settings. For each flow, ≥3 runs, record: did the embedded card in A end up showing a state different from the file (stale yes/no), and was the next real click in A's embedded card refused (refusal Notice text)?
- **B1 (most important) — clicks inside the embed itself, then undo them by clicks:** in A's embedded card, damage a hero by N then heal by N (back to the starting stamina); also add a condition then remove it; also mark a turn taken then untaken. First check whether each pair returns the file to its EXACT starting bytes (byte-compare). Then the stale/refused verdict. Run with `viewAdoption` ON (default) and OFF.
- **B2 — the same click pairs done in a second pane** where B itself is open (Reading view and Live Preview), while A stays open elsewhere.
- **B3 — user edits B's source in a second pane then Undo** with real typing and Ctrl+Z, autosave allowed in between (r1 measured this 4/4 stale with `editor.undo()`; confirm with real keys).
- **B4 — block edit form**: open the card's edit form (pencil) in A's embed, change a value and Save, then change it back and Save. Byte-compare, stale verdict, refused-click verdict.
- **B5 — anything else that writes B back to earlier bytes during normal play** that you find in the tracker UI (e.g. Advance round has no undo; a "reset"/clear button if one exists). List what exists and run any that can produce a byte revert.

The rarity verdict hinges on B1/B4: if an ordinary damage-then-heal or edit-then-revert inside the embed (default settings) leaves the card stale or refuses the next click, it is NOT rare. Report the deciding rows plainly.

**Live Preview probe rule:** scroll each block into view before measuring it; never count `.cm-embed-block`.

## 3. Gates
None (no code change, no commits). Do not run shots / parity / the full lifecycle. Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` row 4 for how the lifecycle harness spawns Obsidian. Since SC-551 no private `DSE_LIFECYCLE_PORT` is needed.

## 4. Report
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/sc538-r2-rarity-report.md`, evidence beside it, every name prefixed `sc538-r2-`.
- Open with a ≤10-line executive summary: Part A reproduced n/N per variant + Obsidian version; Part B deciding rows (B1/B4) with stale and refused counts; a one-line rarity verdict with its reason.
- If the report-file write is blocked by your harness, return the report inline.

## 5. Footguns (all apply)
- Scratch: private subfolder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/be71a0a9-199f-4e14-967b-191935312b05/scratchpad/sc538-r2-<yourAgentId>/`, unique script/log names. Write scratch files with the Write tool, not heredocs.
- `devbox run -c /home/scott/code/steelCompendium/worktrees/sc538-embed-stale-tracker/draw-steel-elements -- bash <script-file>`. Never `cd X && …` in a compound command; absolute paths; `git -C <abs path>` for every git command. Devbox eats `$?` in `bash -c '…; echo rc=$?'` — record exit codes from inside a script file.
- One probe per Bash call, foreground and blocking, output redirected to a unique log (600 s tool timeout / stream watchdog). No `run_in_background`, no Monitor, no waiting on completion notices. If something must run long, have it write a unique log + rc file and poll that.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and branches. Read the process's own output or write to a per-run unique path.
- Never `pkill`/`killall` by pattern. Kill only by literal PID whose command line contains `worktrees/sc538-embed-stale-tracker/` or whose `readlink /proc/<pid>/cwd` is inside it.
- Never `rm` with a shell-variable target, never a glob `rm` (never `/tmp/dse-obsidian-lifecycle-*`), never touch `/home/scott/code/steelCompendium/workspace/.superpowers/` beyond your own `sc538-r2-*` files.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'` reaches the dispatcher. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question. If you ever send a message anyway, its FIRST WORD must be `SC-538:`.

## 6. Return contract
Final text: raw facts — STATUS, dse sha probed, Obsidian version, Part A counts per variant, Part B table (flow × adoption × pane → byte-revert? stale n/N, refused n/N), rarity verdict + reason, and the absolute path of every artifact (report, logs, probe scripts, the screenshot).
