# gh347 r1 brief: prove the cause, then fix, then a GitHub sample (implementer)

You are replaceable: everything is in files. Always absolute paths and `git -C <abs path>`, never `cd X; git ...`.

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh347-gs11/gh347-decisions.md` (ledger L). Rulings there are verbatim; obey them.
- $W = `/home/scott/code/steelCompendium/worktrees/gh347-gs11`, $DSE = `$W/draw-steel-elements`, both on branch `gh347-gs11`, base develop `63ec9cfb`. `git -C $DSE fetch origin` and
  rebase on `origin/develop` if it moved. Work only there; never edit `/home/scott/code/steelCompendium/workspace` except files in the ledger dir.
- You never touch an issue, PR or tracker. No Claude/AI attribution or co-author trailer in commits. No version, tag, release, settings, CHANGELOG change.
- Private scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh347-r1/` (create). Node only via devbox: `devbox run -c $DSE -- bash <script file>`; record exit codes inside the script.
- `npm ci` in $DSE first, then `npm run build-no-check` (or what `npm run obsidian-lifecycle` runs before the harness: see package.json).
- Code: `$DSE/visual-harness/obsidian-lifecycle.mjs`: `ev`/`waitFor` 1040-1064, G-S10 3581, G-S11 3666, G-S12 3737 (pins at 3810 and 3840), G-S33 4439, G-S40 4495, runner loop near 9840.
  Product: `$DSE/src/framework/sidebar/registration.ts` (`openSidebarView`, `bindBlockToSidebar`), `DseSidebarView.ts` (`addPanel`).

## 2. Stage 1: prove or disprove (old harness = develop's file, plus scratch-only instrumentation)
Instrumented copies must sit in `$DSE/visual-harness/` to resolve imports: name them `obsidian-lifecycle.gh347-*.mjs`, never commit them on `gh347-gs11`, delete by literal path at the end. All levers are env-gated and
injected into the page after the plugin has loaded, or into the harness's own poll; product code is never changed.
 - **Measure** the natural window: for each pin, the time from the stamp being readable on disk by node (tight 1 ms poll with `fs.readFileSync`) to (a) the `dse-sidebar` leaf's view existing with `getState().panels`, (b) its first
   panel. Page side: record `Date.now()` by wrapping what is needed (`WorkspaceLeaf.prototype.setViewState`, the view's `addPanel`), same clock as node. At least 20 pins; give min/median/max, and first-pin-of-a-session apart.
 - **L0, no injected delay**: old harness with only its 100 ms disk poll changed to 1 ms. If the race is real this should be red often with nothing slowed. n = 10 of `--only=G-S11`.
 - **L1**: `setViewState({type:'dse-sidebar'})` held 500 ms before it runs. n = 10 of `--only=G-S11`, and 5 each of G-S10 and G-S12. Expect the issue's exact message (`Cannot read properties of undefined (reading 'view')`).
 - **L2**: `app.workspace.revealLeaf` held 500 ms for the sidebar leaf (leaf exists, no panel yet). n = 5 of G-S10, G-S11 and G-S12.
 - **Cascade (LC)**: `--only=G-S11,G-S12,G-S33,G-S40` (or whole part 2 once) with L1 active for G-S11's FIRST pin only: expect the same four FAIL lines as the issue (three `d5b05a`). n = 5. Also run that set once with no lever: 4/4 ok.
 - **Product probe P**: in a scratch script or scenario copy, fire `send-block-to-sidebar` on a counter twice back to back with no wait and with the sidebar closed; then the same with L1 at 500 ms; and two DIFFERENT
   blocks back to back. Report how many `dse-sidebar` leaves and panels result, what the note holds, any Notice or page error; and the natural window for a real user (from Measure). Facts only; the owner decides if it is a bug.
**STOP and return (STATUS: NEEDS_DECISION) after stage 1 if**: L1 does not give the issue's message N of N, the cascade does not reproduce, or anything points at the product rather than the harness for #347's own failure.
A bad result of P alone does not stop you: report it and go on.

## 3. Stage 2: the fix (one commit on `gh347-gs11`, one file)
Per L's "Owner design". Concretely: one helper near `ev`/`waitFor` or beside the scenarios (e.g. `t.sidebarPanel(label)`: `t.waitFor("(app.workspace.getLeavesOfType('dse-sidebar')[0]?.view?.getState?.()?.panels?.length ?? 0) > 0", ...)`; check
what a not-yet-loaded view returns from `getState()` and that the held check cannot be satisfied by something weaker than a mounted DSE panel), called immediately after each `waitDisk(..., 'the anchor stamp')` in G-S10, G-S11, G-S12 (both pins), before anything else can throw,
so no pin is still in flight when a scenario fails later. Assertions, sleeps, polls, timeouts of the scenarios unchanged. Runner loop: in the `catch`, AFTER the screenshot, detach every `dse-sidebar` leaf, best effort (a dead CDP socket must not mask or crash).
Comment both places in 2 to 4 lines, literal words, citing #347. Check whether any other scenario of the file has the unguarded `[0].view` read right after a pin (grep `getLeavesOfType('dse-sidebar')[0].view`); G-S33's follows a wait for the mounted counter, verify that and leave it.
Commit message: `test(lifecycle): wait for the sidebar panel before reading it; close the sidebar after a failed scenario (#347)`.
Then the same levers on the new harness, same n: L0, L1, L2 all green. L0 needs the disk poll changed in the instrumented copy only. LC': G-S11 forced to fail AFTER its first pin (scratch-only `throw`), with G-S12/G-S33/G-S40 after it: new harness = only
G-S11 red, n = 5; and the same throw on the old harness with 3 to 4 red, n = 2. Save each lever as a `.diff` in the ledger dir.

