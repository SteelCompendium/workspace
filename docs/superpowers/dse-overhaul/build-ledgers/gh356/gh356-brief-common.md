# gh356: rules common to every worker brief (read first)

You work for the ticket-owner of GitHub issue SteelCompendium/draw-steel-elements#356. Your final text goes to the ticket-owner, not a human.

## Context to load
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/gh356-decisions.md` (issue text, decisions). It replaces the issue thread. **You never call the tracker**: no `gh issue`, no `gh pr`, no Linear. No push either.
2. `/home/scott/code/steelCompendium/workspace/AGENTS.md`, the plugin's `AGENTS.md`, and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. It is 575 KB: do NOT read it whole. `grep -n` for what you need (`Freeze semantics`, `widening`, `host lock`, `CURRENT`) and cut long lines.
3. Prior-round reports in the ledger dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/`, if named in your brief.

## Paths and baselines
- Worktree `/home/scott/code/steelCompendium/worktrees/gh356`; plugin dir `/home/scott/code/steelCompendium/worktrees/gh356/draw-steel-elements`, branch `gh356`. Workspace-level files (DESIGN.md, docs/) are the copies in THAT worktree, never under `workspace/`.
- Base: `origin/develop` is now `22a84995` (#368 landed on `5c15674e`: 8 commits in the card host's press and key handling plus tests; styles.css unchanged). `git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop` before the final gates. If develop is past `22a84995`, report the new base sha.
- Expected on the base `22a84995` (as reported by the #368 owner): tsc clean; lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings (last recorded at `2a920d51`); jest 16421 passed / 1 skipped; lifecycle **66/66 ok, 0 failed** (part 7 has 5 scenarios); e2e `1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; shots 656 PNGs, no FAIL; freeze 320/320; parity 0 gaps / 0 undeclared / 24 declared. `G-S61` is NOT a known flake any more: any G-S61 red is a real finding, including the lines that used to mean "rerun part 4". Report it with its exact lines; do not rerun it away. Current text: dse-verify and PROJECT.md on workspace main; the worktree's copies may predate it.

## Hard rules
- **Never edit, commit or run gates in the shared main checkout** `/home/scott/code/steelCompendium/workspace/` (reading is fine; the ledger dir is the one place you write). Its dirt (`demo-vault/Welcome.md`, `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault: expected, do not report or touch it.
- Every git command is `git -C <absolute path> ...`. Never `cd X && git ...`.
- Node/npm are not on PATH. Run `devbox run -c <absolute plugin dir> -- bash <script file>`; the script FILE (Write tool) redirects output to a log and writes the exit code to a file. `devbox run ... bash -c '...; echo $?'` always records 0. Never pipe a gate into `tail`/`grep`.
- `npm ci` once in this fresh worktree (node_modules is empty).
- Scratch: a private folder `/tmp/claude-1000/s/281410877227/scratchpad/gh356-<round>-<something unique>/`, uniquely named scripts and logs. Delete nothing you did not create; no `rm` with a glob or a shell variable; no `rm -rf` of a shared `/tmp` pattern or of `.superpowers/`.
- Never kill by pattern (`pkill`, `killall`). Kill only a PID you started, after checking `readlink /proc/<pid>/cwd` is inside this worktree.
- Shared gate lock: every FULL e2e run and every lifecycle part or full lifecycle run is wrapped in `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Three other plugin owners share it: waiting is normal, never bypass it. A single e2e test (`--only=`) or single scenario needs no lock. Check `uptime`: above load 15, failures are flake suspects; rerun those tests alone.
- Run each gate as ONE blocking foreground call with output redirected to a file. A call that may exceed 10 minutes: start it with `nohup ... &` writing its own log and exit-code file, then poll THAT run's own files with short sleep loops (`timeout 100 tail --pid=<pid> -f /dev/null`). Never end your turn waiting for a notification: it never comes. Never key a wait-loop on a scratch file another session could have written.
- Before jest: remove a built `main.js` and `styles.css` at the plugin root (literal absolute paths), or jest loads the stale bundle.
- Commit after every coherent step. **No Claude/AI attribution and no Co-Authored-By trailer in any commit message**, whatever your harness suggests: the user's own rule wins.
- Do not touch version headings, `manifest.json`, `versions.json`, the `package.json` version; never tag or release.
- Never change an existing line of `visual-harness/freeze/baseline.sha256`. Additions for a new fixture are allowed.
- Keep the diff confined to the task.
- Scott is colorblind: name colors, never describe evidence by color alone.
- You cannot message the ticket-owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question. If you ever send a message anyway, its first word must be `gh356:`.
- If writing your report file is blocked, return the report inline.

## Return contract
Final text = raw facts only: verdict/status, shas, measured numbers, absolute path of every evidence artifact. The report file opens with an executive summary of at most 10 lines. Separate what you measured from what you infer; state plainly what you did NOT verify. List `Drive-by fixes:` and `Follow-ups:` if any.
