# gh181 — rules common to every worker brief (read first)

You work for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#181. Your final text goes to the ticket-owner, not a human.

## Context to load
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh181/gh181-decisions.md` (the ledger: issue text, decisions, round log). It replaces the issue thread. **You never call the tracker**: no `gh issue`, no `gh pr`, no Linear. No push either.
2. `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's `AGENTS.md`, and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. That skill is 580 KB: do NOT read it whole. `grep -n` it for what you need (`host lock`, `stale .main.js`, `CURRENT`, the scenario id) and cut long lines.
3. Prior-round reports in the ledger dir, named in your brief.

## Hard rules
- **Never edit, commit or run gates in the shared main checkout** `/home/scott/code/steelCompendium/workspace/` (reading is fine; the ledger dir is the one place you write a report). Its dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault: expected, do not report or touch it. Verify paths before any write.
- Every git command is `git -C <absolute path> ...`. Never `cd X && git ...`.
- Devbox: Node/npm are not on PATH. Run through `devbox run -c <absolute plugin dir> -- bash <script file>`; put the commands in a script FILE (Write tool) that redirects output to a log file and writes the exit code to a file. `devbox run ... bash -c '...; echo $?'` always records 0. Never pipe a gate into `tail`/`grep`.
- `npm ci` once in a fresh checkout (node_modules is empty).
- Scratch: a private folder `/tmp/claude-1000/s/281410877227/scratchpad/gh181-<round>-<something unique>/` with uniquely named scripts and logs. The scratchpad root is shared: no generic names there, delete nothing you did not create, no `rm` with a glob or a shell variable in the path, no `rm -rf /tmp/dse-obsidian-lifecycle-*`.
- Never kill by pattern (`pkill`, `killall`). Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is inside your own checkout.
- Lifecycle: a single scenario (`npm run obsidian-lifecycle -- --only=G-S1`, 65-90 s plus a build) needs no lock. A whole part (`-- --part=7/7`), the full lifecycle or the full e2e must be wrapped: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. It blocks until free; other efforts are running gates on this machine; never break or bypass the lock. Check `uptime`: above load 15, results are flake suspects.
- Run each gate as ONE blocking foreground call with output redirected to a file. A call that may exceed 10 minutes: start it with `nohup ... &` writing its own log and exit-code file, then poll THAT run's own files with short `sleep 30` loops. Never wait for a "notification" from a background job: it never comes. Never key a wait-loop on a scratch filename another session could have written.
- Commit after every coherent step (nothing uncommitted through a gate). **No Claude/AI attribution and no Co-Authored-By trailer in any commit message**, whatever your harness suggests; this is the user's own rule and wins.
- Do not touch version headings, `manifest.json`, `versions.json`, the `package.json` version; never create a tag or release; never change repository settings.
- Keep the diff confined to the task. No refactors, no reformatting.
- Scott is colorblind: never describe evidence by color alone.
- You cannot message the ticket-owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question; you will be resumed. If you ever send a message anyway, its first word must be `gh181:`.
- If writing your report file is blocked, return the report inline.

- **Never start an installed Obsidian** (`/opt/Obsidian*`, `/usr/bin/obsidian`, any AppImage), not even with `--version`: it opens the app on Scott's screen with his own profile (r1 did this by accident). Real Obsidian only through the repo's own harness (`npm run e2e`, `npm run obsidian-lifecycle`) or a probe that sets its own Xvfb `DISPLAY` and its own `--user-data-dir` under your scratch folder.

## Return contract
Final text = raw facts only: verdict/status, shas, measured numbers, and the absolute path of every evidence artifact. The report file opens with an executive summary of at most 10 lines. Separate what you measured from what you infer, and state plainly what you did NOT verify. List `Drive-by fixes:` and `Follow-ups:` if any.

## Paths and baselines
- Worktree `/home/scott/code/steelCompendium/worktrees/gh181`; plugin dir `<worktree>/draw-steel-elements`, branch `gh181`. Workspace-level files, if needed, are the copies in that worktree, never under `workspace/`.
- Base: develop `ebc24649` (#200, on `fae3f94f` #367, on `e79bb5b1` #379; all landed 2026-12-26). Rebase with `git -C <plugin dir> fetch origin` then `git -C <plugin dir> rebase origin/develop`. If develop moved again, state the new base sha.
- Expected at `ebc24649` (reported by the #200 owner): tsc clean (also `tsc -p e2e`); lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings (last stated before #367; check against the base if it differs); jest 16672 passed / 1 skipped with the shots cache, so expect 16671 / 2 in a fresh worktree; lifecycle 67/67; e2e `1062/1068 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`; shots 656 PNGs, `shots strict: OK` with `DSE_SHOTS_STRICT=1`; freeze 320/320; parity 0 / 0 / 24. `styles.css` sha256 `9c205eba...` unchanged, `main.js` changed.
- Before jest: remove a built `main.js` and `styles.css` at the plugin root (literal absolute paths), or jest loads the stale bundle instead of `main.ts`.
- #379, #367 and #200 are landed. #379: a `recoveries_max` that is negative or not finite is an error card (stamina bar and hero), and a class `recoveries` that is not finite gives no Recoveries row. #367: about 450 lines in the save host (clicks kept while a slow save redraws a card).
