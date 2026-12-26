# GH200 r2 brief: independent review and full battery (reviewer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh200/decisions.md` (D1 to D7 are owner calls, the log has the head to review), then the task in `gh200-r1-brief.md` and `gh200-r1-report.md` in the same folder. Never call any tracker, to read or to post.
- Plugin dir: `/home/scott/code/steelCompendium/worktrees/gh200/draw-steel-elements`, branch `gh200`, base `e79bb5b1` (origin/develop). Review `git -C <plugin dir> diff e79bb5b1..HEAD`. You did not write this code. Do not edit it: revert every probe, and leave `git status` clean. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- Do not push, do not rebase.

## 2. Review: execute and probe, do not only read
1. **Nothing is written by a selection.** In a real Obsidian (the lifecycle or e2e driver), Reading view, Live Preview, pinned sidebar, embed, hover preview: click several creatures by mouse and by keyboard; the note stays byte-identical, also after closing the note, reloading the plugin and quitting. Then one real save (Malice +): the bytes equal those of the same save without the clicks.
2. **The selection is not lost while playing.** After each of: Malice + and -, turn toggles, action pips, Advance round, Reset turns, a Stamina edit from the cell and from the detail row, a pool Apply with a kill, a condition added and removed, Make / Relieve captain, a title edit, collapse and expand, an outside edit elsewhere in the note, an outside edit of the block, a line added above the block (then a save): the same creature is still open. Reading view (view adoption on and off), Live Preview, sidebar. Compare with the base, where the key in the note kept it: every case where the base keeps the creature and the head shows another one is a finding, except a restart, a plugin reload, a move of the note, another device, and note versus sidebar (D2, D5).
3. **No wrong creature.** Two trackers in one note; delete the upper one; swap them; two same-named groups; a group inserted, moved, renamed; a creature removed; `amount` lowered below the selected one. Never a throw, never two pressed cells, the detail row and the pressed cell always agree, and any action (Stamina, condition, captain) goes to the creature shown.
4. **Old notes.** With `selectedInstanceKey` in the note: shown first; a click overrides it; every save keeps the line exactly; Reset encounter removes it and shows the first creature; a nonsense value (`5`, `[]`, `"9-9"`, `null`) is as on the base.
5. **The rewritten tests still have teeth.** For each test or scenario whose trigger was changed: does it still test what its title says? Mutate one at a time, show a red test, revert: (a) the click persists again; (b) the session store is not read by a fresh view; (c) the selection is not put back under the current block key on save; (d) Reset encounter does not forget the session selection; (e) the in-note key is ignored; (f) groups addressed by index; (g) the cell and the detail row resolve separately. `G-S2` red with view adoption off; `G-S342`'s two-pane trial red when the press reaches the other creature (break `pressCarry` for that case, or the way its ledger did it).
6. **Focus.** After a cell click by mouse and by keyboard, focus is as the SC-609 / SC-615 / SC-602 scenarios require, now that no redraw follows.
7. CHANGELOG, docs and comments are true, short and plain.

Findings by severity with file:line, failure scenario and prescribed fix.

## 3. Battery, on the committed head
Read the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is very large: lines 22-40, 100-112, 204-326, 360-375, and the entry that starts with `**CURRENT`, found with grep). Do not read it whole. One run each, from script files, exit code captured in the script, no reruns without reporting the first result. Expected:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings
- `npx jest`: base 16558 passed / 2 skipped in a fresh worktree (16559 / 1 with the shots cache) plus the r1 report's new tests. Before jest, delete the built `main.js` and `styles.css` in the plugin root by literal absolute path.
- `npm run build`: report both sha256. `styles.css` must be `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25`.
- lifecycle, under the host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle` = `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed` (21 / 16 / 9 / 4 / 7 / 4 / 5 by part). No scenario is known to be flaky.
- e2e, under the same lock: `npm run e2e` = `OBSIDIAN-E2E done: 1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs` plus the r1 report's new scenarios. Check `uptime` first; above load 15 it is unreliable.
- shots: `DSE_SHOTS_STRICT=1 npm run shots` = 656 PNGs and `shots strict: OK`, with the ordinary HOME.
- `npm run freeze` 320/320; `npm run parity` last, 0 / 0 / 24.
Other owners share the lock, so a locked run may wait. Waiting is not a failure; run it with a log so you can see whether it has started.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh200/gh200-r2-review.md`, opening with an executive summary of at most 10 lines (verdict, findings count by severity, every gate number, the reviewed sha). If the write is blocked by your harness, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every log.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh200-r2-review/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob, and never touch a `/tmp/dse-*` path you did not create.
- Never start `/opt/Obsidian/obsidian` or anything on display `:1`; the gates bring their own Obsidian and Xvfb.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock wait would exceed that, start the run in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH200:`.
