# gh237 r1b — GitHub-runner baseline of G-S115 with a diagnostic record (implementer; probe branch only)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-brief-common.md` first and
follow it. Then the ledger it names. Scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r1b/`.

## Goal

Catch a NATURAL red of lifecycle G-S115 cell (g) on GitHub runners with enough recorded state to say which
product rule refused the save, and measure the base rate. Nothing from this round lands: it is a throwaway probe.

Background (ledger, "Facts established"): the one runner red (Plugin CI run 50562091053 attempt 1, job
`lifecycle-part (7)`) left only the line
`G-S115 FAIL: (g) hover rv card top: values [5,5], want [6,5]; unexpected Notice ["… was not saved — the block changed on disk first."]`.
Rate so far: 1 red in about 28 part-7 runs. A parallel round (r1a, a reviewer) is working out the mechanism
locally in the worktree `…/worktrees/gh237-gs115g`; **do not work in that worktree**.

## Where you work

Your own scratch clone (the gh323 effort did the same; see
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-decisions.md`, round r1c and r8,
and `gh323-r8-brief-pr-impact.md` in that directory for the probe-branch pattern):

```
git clone git@github.com:SteelCompendium/draw-steel-elements.git /tmp/claude-1000/s/064837149387/scratchpad/gh237-r1b/dse
git -C /tmp/claude-1000/s/064837149387/scratchpad/gh237-r1b/dse checkout -b gh237-probe-base origin/develop
```

(origin/develop is `5eca7d82` or later; record the sha you cut from.) Never re-point a remote. Push ONLY the
branch `gh237-probe-base`. Never open a PR. Never push to `develop`, `main` or `gh237-gs115g`.

## Task 1: the diagnostic record (harness only, in `visual-harness/obsidian-lifecycle.mjs`, G-S115 only)

In `gs115Cell` (~:2546-2640) and the G-S115 scenario body (~:9195-9245), add a record that is PRINTED in the
scenario's output for every hover cell that expects a save (cell (g)), pass or fail, and for a failing cell of any
kind. It must not change what the cell does before its verdict (same waits, same click, same order); reads only.

Just BEFORE the outside write (in the same page evaluation that performs the write and the click, synchronously
before `vault.process` is called), for the card `(ES)[0]` and its `host`:

- `msSinceHover`: time since `K.hover` returned.
- `drawn`: is `host.drawn` null; if not, is `host.drawn.text` null, `host.drawn.rebound`, `host.drawn.seq`;
  `host.drawnSeq`; is `host.drawn.text` equal to the note as it is on disk now (`rec.before`).
- `shown`: what `hoverDrawnText(app, host.containerEl)` would return (read `src/framework/host/hoverLinks.ts` and
  reproduce its lookup in the page; it reads an internal Obsidian record of the popover): null, or equal to
  `host.drawn.text`, or equal to the note on disk, or neither (then its length and the first differing offset).
- `link`: what `hoverLinkOf(app, host.containerEl)` would return (linktext), or null.
- `meta`: a signature of `metadataCache.getFileCache(file)` WITH offsets: for each heading
  `name@line:offset`, plus `sections.length` and the last section's end offset.
- live card count for the source note inside the popover, and whether the popover element is still the one
  `K.hover` found.

AT the scripted click (same tick, just before `b.click()`): `msSinceWrite`, `tCache`, the `meta` signature again
(did the offsets move yet?), whether `await app.vault.cachedRead(file)` taken right before equals the edited note
(careful: an extra `await` moves the click by a task; take this read in a way that does not delay the click, e.g.
start it and record its result afterwards, and say in the report what you did), `b.isConnected`, live card count,
`host.drawn` state again.

AFTER the verdict, only when a cell that expects a save was refused: wait 1500 ms, read the `meta` signature and
`host.drawn` state again, then click + once more on the card now drawn in the popover (if still open) and record
whether that second click saved (values, Notices). This tells a refusal that heals from one that repeats until
the preview is reopened. This extra click happens after the cell's verdict is fixed; it must not change the
verdict.

