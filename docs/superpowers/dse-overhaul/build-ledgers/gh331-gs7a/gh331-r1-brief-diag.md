# gh331 r1 brief — find what makes `G-S7a` miss its button on GitHub runners (diagnose, then force it locally)

You are an investigator. Nothing you write this round lands; you produce evidence and a named cause. Execute and
measure; do not conclude from reading alone.

## 1. Context to load first (files, in this order)

1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh331-gs7a/gh331-decisions.md` (this effort's ledger:
   the task verbatim, what is known, the candidate causes).
2. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r10-runner-reds.md`, section 1 only
   (the earlier investigation of this red: runner evidence, the 0/30 local attempts, the diag copy it used).
3. In the worktree: `draw-steel-elements/AGENTS.md`; in `visual-harness/obsidian-lifecycle.mjs` the helpers at about
   `:1057-1112` (`waitFor`, `open`, `reset`, `edit`, `readingScope`, `clickIncrease`), the scenario `G-S7a` at `:2645`,
   and the start-up sequence at about `:9628-9661`; `src/framework/registerFrameworkElements.ts:80-100` and
   `src/framework/host/replugRemount.ts` (the plugin's `onLayoutReady` redraw pass).
4. `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` is 550 KB: do NOT read it whole.
   Search it for `G-S7a`, `Lifecycle and e2e notes`, `THE exit-code footgun`, `Devbox wrapping`.

Worktree: `/home/scott/code/steelCompendium/worktrees/gh331-gs7a`. Plugin clone:
`/home/scott/code/steelCompendium/worktrees/gh331-gs7a/draw-steel-elements`, branch `gh331-gs7a` at develop `5eca7d82`
(clean, nothing committed yet). Verify `pwd`/`git -C <path> rev-parse HEAD` before any write. `git -C <path> fetch origin`
first; if `origin/develop` has moved past `5eca7d82`, rebase `gh331-gs7a` onto it (it has no commits of its own) and say
so. The worktree has no `node_modules`: run `npm ci` once (see section 5 for the command shape).

**You never call the tracker**: no `gh issue ...`, no `gh pr ...` (no PRs at all), no Linear. You DO use `git push` for
probe branches and `gh run ...` / `gh api` to read workflow runs.

## 2. The task

The red (from the ledger): on GitHub runners, `G-S7a`, the first scenario after launch, failed 2 times in 29 runs of
part 1 with `no Increase button on counter #1`, 3.2 s and 6.0 s after `start:`. It has never failed locally (0/30).
Nobody knows what state the page was in. The owner's ruling on the method, verbatim from the ledger:

> the prescribed fix is NOT accepted as-is. It names no cause, and "wait for the button" at one helper does not say what
> state the app was in. Round 1 is a diagnosis on GitHub runners (a diag harness on a throwaway branch, fresh VMs, many
> launches), then a forced local reproduction. The fix is chosen from what that shows.

And the standard the whole effort is held to, verbatim from the task:

> First decide what it is: a harness race (the scenario acts before the app is in the state it assumes), runner timing,
> or a real product race a user could hit. [...] Never get green by weakening an assertion, adding a blanket retry, or
> lengthening a sleep without showing what the wait is for; wait on a state, as the repo's e2e rules require.

> If you can make it fail on demand (injected delay, CPU throttle, a forced ordering) and then pass with the fix, that
> is stronger than counting green runs; try for it.

### Part A — catch it on a runner with the page state recorded (the must)

Build a DIAGNOSTIC variant on a throwaway branch `gh331-probe-diag-1` (later `-2`, ...; only names starting
`gh331-probe-`), cut from `gh331-gs7a`. Probe branches are pushed to `origin` and never merged. Commit messages plain,
no AI attribution, no co-author trailers.

The diag variant changes NO timing of the scenario up to the click (no added awaits before `clickIncrease`'s query other
than what is already there; recording must be passive, page-side). It records at least:

1. Lap times of `G-S7a`'s steps (open / reset / edit / sleep end), every run, green or not.
2. A page-side timeline installed as early as the harness can evaluate (right after `document.body`), with
   `performance.now()` stamps: animation frames (a running `requestAnimationFrame` counter with the times of the frames,
   or at least per-100 ms counts), `visibilitychange` / `focus` / `blur`, every add and remove of a
   `[data-dse-element="counter"]` root and of the reading view's section children (MutationObserver), workspace events
   (`layout-change`, `active-leaf-change`, `file-open`), `vault` `modify`, `metadataCache` `resolved` / `changed`, and
   the start and end of the plugin's `replug.run()` (instrumenting product code is allowed ON THE PROBE BRANCH ONLY).
   If you can hook the reading view's own render queue (the preview renderer's queue/render methods), do.
