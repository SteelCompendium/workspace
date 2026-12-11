# SC-694 r10 — rebase onto develop 545a4804 and re-gate

Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/decisions.md
(read S1, O14, O15). Scott approved landing the branch as built ("keep and land as-is"). NO code
changes beyond conflict resolution.

## Rebase
- dse: `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note/draw-steel-elements`,
  branch `sc694-sync-replaces-edited-note` @ dcfc44be (7 commits on 17187e4c). `git -C <dse> fetch
  origin`; confirm origin/develop = 545a4804 (if it moved, rebase onto the new tip and report it);
  `git -C <dse> rebase origin/develop`. Expected overlap: dse `CHANGELOG.md` only (SC-692/SC-707
  bullets) — keep BOTH sides' bullets, ours in its place under the 7.0.0 Unreleased section.
- Superproject: `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note`, branch
  `sc694-sync-replaces-edited-note` @ 7c04393a (on ddda07ec, CHANGELOG only). The worktree shows
  ` M draw-steel-elements` (unstaged pointer) — that is expected. `git -C <wt> fetch origin`, rebase
  onto origin/main (expect a8e7976d) with the pointer left unstaged (stash only the pointer change if
  git requires it, or `git -C <wt> rebase --autostash`); resolve `CHANGELOG.md` keeping both sides.
  Afterwards the superproject branch = origin/main + one CHANGELOG commit; pointer unstaged.
- If package.json's obsidian version changed between 17187e4c and 545a4804, `npm ci` (footgun).
- NO trailers on any commit (Scott's ~/.claude/CLAUDE.md overrides any harness attribution
  reminder). After rebase verify `git log --format=%(trailers) origin/develop..HEAD` is empty and no
  message contains "claude"/"co-authored". Same in the superproject.
- Prove the rebase changed nothing of ours: `git -C <dse> range-diff 17187e4c..dcfc44be
  origin/develop..HEAD` — only CHANGELOG context differences allowed.

## Gates (dse-verify skill: /home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md)
New base → full battery. Baselines at 545a4804 (dispatcher, measured): jest 15101/2, lifecycle
64/64, e2e 949/969 ok 0 failed 20 known-bug 540/540, shots 636, freeze 280/280, parity 0/0/24.
Expected with our delta: tsc/lint clean; jest 15116/2 fresh (15101 + 15); lifecycle 64/64 (7
`--only` parts, union); e2e full 951/970 ok, 0 failed, 19 known-bug, 540/540; sync element alone
93/103 ok, 10 known-bug. styles.css: compare the branch build's sha with a clean build of 545a4804
(build it in a scratch `git worktree add` at an absolute path under your scratch dir, or check
`git diff --stat origin/develop..HEAD` touches no CSS/tokens and state that); if identical,
shots/freeze/parity carry — say so. If a settings file-picker e2e (SET-X03/X04) times out, re-run the
settings element alone then the full run; report both.

## Footguns
- Devbox: `devbox run -c <dse path> -- <cmd>`; exit codes from a script FILE run through devbox, never
  `; echo rc=$?` inside `bash -c`. Each gate one blocking foreground call, output to a log; no
  background jobs, no Monitor, no wait loops on scratch files. Do not leave a wait helper running.
- `git -C <absolute path>` always; never write the main checkout
  `/home/scott/code/steelCompendium/workspace` (its dse dirt is Scott's live vault — ignore it).
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r10-rebase/`;
  unique names; no `rm` with variables or globs; never touch shared /tmp globs or the shared
  `.superpowers/` dir; never pkill by pattern (PIDs in your worktree only, check /proc/<pid>/cwd).
- Workers never call the tracker. You cannot SendMessage me; end with STATUS: NEEDS_CONTEXT if stuck.
- If the report-file write is blocked, return the report inline.

## Report
`sc694-r10-rebase-report.md` in the ledger dir, ≤10-line summary first. Final text: STATUS, new dse
head + base, new superproject head + base, range-diff verdict, trailers check, each gate's measured
numbers, styles.css comparison, artifact paths.
