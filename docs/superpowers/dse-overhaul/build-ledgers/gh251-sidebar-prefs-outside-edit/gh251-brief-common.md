# gh251 — rules common to every worker brief (read first)

You work for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#251. Your final text goes to the ticket-owner, not a human.

## Context to load
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh251-sidebar-prefs-outside-edit/gh251-decisions.md` (the ledger: the task verbatim, facts, decisions, round log). It replaces the issue thread. **You never call the tracker**: no `gh issue ...`, no `gh pr ...` comments, no Linear. No push either.
2. `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's `AGENTS.md`, and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. That skill is 557 KB: do NOT read it whole. `grep -n` it for `host lock`, `stale .main.js`, `CURRENT`, `SC-625`, and read only those lines (cut long lines).
3. Prior-round reports in the ledger dir, named in your brief.

## Hard rules
- **Never edit, commit or run gates in the shared main checkout** `/home/scott/code/steelCompendium/workspace/` (reading it is fine). Its dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault: expected, do not report or touch it. Verify `pwd`/paths before any write.
- Every git command is `git -C <absolute path> ...`. Never `cd X && git ...`.
- Devbox: Node/npm are not on PATH. Run through `devbox run -c <absolute plugin dir> -- bash <script file>`; put the commands in a script FILE (written with the Write tool) that redirects output to a log file and writes the exit code to a file. `devbox run ... bash -c '...; echo $?'` always records 0. Never pipe a gate into `tail`/`grep`.
- `npm ci` once in a fresh checkout before anything else (node_modules is empty).
- Scratch: use a private folder `/tmp/claude-1000/s/281410877227/scratchpad/gh251-<round>-<something unique>/` with uniquely named scripts and logs. The scratchpad root is shared with other agents: never write generic names there, never delete anything you did not create, no `rm` with a glob or a shell variable in the path, no `rm -rf /tmp/dse-obsidian-lifecycle-*`.
- Never kill by pattern (`pkill`, `killall`). Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is inside your own checkout.
- Lifecycle runs: a single scenario (`npm run obsidian-lifecycle -- --only=G-S1`, about 65-90 s plus a build) needs no lock. A whole part (`-- --part=7/7`, about 6-7 min) or the full run must be wrapped: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`; it blocks until free and other efforts (gh339-migration-report-links, gh266-sidebar-anchor-nonmap) are running gates on this machine; never break or bypass the lock, so expect to queue. Check `uptime` first; above load 15 results are flake suspects.
- Run each gate as ONE blocking foreground call with output redirected to a file (the stream watchdog kills an agent that is silent for 600 s; a foreground call that may exceed 10 minutes must instead be started with `nohup ... &` writing its own log and exit-code file, which you then poll with short `sleep 30` loops reading THAT run's own log). Never wait for a "notification" from a background job: it never comes. Never key a wait-loop on a scratch filename or contents that another session could have written: use per-run unique paths.
- Commit after every coherent step (nothing uncommitted through a gate). No Claude/AI attribution or co-author trailers in any commit message.
- Do not touch `CHANGELOG.md` version headings, `manifest.json`, `versions.json`, the `package.json` version; never create a tag or release; never change repository settings.
- Keep the diff confined to what the brief names. No refactors, no reformatting.
- Scott is colorblind: never describe evidence by color alone.
- You cannot message the ticket-owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question in your final text; you will be resumed. If you ever send a message anyway, its first word must be `gh251:`.
- If writing your report file is blocked, return the report inline.

## Return contract
Final text = raw facts only: verdict/status, shas, branch names, run ids, measured numbers, and the absolute path of every evidence artifact (logs, screenshots, report). The report file must open with an executive summary of at most 10 lines. State plainly what you did NOT verify.

## Paths and baselines (gh251)
- Worktree `/home/scott/code/steelCompendium/worktrees/gh251-sidebar-prefs-outside-edit`; plugin dir is `<worktree>/draw-steel-elements`, branch `gh251-sidebar-prefs-outside-edit`. Work only there. Workspace-level files, if ever needed, are the copies in that worktree, never under `workspace/`.
- Before starting: `git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop` (base at dispatch: `76b5d63a`). If develop moved, say so and give the new base sha.
- Expected at base (dse-verify CURRENT, `f657ae67`/`e3815d85`): tsc clean; lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings; jest 15842 passed / 2 skipped (15843 / 1 once a shots run cached `visual-harness/dist/obsidian-app.css`); lifecycle 65/65; e2e `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; shots 656 PNGs, no FAIL; freeze `320/320`; parity 0 gaps / 0 undeclared / 24 declared.
- Before jest: remove a built `main.js` and `styles.css` at the plugin root (literal absolute paths), or jest loads the stale bundle instead of `main.ts`.
- Full e2e and lifecycle parts go under the host lock. Under load, a red outside your code is rerun alone before you act on it.
