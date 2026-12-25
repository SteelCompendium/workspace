# gh368 r5 — rebase onto `5c15674e` and start the final battery

Mechanical. Read `gh368-brief-common.md` first (hard rules). Plugin dir: `W=/home/scott/code/steelCompendium/worktrees/gh368/draw-steel-elements` (write the path out in commands).

1. `git -C <W> status --short` must be empty and HEAD `c6fbec4b`. If not: stop and report.
2. `git -C <W> fetch origin`; `git -C <W> rev-parse --short=8 origin/develop` must be `5c15674e`. If not: stop and report.
3. `git -C <W> rebase origin/develop`. Only `CHANGELOG.md` may conflict (both add bullets under "Unreleased"): keep every bullet of both sides, unchanged. Any conflict in another file: `git -C <W> rebase --abort`, stop and report.
4. Save `git -C <W> range-diff b16117e2..c6fbec4b origin/develop..HEAD` to `gh368-r5-rangediff.txt` in the ledger dir. `package.json` and `package-lock.json` did not change, so no `npm ci`.
5. Create the folder `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3/gates5/`. Copy `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3/scripts/k9d3-gates4.sh` to `k9d3-gates5.sh` in the same scripts folder, and in the copy change `gates4` to `gates5`. Nothing else in it changes. Do not touch `gates4/`.
6. Start it detached, and do NOT wait for it:
   `nohup setsid devbox run -c /home/scott/code/steelCompendium/worktrees/gh368/draw-steel-elements -- bash /tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3/scripts/k9d3-gates5.sh > /tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3/gates5/g-outer.log 2>&1 &`
7. After about 60 seconds check that `gates5/g-progress.txt` exists and `gates5/g-head.txt` holds the new HEAD.
8. End your turn. Change nothing in the worktree afterwards.

Return: new HEAD sha, which files conflicted, whether the range-diff shows any commit marked `!` and in which file, the PID of the `bash ...k9d3-gates5.sh` process (`pgrep -af k9d3-gates5.sh`), and the content of `g-progress.txt`. No push, no tracker, no other edits.
