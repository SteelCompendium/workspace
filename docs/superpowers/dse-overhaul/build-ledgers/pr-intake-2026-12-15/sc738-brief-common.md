# SC-738 — common brief (every worker reads this first)

You are a worker for ticket **SC-738** (PR intake 2026-12-15). Your owner is the SC-738 ticket-owner.

## Context loading

1. Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/decisions.md` (the ledger —
   current state; Scott's rulings are quoted there verbatim).
2. Read the workspace rules: `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's
   `draw-steel-elements/AGENTS.md` (or CLAUDE.md) in your tree, and the gate skill
   `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (sections "The battery, in order",
   "Devbox wrapping", "THE exit-code footgun", "Lifecycle and e2e notes", "Current expected numbers").
3. Ten PR heads are already fetched as refs in the dse clone
   `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements`:
   `refs/pr/300` … `refs/pr/309`. Base is dse develop `bd07269a58000a15063c12a0cee1e7db45b98297` (`origin/develop`).
   Verify each ref's sha against the ledger table before using it.

**You never call the tracker (Linear)** — not to read, not to post. **GitHub is read-only**: `gh pr view/diff` is fine;
no comments, reviews, merges, closes, edits, pushes. **No `git push` anywhere, ever.** Never create a tag.

## Baseline numbers at `bd07269a` (dse-verify CURRENT)

tsc and lint clean · `lint:review` **0 errors / 41 warnings** · jest **15482 passed / 1 skipped** (a fresh tree reads one
fewer passed and 2 skipped until `npm run shots` has run) · e2e **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16
known-bug, coverage: 560/560 pairs`** · lifecycle **63/64** (the one failure is G-S112 = SC-719, known) · shots **656**,
freeze **280/280**, parity **0 / 0 / 24** · `main.js` sha256 `53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96`,
`styles.css` sha256 `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1`.
PRs add tests, so jest/e2e counts may rise; any new failure, any `lint:review` error, or any rise above 41 warnings is a
finding. Freeze 280/280 must hold unless a PR deliberately changes a frozen print surface (then report which, with the
moved hashes — never touch `.superpowers/sdd/freeze-baseline.sha256`).

## Footguns (each cost real time once)

- **Devbox:** Node is not on PATH. Use `devbox run -c <absolute dse dir> -- bash <script file>` (the plugin's own devbox,
  node 24). Devbox's `sh` wrapper eats `$?`/`$PIPESTATUS`, and piping a gate into `tail` eats failures: run each gate
  from a script FILE that writes its exit code to a uniquely named file, with output redirected to a log; read each
  gate's own summary line.
- **Every git command is `git -C <absolute path> …`** — never `cd X; git …` (a failed cd once ran a reset in the shared
  main checkout). Never touch `/home/scott/code/steelCompendium/workspace/` except to read docs and write your report
  in the ledger dir. The main checkout's dse dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`,
  `demo-vault/*.md`) is Scott's live vault and expected — ignore it.
- **Private scratch:** put scripts and logs only under
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-<your-role>/`
  with unique names. Create files with the Write tool, not heredocs. No `rm` with a variable or glob target; never
  `rm -rf` any shared dir (`.superpowers/`, `/tmp/dse-obsidian-lifecycle-*`, …) — delete only a literal path you created.
- **Never `pkill`/`killall` by pattern.** Kill only a PID whose command line or `readlink /proc/<pid>/cwd` is inside YOUR
  tree; other efforts run the same gate commands concurrently.
- **Run each gate as one blocking foreground Bash call** (no `run_in_background`, no Monitor — a background job's
  completion notice never wakes you). Split lifecycle into the `--only` parts dse-verify lists so each call stays under
  the 600 s tool limit; redirect long output to a log file rather than streaming it. If you must background something,
  poll the job's own log/exit-code file, never a generic scratch filename (stale logs from other branches match).
- `npm ci` before the first build/test in any fresh tree.
- If a report-file write is blocked by your harness, return the report inline.

## Return contract

Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the
absolute path of every evidence artifact (report, logs). Your report file opens with a **≤10-line executive summary**.
You cannot `SendMessage` the owner (a depth-2 agent cannot reach its parent; `to: "main"` reaches the dispatcher). If you
need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT` and the question; the owner will resume you. If you ever
send a message anyway, its first word must be `SC-738:`.

Report **`Drive-by fixes:`** (none expected — you do not edit PR code) and **`Follow-ups:`** (anything worth a ticket)
as separate lists.
