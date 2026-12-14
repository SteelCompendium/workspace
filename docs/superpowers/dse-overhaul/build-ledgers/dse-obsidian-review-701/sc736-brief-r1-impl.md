# SC-736 r1 — implementer brief

## 1. Context loading

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-obsidian-review-701/decisions.md`
  (the ledger — current state of every decision) and `scott-report-2026-12-13.md` in the same dir (the review's
  full error/warning list with file:line).
- Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` — the battery table at the
  top and "Current expected numbers" (only the CURRENT entry). Also skim the
  `obsidian-plugin-development` rules at `/home/scott/.claude/skills/obsidian-plugin-development/SKILL.md`.
- Worktree: `/home/scott/code/steelCompendium/worktrees/dse-obsidian-review-701`. Plugin dir:
  `/home/scott/code/steelCompendium/worktrees/dse-obsidian-review-701/draw-steel-elements`, branch
  `dse-obsidian-review-701`, at `2822d4ab` (= origin/develop now). Run `git -C <plugin dir> fetch origin` and
  confirm `origin/develop` is still `2822d4ab`; if it moved, rebase onto it and say so in the report.
- Verify `pwd`/paths before every write. **Never edit anything under `/home/scott/code/steelCompendium/workspace/`**
  except your report file in the ledger dir. The workspace-level `CHANGELOG.md` you edit is YOUR worktree's
  superproject copy: `/home/scott/code/steelCompendium/worktrees/dse-obsidian-review-701/CHANGELOG.md`.
- The main checkout's dse has expected dirt (Scott's live vault: modified `demo-vault/Welcome.md`, untracked
  `compendium-manifest.json` / `demo-vault/*.md`). Not yours, not foreign changes; don't touch or report it.
- **You never call the tracker (Linear)** — not to read history, not to post.
- A fresh worktree has no `node_modules`: run `npm ci` in the plugin dir first (script file through devbox, output
  to a log).

## 2. The task

Implement owner decisions **O1–O6** in `decisions.md` exactly as written (quote them to yourself; don't
reinterpret). Notes:

- O1 trash call: the ledger states the reason (SC-653 D2). Do not switch to `fileManager.trashFile`.
- O1 timers: watch for jest tests that use fake timers or spy on global `setTimeout`; keep them green without
  weakening them.
- O2 `lint:review`: build it as a separate flat config (e.g. `eslint.review.config.mjs`) run by
  `npm run lint:review`. Report its output summarized as: errors by rule, warnings by top-level dir and rule, before
  (at `2822d4ab`) and after. Sanity check: at `2822d4ab` it should reproduce the review's 5 errors (the four
  "disabling X" errors plus innerHTML) — say whether it does; if the mirror misses some of the review's findings,
  say which. The repo's normal `npm run lint` must stay clean.
- O4: compare the externals list (or `main.js`) built before and after the `builtin-modules` swap.
- O5 e2e awaits: before removing an `await`, check the awaited expression's type is truly not a thenable (the
  existing config notes wdio chainables are thenables). If unsure, leave it and list it.
- O6: version 7.0.1 + changelog entries. One-line user-facing story, roughly: "Passes Obsidian's community review
  (lint fixes only; no feature changes)." If the dse repo has `version-bump.mjs`, check what it does but edit the
  files directly; do not run `npm version` (it can tag). **Never create a git tag. Never push.**
- Commit after each coherent step on branch `dse-obsidian-review-701` (plugin repo; the superproject CHANGELOG edit
  is a separate commit in the worktree superproject). Do not push anything.
- Drive-by fixes allowed only if obviously correct, local to a file you touch, and gate-neutral — list them under
  `Drive-by fixes:`. Anything else goes under `Follow-ups:` for me to rule on.

## 3. Gates (dse-verify battery, in order, all against the worktree plugin dir)

Expected at the end (from dse-verify CURRENT @ `2822d4ab`; a lint-only change should not move them):

- `npm run tsc` and `tsc -p e2e`: clean. `npm run lint`: clean, exit 0. `npm run lint:review`: **0 errors**.
- `npx jest`: **15471 passed / 1 skipped** after a shots run (new tests may add to passed; say how many and why).
- `npm run obsidian-lifecycle` (run as its `--only` parts per dse-verify): **63/64**, the one failure G-S112 (SC-719,
  known; Obsidian 1.16.1 line-break change). Any other failure is a real red.
- `npm run e2e`: **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`**.
- `npm run shots`: **656** shots. Freeze:
  `bash /home/scott/code/steelCompendium/workspace/.superpowers/sdd/check-freeze.sh <plugin dir>/visual-harness/shots`
  → **280/280, 0 FAILED**. A freeze failure means the harness or a `createEl` swap changed output: fix the code,
  never touch the baseline.
- `npm run parity` (last): **0 GAPs / 0 undeclared WARNs / 24 declared**, exit 0.
- Also `npm run build` and report `sha256sum main.js styles.css` (styles.css should equal the 7.0.0 build's
  `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1`).

## 4. Footguns (read all)

- Devbox: `devbox run -c <abs plugin dir> -- bash <script file>`. Never `cd X && devbox …`; devbox's `sh` eats `$?`
  and pipes eat failures — record exit codes from inside a script file, and read each gate's own summary line.
- Use a private scratch folder: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r1-impl/`
  with uniquely named scripts and logs. Write scratch files with the Write tool, not heredocs.
- Every git command as `git -C <absolute path> …`, never `cd X; git …`.
- Run each gate as a blocking foreground call with output redirected to a log (split lifecycle/e2e into parts to
  stay under the 600 s tool limit). No `run_in_background`, no Monitor, no waiting for a notification — a job you
  start does not wake you. If a gate must outlive a call, poll its own log / rc file, or `tail --pid`.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is shared and pre-populated across
  sessions; a stale log from another branch will match. Read the process's own output, or use a per-run unique path.
- Never `pkill`/`killall` by pattern; kill only by PID whose cwd (`readlink /proc/<pid>/cwd`) is inside your worktree.
- No glob `rm`, no `rm` with a shell-variable path, never `rm -rf` anything under `.superpowers/` or a `/tmp` glob.
- If the report-file write is blocked by your harness, return the report inline.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'` reaches the dispatcher,
  not me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question; I'll resume you. If you
  ever do send a message, its first word must be `SC-736:`.

## 5. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-obsidian-review-701/sc736-r1-impl-report.md`.
It opens with a ≤10-line executive summary (verdict, final plugin sha, superproject sha, every gate number). Then:
per-decision (O1–O6) what changed with file:line; the `lint:review` before/after tables; anything left and why;
`Drive-by fixes:`; `Follow-ups:`.

## 6. Return contract

Your final text goes to the ticket-owner, not a human: raw facts only — verdict, shas, measured gate numbers — plus
the absolute path of every evidence artifact you produced (report, gate logs). No prose.
