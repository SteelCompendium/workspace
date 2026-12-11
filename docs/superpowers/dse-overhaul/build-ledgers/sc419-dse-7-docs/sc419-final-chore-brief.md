# SC-419 final chore — full jest/tsc/lint at the final head + one workspace CHANGELOG bullet

Mechanical. Your final text goes to the SC-419 ticket-owner. **Never call the tracker.**

## 1. Gates at the final dse head
dse worktree: `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`.
Expected HEAD: `48b4c2c5`; check with `git -C <path> log --oneline -1`. If it's different, stop and
report it.

Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-final-<random>/`.
Write this script file with the Write tool as `<scratch>/sc419-final-gates.sh`:

```bash
#!/bin/bash
cd /home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements || exit 9
npx tsc --noEmit > "$1/tsc.log" 2>&1; echo "tsc rc=$?" > "$1/rc.txt"
npx tsc --noEmit -p e2e > "$1/tsc-e2e.log" 2>&1; echo "tsc-e2e rc=$?" >> "$1/rc.txt"
npm run lint > "$1/lint.log" 2>&1; echo "lint rc=$?" >> "$1/rc.txt"
npx jest > "$1/jest.log" 2>&1; echo "jest rc=$?" >> "$1/rc.txt"
```

Run it as ONE blocking foreground call (timeout 600000):
`devbox run -c /home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements -- bash <scratch>/sc419-final-gates.sh <scratch>`
If the tool call times out, the script keeps running: poll `<scratch>/rc.txt` with `cat`
until it has 4 lines. Don't wait for a notification; it never comes.
Then read `rc.txt` and the jest summary (`grep -E "^Tests:|^Test Suites:" <scratch>/jest.log`).
Expected: every rc=0, and jest `Tests: 2 skipped, 15143 passed` (give or take 1: the
docs-examples test gained a README case). Report the exact lines.

## 2. Workspace CHANGELOG bullet
The file is the **worktree superproject's** `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/CHANGELOG.md`.
Never edit `/home/scott/code/steelCompendium/workspace/CHANGELOG.md`.
Insert this bullet exactly as written, as the FIRST bullet under `## Unreleased`, followed by a
blank line before the next bullet:

```
- **DSE plugin: the plugin's docs are rewritten for people who have never written YAML (SC-419).**
  A "YAML in 5 minutes" page, a glossary, and one page per element that shows how to use it at the table first and then how to set it up, with numbered notes on every example.
  New help pages: "Something isn't working" and "What works and what doesn't yet". The docs now say blocks work in Live Preview, and every docs screenshot and GIF is regenerated.
```

Commit only that file:
`git -C /home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs add CHANGELOG.md`, then
`git -C /home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs commit -m "docs(changelog): SC-419 DSE docs rewrite"`.
Use no co-author or AI trailer. Do **not** stage `draw-steel-elements` (the pointer bump is the
lander's job). Do not push.

## Rules
- Use `git -C <abs path>` for every git command.
- No `rm` with variables, no glob `rm`.
- Never `pkill` by pattern.
- If a write is blocked, report it.
- You cannot `SendMessage` me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT`.

## Return
- STATUS
- the contents of `rc.txt`
- the jest summary lines
- the superproject commit sha
- absolute log paths
