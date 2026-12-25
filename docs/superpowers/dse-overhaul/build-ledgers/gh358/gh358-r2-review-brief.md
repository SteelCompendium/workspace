# GH358 r2 brief: independent review + full gate battery (reviewer)

## 1. Context
- Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/decisions.md`, then `gh358-r1-brief.md` (the task and issue text, verbatim) and `gh358-r1-report.md` in the same folder. Treat the report's claims as unproven. You did not write this code. Never call any tracker.
- Branch `gh358` in `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, base `bc8497dd` (origin/develop). Review `git -C <plugin dir> diff bc8497dd..gh358`. Do not commit; leave the tree clean and on the branch head. For a base copy use `git -C <plugin dir> archive bc8497dd` into your scratch folder, never the main checkout.

## 2. What to probe (execute, do not just read)
1. **Recorded results are honest.** From a base copy, run the unmodified `parseEncounterData` on the same sources yourself, with your own script, and compare with the committed fixtures (models, writer bytes, error messages). Any difference is HIGH.
2. **The replacement check still bites.** At least 8 mutants of your own in the live parser (`elements/initiative/model.ts`, `resolveRefs.ts`, and the helpers it shares in `EncounterData.ts`: `defaultAmount`, `initMinionPool`, `validateSquad`, `mergeStatblockStamina`). Run the same mutants against the base suites. A mutant the base killed and the branch does not is HIGH.
3. **No coverage lost.** For every deleted or changed test: is the behaviour a user can reach still tested on the live path? Check the schema-refusal cases (stamina bar, skills, counter wrong-block), the 5-step file lookup, the `scc` branch, and the malformed-YAML error card. Check the implementer's mapping table entry by entry.
4. **No behaviour change.** Compare base and branch bundles: explain every non-comment source difference. Confirm that nothing live imported a deleted symbol, that `ComponentWrapperSchema` is still registered with the framework validator, and that a stamina bar and a skills block with `collapsible:` still validate. Plugin enable, disable, enable leaves no error.
5. **Comments and docs are true.** Read every changed comment against the code. Grep main.ts, src, test, e2e, visual-harness, `.repo-docs` (not decisions), CONTRIBUTING, AGENTS, README for the deleted names and for claims that a legacy path still runs. Check `.repo-docs/architecture.md` line by line where changed.
6. Scope: nothing beyond decisions D1-D7; no baseline, snapshot or freeze line edited; no AI attribution in any commit message.

## 3. Gates (all, on the branch head; base numbers at `bc8497dd`)
- tsc clean (incl. `tsc -p e2e`); lint 0 errors / 1 warning; `lint:review` 0 errors / at most 42 warnings;
- jest: base 15997 passed / 2 skipped, 349 suites + 1 skipped (without the shots cache); the branch number must match the report's accounting;
- lifecycle `65/65 ok, 0 failed` (known flake: `G-S61`, #365; rerun rule in dse-verify's `9117187e` entry);
- e2e `OBSIDIAN-E2E done: 1038/1045 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`;
- shots 656 strict OK; `npm run freeze` 320/320 with no baseline change; parity 0 / 0 / 24 (last);
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`; report the new `main.js` sha256 and size.
Commands and pass criteria: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (588 KB: read lines 22-40, 96-130, 202-222, 291-326, 1654; do not read it whole).
Two other plugin owners (#342, #366) are running. Wrap every FULL e2e run and every lifecycle part in `flock /tmp/dse-full-gate.lock <command>` (`/home/linuxbrew/.linuxbrew/bin/flock`); waiting for it is normal. Run lifecycle as `--part=1/7` ... `--part=7/7`, one call each. Check `uptime` before e2e; above load 15, wait. A failure outside the diff under load: rerun that test alone, and report both results.

## 4. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/gh358-r2-review.md`, opening with an executive summary of at most 10 lines: verdict, findings count by severity, gate table. Findings by severity with file:line, a failure scenario and a prescribed fix. If the write is blocked by your harness, return the report inline. Your final text goes to the ticket-owner, not a human: raw facts, plus the paths of every log.

## 5. Footguns
- `git -C <absolute path>` always; never `cd X; git ...`. Do not push.
- Private scratch subfolder `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r2-review/`, uniquely named scripts and logs, Write tool for files. Never `rm` with a variable or glob, never touch `/tmp` globs or other efforts' `.superpowers/` folders.
- Never key a wait-loop on a scratch filename or its contents. Read the process's own output or a per-run unique path.
- Gates run through a script file: `devbox run -c <plugin dir> -- bash <script>`, output redirected to a log (a 600 s watchdog kills silent agents), exit code captured inside the script. An echoed `$?` inside `bash -c '...'` is always 0. One blocking foreground call per gate, 600000 ms timeout. If a call is moved to the background, poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Before jest, remove the built `main.js` and `styles.css` in the plugin root by literal absolute path; a stale `main.js` shadows `main.ts`. Do not run jest in the worktree while a mutant is applied for another check.
- Never `pkill` / `killall` by pattern; kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- You cannot `SendMessage` me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH358:`.
