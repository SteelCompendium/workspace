# gh323 r8 — measure: would any of the nine open contributor PRs go red on the NEW gates after a rebase?

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it, with the differences below. Then the ledger (task verbatim; round log).

From the task (ledger, verbatim): "Nine contributor PRs are open against develop; keep the workflow change small
enough that they only need a rebase, and note if any will go red from the new gates for reasons that are not
their fault."

Already established: none of the nine touches a file this effort changed (r5a, section E), so a rebase is clean.
Not yet known: whether the new jobs (`shots-freeze`, the seven `lifecycle-part` cells, `lifecycle`) pass on each
PR's code. Their existing `test` / `e2e` results are known and are NOT your subject (three are red on e2e flakes,
issue #325).

## Method (GitHub runners; nothing runs locally)

Work in YOUR OWN clone: `git clone` draw-steel-elements from GitHub into
`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/dse`. All git via `git -C <that path>`. No `npm ci`, no
local gates. `gh pr list` / `gh pr view <n> --json …` / `gh pr diff` READS are allowed for this round (you may
not comment on, edit, review, rebase, close or merge any PR, and you never push to a contributor's branch).

The PRs (all against develop): #313, #314, #315, #316, #318, #319, #320, #321, #322.

For each PR `<n>`:
1. `git -C <clone> fetch origin pull/<n>/head:pr-<n>`; note its head sha, its commit count on top of its merge
   base with `origin/develop`, and its changed files.
2. Create branch `gh323-probe-pr-<n>` at the effort head `90442d73245b7d9f850d794207e15fe429569fc2`
   (`origin/gh323-ci-gates`; confirm it is still that sha — if it moved, use the new head and report it), and
   cherry-pick the PR's commit(s) onto it (`git cherry-pick <merge-base>..pr-<n>`). A conflict is a finding:
   abort, record the conflicting paths, skip that PR.
3. Add ONE probe-only commit that edits `.github/workflows/plugin-ci.yml` on that branch only:
   - `on.push.branches` gains `gh323-probe-pr-<n>`;
   - a top-level `permissions: contents: read` (so every job, including `test`, runs with a read-only token —
     this is unreviewed contributor code running on a push event);
   - the `test` and `e2e` jobs get `if: ${{ false }}` (they already ran on the contributor's own PR; skipping
     them keeps the queue short). Leave `shots-freeze`, `lifecycle-part`, `lifecycle` exactly as they are.
4. Push the branch (authorized: only branches named `gh323-probe-pr-<n>`). Push them in two or three batches
   rather than all nine at once (GitHub runs about 20 jobs at a time for this repo, and the owner's stability
   runs on PR #326 share that pool).

Then wait with blocking foreground calls (≤ 9 minutes each; `gh run list -R SteelCompendium/draw-steel-elements
--branch gh323-probe-pr-<n> --json databaseId,status,conclusion`) until every run completes, and collect per PR:
`shots-freeze` conclusion + minutes + its `freeze OK (…)` / `FREEZE VIOLATED (…)` line and any `::warning::`
about unbaselined files; each `lifecycle-part (N)` conclusion + minutes + its `OBSIDIAN-LIFECYCLE done:` line;
`lifecycle` conclusion.

For every RED job: save its log to your scratch folder, quote the FAIL line(s), download its failure artifact,
and classify with evidence:
- **caused by the PR's change** — the failing scenario / print shot exercises code the PR touched (name the
  file and the link); for a freeze failure list the moved PNG names and say whether the PR intends a print
  change;
- **not the PR's fault** — the failure is unrelated to the files it touched. Then re-run ONLY that job once
  (`gh run rerun <run id> --job <job databaseId>`) to see whether it repeats, and report both outcomes. This
  re-run is a measurement for classification, not a way to turn the run green: report the original red as a
  red. If it repeats, check whether the same job is red on the effort head without the PR (PR #326's runs:
  `gh run list --branch gh323-ci-gates`).
Do not fix anything, in the PRs or in the gates.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r8-pr-impact.md` — executive
summary (≤10 lines): how many of the nine are fully green on the new gates; each red with PR number, job,
scenario or shot, classification; total job-runs and how many were red; the list of branches you pushed (the
owner deletes them). Then one table row per PR (head sha, commits, files, run id, `shots-freeze`, cells 1–7,
`lifecycle`, minutes of the slowest job), and the evidence for each red. These runs also count as stability
samples for the new jobs: give the totals (N `shots-freeze` runs, N cell-runs, reds, min/median/max minutes per
job). Final text: raw facts + paths.

Scratch folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/`.
