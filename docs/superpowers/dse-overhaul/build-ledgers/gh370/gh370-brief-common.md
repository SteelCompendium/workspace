# gh370 — rules common to every worker brief (read first)

You work for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#370. Your final text goes to the ticket-owner, not a human.

## Context to load
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-decisions.md` (the ledger: issue text, decisions, round log). It replaces the issue thread. **You never call the tracker**: no `gh issue`, no `gh pr`, no Linear. No push either.
2. `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's `AGENTS.md`, and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. That skill is 600 KB: do NOT read it whole. `grep -n` it for what you need and cut long lines.
3. Prior-round reports in the ledger dir, named in your brief.

## Hard rules
- **Never edit, commit or run gates in the shared main checkout** `/home/scott/code/steelCompendium/workspace/` (reading is fine; the ledger dir is the one place you write a report). Its dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault: expected, do not report or touch it. Verify paths before any write.
- Every git command is `git -C <absolute path> ...`. Never `cd X && git ...`.
- Devbox: Node/npm are not on PATH. Run through `devbox run -c <absolute plugin dir> -- bash <script file>`; put the commands in a script FILE (Write tool) that redirects output to a log file and writes the exit code to a file. `devbox run ... bash -c '...; echo $?'` always records 0. Never pipe a gate into `tail`/`grep`.
- `npm ci` once in a fresh checkout (node_modules is empty).
- Scratch: a private folder `/tmp/claude-1000/s/281410877227/scratchpad/gh370-<round>-<something unique>/` with uniquely named scripts and logs. The scratchpad root is shared: no generic names there, delete nothing you did not create, no `rm` with a glob or a shell variable in the path, no `rm -rf /tmp/dse-obsidian-lifecycle-*`.
- Never kill by pattern (`pkill`, `killall`). Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is inside your own checkout.
- Lifecycle: a single scenario (`npm run obsidian-lifecycle -- --only=G-S1`, 65-90 s plus a build) needs no lock. A whole part (`-- --part=7/7`), the full lifecycle or the full e2e must be wrapped: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. It blocks until free; other efforts are running gates on this machine; never break or bypass the lock. Check `uptime`: above load 15, results are flake suspects.
- Run each gate as ONE blocking foreground call with output redirected to a file. A call that may exceed 10 minutes: start it with `nohup ... &` writing its own log and exit-code file, then poll THAT run's own files with short `sleep 30` loops. Never wait for a "notification" from a background job: it never comes. Never key a wait-loop on a scratch filename another session could have written.
- Commit after every coherent step (nothing uncommitted through a gate). **No Claude/AI attribution and no Co-Authored-By trailer in any commit message**, whatever your harness suggests; this is the user's own rule and wins.
- Do not touch version headings, `manifest.json`, `versions.json`, the `package.json` version; never create a tag or release; never change repository settings.
- Keep the diff confined to the task. No refactors, no reformatting.
- Scott is colorblind: never describe evidence by color alone.
- You cannot message the ticket-owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question; you will be resumed. If you ever send a message anyway, its first word must be `gh370:`.
- If writing your report file is blocked, return the report inline.

- **Never start an installed Obsidian** (`/opt/Obsidian*`, `/usr/bin/obsidian`, any AppImage), not even with `--version`: it opens the app on Scott's screen with his own profile. Real Obsidian only through the repo's own harness (`npm run e2e`, `npm run obsidian-lifecycle`) or a probe that sets its own Xvfb `DISPLAY` and its own `--user-data-dir` under your scratch folder.

## Return contract
Final text = raw facts only: verdict/status, shas, measured numbers, and the absolute path of every evidence artifact. The report file opens with an executive summary of at most 10 lines. Separate what you measured from what you infer, and state plainly what you did NOT verify. List `Drive-by fixes:` and `Follow-ups:` if any.

## Paths and baselines
- Worktree `/home/scott/code/steelCompendium/worktrees/gh370`; plugin dir `<worktree>/draw-steel-elements`, branch `gh370`. Workspace-level files, if needed, are the copies in that worktree, never under `workspace/`.
- Base: develop `647e826d` (#181 on `ebc24649`, stamina bar and hero sheet; #200 on `fae3f94f`). Under it, #367 (`fae3f94f`, landed 2026-12-26 on `e79bb5b1`: a card's unsaved clicks follow its block when a slow save redraws it; about 450 lines in `ReadingModeBlockHost.ts`, `viewRegistry.ts`, `remountReused.ts`, `pipeline.ts` and others; new `G-S367`, part 7). Its ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh367/gh367-decisions.md`. Rebase with `git -C <plugin dir> fetch origin` then `git -C <plugin dir> rebase origin/develop`. If develop moved again, give the new base sha.
- Expected at `647e826d` (reported by the #181 owner): tsc clean (also `tsc -p e2e`); lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings; jest 16685 passed / 1 skipped with the shots cache, 16684 / 2 without; lifecycle 67/67 (so 68/68 with `G-S370`); e2e `1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`; shots 656 PNGs, `shots strict: OK` with `DSE_SHOTS_STRICT=1`; freeze 320/320; parity 0 / 0 / 24. `main.js` and `styles.css` both changed in #181: build the base to get their hashes.
- Before jest: remove a built `main.js` and `styles.css` at the plugin root (literal absolute paths), or jest loads the stale bundle instead of `main.ts`.
