# SC-744 implementer brief, round 1

You are the implementer for SC-744. Your final text goes to the ticket-owner (an agent), not a human.

## 1. Context loading (do this first)

- Read the decisions ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc744-contributor-setup/decisions.md`. It holds Scott's ruling, the ticket scope verbatim, and the owner decisions D1-D4. It is the source of truth; follow it over anything else.
- **Workers never call the tracker** (Linear) — not to read history, not to post. Everything you need is in the ledger and this brief.
- Read these repo docs (main checkout copies are fine for READING only):
  - `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` §8 (footguns 1, 9, 10, 11, 12, 13).
  - The dse-verify skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. It is 2,500+ lines: read the battery table (lines ~20-45) and grep for the sections you need (`main.js`, `exit code`/`rc=`, `timeout`, `under load`, `npm ci`). Do NOT read it top to bottom.
  - In your worktree: dse `AGENTS.md`, `README.md`, `.repo-docs/index.md`, `.repo-docs/development.md`, `.repo-docs/troubleshooting.md`, `.repo-docs/ci-cd.md`, `.github/workflows/plugin-ci.yml`, `e2e/README.md`, `package.json` scripts.

### Worktree

- Superproject: `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup`
- Plugin: `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements` (branch `sc744-contributor-setup`, currently at `59292597`).
- **Verify `pwd`/paths before every write.** Use `git -C <absolute path>` for every git command, never `cd X; git …` (footgun 10).
- **The workspace-level file you edit (the dse-verify skill) lives in YOUR worktree's superproject at `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/.claude/skills/dse-verify/SKILL.md` — never under `/home/scott/code/steelCompendium/workspace/`.** The main checkout is shared global state; never write there except your report file in the ledger dir.
- The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault and expected; ignore it.

### Rebase first (D1)

```
git -C /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements fetch origin
git -C /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements merge --ff-only 036f6fe08b76b08205270bd7d84caf3b97f10786
```
Confirm HEAD is `036f6fe0` before editing. If origin/develop has moved past `036f6fe0`, stay on `036f6fe0` and say so in the report.

Then `npm ci` in the plugin dir (fresh worktree has no node_modules), through devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements -- bash <script file>` with output to a log.

## 2. The task

Scott's ruling, verbatim from the ledger: **"Go ahead with your recommendations"** — all three SC-744 parts approved. The ticket scope (verbatim in the ledger) and owner decisions D2/D3 define what to build:

### Part 1 — `CONTRIBUTING.md` (dse repo root) + `.github/pull_request_template.md`

From the ticket, verbatim: "GitHub's default branch is `main`, which holds released code only, so a fork's PR targets `main` unless the contributor changes it. #309 was opened that way. The doc should cover:
* target `develop`, one commit per PR, linked to its issue
* don't edit `CHANGELOG.md`: maintainers add entries at release
* the checks to run before opening a PR: `tsc`, `lint`, `lint:review`, `jest`, `e2e`"

Guidance:
- Audience: an outside contributor who cloned only this repo. No workspace paths, no Linear, no agent/orchestration vocabulary, no devbox-only instructions (devbox can be mentioned as an option since the repo ships `devbox.json`, but plain Node per `package.json` `engines` must work). Check `engines` for the Node version.
- Open with the branch rule, prominently: base your PR on `develop`, and how to change the base on GitHub if it was opened against `main`.
- Setup: fork, clone, `npm ci`, `npm run dev`/build, how to load into a test vault if the repo docs already describe it (link, don't invent).
- The checks: exact commands (`npm run tsc`, `npm run lint`, `npm run lint:review`, `npx jest` or `npm test`, `npm run e2e`) and what passing looks like for each (lint:review: 0 errors, warnings allowed). For e2e: state its real prerequisites from `e2e/README.md` (OS, Xvfb, Obsidian download) honestly; if contributors on macOS/Windows cannot run it, say CI runs it on every PR. Link to `.repo-docs/development.md` for the detail rather than duplicating it.
- One commit per PR, linked to its issue (e.g. "Fixes #123" in the PR body).
- Don't edit `CHANGELOG.md`; maintainers add entries at release. Don't bump versions / `manifest.json` / `versions.json`. Releases are made by the maintainer only.
- Keep it short and literal. Short paragraphs; lists only for genuinely parallel items.
- PR template: a short checklist — base is `develop`; linked issue; one commit; checks run (the five); no CHANGELOG/version edits; plus a "What changed / how tested" section. Keep it short enough that contributors fill it in.

### Part 2 — `npm run lint:review` in Plugin CI

- Add a `lint:review` step to `.github/workflows/plugin-ci.yml`, right after the `Lint` step, with a comment in the file's existing style: why (mirrors Obsidian's community review scan, which rejected 7.0.0 — SC-736) and the policy (D2, verbatim from the ledger: "fail on errors only. No `--max-warnings` ratchet." — warnings stay visible in the log).
- Verify locally that `npm run lint:review` exits 0 on this branch with 0 errors (record the warning count) — use a script file so the exit code is real (footgun 1/13: `echo rc=$?` inside `devbox run -- bash -c '…'` always records 0).
- Verify the error path really fails: in a throwaway way that leaves NO trace in the branch (e.g. `git stash`-free: copy a file to your private scratch dir, or add a temp file and delete it by literal path), confirm a lint:review error makes the command exit non-zero. Report both exit codes.
- Validate the YAML parses (`yq` is in the workspace devbox; `actionlint` if available — say if not).
- Update `.repo-docs/ci-cd.md` to list the new step.

### Part 3 — contributor copy of the dse-verify content in the plugin's docs

From the ticket, verbatim: "These are the battery commands and what passing looks like, the stale `main.js` that breaks jest, the exit-code trap, and jest timeouts under load. Freeze, parity, camera, landing and workspace paths stay in the skill."

