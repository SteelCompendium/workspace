# gh349 r4: every gate on the final commit (read `gh349-brief-common.md` first)

Mechanical. Change no file under version control. In the plugin dir of the worktree, at the sha given in your prompt (check `git -C <plugin dir> rev-parse HEAD` and a clean `git status` first, and again at the end):
1. `npm run e2e`, whole suite, under the lock. Expect `1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
2. `npm run obsidian-lifecycle -- --part=N/7` for N = 1 to 7, one run per part, each under the lock. Expect 21, 16, 9, 4, 7, 4, 5, all ok (66/66).
3. `sha256sum main.js styles.css` after the builds: must equal the two values in the common brief.
4. Not at the same time as 1 or 2 of your own: `DSE_SHOTS_STRICT=1 npm run shots` with the ordinary HOME (exit 0; copy the `host-copy pin OK`, `OBSIDIAN HOST COPY NOTICE` first line and `shots strict: OK` lines; count the PNGs: 656; count `FAIL` lines: 0), then `npm run freeze` (320/320).
5. `npm run tsc`, `npx tsc -p e2e`, `npm run lint`, `npm run lint:review`, then jest (remove the built `main.js` and `styles.css` first; expected count in your prompt), then parity last (command and pass line: `grep -n "parity" ` in the dse-verify skill's battery table, 0 / 0 / 24).
Record `uptime` before each run. Do not rerun a red: copy its exact lines into the report and go on with the next part.
Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh349/gh349-r4-gates.md`: the summary line, exit code, seconds, load and log path of every run.

Every exit code comes from a script file, never from `$?` inside `devbox run -- bash -c`.
