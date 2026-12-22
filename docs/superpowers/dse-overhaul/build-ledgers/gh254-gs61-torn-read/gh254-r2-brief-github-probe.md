# gh254 r2 — prove the recorder fix on GitHub runners (implementer; a throwaway probe branch)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-brief-common.md` first and
follow it. Then the ledger (`gh254-decisions.md`) and the first 10 lines of `gh254-r1b-fix.md` (the fix and the
probe patch you will use). Your scratch folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r2-probe/`.

**This brief authorizes you to push ONE kind of thing: throwaway branches named `gh254-probe-<n>` to
`git@github.com:SteelCompendium/draw-steel-elements.git`.** Nothing else: no push to `develop`, `main` or
`gh254-gs61`, no PR, no tag, no release, no issue/PR comment, no repository-settings change. You do NOT edit the
worktree `/home/scott/code/steelCompendium/worktrees/gh254-gs61` at all this round.

## Setup (a clone of your own)

1. `git clone git@github.com:SteelCompendium/draw-steel-elements.git <scratch>/dse` (its `origin` is right from
   the start; never re-point a remote). Every git command `git -C <scratch>/dse ...`.
2. Fetch the fix from the worktree's clone by PATH:
   `git -C <scratch>/dse fetch /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements gh254-gs61`
   and create `gh254-probe-1` at that commit (expected `fffad471`, one commit on develop `5eca7d82`; check both).
3. `git revert --no-edit 26f9e1fa` on the probe branch (restores the `lifecycle-part` matrix and the `lifecycle`
   aggregate in `.github/workflows/plugin-ci.yml`). Commit messages carry no attribution trailers.
4. ONE probe-only commit on top, touching only `.github/workflows/plugin-ci.yml` and new files under
   `visual-harness/probe-gh254/`:
   - `on:` becomes `push: branches: ['gh254-probe-*']` only (no `pull_request`). Top-level
     `permissions: contents: read`.
   - `test`, `e2e`, `shots-freeze`: `if: false` (they are not what is being measured).
   - A job `prime` (ubuntu-24.04, the same steps as a `lifecycle-part` cell) that runs
     `npm run obsidian-lifecycle -- --only=G-S57` once and SAVES the Obsidian download cache (the cache has never
     been saved on a scope this branch can read, so without it 60 cells each download 365 MB). The matrix
     `needs: prime` and restores the cache; adapt the "save only from part 1" conditions accordingly.
   - `lifecycle-part` matrix: `part: [4]` and `copy: [1, 2, ..., 60]`, `fail-fast: false`; the concurrency group
     must include `matrix.copy` (otherwise the copies cancel each other); the step still runs
     `npm run obsidian-lifecycle -- --part=4/7` with the log `tee`d; upload the log as an artifact ALWAYS
     (`if: always()`, name with part, copy and `github.run_attempt`), plus the FAIL shots on failure as today.
   - A job `w-control` (needs `prime`), matrix `kind: [old, new]` x `rep: [1, 2, 3]`: the on-demand red.
     Commit under `visual-harness/probe-gh254/` a copy of the probe patch
     (`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-tool-probe-patch.py`) and a copy
     of the OLD harness (`git show 5eca7d82:visual-harness/obsidian-lifecycle.mjs`). The job runs
     `npm run build-no-check`, makes the probe harness INSIDE `visual-harness/` (the harness imports
     `../scripts/*.mjs` relative to itself) from the old copy (`kind: old`) or the branch's harness
     (`kind: new`) with `python3 -I <patch> <in> <out>`, and runs
     `GH254_WRITE_GAP_MS=200 node visual-harness/<probe>.mjs --only=G-S61` with the same `TMPDIR` /
     `OBSIDIAN_CACHE` environment as a normal cell, log `tee`d and uploaded always. The job ASSERTS the expected
     result and is green only then: `old` must end `G-S61 FAIL` with `torn in` ... `frames in a row` in the FAIL
     line and no other failure cause in it; `new` must end `done: 1/1 ok, 0 failed`. (First check locally in your
     clone that the patch applies to both files and that both commands behave as on r1b's machine run: `W0` FAIL,
     `W1` PASS. `npm ci` in your clone, or symlink the worktree's `node_modules`.)
   - Keep the aggregate `lifecycle` job as it is (it will be red if any copy is red; that is fine).
5. Validate the YAML before pushing (`python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" <file>`, and
   read the diff once). Push `gh254-probe-1`. Find the run with `gh run list --repo SteelCompendium/draw-steel-elements --branch gh254-probe-1`.

Three sibling agents are running their own probe matrices in the same repository, so jobs queue (20 run at a
time for the whole repository). Poll with short foreground calls (`gh run view <id> --repo ... --json status,conclusion,jobs`),
sleeping at most ~4 minutes per call; do not use `gh run watch` in the background.

## What to measure

For EVERY part-4 copy, from its log (download with `gh api repos/SteelCompendium/draw-steel-elements/actions/jobs/<job id>/logs`
or the artifact; save all of them under your scratch folder), parse the G-S61 line (`OBSIDIAN-LIFECYCLE G-S61 ok ...`
or `... FAIL: ...`) and each recorded cell's bracket:
`disk reads: torn in T frame(s) (E explained by a write in flight; longest run of the others U; longest run of torn frames of any kind, what the old rule judged: A), failed in F; writes of the note seen W (longest M ms), missed X`,
plus the frame count and the `catching up` numbers. Write a parser script (keep it) and a table (TSV) with one row
per copy x cell.

Report, per batch of 60 and in total:
- copies run / green / red; for every red copy the failing scenario and the full FAIL line (a red in G-S57, G-S62
  or G-S56 is reported separately: it is not this ticket's scenario, but it is data);
- **old-rule reds**: the number of copies with at least one cell where A >= 3 (the copy the old recorder would
  have failed), with each such cell's T / E / U / A / M and whether the copy was green;
- cell-runs with any torn frame (T > 0), and of those how many had E = T (all explained) and how many had U > 0;
- the distribution of M (longest write of the note per cell): median, p90, max;
- any `missed` > 0, any "saw no write", any `failed in` > 0;
- the `w-control` cells: 3 x old (expect the job green = the harness went red by the torn-run rule; quote N per
  cell from one log) and 3 x new (expect green; quote T / E / A / M from one log);
- job minutes (median) and the run's wall time.

**How many copies.** One batch is 60. After a batch, if fewer than 3 old-rule reds have been seen in total, run
another batch by re-running the whole run (`gh run rerun <id> --repo ...`; it becomes attempt 2, same sha) —
up to 3 batches (180 copies). Stop earlier as soon as 3 old-rule reds are in hand. If ANY copy is red in G-S61,
stop batching, save its log and artifact, and report immediately with the full FAIL line: that is a finding for
the owner, not something for you to fix.

For reference, the base rate measured before the fix was 2 red in 31 part-4 runs.

## Cleanup and report

- Leave the probe branch on origin when you report (the owner may want another batch); name it in the report so
  the owner deletes it. Do not delete other agents' branches.
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-r2-github-probe.md`,
  executive summary of at most 10 lines first (branch and shas, run id and attempts, copies / green / red,
  old-rule reds, torn cell-runs explained vs not, w-control result, anything unexpected). Then the tables, the
  run URLs, the exact workflow diff (as a file `gh254-r2-probe-workflow.diff` in the ledger dir), and the
  absolute paths of the saved logs, the parser and the TSV. Copy the TSV and the parser into the ledger dir as
  `gh254-r2-*.{tsv,py}`.
