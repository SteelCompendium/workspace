# gh237 — common brief (read first; every gh237 round brief points here)

You are a worker for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#237 (the DSE Obsidian
plugin, a submodule of the Steel Compendium workspace). **Workers never call a tracker**: no `gh issue`, no
`gh pr comment`, no Linear, not to read history and not to post. Everything you need is in files named here.

## Context to load, in this order

1. Ledger (current state, rulings verbatim): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-decisions.md`
   and any prior-round reports `gh237-r*.md` in that directory (read each report's first 10 lines; go deeper only
   where your task needs it).
2. `/home/scott/code/steelCompendium/worktrees/gh237-gs115g/AGENTS.md` and
   `/home/scott/code/steelCompendium/worktrees/gh237-gs115g/draw-steel-elements/AGENTS.md`.
3. The gate skill `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. It is 557 KB:
   do NOT read it whole. Read lines 22-135 (battery, lifecycle notes, host lock), 191-202 (devbox wrapping),
   252-300 (lifecycle notes, exit-code footgun), and search it for `G-S115`, `SC-621`, `SC-607`, `drawn-from`,
   `17-44 ms`, `mount window` (lines ~554-585 are the product rules for a + in a hover preview of part of a note).
4. The scenario: `visual-harness/obsidian-lifecycle.mjs`, fixtures and `gs115Cell` at ~:2511-2640, the scenario
   body `G-S115` at ~:9195-9245, the kit `gs83Kit` (`K.openHost`, `K.hover`, `K.moveTo`, `K.click`).
5. The product: `src/framework/host/ReadingModeBlockHost.ts` (`snapshotDrawn` ~:650, the card pin ~:900-945,
   `rebaseCardPin` ~:988-1075, `cardLinkLine` ~:1096, `replaceSource` ~:1290-1320, `metaMatchesText` ~:422),
   `src/framework/host/hoverLinks.ts` (`hoverLinkOf`, `hoverDrawnText`), `src/framework/host/lineMap.ts`,
   `src/framework/host/droppedWriteNotice.ts`.

## Where you work

- Worktree (superproject): `/home/scott/code/steelCompendium/worktrees/gh237-gs115g`; the plugin is
  `/home/scott/code/steelCompendium/worktrees/gh237-gs115g/draw-steel-elements`, branch `gh237-gs115g`, cut at
  develop `5eca7d82`. **Never write under `/home/scott/code/steelCompendium/workspace/`** except the ledger
  directory above (reports only). Verify `pwd` / use absolute paths before any write. The main checkout's dse dirt
  (a modified `demo-vault/Welcome.md`, untracked vault files) is Scott's live vault: not yours, do not report it.
- Private scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh237-<round>/` (create it; uniquely named scripts
  and logs inside; the parent scratchpad is shared by every agent, so never use a generic name outside your folder).
- Three other agents are editing the same file (`visual-harness/obsidian-lifecycle.mjs`) in other worktrees for
  #331 (G-S7a), #254 (G-S61), #332 (G-S83). Keep every change confined to G-S115 and helpers only it uses. If you
  believe a shared helper must change, do not change it: say so in your report.

## Rules that have each cost real time here

- Devbox: Node, npm, just are NOT on PATH. Shape: `devbox run -c /home/scott/code/steelCompendium/worktrees/gh237-gs115g -- bash <script file>`
  or `devbox run -c <that path> -- bash -c 'cd /abs/path && <cmd>'`. Never `cd X && devbox run …` in one compound
  command. Devbox's wrapper eats `$?` / `$PIPESTATUS`, and piping a gate into `tail` eats failures: run gates from
  a script FILE that writes the exit code to a uniquely named file, redirect output to a log file, and read the
  gate's own summary line.
- A fresh worktree has no `node_modules` and no build: `npm ci` then `npm run build` in the plugin dir before any
  harness run. Rebuild after any `src/` change (the harness loads the built `main.js`).
- Lifecycle command: `npm run obsidian-lifecycle -- --only=G-S115` (equals sign; `--only G-S115` with a space
  silently runs all 64). Part 7 is `--part=7/7` (`G-S108,G-S112,G-S115`, about 200 s, expected
  `OBSIDIAN-LIFECYCLE done: 3/3 ok, 0 failed`). The default runs the pinned public Obsidian 1.15.1 (Electron 43 /
  Chrome 150) from the launcher cache; no flag needed. A FULL 64-scenario run must be wrapped in
  `flock /tmp/dse-full-gate.lock …` (`/home/linuxbrew/.linuxbrew/bin/flock`); `--only` reruns skip the lock. Other
  agents run lifecycle on this machine at the same time: check `uptime`, note the load next to every measurement.
- Run each gate as ONE blocking foreground call with output redirected to a file (stay under the 10-minute tool
  timeout; split longer work). No `run_in_background`, no Monitor, no "I'll wait for the notification": a job you
  start does not wake you. If something must run long, poll its own log or exit-code file.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions
  and branches, and a stale log from another branch will match. Read the process's own output, or write to a
  per-run unique path.
- Redirect long-running output to a file rather than streaming it: the 600 s stream watchdog kills silent agents.
- Never `pkill` / `killall` by pattern (other agents run the same commands). Kill only a PID you started, after
  checking `readlink /proc/<pid>/cwd` is inside your worktree or clone.
- Never `rm -rf` a `/tmp` glob (`/tmp/dse-obsidian-lifecycle-*` belongs to every concurrent run). Delete only a
  path you created and recorded. No `rm` whose target is a shell variable (it prompts and hangs a background
  worker): overwrite with `>` or use fresh unique names.
- Every git command as `git -C <absolute path> …`, never `cd X; git …` (a failed `cd` lands the command in the
  shared main checkout).
- Commits: no Claude/AI attribution, no co-author trailers, no "Generated with" lines. Do not touch `CHANGELOG.md`
  version headings, `manifest.json`, `versions.json`, the `package.json` version. Never create a tag or a release.
  Never change repository settings. Never re-add the lifecycle jobs to `.github/workflows/plugin-ci.yml` on
  `develop` or on the `gh237-gs115g` branch (probe branches only).
- Never get green by weakening an assertion, adding a blanket retry, or lengthening a sleep without showing what
  the wait is for. Waits are on a named state.
- Scott is colorblind: never let a color be the only identifier in anything you write.

## Return contract

- Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers, run ids),
  no prose padding, plus **the filesystem path of every evidence artifact you produced** (logs, screenshots,
  patches, the report).
- Write your report to the path your round brief names. **It must open with an executive summary of at most 10
  lines.** If the report-file write is blocked by your harness, return the report inline.
- List separately: `Drive-by fixes:` (already made, obviously correct, local to a file your task touched) and
  `Follow-ups:` (left alone), and `Not verified:`.
- You cannot `SendMessage` the owner: a depth-2 agent cannot address its parent by any name, and `to: 'main'`
  routes to the top-level dispatcher, not the owner. If you need input mid-task, end your turn with
  `STATUS: NEEDS_CONTEXT` and the question in your report; the owner will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be `#237:`.
- You cannot spawn agents. A task that needs a sub-dispatch comes back to the owner.
