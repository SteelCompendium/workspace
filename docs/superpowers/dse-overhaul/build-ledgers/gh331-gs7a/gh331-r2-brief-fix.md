# gh331 r2 brief: the fix, the forced red/green, the GitHub probe, the gates (implementer)

You are replaceable: everything you need is in files. Use absolute paths, `git -C <abs path>`, never `cd X; git ...`.

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh331-gs7a/gh331-decisions.md` (the cause is ESTABLISHED there; do not re-derive).
- Work ONLY in `/home/scott/code/steelCompendium/worktrees/gh331-gs7a` (superproject, branch `gh331-gs7a`) and its submodule
  `.../gh331-gs7a/draw-steel-elements` (= $DSE below). The submodule is on the probe branch `gh331-probe-diag-1` now, clean. Switch it to the local
  branch `gh331-gs7a` (at develop `5eca7d82`), `git fetch origin`, and rebase on `origin/develop` if it moved. Never edit the main checkout
  (`/home/scott/code/steelCompendium/workspace`) except files in the ledger dir above.
- You never touch any issue/PR/tracker. No Claude/AI attribution or co-author trailer in any commit. Do not touch CHANGELOG version headings,
  manifest.json, versions.json, package.json version, tags, releases, repository settings, or develop's `plugin-ci.yml`.
- Private scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/` (create it). r1's scratch, read-only: `.../scratchpad/gh331-r1-diag/`.

## 2. The change (one commit on `gh331-gs7a`, one file: `visual-harness/obsidian-lifecycle.mjs`)
In `main()`'s start-up, right after the `'plugin loaded'` waitFor and before `await sleep(800)`, wait on a STATE: the window has produced an animation
frame. Use the existing helper, no new machinery:

    await t.ev('window.__lcFirstFrame = false; requestAnimationFrame(() => { window.__lcFirstFrame = true; }); true');
    await t.waitFor('window.__lcFirstFrame === true', "the window's first animation frame", 30000);

