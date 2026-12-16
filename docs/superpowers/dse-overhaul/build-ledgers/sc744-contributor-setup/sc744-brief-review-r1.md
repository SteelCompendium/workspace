# SC-744 independent review brief, round 1

You are the independent reviewer for SC-744. You did not write this work. Your final text goes to the ticket-owner (an agent), not a human.

## 1. Context loading

- Decisions ledger (source of truth, incl. Scott's ruling and the ticket scope verbatim): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc744-contributor-setup/decisions.md`.
- The implementer's brief and report (read the report's executive summary first): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc744-contributor-setup/sc744-brief-impl-r1.md`, `.../sc744-impl-r1-report.md`.
- **Workers never call the tracker** (Linear).
- Worktree: superproject `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup`, plugin `.../draw-steel-elements` on branch `sc744-contributor-setup`. Diff to review: `git -C <plugin> diff 036f6fe0..HEAD` and `git -C <superproject> log -p -1` for the dse-verify skill edit. Use `git -C <absolute path>` for every git command. Do not commit, push, or edit files on the branch — review only. Put any probe files in a private scratch subfolder (below) and nowhere else.
- The dse-verify skill (`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`, 2,500+ lines) is the source the contributor docs were translated from — grep it for the specific claims you check; do not read it top to bottom.

## 2. What to review — execute and probe, don't just read

The goal: a contributor who clones ONLY `draw-steel-elements` can open a correct PR. Check:

1. **Accuracy of every command and claim in `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.repo-docs/development.md`, `.repo-docs/troubleshooting.md`, `.repo-docs/ci-cd.md`, README/AGENTS.md edits.** Each `npm run …` script named must exist in `package.json`; each pass criterion must match what the command actually prints. Probe at least: `npm run lint:review` output shape and exit code; the "stale `main.js` breaks jest" claim (reproduce it, or show from the jest config/tests why it happens, and that the documented fix works); the exit-code trap claim (demonstrate it in a tiny script); the e2e prerequisites claimed vs `e2e/README.md` / `e2e/run.mjs` (OS, Xvfb, how Obsidian is obtained).
2. **CI change** (`.github/workflows/plugin-ci.yml`): YAML valid; the step runs `npm run lint:review` after Lint in the same job, after `npm ci`; policy is errors-only per ledger D2 ("fail on errors only. No `--max-warnings` ratchet."); confirm `lint:review` exits non-zero on an error and 0 with only warnings (probe with a throwaway file in your scratch or a temp file you delete by literal path — leave the branch clean, verify `git status` clean afterwards). Also check: does `lint:review` depend on anything CI hasn't produced at that point (a build output, `visual-harness/dist`, generated files) that would make it fail or differ in CI but pass locally? Check the file globs in the `lint:review` script against what a fresh `npm ci` checkout contains.
3. **Contributor-facing hygiene:** no workspace paths (`/home/scott`, `worktrees/`, `.superpowers`), no Linear keys (`SC-…`) as the only explanation, no agent/orchestration vocabulary, no devbox-only instructions, no machine-specific moving counts presented as requirements. Grep for these.
4. **Scope:** nothing from the ticket's out-of-scope list; no CHANGELOG edits; no src/test/e2e code changes; no default-branch change; no Linear keys or AI attribution in dse commit messages (`git log --format=%B 036f6fe0..HEAD`). The dse-verify edit changes only step 2b + the one pointer line.
5. **Coverage of the ticket's required bullets** (verbatim in the ledger): target `develop` + how to fix a PR opened against `main`; one commit per PR; linked issue; don't edit CHANGELOG; the five checks; releases maintainer-only.
6. **Readability:** short, literal, an outside contributor can follow it. Flag anything confusing or wrong-tone, but keep style nits LOW.

Gates: you do NOT need to re-run lifecycle/e2e (the implementer ran them; spot-check their logs' summary lines at the paths in the report). Do run `npm run tsc`, `npm run lint`, `npm run lint:review` yourself through `devbox run -c /home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements -- bash <script file>` with the exit code captured inside the script file (footgun: `echo rc=$?` inside `devbox run -- bash -c '…'` always records 0).

## 3. Footguns

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — scratch is pre-populated across sessions; use per-run unique paths.
- Redirect long-running output to a file; no background gates, no Monitor waits.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-rev-<random suffix>/`, uniquely named scripts, written with the Write tool.
- `devbox run -c <abs path>`; never `cd` inside a compound command; no `rm` with variable/glob targets; never touch `.superpowers/` beyond writing your report; never `pkill` by pattern.
- The main checkout's dse dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`, `demo-vault/*.md`) is Scott's vault; ignore it, never write in the main checkout.
- You cannot `SendMessage` me. If you need input, end with `STATUS: NEEDS_CONTEXT` and the question. If you send a message anyway, its first word must be `SC-744:`.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc744-contributor-setup/sc744-review-r1-report.md`, opening with a ≤10-line executive summary: verdict (LAND / FIX FIRST), count by severity.

Findings by severity (BLOCKER / HIGH / MEDIUM / LOW / INFO), each with file:line, the failure scenario (what a contributor or CI would hit), and a prescribed fix (exact wording or change). Then the probe results with exit codes, and the absolute path of every probe log.

## 5. Return contract

Final text to the ticket-owner: verdict, severity counts, the one-line finding titles, report path, probe-log paths. Raw facts, no prose.
