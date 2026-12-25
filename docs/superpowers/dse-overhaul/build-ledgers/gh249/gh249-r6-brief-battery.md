# gh249 r6: full battery (chore worker)

Read `gh249-brief-common.md` first (rules). Change no source file, make no commit, do not rebase, do not push.

Plugin dir `P` = `/home/scott/code/steelCompendium/worktrees/gh249/draw-steel-elements`, branch `gh249`, head as given in your prompt. Confirm the head and a clean tree before and after.
Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r6-battery/` (create it; if it exists already, use `gh249-r6-battery-2`).

Command shapes: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`, "The battery, in order". Before gate 1 remove a leftover `P/main.js` and `P/styles.css` by literal path. Each gate has its own log and exit-code file, in this order:

| # | Gate | Expected |
|---|---|---|
| 1 | tsc, `tsc -p e2e`, build (then sha256 of `main.js`, `styles.css`) | exit 0; `main.js` `0d732a7f1b3189bb9d2d84099ce9faec5fe9a89139e858521c49f18481a5100e`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |
| 1 | lint / `lint:review` | 0 errors 1 warning / 0 errors 42 warnings |
| 2 | full lifecycle, host lock | 66/66 |
| 3 | full e2e, host lock | 1045/1052 ok, 0 failed, 7 known-bug; coverage Y/Y (564/564 unless the new scenarios added pairs: report the number) |
| 4 | shots strict | 656 PNGs, `shots strict: OK`, exit 0 |
| 5 | freeze, at once after shots | 320/320 |
| 6 | parity | 0 gaps / 0 undeclared / 24 declared |
| 7 | remove the built `main.js` and `styles.css` by literal path, then full jest | 16348 passed / 1 skipped |

Host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Other efforts (#368, #356) hold it at times; waiting is normal. Never break or bypass it.

Shots need a private HOME (Obsidian 1.16.2 is installed here, known issue #349):
- make `<scratch>/home/.config/obsidian/` and COPY `/home/scott/.config/obsidian/obsidian-1.15.1.asar` into it;
- `HOME=<scratch>/home PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`. HOME is set for that one command only.

Long gates: `nohup` with their own log and exit-code file, then poll those files with `sleep 30` loops inside foreground calls. Never end your turn while a gate is running. A red gate: no rerun, no fix; run the rest and report its lines verbatim with `uptime`. Report every difference from the table, harmless ones too.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh249/gh249-r6-battery-report.md`. Final text: head sha, one line per gate with its summary line verbatim, the two sha256 values, log paths.
