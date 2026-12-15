# SC-738 r1-merge — sequential squash merge of all ten PRs + full battery

Read `sc738-brief-common.md` in this dir first; everything there applies.

Scott's ruling (verbatim, from the ledger): "Thre are new PRs in the repo - please look over these, review the code,
and pull in what makes sense, then release 7.0.2"

The dispatcher will squash-merge the accepted PRs on GitHub, one after another, onto dse `develop`. Your job is to
reproduce that locally on the worktree branch and run the full battery on the result. Reviewers are judging the PRs in
parallel; if they drop one, you will be resumed to redo the merge without it.

## Tree

`/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements`, branch `pr-intake-2026-12-15`,
which must be at `bd07269a58000a15063c12a0cee1e7db45b98297` (= `origin/develop`) with a clean status before you start.
Verify `git -C <tree> rev-parse HEAD` and `git -C <tree> status --porcelain` first; if either is off, stop and report.

## Step 1 — sequential squash merge (order matters)

Order: **#304, #302, #301, #305, #303, #306, #307, #308, #309, #300.** For each PR `n`, at the current branch head:

    git -C <tree> merge --squash refs/pr/<n>

- Clean → commit with the PR's commit author as author (`git -C <tree> log -1 --format='%an <%ae>' refs/pr/<n>`, pass via
  `--author`), message `<PR title> (#<n>)` (title from `gh pr view <n> --json title`), **no trailers** of any kind
  (no Co-Authored-By, no Claude lines). Record the new commit sha and `HEAD^{tree}`.
- Conflict → `git -C <tree> merge --abort` if applicable, else `git -C <tree> reset --hard HEAD` (literal), record the
  conflicting files and hunks (paste the conflict markers into your report), **skip that PR** and continue.

Also, on a throwaway branch `sc738-alt` cut from `bd07269a`, squash #309 then #308 (reverse order) and report whether
that order conflicts; delete the branch afterwards (`git -C <tree> branch -D sc738-alt`). Do not leave it checked out.

## Step 2 — full battery on the final head

Per dse-verify, in order: `npm ci`; tsc; lint; `npm run lint:review` (errors/warnings); a production `npm run build`
then `sha256sum main.js styles.css` and `grep -c 'require("fs")' main.js` (must be 0); jest (full); lifecycle
(`npm run obsidian-lifecycle`, in the `--only` parts dse-verify lists, union reported); e2e (`npm run e2e`, full, must
end `0 failed` with `coverage: Y/Y pairs`); `npm run shots`; freeze check; parity last. Use the exact command shapes in
dse-verify. Compare every number with the baseline in the common brief and explain every delta by PR (e.g. new jest
tests per PR: count them from the diffs). If a gate fails, find which PR causes it (bisect along your commit chain using
a scratch `git worktree add --detach` of an intermediate commit if needed) and report — do not fix PR code.

Commit nothing beyond the squash commits. Do not edit CHANGELOG or any file.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/sc738-r1-merge-report.md`, executive
summary first: final HEAD sha, `HEAD^{tree}`, the table (PR, head sha, clean/conflict, squash commit sha, tree after),
each gate's summary line vs baseline, `main.js`/`styles.css` sha256, the alt-order result. Then logs' absolute paths.