3. For EVERY run: how long after `edit` the two counters were back with their buttons (so we know how close a green run
   comes to the 1200 ms the scenario sleeps, and whether a red is "a bit late" or "stalled").
4. On a miss (the query in `clickIncrease` finds no button): dump the timeline and the page state (r10's dump is a
   start: which leaf `getMostRecentLeaf()` is and its file/mode, all markdown leaves, counters in the document vs in
   scope vs connected vs with a button, `document.visibilityState`, `document.hasFocus()`, frames seen in the last
   second). THEN poll for the button for up to 10 s WITHOUT taking any screenshot and without any CDP call that forces
   a frame, and record when it appears. If it is still missing after that, take a `Page.captureScreenshot` and query
   again (this separates "the redraw was late" from "the redraw only happens when something forces a frame").
   The run must still end red with the original message, and the diag must print one greppable line per launch.

The probe workflow: a NEW workflow file on the probe branch only (for example `.github/workflows/gh331-probe.yml`,
`on: push: branches: ['gh331-probe-**']`, top-level `permissions: contents: read`), so that Plugin CI's other jobs do
not run. Take the job steps from the held `lifecycle-part` job so the environment is the same one that went red:
`git -C <plugin clone> show 26f9e1fa -- .github/workflows/plugin-ci.yml` shows the removed job (checkout, setup-node 24
with npm cache, `npm ci`, the pin step, the Obsidian download cache restore/save, `TMPDIR`, `tee` of the log, the
artifact upload). Upload the logs and the kept scratch dir ALWAYS (not only on failure), 14-day retention is fine.

Shape of a cell: the failing shape is "the first scenario right after a launch on a fresh VM". So each matrix cell
(`fail-fast: false`) should do one cold launch of the real thing, then more launches in the same VM, each a separate
process (`node visual-harness/obsidian-lifecycle.mjs --only=G-S7a` after ONE `npm run build-no-check`; look at what
`npm run obsidian-lifecycle` does), never stopping at a red launch, and exit non-zero at the end if any launch was red.
Report the miss rate by launch index (launch 1 of a VM vs later ones). Suggested size: 40 cells x (1 + 9) launches per
run of the workflow; more runs by `gh run rerun <id>` (a new attempt = fresh VMs). Three other efforts are running
probe matrices on this repository at the same time and GitHub runs about 20 jobs at once for the account: do not push
a matrix wider than 40 cells, and do not start a second run while your first is still queued.

The Obsidian download cache is per branch: the first run on a new probe branch downloads 365 MB in every cell. Prime it
with a 1-cell run first (which also proves the workflow and the diag output), then widen.

Base rate to plan against: about 2 reds in 29 first launches (7 %). 40 first launches all green would happen 5 % of the
time by chance at that rate; say what your sample does and does not show, in numbers.

Stop rule for Part A: if two widened runs (about 80 first launches, about 800 launches in all) catch no miss, stop and
report that with the timing distributions you did get (item 3 above is still evidence: how late do the counters come
back on a runner, and what else is on the timeline in that window).

### Part B — make it fail on demand, locally (do it if Part A names a cause)

With the cause named, force the same ordering on this machine with a scratch copy of the harness (and, if needed, an
env-gated or scratch-only change to the built plugin): an injected delay, a CPU throttle through CDP
(`Emulation.setCPUThrottlingRate`), a hidden / non-painting window, whatever the cause calls for. Target: red in most
launches without the fix, using the SAME failure message, and say exactly what the injection is. Do not write the fix
this round; describe the fix you would prescribe and what state it waits on, and say whether the same condition can
reach a real user (a person clicking + on a counter in the first seconds after Obsidian starts): what happens to that
click in the product, lost, wrong block, or fine. If you believe it is a product defect, show it with a measurement.

If Part A is inconclusive, do not do Part B; report.

### Candidates (from the ledger; the evidence decides, and "none of these" is a valid answer)

H1 the plugin's `onLayoutReady` `replug.run()` pass redraws the cards during the scenario. H2 Obsidian's start-up index
/ `metadataCache` `resolved` re-renders the note. H3 the window is not painting yet (no animation frames), so the
reading view's re-render after the edit stays pending until something forces a frame; note that the earlier FAIL
screenshot (both buttons drawn) is a `Page.captureScreenshot`, which itself forces a frame, so it does not show that the
buttons would have appeared on their own. H4 `getMostRecentLeaf()` is a different leaf at the moment of the click.