## 4. Stage 3: GitHub sample (push as soon as the fix commit exists; run stage 2's local arms while it runs)
Branch `gh347-probe-1` from the fix commit plus ONE probe commit: a workflow `.github/workflows/gh347-probe.yml` modelled on `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/gh333-lifecycle-ci/gh333-probe.yml`
(`on: push` to `gh347-probe-**`, `ubuntu-24.04`, `fail-fast: false`, `max-parallel: 14`, cache restore only, log of every cell uploaded, FAIL shots on failure), with these cells:
 - `new` x 40: the fixed harness, whole part 2 (`--part=2/7`), with probe-only logging: for each pin whose panel was NOT there on the helper's first look, and the ms until it was (a first look that misses = the old harness would have been red there).
 - `old-L1` x 5 and `new-L1` x 5: `--only=G-S11` with the 500 ms lever, the first with develop's harness (committed on the probe branch as an extra file).
 - `old-L0` x 10 and `new-L0` x 10: `--only=G-S11` with the 1 ms poll, no delay.
 - Every cell also logs the measured windows if that instrumentation is cheap.
Validate the YAML. Push once. Tabulate from the logs (a script; keep it and its output in the ledger dir): per arm green/red, every FAIL line quoted, first-look misses, windows. Do not re-run red cells. Do not delete the branch; the owner does.

## 5. Not yours
Docs, final gates and landing come in a later round. Only: `npx tsc --noEmit` / lint as package.json has them on the touched file, `--check-parts` ok (7 parts, 64 scenarios), and one clean unforced local run of part 2 (16/16) on the fix commit.

## 6. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh347-gs11/gh347-r1-report.md`, opening with an executive summary of 10 lines or fewer; append after EACH stage. Final text to me: raw facts (verdict per lever with counts, shas, run id, numbers, paths of logs and diffs), no prose.
List `Drive-by fixes:` and `Follow-ups:` if any.
Footguns: the harness takes a HOST lock and other agents (a release run, #340) use it: expect waits, never kill anything but pids you started. No `pkill` by pattern, no glob `rm`, no `rm` with a variable path, never `rm -rf` in `/tmp` anything you did not create.
Never key a wait on a scratch file's old contents; unique names per run. Redirect long output to files. Each run one blocking foreground call under the 10 min tool limit; if you must background one, poll its own log or exit-code file, a finished background job does not wake you.
If the report write is blocked, return it inline. You cannot message me: if you need input, end with STATUS: NEEDS_CONTEXT and the question.
