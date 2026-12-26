# GH372 r2 brief: independent review and full battery (reviewer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh372/decisions.md` (D1 to D5 are owner calls), then the task in `gh372-r1-brief.md` and `gh372-r1-report.md` in the same folder. Never call any tracker, to read or to post.
- Plugin dir: `/home/scott/code/steelCompendium/worktrees/gh372/draw-steel-elements`, branch `gh372`, base `a1e7fc3b` (origin/develop). Review `git -C <plugin dir> diff a1e7fc3b..HEAD`. You did not write this code. Do not edit it: revert every probe, and leave `git status` clean. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- Do not push, do not rebase.

## 2. Review: execute and probe, do not only read
1. For every montage state you can build, the folded line says "complete" exactly when the open card's chip says "Complete", and otherwise names the same round as the chip. Sweep `rounds`, `current_round`, both limits, both tallies, including 0, negative, fractional, `.inf` and quoted values, through the real parse and the drawn card, not through a copy of the rule.
2. The line is never stale: fold, then change the note from outside; End round on the last round, then fold; Back to round, Reopen and Reset progress, then fold; a block drawn already folded; a montage pinned in the sidebar; Live Preview. Compare any oddity with the base before calling it a finding.
3. Where else the folded line is shown or read (print, screen-reader names, sidebar, docs, camera and shots checks): nothing keyed to `round N` breaks.
4. No check is vacuous. Mutate one at a time, show a red test for each, revert: (a) the condition is always false; (b) always true; (c) `current_round > rounds` only, so limits are missed; (d) `current_round >= rounds`; (e) the successes are dropped from the finished line.
5. `MONT-C08` leaves no folded state behind for later scenarios, also when it fails halfway.
6. CHANGELOG, the two docs pages and the comments are true, short and plain.

Findings by severity with file:line, failure scenario and prescribed fix.

## 3. Battery, on the committed head
Read the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is very large: lines 22-40, 100-112, 204-326, 360-375, and the CURRENT entry at line 1656). Do not read it whole. One run each, from script files, exit code captured in the script, no reruns without reporting the first result. Expected:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings
- `npx jest`: base 16439 passed / 2 skipped in a fresh worktree (one more passed and one fewer skipped with the shots cache) plus the new tests in the r1 report. Before jest, delete the built `main.js` and `styles.css` in the plugin root by literal absolute path.
- `npm run build`: report both sha256. `styles.css` must be `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`.
- lifecycle, under the host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle` = `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`. No scenario is known to be flaky.
- e2e, under the same lock: `npm run e2e` = `OBSIDIAN-E2E done: 1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` (base 1049/1056 plus `MONT-C08`). Check `uptime` first; above load 15 it is unreliable.
- shots: 656 PNGs and `shots strict: OK`. This machine has Obsidian 1.16.2 installed (known issue #349), so use a private HOME for this one command: make `<your scratch>/home/.config/obsidian/`, COPY `/home/scott/.config/obsidian/obsidian-1.15.1.asar` into it, then `HOME=<your scratch>/home PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`.
- `npm run freeze` 320/320; `npm run parity` last, 0 / 0 / 24.
Two other owners share the lock, so a locked run may wait. Waiting for the lock is not a failure; run it with a log so you can see whether it has started.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh372/gh372-r2-review.md`, opening with an executive summary of at most 10 lines (verdict, findings count by severity, every gate number, the reviewed sha). If the write is blocked by your harness, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every log.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`. Use `devbox run -c <plugin dir> -- bash <script>`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh372-r2-review/`, uniquely named files. Use the Write tool for scratch files. Never `rm` with a variable or a glob, never touch `/tmp/dse-*` paths you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock or a long run would exceed that, start it in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH372:`.
