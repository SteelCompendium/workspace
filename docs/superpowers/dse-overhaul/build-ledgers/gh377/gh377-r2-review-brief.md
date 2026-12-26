# GH377 r2 brief: independent review and full battery (reviewer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh377/decisions.md` (D1 to D6 are owner calls), then the task in `gh377-r1-brief.md` and `gh377-r1-report.md` in the same folder. Never call any tracker, to read or to post.
- Plugin dir: `/home/scott/code/steelCompendium/worktrees/gh377/draw-steel-elements`, branch `gh377`, base `53d5ae53` (origin/develop). Review `git -C <plugin dir> diff 53d5ae53..HEAD`. You did not write this code. Do not edit it: revert every probe, and leave `git status` clean. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- Do not push, do not rebase.

## 2. Review: execute and probe, do not only read
**An infinite count never stops drawing and eats the machine's memory. Give every probe that draws a guard (throw after a few thousand elements) and a hard `timeout`.**
1. No number typed for any montage key can make the card draw without end or show `Infinity` / `NaN`: sweep `.inf`, `-.inf`, `.nan`, `.Inf`, `+.inf`, `1e999`, `".inf"`, `"Infinity"`, `"1e999"` over `rounds`, `success_limit`, `failure_limit`, `successes`, `failures`, `current_round`, and an entry's `round`, through the real parse and the drawn card, open and folded.
2. The note: a save that does not touch the value gives back what was typed; a save that does writes a plain number; parse, save, parse gives the same model. Try every control that writes (quick success / failure, log an action, undo, End round, Back to round, Reopen, Add a round, Set limits, Remove a hero, Reset progress), and an autocomplete or form path if one can write a limit.
3. Ordinary values read, draw and save exactly as on the base: sweep finite numbers, quoted numbers, negatives, fractions, wrong types; compare the two parses side by side.
4. No check is vacuous. Mutate one at a time, show a red test for each (red, not hung), revert: (a) the finite check removed for the limits; (b) for the tallies; (c) it returns 1 instead of the default; (d) the typed value is not remembered, so the note loses `.inf`; (e) `.nan` passes through.
5. `MONT-W13` leaves nothing behind for later scenarios, also when it fails halfway.
6. CHANGELOG, docs row and comments are true, short and plain.
7. **Measure, for D4:** in real Obsidian, how long a montage with `success_limit: 1000`, `10000` and `100000` takes from opening the note to a drawn card. One run each, guarded by a timeout; skip 100000 if 10000 is already over 20 s.
8. **Probe, outside this change (report only, do not fix):** the same class in other elements. Candidates read from the code: the `ds-initiative` minion `amount` (`src/elements/initiative/view.ts:1389`, `for (let i = 1; i < amount; i++) ticks.push`, and `src/views/MinionStaminaPoolModal.ts:144`), the recoveries strip (`src/framework/kit/RecoveriesStrip.ts:145`, `opts.max`), and `src/framework/kit/track.ts:92`. For each: can a typed `.inf` in a real block reach it, and what happens? State the exact block text that does it.

Findings by severity with file:line, failure scenario and prescribed fix.

## 3. Battery, on the committed head
Read the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is very large: lines 22-40, 100-112, 204-326, 360-375, and the CURRENT entry at line 1656). Do not read it whole. One run each, from script files, exit code captured in the script, no reruns without reporting the first result. Expected:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings
- `npx jest`: base 16450 passed / 2 skipped in a fresh worktree (one more passed and one fewer skipped with the shots cache) plus the new tests in the r1 report. Before jest, delete the built `main.js` and `styles.css` in the plugin root by literal absolute path.
- `npm run build`: report both sha256. `styles.css` must be `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`.
- lifecycle, under the host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle` = `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`. No scenario is known to be flaky.
- e2e, under the same lock: `npm run e2e` = `OBSIDIAN-E2E done: 1051/1058 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` (base 1050/1057 plus `MONT-W13`). Check `uptime` first; above load 15 it is unreliable.
- shots: 656 PNGs and `shots strict: OK`. This machine has Obsidian 1.16.2 installed (known issue #349), so use a private HOME for this one command: make `<your scratch>/home/.config/obsidian/`, COPY `/home/scott/.config/obsidian/obsidian-1.15.1.asar` into it, then `HOME=<your scratch>/home PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`.
- `npm run freeze` 320/320; `npm run parity` last, 0 / 0 / 24.
Two other owners share the lock, so a locked run may wait. Waiting for the lock is not a failure; run it with a log so you can see whether it has started.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh377/gh377-r2-review.md`, opening with an executive summary of at most 10 lines (verdict, findings count by severity, every gate number, the reviewed sha). If the write is blocked by your harness, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every log.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`. Use `devbox run -c <plugin dir> -- bash <script>`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh377-r2-review/`, uniquely named files. Use the Write tool for scratch files. Never `rm` with a variable or a glob, never touch `/tmp/dse-*` paths you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock or a long run would exceed that, start it in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH377:`.
