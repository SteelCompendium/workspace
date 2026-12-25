# gh246 r4: rebase and full battery (chore worker)

Read `gh246-brief-common.md` (rules) and `gh246-battery-brief.md` (gate order, reporting) first. This brief overrides both where they differ. The rebase below is part of your task: develop moved, and the dispatcher asked for it.

Plugin dir `P` = `/home/scott/code/steelCompendium/worktrees/gh246/draw-steel-elements`, branch `gh246`.
Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh246-r4-battery/`.

## 1. Rebase
1. Confirm the branch is at `0328c011` with a clean tree and that no process has its cwd inside `P`.
2. `git -C P fetch origin`, then `git -C P rebase fa4dc3e2`. On a conflict: `git -C P rebase --abort`, stop, report. Do not resolve it.
3. `git -C P range-diff 29829577..0328c011 fa4dc3e2..gh246`: expect three commits, all `=`. Put the output in the report.
4. `git -C P diff --name-only 29829577 fa4dc3e2 -- package.json package-lock.json`: if it prints anything, run `npm ci`.

## 2. Battery on the new head
Order as in `gh246-battery-brief.md`. Before gate 1, remove a leftover `main.js` and `styles.css` at the plugin root by literal path.

| Gate | Expected |
|---|---|
| tsc, `tsc -p e2e`, build | exit 0 |
| lint | 0 errors, 1 warning |
| `lint:review` | 0 errors, 42 warnings |
| lifecycle (host lock) | 66/66 |
| e2e (host lock) | 1040/1047 ok, 0 failed, 7 known-bug, 564/564 pairs |
| shots strict | 656 PNGs, `shots strict: OK`, exit 0 |
| freeze | 320/320 |
| parity | 0 / 0 / 24 |
| jest | 16333 passed, 1 skipped |

Shots must run with a private HOME, because this machine has Obsidian 1.16.2 installed (known issue #349; `dse-verify`, "Strict shots on Scott's machine"):
- make `<scratch>/home/.config/obsidian/` and COPY `/home/scott/.config/obsidian/obsidian-1.15.1.asar` into it;
- `HOME=<scratch>/home PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`. HOME is set for that one command only, not for freeze or any other gate.

Report every difference from the table, harmless ones too. A red gate: no rerun, no fix, run the rest, report its lines verbatim. Never end your turn while a gate is running. No push.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh246/gh246-r4-battery-report.md`. Final text: new head sha, range-diff, one line per gate, sha256 of `main.js` and `styles.css`, log paths.
