# gh323 — common brief preamble (every worker on this effort reads this first)

You are a worker for the ticket-owner of GitHub issue draw-steel-elements#323 ("CI: run lifecycle, shots and
the freeze check on every pull request and every push to develop/main"). You may be a replacement for an
earlier worker: everything you need is in files.

## Context loading (in this order)

1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-decisions.md` — the
   decisions ledger: the task verbatim, established facts, owner decisions, round log. It is the current state.
   Read prior-round reports named in its round log (their first 10 lines are an executive summary).
2. `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` §8 (project footguns).
3. The `dse-verify` skill, `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`
   (2500+ lines with very long lines: `grep -n` it and read ranges through `cut -c1-1500`, never whole).
4. In the worktree: `draw-steel-elements/AGENTS.md`, `CONTRIBUTING.md`, `e2e/README.md`,
   `.github/workflows/plugin-ci.yml`, `visual-harness/README.md`.

**Workers never call a tracker**: no `gh issue ...`, no Linear, not to read and not to post. (`gh run ...`,
`gh pr checks`, `gh api .../actions/...` for reading CI results are fine when your brief asks for them.)

## Where you work

- Worktree: `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates`; the plugin is the submodule
  `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch `gh323-ci-gates`, cut at
  develop `230514d0`. `node_modules` is installed (`npm ci` done by the owner).
- NEVER write under `/home/scott/code/steelCompendium/workspace/` except your report files in
  `.superpowers/sdd/gh323-ci-gates/` (prefix every file `gh323-`). That checkout is shared; its dse dirt
  (`demo-vault/Welcome.md`, `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault and expected.
  Workspace-level files you are asked to edit live in YOUR worktree's superproject
  (`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/...`).
- Verify `pwd` / the path before any write. Every git command is `git -C <absolute path> ...`; never `cd X; git ...`.
- Scratch: a private folder `/tmp/claude-1000/s/064837149387/scratchpad/gh323-<round>-<your role>/` with uniquely
  named scripts and logs. Use the Write tool for scratch files. No `rm` with a variable or glob target; never
  `rm -rf` a shared `/tmp` glob or anything under `.superpowers/` that is not this effort's.

## Running things

- Node/npm are not on PATH. Run through devbox with a script FILE:
  `devbox run -c /home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements -- bash <script>`.
  The script `cd`s to an absolute path itself, redirects output to a uniquely named log, and writes the exit
  code to a uniquely named rc file (`echo "rc=$?" > file` INSIDE the script). `devbox run ... -- bash -c '...; echo $?'`
  always records 0. Never pipe a gate into `tail`. Read each gate's own summary line.
- Run each gate as ONE blocking foreground call (10-minute tool timeout; lifecycle only by `--only=` parts).
  No `run_in_background`, no Monitor, no waiting on a notice. If something must exceed 10 minutes, start it
  detached with output to a unique log + rc file and poll THAT rc file with short foreground calls.
- Redirect long output to files; a silent agent is killed by the 600 s stream watchdog.
- Never key a wait-loop on a scratch filename or its contents from another run — the scratch dir is pre-populated
  across sessions and branches, and a stale log will match. Use per-run unique paths.
- Never `pkill`/`killall` by pattern. Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is
  inside your worktree or your scratch folder.
- A FULL lifecycle or FULL e2e run takes the shared host lock:
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Single parts / single tests skip it.
  Check `uptime` first; above load ~15 real-Obsidian results are flake suspects.
- Lifecycle filter syntax is `--only=A,B,C` with an equals sign (a space is silently ignored and runs everything).

## Standing constraints (from the task; quoted in the ledger)

- No tags, no releases. No change to repository settings (branch protection, rulesets, required checks,
  Actions settings). Do not weaken or delete scenarios or baselines to get green. No blanket retries.
- No Claude/AI attribution or co-author trailers in commits, PR text or anything pushed.
- Do not push, open a PR or comment anywhere unless your brief says so explicitly.

## Return contract

- Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers, exact
  commands), no prose padding, plus the absolute path of every evidence artifact you produced (logs, hash
  lists, reports).
- Write your report to the path your brief names. It MUST open with an executive summary of at most 10 lines.
  If the report-file write is blocked by your harness, return the report inline.
- List `Drive-by fixes:` (made) and `Follow-ups:` (left alone) separately.
- You cannot SendMessage the owner (`to: "main"` reaches the dispatcher, not the owner). If you need input,
  end your turn with `STATUS: NEEDS_CONTEXT` and the question in your report; the owner will resume you. If you
  ever message anyone anyway, the first word must be `gh323:`.
