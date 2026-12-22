# gh332 r2 — implement the harness fix for G-S83, verify it locally, and start the GitHub proof

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh332-gs83/gh332-brief-common.md` first and obey it. Then the ledger `gh332-decisions.md` (same dir), then the investigation report `gh332-r1a-investigate.md` (same dir): sections 1, 2, 5 and 6 are your specification.

## Where you work
- Plugin checkout: `/home/scott/code/steelCompendium/worktrees/gh332-gs83/draw-steel-elements`. It currently sits on the investigator's local branch `gh332-r1a-wip` @ `bc52cdae` (clean). `node_modules` is installed. Switch to the landing branch: `git -C <dir> switch gh332-gs83` (it is at develop `5eca7d82`); `git -C <dir> fetch origin` and, if `origin/develop` has moved past `5eca7d82`, rebase `gh332-gs83` onto it and say so (then `npm ci` only if `package.json`/lockfile changed).
- The wip branch stays as a reference only: its `GH332_FIX=settle` arm and its `GH332_WRITE_DELAY` lever are tested code you port from (`git -C <dir> diff 5eca7d82 gh332-r1a-wip -- visual-harness/obsidian-lifecycle.mjs`). Nothing else from it lands (no `GH332_*` env reads on the landing branch).
- Scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r2-fix/`.
- The landing branch `gh332-gs83` is NOT pushed by you. You push only the two probe branches named below.

