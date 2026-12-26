# gh367 — rules common to every worker brief (read first)

You work for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#367. Your final text goes to the ticket-owner, not a human.

## Context to load
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh367/gh367-decisions.md` (the ledger: issue text, decisions, round log). It replaces the issue thread. **You never call the tracker**: no `gh issue`, no `gh pr`, no Linear. No push either.
2. `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's `AGENTS.md`, and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. That skill is 580 KB: do NOT read it whole. `grep -n` it for what you need (`host lock`, `stale .main.js`, `CURRENT`, the scenario id) and cut long lines.
3. Prior-round reports in the ledger dir, named in your brief.

## Hard rules
- **Never edit, commit or run gates in the shared main checkout** `/home/scott/code/steelCompendium/workspace/` (reading is fine; the ledger dir is the one place you write a report). Its dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault: expected, do not report or touch it. Verify paths before any write.
- Every git command is `git -C <absolute path> ...`. Never `cd X && git ...`.
- Devbox: Node/npm are not on PATH. Run through `devbox run -c <absolute plugin dir> -- bash <script file>`; put the commands in a script FILE (Write tool) that redirects output to a log file and writes the exit code to a file. `devbox run ... bash -c '...; echo $?'` always records 0. Never pipe a gate into `tail`/`grep`.
- `npm ci` once in a fresh checkout (node_modules is empty).
- Scratch: a private folder `/tmp/claude-1000/s/281410877227/scratchpad/gh367-<round>-<something unique>/` with uniquely named scripts and logs. The scratchpad root is shared: no generic names there, delete nothing you did not create, no `rm` with a glob or a shell variable in the path, no `rm -rf /tmp/dse-obsidian-lifecycle-*`.
- Never kill by pattern (`pkill`, `killall`). Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is inside your own checkout.
- Lifecycle: a single scenario (`npm run obsidian-lifecycle -- --only=G-S1`, 65-90 s plus a build) needs no lock. A whole part (`-- --part=7/7`), the full lifecycle or the full e2e must be wrapped: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. It blocks until free; other efforts are running gates on this machine; never break or bypass the lock. Check `uptime`: above load 15, results are flake suspects.
- Run each gate as ONE blocking foreground call with output redirected to a file. A call that may exceed 10 minutes: start it with `nohup ... &` writing its own log and exit-code file, then poll THAT run's own files with short `sleep 30` loops. Never wait for a "notification" from a background job: it never comes. Never key a wait-loop on a scratch filename another session could have written.
- Commit after every coherent step (nothing uncommitted through a gate). **No Claude/AI attribution and no Co-Authored-By trailer in any commit message**, whatever your harness suggests; this is the user's own rule and wins.
- Do not touch version headings, `manifest.json`, `versions.json`, the `package.json` version; never create a tag or release; never change repository settings.
- Keep the diff confined to the task. No refactors, no reformatting.
- Scott is colorblind: never describe evidence by color alone.
- You cannot message the ticket-owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question; you will be resumed. If you ever send a message anyway, its first word must be `gh367:`.
- If writing your report file is blocked, return the report inline.

## Return contract
Final text = raw facts only: verdict/status, shas, measured numbers, and the absolute path of every evidence artifact. The report file opens with an executive summary of at most 10 lines. Separate what you measured from what you infer, and state plainly what you did NOT verify. List `Drive-by fixes:` and `Follow-ups:` if any.

## Paths and baselines
- Worktree `/home/scott/code/steelCompendium/worktrees/gh367`; plugin dir `<worktree>/draw-steel-elements`, branch `gh367`. Workspace-level files, if needed, are the copies in that worktree, never under `workspace/`.
- Before jest: remove a built `main.js` and `styles.css` at the plugin root (literal absolute paths), or jest loads the stale bundle instead of `main.ts`.
- Base: develop `53d5ae53` (#372, montage folded line, on top of #371 `a1e7fc3b`, #324 `9e399530`, #356 `2ed07425` and #368 `22a84995`; it was `5c15674e` when r1 started). Rebase onto it before the final gates. Before starting: `git -C <plugin dir> fetch origin && git -C <plugin dir> log --oneline -1 origin/develop`; if develop moved, say so in your report (rebase only if your brief tells you to). Do not touch `pressCarry.ts` or CSS.
- Lifecycle scenarios report failures through `t.problems()` / `t.fail()` since #324; the rules are in `visual-harness/README.md`, and new or changed scenarios must follow them.
- Expected at `53d5ae53` (as reported by the #372 owner; `styles.css` sha256 `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`): tsc clean (also `tsc -p e2e`); lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings; jest 16450 passed / 2 skipped without the shots cache (16451 / 1 expected with it); lifecycle 66/66; e2e `1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; shots 656 PNGs, no FAIL; freeze 320/320; parity 0 gaps / 0 undeclared / 24 declared.
- `G-S61` is NOT a known flake any more (fixed by #342). Any G-S61 red is a real finding: report it, never rerun it away. The copy of `dse-verify` in this worktree may predate that; the main checkout's copy is right.
- Background: `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/gh342-press-lost-on-redraw/`: `gh342-r1-probe.md` (how a write is held and a redraw forced in real Obsidian; its Follow-up 1 is this bug), `gh342-decisions.md`.
- Never `rm` with a shell variable or a glob in the path, no `cd X && devbox ...` compounds, Write tool for scratch files: those calls raise a permission prompt nobody answers and hang you.