First check the private fields are reachable in the built `main.js` (the bundler must not have renamed `drawn`,
`drawnSeq`, `drawnRead`, `lastWrite`; `command grep -a -c drawnSeq main.js` after `npm run build`). If they are
renamed, say so and record what IS readable.

Run it locally once: `npm ci`, `npm run build`, `npm run obsidian-lifecycle -- --only=G-S115` must still end
`done: 1/1 ok, 0 failed` with the record printed for (g). Build a second local run in which you force a refusal of
(g) any way you like (a scratch-only change, not pushed) to prove the failure branch of the record prints and the
second click is recorded.

## Task 2: the probe workflow on `gh237-probe-base`

Take the `lifecycle-part` job that commit `26f9e1fa` removed from `.github/workflows/plugin-ci.yml`
(`git show 26f9e1fa -- .github/workflows/plugin-ci.yml`) as the template: same runner (`ubuntu-24.04`), Node 24,
`npm ci`, the pinned-Obsidian cache restore, `TMPDIR` under `runner.temp`, the upload step. Make a workflow that
runs ONLY on a push to `gh237-probe-base` (and `workflow_dispatch`), with top-level `permissions: contents: read`,
and make sure the regular `test` / `e2e` / `shots-freeze` jobs do NOT run for this branch (delete or gate them on
the probe branch only; this branch is thrown away). Two matrices:

- **A (the real shape): 14 jobs, each runs `npm run obsidian-lifecycle -- --part=7/7` three times in a row**
  (fresh Obsidian each time; a red run must not stop the next one; the step fails at the end if any was red).
- **B (the scenario alone): 10 jobs, each runs `npm run obsidian-lifecycle -- --only=G-S115` eight times in a row.**

`fail-fast: false`. Cap parallelism (`max-parallel`) so that A + B together use at most 12 runners at once: three
other agents are running probes in the same organisation. Upload each job's logs ALWAYS (not only on failure),
named by matrix and copy, and the FAIL screenshots when present. Do not save the Obsidian cache from more than one
job (the key is immutable; see the removed YAML's comment), or skip the save if the restore hits.

Push, watch the run to completion (poll `gh run view <id> --json status,conclusion,jobs` from a script that sleeps
between polls; `gh run watch` output goes to a file), download every log, and tabulate.

If the first whole run shows no (g) red, re-run the whole workflow (a new attempt or an empty-commit push) once
more, then stop: total budget is 2 whole runs (about 84 part-7 runs and 160 G-S115-only runs). Do not go beyond
it without asking.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-r1b-runner-baseline.md`, opening
with an executive summary of at most 10 lines. Raw facts:

- the sha `gh237-probe-base` was cut from, the pushed sha, run id(s) and attempt numbers, the workflow file path;
- matrix A: part-7 runs done, reds, each red's scenario and FAIL line; matrix B: G-S115 runs done, reds, FAIL lines;
- for EVERY (g) red: the full diagnostic record, verbatim, and the same record from three green (g) runs of the
  same job for comparison; whether the second click saved;
- for the green (g) runs overall: min / median / max of `msSinceHover`, `msSinceWrite`, and how often the
  metadata offsets had already moved at the click;
- any OTHER scenario or cell that went red (G-S108, G-S112, other G-S115 cells), with its line;
- job minutes per job, total runner minutes used;
- where the logs are on disk (a directory under your scratch dir; keep them, the owner reads them);
- the diagnostic patch as a file (`git -C <clone> format-patch -1 --stdout > <scratch>/gh237-r1b-diagnostic.patch`
  for the harness commit alone, separate from the workflow commit), because the next round applies it elsewhere.

Leave the branch `gh237-probe-base` on origin when you finish (the owner deletes probe branches at the end) and
say so. Not in scope: any fix, any change to what the cell asserts, any other scenario, issue #324 (the FAIL
screenshot is taken after cleanup) beyond noting it.
