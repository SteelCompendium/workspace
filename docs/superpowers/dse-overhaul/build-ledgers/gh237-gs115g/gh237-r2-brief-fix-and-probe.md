# gh237 r2 — fix the G-S115 wait, prove locally, prepare and push the GitHub probe (implementer)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-brief-common.md` first (rules, paths, return contract), then
the sections "Takeover 2026-12-22" and "Owner decisions (2026-12-22)" of `gh237-decisions.md` beside it. Scratch:
`/tmp/claude-1000/s/064837149387/scratchpad/gh237-r2/`. First: `git -C <plugin dir> fetch origin` and rebase branch `gh237-gs115g` on
`origin/develop` (`5eca7d82` at writing, no own commits yet). `node_modules` and a build are there (built from a clean tree? run
`npm run build` once to be sure `main.js` is the unmodified source; `git status` must show only the untracked probe file
`visual-harness/gh237-r1a-probe.mjs`: move it into your scratch dir, it must never be committed).

## Part 1: the fix (tracked, one commit on `gh237-gs115g`)

File `visual-harness/obsidian-lifecycle.mjs`, function `gs115Cell` only (~:2589-2602, the `else` branch that sets `rec.run`), plus the scenario's
header comment (~:9195). Nothing else in the file; no shared helper.

Now: the page script polls `sig() !== before` or 250 ms, then clicks. The empty cache entry Obsidian holds while it re-indexes the note makes
`sig()` differ, so the click can land inside the window in which there is no cache at all; and an edit that moves no line never changes
`sig()`, so cell (g) otherwise clicks on a fixed 250 ms.
Wanted: the click waits for the STATE "Obsidian's metadata cache has parsed the note as the outside write left it":
- before the write, register `app.metadataCache.on('changed', (file, data) => ...)` for this note; collect `data`;
- do the write, keep what `vault.process` returned (`written`);
- proceed when a 'changed' event for this file carried `data === written` (it may have come before `process` resolved: check the collected ones) and
  `app.metadataCache.getFileCache(f) !== null`;
- bound 5000 ms; on timeout DO NOT click: `clicked` stays false, so the scenario fails with its existing "the OLD card was not clicked"
  line. No fallback click, no retry. Always `offref` the listener;
- click only if the old button is still connected (as now); keep the returned fields `tCache` (ms from just before the write to the event, or null),
  `clicked`, `oldCardGone`.
- `SIG` / `sig` go away if nothing else uses them.
A tested prototype of exactly this is in `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r1a/gen2.py` (the `GH237_FIX` branch).
Comment: 2-4 lines saying what is waited for and why (an entry that is null mid-index is not "caught up"; the product refuses a click there, #237).
Also add the run record to the FAIL text of a cell that expects a save (`JSON.stringify(r.run)`), so a future red names its click time. Assertions are not
changed in any other way.
Commit message in the repo's style, e.g. `test(lifecycle): G-S115 clicks after the metadata cache parsed the outside write, not while its entry is empty (#237)`.
No attribution lines. Do not push the branch.

## Part 2: probe knobs (separate commit, on branch `gh237-probe-fix` only)

Create `gh237-probe-fix` from the fix commit in a private clone (`<scratch>/dse`, as r1b did in `scratchpad/gh237-r1b/dse`; copy or `npm ci`).
Commits on it, never on `gh237-gs115g`:
1. `git revert 26f9e1fa` (lifecycle jobs back in `plugin-ci.yml`), and add `gh237-probe-fix` to that workflow's push branches so it runs.
2. Env knobs in `gs115Cell`, off by default:
   - `GH237_OLDWAIT=1`: the wait exactly as on develop (keep the old code beside the new);
   - `GH237_WORKDELAY=<ms>`: hold the answer of `app.metadataCache.work` for this note's outside write by that many ms (see `workDelay` / `workArmed` in
     `gh237-r1a/probe-insert.mjs.txt`: wrap `mc.work`, arm just before the write, one shot; undo in the cell's `finally`);
   - `GH237_THROTTLE=<rate>`: `Emulation.setCPUThrottlingRate` around each cell, reset to 1 in a `finally`;
   - for EVERY cell with an outside write print one line `GH237-CELL {"cell":..,"run":..,"metaAtClick":true|false,"values":..,"notices":N}` where
     `metaAtClick` = `getFileCache(f) !== null` in the same tick just before `b.click()`.
3. Workflow `.github/workflows/gh237-fix.yml` (start from r1b's `gh237-probe.yml` and `.github/probe/probe-loop.sh` on `origin/gh237-probe-base`;
   `permissions: contents: read`; push to this branch only; a loop never stops at a red; logs uploaded; `max-parallel` so that at most 8 jobs of
   this workflow run at once: other efforts share the runners). `prime` first, then, all with `--only=G-S115`:
   - `forced-old`: 2 jobs x 5 runs, `GH237_OLDWAIT=1 GH237_WORKDELAY=30` (expected: (g) red in every run; record, do not invert the exit code);
   - `forced-new`: 2 jobs x 10 runs, `GH237_WORKDELAY=30` (expected green);
   - `throttle-old`: 1 job x 5 runs `GH237_OLDWAIT=1 GH237_THROTTLE=20`; `throttle-new`: 1 job x 10 runs `GH237_THROTTLE=20`;
   - `natural-new`: 12 jobs x 10 runs, no knob (120 runs, against 5 red in 123 before).

Prove locally before pushing (host load noted): knobs off ok 1/1; `OLDWAIT+WORKDELAY=30` red on (g) with the known FAIL line 1/1; `WORKDELAY=30` ok 1/1;
`OLDWAIT+THROTTLE=20` 1/1; `THROTTLE=20` ok 1/1. On the fix branch itself: `npm run obsidian-lifecycle -- --only=G-S115` ok twice,
`--part=7/7` 3/3 ok once, `-- --check-parts` ok, `npm run lint` clean.
Then push `gh237-probe-fix` to origin (only that branch) and return at once with the run ids; do NOT wait for the runs. Leave the clone in place.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-r2-fix-and-probe.md` (summary of at most 10 lines first): fix sha, probe tip
sha, run ids, the local results table, log paths, the diff of `gs115Cell`.