with a short comment (3 to 5 lines) that says what it is for: on a cold machine the page is scriptable seconds before Chromium's GPU process lets the
window paint (up to 6.7 s after `start:` measured on GitHub runners); Obsidian's Reading view draws in requestAnimationFrame, so a scenario that starts
earlier acts on a note that was never drawn (#331: G-S7a, the first scenario of part 1, "no Increase button on counter #1"). Not a retry and not a sleep.
A timeout throws like the waits above it (exit 2, environment). Do NOT change `clickIncrease`, G-S7a, any assertion, any sleep, or any shared helper.
Suggested message: `test(lifecycle): wait for the window's first animation frame before the first scenario (#331)`.

## 3. Forced red/green, local (3 arms, n=5 each, `--only=G-S7a`, `npm run build-no-check` once first)
Make a scratch-only instrumented copy of the harness (it must sit in `visual-harness/` to resolve imports: name it `obsidian-lifecycle.gh331r2.mjs`, never
commit it, delete it by literal path afterwards). The only instrumentation is the GPU-process hold from
`.superpowers/sdd/gh331-gs7a/gh331-r1-partb-injection-and-gate.diff` (env `GH331_STOP_GPU_MS`; SIGSTOP the `--type=gpu-process` child of OUR Obsidian, SIGCONT
at that many ms after spawn; it signals only our own descendants). Two versions: from develop's harness and from yours.
 (a) develop's harness, hold 7000: expect 5/5 red `no Increase button on counter #1`. (b) your harness, hold 7000: expect 5/5 green.
 (c) your harness with a hold of 60000: the wait must time out with its message and exit 2, not a scenario FAIL (n=1).
If an arm does not do what is expected, stop and report. The harness takes a host lock; other agents queue on it: wait, do not kill anything but pids you started.

## 4. GitHub probe (this starts first in wall time: push it as soon as the commit exists, then do section 3 while it runs)
Branch `gh331-probe-fix-1`, cut from your `gh331-gs7a` head, never merged:
 1. `git revert` of `26f9e1fa` (restores the lifecycle jobs), so the branch is the real thing.
 2. One commit "probe" that: adds ONE console.log after the wait printing `GH331-FIRST-FRAME waited <ms>` (ms since the plugin-loaded wait returned); and adds a
    workflow `.github/workflows/gh331-probe.yml`, `on: push: branches: ['gh331-probe-**']`, whose jobs copy the restored `lifecycle-part` job's steps exactly
    (same `runs-on`, cache restore of the Obsidian download, `npm run obsidian-lifecycle -- --part=N/7`; restore the cache only, no save): a 40-cell matrix all running
    `--part=1/7`, plus a second 6-cell matrix running parts 2 to 7 once. `fail-fast: false`, `timeout-minutes: 30`. Upload each cell's log always, 14 days.
    (Do not add the branch to `plugin-ci.yml`'s trigger: a full CI run is not needed here.) Validate the YAML before pushing.
Push it to origin once. Record the run id. When it finishes (poll `gh run view <id> --json status,conclusion` every 60 s or more in blocking foreground calls), tabulate from the logs:
per part-1 cell: `GH331-FIRST-FRAME waited`, G-S7a ok/FAIL, `done: n/21`. Name every red scenario of any part with its message (red scenarios other than G-S7a are probably the
known flakes G-S61/#254, G-S115/#237, G-S83/#332: quote, do not chase). Count how many part-1 cells waited longer than 3900 ms: those would have been red under the old
harness (its click falls about 800 + 2950 ms after plugin load; check that number against r1's timelines if cheap, otherwise state it as approximate). Do not push a second time without returning to me.

## 5. Docs (in YOUR worktree's superproject and submodule, never under `workspace/`)
- `$DSE/visual-harness/README.md` lifecycle section, and `$DSE` docs/AGENTS/CONTRIBUTING only where they list #331 as an open flake: grep `#331` and `G-S7a`; say it is fixed and by what. Keep the edit to the #331 words
  (three other agents are editing the same sentences for their own issues). Add one bullet to the README's lifecycle section: a run starts its first scenario only after the window's first animation frame.
- Superproject `.claude/skills/dse-verify/SKILL.md` (the "Lifecycle held (#333)" paragraph: #331's cause and fix; its text now says `clickIncrease` should wait, which was the wrong place) and
  `docs/handoffs/HANDOFF.md` (the #323 entry's list: one short line for #331). Leave the numbers I must fill (landed sha) as `<LANDED_SHA>`.
Separate commits: submodule docs commit; superproject docs commit. Do NOT commit the submodule pointer in the superproject yet.

## 6. Gates on the final `gh331-gs7a` head (each one blocking foreground call from a script FILE run via `devbox run -c <abs $DSE> -- bash <script>`; output to a unique log; exit code recorded inside the script; see the dse-verify skill's command table)
tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42; jest 15659+ passed / 1 skipped; `--check-parts` ok (7 parts, 64 scenarios); lifecycle parts 1 to 7, one call per part (`npm run obsidian-lifecycle -- --part=N/7`, 3 to 6.5 min each,
expect 21/16/9/4/7/4/3); e2e full (`npm run e2e`, `0 failed`, coverage Y/Y). Tool timeout is 10 min per call; the lock queue can exceed it: then background it and poll the log. No shots/freeze/parity (no style, fixture or src change).

## 7. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh331-gs7a/gh331-r2-fix.md`, opening with a 10-line-max summary; append to it after EACH section so a cut-off loses nothing. Then your final text to me: raw facts (shas, run id, per-arm counts, gate numbers, paths). If the file write is blocked, return it inline.
Footguns: never key a wait on a scratch file's old contents (unique names per run). Redirect long output to files. No `pkill` by pattern, no glob `rm`, no `rm` with a variable path, never `rm -rf` anything under `/tmp` you did not create.
You cannot message me: if you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. A job you start in the background does not wake you: poll it.