- Put it in `.repo-docs/development.md` (battery commands + what passing looks like) and `.repo-docs/troubleshooting.md` (stale `main.js` breaking jest, the exit-code trap, jest timeouts under load). Read what those files already say first and merge, don't duplicate. Update `.repo-docs/index.md` if its routing needs it.
- Translate, don't transplant: no workspace paths, no ticket keys as the only explanation, no devbox-wrapper-only phrasing. The exit-code trap must be explained in terms a contributor hits (e.g. piping a gate into `tail`/`tee` hides its exit code; wrappers that run `bash -c` can report 0) — verify the claim before writing it.
- Don't include machine-specific expected counts that move every week (e.g. exact jest test totals); describe what passing looks like ("all suites pass", "0 failed", "0 errors").
- Do not copy freeze, parity baselines, camera/obsidian-shots, landing, or workspace paths.

### Pointers

- dse `AGENTS.md`: a short pointer to `CONTRIBUTING.md` near the top (so contributors' agents find it).
- dse `README.md`: in the Build section, a pointer to `CONTRIBUTING.md`; if there is a Release section, make sure it says releases are made by the maintainer only. Keep the edit minimal.
- Worktree-superproject `dse-verify` SKILL.md (path above): step 2b currently says "Not a CI gate; run it before preparing any release." Change to say it is a Plugin CI gate since SC-744 (fails on errors only; warnings allowed). Add one line near the top of the skill: the contributor-facing copy of the battery and footguns lives in dse `CONTRIBUTING.md` + `.repo-docs/development.md` / `.repo-docs/troubleshooting.md`; when a command or pass criterion changes here, update it there too. Nothing else in the skill changes.

### Out of scope (verbatim from the ticket)

"Scott's working preferences, the land-stack, linear-flow and orchestration skills, user hooks and plugins, and the third-party Obsidian skill (`lint:review` already enforces its rules)." Also: no CHANGELOG entries anywhere (D3), no default-branch change, no src/test/e2e code edits.

### Commits

- Commit in the plugin repo after each coherent part (three commits is fine; conventional style, e.g. `docs: add CONTRIBUTING and PR template`, `ci: run lint:review in Plugin CI`, `docs: contributor battery and troubleshooting in .repo-docs`). End each commit message with `Refs: SC-744`? NO — this is a public repo; do not put Linear keys in dse commit messages. Do not add Co-Authored-By or any AI attribution lines.
- Commit the dse-verify skill edit in the worktree superproject (`git -C /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup commit …`), message `docs(dse-verify): lint:review is a CI gate; point at the contributor copy (SC-744)`. Do NOT stage or commit the dse submodule pointer — the dispatcher does that at landing.
- Do not push anything.

## 3. Gates (run after all edits are committed)

Run in the worktree plugin dir via `devbox run -c /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements -- bash <script>`, each gate as one blocking foreground call, output to a unique log, exit code captured inside the script file.

Expected (no runtime code changed, so these must match develop `036f6fe0`):
- `npm run tsc` — clean, exit 0.
- `npm run lint` — clean, exit 0 (lint covers `eslint.config.mjs` etc.; a markdown file is not linted).
- `npm run lint:review` — **0 errors**, warnings ~41 (report the exact count).
- `npx jest` — all suites green; recent develop reading was ~15531 passed / 1 skipped (it may be slightly higher after #311/#312; on a fresh worktree without a shots run, expect one fewer passed and 2 skipped — see dse-verify step 3). 0 failed is the criterion.
- `npm run obsidian-lifecycle` — run as the `--only` parts dse-verify step 4 lists (one part per call, output to a log, poll the node pid with `tail --pid`). Expected union: 63/64 ok, the single non-ok being `G-S112` (known bug, SC-719). Any other non-ok is a stop-and-report.
- `npm run e2e` — `OBSIDIAN-E2E done: N/M ok, 0 failed, K known-bug, coverage: Y/Y pairs` (recent develop: about 1014/1029 ok, 0 failed, 15 known-bug, 564/564). Criterion: `0 failed` and `coverage: Y/Y`. If the run exceeds the 600 s tool limit, start it with output to a unique log plus an rc file and poll that file — never wait on a background-completion notice.
- Shots, freeze, parity: NOT required (no render change).

## 4. Footguns (every one has cost real time)

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600 s stream watchdog kills silent agents. No `run_in_background` gates and no Monitor waits; if a job must outlive one call, poll its own log/rc file.
- Scratch: make a private subfolder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-impl-<your agent id or a random suffix>/` and put uniquely named scripts/logs there. Write scratch files with the Write tool, not heredocs.
- `devbox run -c <abs path>`; never `cd` inside a compound command. No `rm` with a variable or glob target; delete only literal paths you created. Never `rm -rf` anything under `.superpowers/` or a shared `/tmp` glob.
- Never `pkill`/`killall` by pattern. Kill only by PID whose command line or `readlink /proc/<pid>/cwd` is inside your worktree.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT` and the question in your report — I will resume you with the answer. If you ever do send a message anyway, its FIRST WORD must be `SC-744:`.

## 5. Report

Write to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc744-contributor-setup/sc744-impl-r1-report.md`. It must open with a ≤10-line executive summary.

Contents: STATUS (DONE / BLOCKED / NEEDS_CONTEXT); dse branch HEAD sha + the commit list (sha + subject); superproject commit sha; files changed; each gate's summary line + real exit code; lint:review warning count + the error-path probe exit code; YAML validation result; anything you could not verify; `Drive-by fixes:` (already made — obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists; the absolute path of every log/evidence file.

## 6. Return contract

Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the filesystem path of the report and every evidence artifact.
