# gh254 — common brief preamble (every worker on this effort reads this first)

You are a worker for the ticket-owner of GitHub issue draw-steel-elements#254: the real-Obsidian lifecycle
scenario **G-S61** went red 2 times in 31 runs of lifecycle part 4 on GitHub runners with
`the recorder's disk read was torn in N frames in a row, so its stale-frame check did not run`. You may be a
replacement for an earlier worker: everything you need is in files.

## Context loading (in this order)

1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-decisions.md` — the decisions
   ledger: the task verbatim, evidence at pickup, the chosen fix design, the proof plan, the round log. It is the
   current state. Prior-round reports sit beside it (`gh254-r*`); their first 10 lines are an executive summary.
2. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r10-runner-reds.md` §2 (the
   earlier, read-only analysis of this red) and, for how probe branches were run on GitHub,
   `gh323-decisions.md` in the same folder (`grep -n -E "probe" ` it; do not read it whole, 48 KB).
3. `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` §8 (project footguns).
4. The `dse-verify` skill, `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`
   (very long lines: `grep -n` it and read ranges through `cut -c1-1500`, never whole). Search `G-S61`, `SC-557`.
5. The SC-557 ledger (the recorder's history and its standing probe controls):
   `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc557-gs61-stale-frame-flake/`
   — `sc557-dse-verify-proposal.md` §3 (how the probes are built and run, the documented verdicts) and
   `sc557-r5-tool-probe-patch.py` (the probe patch).
6. In the worktree: `draw-steel-elements/AGENTS.md`, and the G-S61 block of
   `draw-steel-elements/visual-harness/obsidian-lifecycle.mjs` (`grep -n "id: 'G-S61'"`; the recorder is
   `P.recStart` / `P.recStop`, the judgement is `wrongCards`, about lines 7345-7700; lines are very long, read
   through `cut -c1-1200`).

**Workers never call a tracker**: no `gh issue ...`, no Linear, not to read and not to post. (`gh run ...`,
`gh api .../actions/...` for CI runs are fine when your brief asks for them.)

## Where you work

- Worktree: `/home/scott/code/steelCompendium/worktrees/gh254-gs61`; the plugin is the submodule
  `/home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements`, branch `gh254-gs61`, cut at
  develop `5eca7d82`. `node_modules` is installed (`npm ci` done by the owner).
- NEVER write under `/home/scott/code/steelCompendium/workspace/` except your report files in
  `.superpowers/sdd/gh254-gs61/` (prefix every file `gh254-`). That checkout is shared; its dse dirt
  (`demo-vault/Welcome.md`, `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault and expected.
- Verify `pwd` / the path before any write. Every git command is `git -C <absolute path> ...`; never `cd X; git ...`.
- Scratch: a private folder `/tmp/claude-1000/s/064837149387/scratchpad/gh254-<round>-<your role>/` with uniquely
  named scripts and logs. Use the Write tool for scratch files. No `rm` with a variable or glob target; never
  `rm -rf` a shared `/tmp` glob (`/tmp/dse-obsidian-lifecycle-*` belongs to every agent) or anything under
  `.superpowers/` that is not this effort's.
- Three other agents are editing the same file (`visual-harness/obsidian-lifecycle.mjs`) in their own worktrees
  for G-S7a, G-S115 and G-S83. Any committed change stays inside the G-S61 scenario block. Do not touch shared
  helpers; if you believe one must change, stop and say so in your report.

## Running things

- Node/npm are not on PATH. Run through devbox with a script FILE:
  `devbox run -c /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements -- bash <script>`.
  The script `cd`s to an absolute path itself, redirects output to a uniquely named log, and writes the exit
  code to a uniquely named rc file (`echo "rc=$?" > file` INSIDE the script). `devbox run ... -- bash -c '...; echo $?'`
  always records 0. Never pipe a gate into `tail`. Read each gate's own summary line.
- Lifecycle: `npm run obsidian-lifecycle -- --only=G-S61` (about 100 s; builds first) or `-- --part=4/7` (G-S57,
  G-S62, G-S61, G-S56; about 290 s). Default Obsidian is the pinned public 1.15.1 (downloaded on first use);
  `--obsidian=installed` uses the machine's own. Every argument needs its `=`. To run a scratch copy of the harness
  against a built bundle: `DSE_LIFECYCLE_BUNDLE=<dir with main.js, styles.css, manifest.json> node visual-harness/<file>.mjs --only=G-S61`
  (the harness file run directly does NOT build; see the SC-557 proposal §3).
- Run each harness call as ONE blocking foreground call (10-minute tool timeout). No `run_in_background`, no
  Monitor, no waiting on a notice. If something must exceed 10 minutes, start it detached with output to a unique
  log + rc file and poll THAT rc file with short foreground calls.
- Other agents run lifecycle on this machine at the same time. A FULL lifecycle or e2e run takes the shared host
  lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`; single parts / `--only` runs
  skip it. Record `uptime` (load) next to every result; above load ~15 real-Obsidian results are flake suspects
  (for THIS effort a loaded host is also data: note it, do not discard it).
- Redirect long output to files; a silent agent is killed by the 600 s stream watchdog.
- Never key a wait-loop on a scratch filename or its contents from another run — the scratch dir is pre-populated
  across sessions and branches, and a stale log will match. Use per-run unique paths.
- Never `pkill`/`killall` by pattern. Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is
  inside your worktree or your scratch folder.

## Standing constraints (from the task; quoted in the ledger)

- Never get green by weakening an assertion, raising a cap, adding a blanket retry, or lengthening a sleep.
- No tags, no releases, no repository-settings change. Do not touch `CHANGELOG.md` version headings,
  `manifest.json`, `versions.json` or the `package.json` version (a patch release is being cut from develop).
  Do not re-add the lifecycle jobs to `plugin-ci.yml` on `develop` or on branch `gh254-gs61` (that is issue #333);
  only a throwaway `gh254-probe-*` branch may carry them.
- No Claude/AI attribution or co-author trailers in commits or anything pushed.
- Do not push, open a PR or comment anywhere unless your brief says so explicitly.

## Return contract

- Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers, exact
  commands), no prose padding, plus the absolute path of every evidence artifact you produced (logs, reports).
- Write your report to the path your brief names. It MUST open with an executive summary of at most 10 lines.
  If the report-file write is blocked by your harness, return the report inline.
- List `Drive-by fixes:` (made) and `Follow-ups:` (left alone) separately.
- You cannot SendMessage the owner (`to: "main"` reaches the dispatcher, not the owner). If you need input,
  end your turn with `STATUS: NEEDS_CONTEXT` and the question in your report; the owner will resume you. If you
  ever message anyone anyway, the first word must be `gh254:`.
