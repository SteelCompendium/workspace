# GH379 r2 brief: independent review and full battery (reviewer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh379/decisions.md` (D1 to D7 are owner calls), then the task in `gh379-r1-brief.md` and `gh379-r1-report.md` in the same folder. Never call any tracker, to read or to post.
- Plugin dir: `/home/scott/code/steelCompendium/worktrees/gh379/draw-steel-elements`, branch `gh379`, base `426b9cee` (origin/develop). Head to review: `82681bb9`. Review `git -C <plugin dir> diff 426b9cee..HEAD`. You did not write this code. Do not edit it: revert every probe, and leave `git status` clean. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- Do not push, do not rebase.

## 2. Review: execute and probe, do not only read
**An infinite count never stops drawing and eats the machine's memory. Give every probe that draws a guard (throw after a few thousand elements) and a hard `timeout`; a real-Obsidian probe also needs a memory cap (`systemd-run --user --scope -p MemoryMax=5G`, or `ulimit -v`).**
1. No typed value makes either element draw markers without end: sweep `.inf`, `+.inf`, `.Inf`, `-.inf`, `.nan`, `1e999`, `1e300`, `9007199254740993`, `".inf"`, `"Infinity"`, `true`, `null`, `[]`, `2.5`, `-3` over `recoveries_max` and `recoveries` in `ds-stamina-bar` (and its alias `ds-stamina`), and over `recoveries_max`, `state.recoveries`, `max_stamina`, `level` and a homebrew class NOTE's `recoveries`, `starting_stamina` and `stamina_per_level` in `ds-hero`, through the real pipeline and the drawn card.
2. Same words and same stage in both elements, and the same card `-.inf` gives in a stamina bar on the base.
3. Paths beyond a note block: pinned in the sidebar and then changed from outside to `.inf`; the block edit form (typed in the field, and in the raw YAML box) and its preview; insert and autocomplete; a whole-block reference; an embed; a class page in the compendium with `recoveries: .inf`. None may loop, and none may write to the note because of the refusal.
4. Ordinary blocks validate, draw and save exactly as on the base: run every example, fixture and vault note with either element through both versions and compare. Check that a hero whose `recoveries_max` is omitted or 0 is unchanged.
5. No check is vacuous. Mutate one at a time, show a red test for each (red, not hung), revert: (a) `maximum` removed from the stamina schema; (b) from the hero schema; (c) `minimum` removed from the hero schema; (d) the hero message removed; (e) the finite check removed from `deriveRecoveriesMax`.
6. `STAM-W01` leaves nothing behind for later scenarios, also when it fails halfway.
7. CHANGELOG, docs row and comments are true, short and plain.
8. In real Obsidian, one probe of `ds-hero` with `recoveries_max: .inf` (experimental on): the error card shows and the app still answers.

Findings by severity with file:line, failure scenario and prescribed fix.

## 3. Battery, on the committed head
Read the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is very large: lines 22-40, 100-112, 204-326, 360-375, and the entry that starts with `**CURRENT`, found with grep). Do not read it whole. One run each, from script files, exit code captured in the script, no reruns without reporting the first result. Expected:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings
- `npx jest`: base 16529 passed / 2 skipped in a fresh worktree (16530 / 1 with the shots cache) plus 24 new tests: 16553 / 2, or 16554 / 1 with the shots cache. Before jest, delete the built `main.js` and `styles.css` in the plugin root by literal absolute path.
- `npm run build`: report both sha256. `styles.css` must be `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`.
- lifecycle, under the host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle` = `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`. No scenario is known to be flaky.
- e2e, under the same lock: `npm run e2e` = `OBSIDIAN-E2E done: 1052/1059 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` (base 1051/1058 plus `STAM-W01`). Check `uptime` first; above load 15 it is unreliable.
- shots: `DSE_SHOTS_STRICT=1 npm run shots` = 656 PNGs and `shots strict: OK`, with the ordinary HOME.
- `npm run freeze` 320/320; `npm run parity` last, 0 / 0 / 24.
Two other owners share the lock, so a locked run may wait. Waiting for the lock is not a failure; run it with a log so you can see whether it has started.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh379/gh379-r2-review.md`, opening with an executive summary of at most 10 lines (verdict, findings count by severity, every gate number, the reviewed sha). If the write is blocked by your harness, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every log.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh379-r2-review/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob, and never touch a `/tmp/dse-*` path you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock wait would exceed that, start the run in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH379:`.