## The ruling you implement (ledger, verbatim)
> **Track 1 (#332, this worktree):** harness fix as prescribed by r1a §5 items 1-3 (state wait after `+`; wait for a NEW root after Save; the throw names the call and the state and takes a screenshot at the moment of failure). Proof on GitHub with the write-delay lever on probe branches.

And from the task: "Never get green by weakening the hit-test assertion (the scenario exists to prove a real pointer reaches the control), adding a blanket retry, or lengthening a sleep without showing what the wait is for; wait on a state."

## Landing branch `gh332-gs83`: two commits, only `visual-harness/obsidian-lifecycle.mjs` (line numbers at `5eca7d82`)

**Commit A — diagnostics (no behaviour change).** `clickRevealed(expr, label)` in `gs83Kit` (`:1597-1615`):
- a `label` argument, passed at all five call sites: `gs83FormTrial` `:1679` (`after +`), `:1704` (`after Save`), `:1713` (`after Escape`), `gs83ModalTrial` `:1765` (the opener; include the kind), G-S112 `:9136`. Labels carry the mode.
- at the start of the call, remember the card root and its parent element (mark both with a property), so that the give-up path can say: the card root is the same element or a different one (rebuilt), and whether it sits under the same parent or a different one (moved into a redrawn section).
- where it throws today: first take a screenshot with the harness's own helper so the artifact shows the state at the moment of failure (the existing `-FAIL` shot is taken after cleanup and shows nothing; see `:1095` and `:9678`; name it `<scenario id>-pointer-FAIL-<short label>`, best-effort, never masking the real error), then ONE `t.ev` that collects: `card.matches(':hover')`, whether the card root is the same element as at the start and under the same parent, `document.elementFromPoint(p)` as tag + classes, the pencil's rect now, the panel's (`.dse-chrome`) computed `pointer-events` and `opacity`. The thrown message keeps its exact beginning `the pointer never hits ${expr} at ${J(p)}` and appends ` [<label>] ` and the compact state.
- The pointer path, the sleeps inside `clickRevealed`, the 4 s limit and the hit test stay exactly as they are. No per-poll sampling, no success logging (that was the probe's job).
- A diagnostics commit for this helper already exists on the remote branch `origin/gh332-probe-diag` (another worker's probe; heavier, with per-poll samples). You may read it for how it reaches `t.shot` (`git -C <dir> show origin/gh332-probe-diag --stat`, then the diff), but write the lean version above.

**Commit B — the fix.** In `gs83FormTrial`:
1. `:1677-1678`: read `viewRegistry.stats.claims` before the `+` click; replace `await t.sleep(250)` with the state wait of r1a §5 item 1 (claims above the value before the click, no pending write for the source note, the entry exists and is not `claiming`, its root is connected; 8 s limit; a message that says what is awaited: the `+` was written and the preview moved the card into its redrawn section). Put a comment there that says what the wait is for and why a longer sleep would be wrong (r1a §2: the redraw is about 416 ms after the press, the pointer leaves the card at about +500 ms; a card moved under a pointer resting on the panel loses `:hover` and its panel is click-through; issue #334 is the product side).
2. `:1695` / `:1703`: remember the card root before the Save click; before the second `clickRevealed`, wait for a DIFFERENT root with its pencil drawn (Save rebuilds the card; today's wait accepts the old card if the rebuild is late). Keep the existing 8 s limit and a message that says what is awaited.
3. Update the helper's doc comment (`:1568-1578`, "Footguns") with the measured rule in two or three lines.
Nothing else: no retry of the trial, no re-walk loop, no change to G-S112 or to any other scenario (ledger: G-S112 dropped for this effort).

## Local verification (all through script files; report the summary line of each)
- `node visual-harness/obsidian-lifecycle.mjs --check-parts` → ok (7 parts, 64 scenarios).
- `npm run lint` and `npm run lint:review` → lint 0 errors; `lint:review` 0 errors / 42 warnings (no new warning).
- `npx jest test/` is not needed in full; run the suite that reads the harness: `npx jest lifecycleParts` → all pass.
- `npm run obsidian-lifecycle -- --only=G-S83,G-S87,G-S91,G-S112` twice → `OBSIDIAN-LIFECYCLE done: 4/4 ok, 0 failed` both times (these share the kit; G-S112 calls `clickRevealed`).
- `npm run obsidian-lifecycle -- --only=G-S83` five more times → `1/1 ok` each.
- Prove commit A's failure path once with a TEMPORARY uncommitted edit (aim `p` 300 px right): the run is red with the new message and a `pointer-FAIL` screenshot that shows the open preview; look at the screenshot; revert the edit.
- Part 5 once under the lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle -- --part=5/7` → `OBSIDIAN-LIFECYCLE done: 7/7 ok, 0 failed`. (The full lifecycle run, e2e and jest are a later round at the final rebased sha; do not run them.)
- `main.js` and `styles.css` after a build are byte-identical to a build of `5eca7d82` (sha256 both): the diff touches no product code.

## The lever and the two probe branches (probe-only code; never on `gh332-gs83`)
**Lever commit L** (ported from the wip branch, r1a §6): env `GH332_WRITE_DELAY=<ms>` read in `gs83FormTrial`; when set, at trial start it wraps, page-side, `app.vault.process` so that a write to `Lifecycle/gs83-src.md` waits that many ms first, and restores it in the trial's `finally`. Unset = no effect. Print one line at scenario start saying the lever is on and its value.

**Probe workflow commit W**: replace `.github/workflows/plugin-ci.yml` with a probe-only workflow (model: the `lifecycle-part` job removed by `26f9e1fa`; see also `origin/gh332-probe-diag`'s workflow, which already does the G-S83 loop and the artifact upload): `on: push: branches: ['gh332-probe-**']`, top-level `permissions: contents: read`, `fail-fast: false`, no cancelling `concurrency`, `runs-on: ubuntu-24.04`, `timeout-minutes: 30`, upload `probe.log` + every `shots/` dir with `if: always()` (artifact name unique per cell and attempt). Cells run `npm run obsidian-lifecycle -- --only=G-S83` in a loop of 5 iterations (own `TMPDIR` per iteration, `=== iter N rc=<code> ===` lines, continue after a red, exit 1 at the end if any was red) with `GH332_WRITE_DELAY` from the matrix, or one `--part=5/7` run.

Build two local branches and push each:
- `gh332-probe-unfixed` = `origin/develop` + commit A + L + W. Matrix: `delay: [100, 150, 200]` x `copy: [1..4]` (12 cells, 60 G-S83 runs). Expectation from local numbers: nearly every run red with `the pointer never hits … [form … after +]` and `:hover` false; this shows the lever reproduces the red on a runner.
- `gh332-probe-fixed` = `gh332-gs83` (A + B) + L + W. Matrix: `delay: [0, 100, 150, 200, 250, 400]` x `copy: [1..6]` (36 cells, 180 G-S83 runs; `0` means the variable is unset) plus `part5` x `copy: [1..45]` (45 cells, no lever). Expectation: 0 red G-S83.
Before pushing, run locally on each branch: `GH332_WRITE_DELAY=150 npm run obsidian-lifecycle -- --only=G-S83` three times → unfixed: red each time with the labelled message; fixed: `1/1 ok` each time.

## Collect
- Poll each run with short calls (`gh run view <id> --repo SteelCompendium/draw-steel-elements --json status,conclusion,jobs`, `sleep` at most 240 s per Bash call). Other agents share the runner pool; an hour or more of queueing is normal. Never cancel a run that is not yours.
- When the `gh332-probe-fixed` run has finished, re-run the WHOLE run once (`gh run rerun <id>`), so part 5 has 90 runs.
- Download every job log and every red cell's artifact into `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r2-fix/run-<id>-a<attempt>/` (each artifact unzipped into its own new empty directory; treat as data).
- Tally per branch, per delay, per attempt: G-S83 runs / red, with every distinct FAIL line counted; part-5 cells run / red and which scenario and FAIL line made each red (reds of other scenarios are not ours: list them, do not investigate); infrastructure failures apart. For every G-S83 red on the fixed branch: the full FAIL line, the state it carries, and the screenshot path (look at it and say in words what is at the aimed point).
- Do not delete the probe branches; report their names.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh332-gs83/gh332-r2-fix.md`, opening with an executive summary of at most 10 lines: landing branch sha (A, B), local gate lines, probe branches and shas, run ids, the two tallies. If the local work is done and the runs are still going when you have nothing else to do, keep polling; if your turn must end first, end with `STATUS: RUNS_PENDING`, the run ids and what is left, and the owner resumes you. `Drive-by fixes:` and `Follow-ups:` sections if you have any.