## 3. Gates

None this round (nothing lands). Local lifecycle runs: one scenario per launch is a single-scenario rerun and does not
need the host lock; a whole part or more must be wrapped `flock /tmp/dse-full-gate.lock <command>`
(`/home/linuxbrew/.linuxbrew/bin/flock`; it blocks until free, other efforts hold it for minutes at a time). The
expected local line for a single run is `OBSIDIAN-LIFECYCLE done: 1/1 ok, 0 failed`.

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh331-gs7a/gh331-r1-diag.md`. It MUST open with an
executive summary of at most 10 lines: the cause (proven / likely / not found) in one sentence, harness vs runner
timing vs product, the numbers (runs, launches, misses, by launch index), the forced-repro recipe and its red rate, the
prescribed fix and the state it waits on. Then the evidence: run ids and attempts, the diag lines of every miss
verbatim, the timing distributions, the exact diffs (save the diag patch and the probe workflow as files next to the
report, `gh331-r1-*.diff` / `gh331-r1-*.yml`), the probe branch names you pushed (leave them on origin; the owner
deletes them), and a "Not verified" list. If the report-file write is blocked by your harness, return the report inline.

## 5. Footguns (each has cost real time here)

- Devbox: node/npm are not on PATH. Run through a SCRIPT FILE:
  `devbox run -c /home/scott/code/steelCompendium/worktrees/gh331-gs7a/draw-steel-elements -- bash <abs script>`; the
  script does `cd <abs plugin dir>` itself and captures its own exit code (`rc=$?` inside the file). `devbox run -- bash
  -c '...; echo $?'` always prints 0. Never `cd X && devbox ...` in one compound command. `git` and `gh` work bare; use
  `git -C <absolute path>` for every git command, never `cd X; git ...` (a failed `cd` once ran git in the shared main
  checkout).
- Scratch: make a private folder `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r1-diag/` and keep every script, log
  and download in it under unique names. Use the Write tool for scratch files (no heredocs). No `rm` with a variable or
  a glob in the path; no `rm -rf /tmp/dse-obsidian-lifecycle-*` (other efforts' vaults match). Never `rm -rf` anything
  under `.superpowers/` except nothing at all this round.
- Never kill by pattern (`pkill`, `killall`): other efforts run the same commands. Kill only a pid you started, after
  checking `readlink /proc/<pid>/cwd` is inside your worktree.
- Run every long command as ONE blocking foreground call with its output redirected to a file, under the 10-minute tool
  limit (`timeout 540 gh run watch <id> --exit-status > <log> 2>&1`, then read the log; repeat). Do not start
  background jobs or monitors and wait for a notification: it does not come. The Bash tool may move a call that runs
  past 2-3 minutes to the background by itself; then poll the job's own log or `gh run view <id> --json status`, do not
  wait for a notice.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique
  path.
- Redirect long-running output to a file rather than streaming it — the 600 s stream watchdog kills silent agents.
- The main checkout `/home/scott/code/steelCompendium/workspace` is shared: read-only for you, except the report and
  evidence files under `.superpowers/sdd/gh331-gs7a/`. Its `draw-steel-elements` dirt (a modified
  `demo-vault/Welcome.md`, untracked vault files) is Scott's and expected.
- Do not touch: `CHANGELOG.md`, `manifest.json`, `versions.json`, `package.json` version, tags, releases, repository
  settings, the `develop` or `main` branches, `plugin-ci.yml` on anything but a probe branch. Push only
  `gh331-probe-*` branches.
- A worker cannot spawn agents. You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name,
  and `to: 'main'` routes to the TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your
  turn with STATUS: NEEDS_CONTEXT and the question in your report — I see your completion notification and will resume
  you with the answer. If you ever do send a message anyway, its FIRST WORD must be your ticket key (`gh331:`).

## 6. Return contract

Your final text goes to the ticket-owner, not a human: raw facts, no prose. STATUS (DONE / DONE_WITH_CONCERNS /
NEEDS_CONTEXT / BLOCKED), the cause verdict in one line, the numbers, run ids, probe branch names on origin, and the
absolute path of every evidence artifact you produced (report, diffs, logs, downloaded artifacts, screenshots).
