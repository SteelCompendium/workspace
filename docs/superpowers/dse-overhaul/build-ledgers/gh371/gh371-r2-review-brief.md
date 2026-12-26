# GH371 r2 brief: independent review and full battery (reviewer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh371/decisions.md`, then the task in `gh371-r1-brief.md` and `gh371-r1-report.md` in the same folder. Never call any tracker, to read or to post.
- Plugin dir: `/home/scott/code/steelCompendium/worktrees/gh371/draw-steel-elements`, branch `gh371`, base `9e399530` (origin/develop). Review `git -C <plugin dir> diff 9e399530..HEAD`. You did not write this code. Do not edit it: revert every probe, and leave `git status` clean. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- Do not push, do not rebase.

## 2. Review: execute and probe, do not only read
1. No reference to `parseNegotiationData` is left in the repo, and nothing outside the tests used it at the base (dynamic access, `e2e/`, `visual-harness/`, scripts, docs).
2. Every removed assertion is covered on the live path by the same input or the same message. Check the report's coverage table yourself. In particular the YAML syntax error of a malformed negotiation block.
3. No check became vacuous. Mutate, one at a time, and show a red test for each, then revert: (a) `parse` in `src/elements/negotiation/model.ts` returns a model with a changed `current_interest` default; (b) `NegotiationData`'s constructor drops `motivations`; (c) `serialize` writes an undeclared default; (d) the empty-block and not-a-map refusals are removed. Compare with the base where a mutant survives.
4. The edited comments are true, short and plain.
5. Rebuild at base and at head: is `main.js` byte-identical? If not, say exactly what differs.

Findings by severity with file:line, failure scenario and prescribed fix.

## 3. Battery, on the committed head
Read the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is very large: lines 22-40, 100-112, 204-326, and the CURRENT entry at line 1656). Do not read it whole. One run each, from script files, exit code captured in the script, no reruns without reporting the first result. Expected at base `9e399530`:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings
- `npx jest` 16441 passed / 2 skipped in a fresh worktree (16442 / 1 with the shots cache); the r1 report accounts for the difference. Before jest, delete the built `main.js` and `styles.css` in the plugin root by literal absolute path.
- `npm run build` sha256 at base: `main.js` `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978`, `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`
- lifecycle, under the host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle` = `OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed`. No scenario is known to be flaky.
- e2e, under the same lock: `npm run e2e` = `OBSIDIAN-E2E done: 1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`. Check `uptime` first; above load 15 it is unreliable.
- `npm run shots` 656 with `shots strict: OK`; `npm run freeze` 320/320; `npm run parity` last, 0 / 0 / 24. If `main.js` and `styles.css` are byte-identical to the base build, skip these three and say so.
Two other owners share the lock, so a locked run may wait. Waiting for the lock is not a failure; run it with a log so you can see whether it has started.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh371/gh371-r2-review.md`, opening with an executive summary of at most 10 lines (verdict, findings count by severity, every gate number, the reviewed sha). If the write is blocked by your harness, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every log.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`. Use `devbox run -c <plugin dir> -- bash <script>`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh371-r2-review/`, uniquely named files. Use the Write tool for scratch files. Never `rm` with a variable or a glob, never touch `/tmp/dse-*` paths you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock or a long run would exceed that, start it in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH371:`.
