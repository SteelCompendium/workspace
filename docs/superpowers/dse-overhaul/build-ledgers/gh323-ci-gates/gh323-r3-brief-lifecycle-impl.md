# gh323 r3 — implement: lifecycle on a pinned public Obsidian, a part table with a drift guard, and the CI matrix

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it, with the differences below. Then the ledger (decisions D1, D2, D5), and these reports in the ledger
dir: `gh323-r1a-lifecycle-survey.md` (read §1, §2, §4, §5, §8 and "Commands and evidence" in full — how the
harness finds Obsidian, the launcher API, the part table, CI layout, sandbox) and `gh323-r2a-electron43-reds.md`
(read all of it — the two harness fixes you will apply, with file:line and proven diffs).

## Where you work (differs from the common preamble)

Another implementer (r2b) is committing shots/freeze work on branch `gh323-ci-gates` in the effort worktree
right now. To stay out of its way you work in YOUR OWN clone:

- `git clone` draw-steel-elements from GitHub (same URL as
  `git -C /home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements remote get-url origin`) into
  `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/dse`; create branch `gh323-lifecycle` at develop
  `230514d0`. Never re-point a remote. All git via `git -C <that absolute path>`. Run `npm ci` there once
  (through `devbox run -c <that path> -- bash <script>`, log + rc file).
- You may push exactly ONE branch to origin: the throwaway `gh323-probe-lifecycle` (force-push allowed). No pull
  request, no comments, no push of any other branch. Commit after every coherent step (plain messages citing
  `(#323)`, no attribution trailers).
- Do not write in `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/` at all in this round (T7 excepted).

## Established (do not re-derive)

- D1: the lifecycle pin is Obsidian app **1.15.1** + installer **1.15.1** (Electron 43.8.9 / Chrome 150), the
  newest PUBLIC release. 1.16.1 is an Insiders build that needs a paid login to download.
- obsidian-launcher (already a dependency through `wdio-obsidian-service` 3.3.0) downloads both without a token:
  `ObsidianLauncher.downloadInstaller` + `downloadApp`, or the CLI
  `node node_modules/obsidian-launcher/dist/cli.js download desktop -v 1.15.1 -i 1.15.1 -c <dir>` (17 s, 365 MB;
  ALWAYS pass the installer version — the CLI's default installer is the EARLIEST, 1.5.8). Cache layout:
  `obsidian-installer/linux-x64/Obsidian-<v>/obsidian`, `obsidian-app/obsidian-<v>.asar`. A populated private
  cache already exists at `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1a-survey/obs-cache/` (READ ONLY: copy
  it if you want to skip a download while iterating).
- Full local run on that pairing at `230514d0`, unmodified harness: 62/64 — G-S52 red every time (cell (d)
  compares integer scrollTop against ROUNDED heights; Chrome 150 lands 0.45 px off), G-S62 red on most runs
  (`Runtime.evaluate: Promise was collected` in `t.ev`). r2a proved both are harness problems and proved the
  fixes on scratch copies (`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2a-investigate/r2a-fixall.diff`): with
  both, part 3 is 9/9 and part 4 is 4/4 on Electron 43, G-S62 8/8, and the product-hold-disabled control bundle
  still FAILS G-S52. Parts 1, 2, 5, 6, 7 were green once each (178 / 301 / 372 / 289 / 199 s).
- The launcher's `chrome-sandbox` is not setuid; ubuntu-24.04 restricts unprivileged user namespaces, so the
  binary is expected to need `--no-sandbox` on the runner (e2e gets it from wdio). Not yet verified on GitHub.

From the task (ledger, verbatim): "check that the part lists cannot silently drift from the SCENARIOS list (a
scenario in no part must fail CI, not be skipped)", "CI has no retries by policy; do not add a blanket retry",
"Do not weaken or delete scenarios/baselines to get green", "The pin must live in the repo so a contributor gets
the same version locally."

## Tasks, in order

### T1. The two harness fixes (r2a)

Apply r2a's prescribed fixes to `visual-harness/obsidian-lifecycle.mjs` (G-S52 cell (d): unrounded heights,
`|Δscroll − growth| < 1`, reference line `≤ 1` px; `t.ev`: evaluate into a per-call `objectGroup`,
`Runtime.awaitPromise` for a promise, `callFunctionOn` by value otherwise, release the group in `finally`; no
retry). Re-read the code rather than applying the diff blind; keep each assertion's message truthful (say the
measured numbers, including the fractional growth). Add a comment at G-S52 (d) stating WHY the bound is under one
pixel (scrollTop is a whole number, the growth is fractional: 109.546875 px measured; Chrome 106 landed 109,
Chrome 150 lands 110) and that the no-hold control still fails. One commit per fix.

### T2. The pin and how the harness gets Obsidian

1. A pin file in the repo next to the harness, in the style of `visual-harness/obsidian-app-css.pin.mjs`
   (suggested `visual-harness/obsidian-lifecycle.pin.mjs` exporting app + installer versions, both `1.15.1`),
   with a header comment: why 1.15.1 (newest public; 1.16.x is Insiders-only), that e2e keeps its own pin
   (`const PINNED` in `e2e/run.mjs`, 1.14.4) and why they are separate for now, and what to do on a bump (run
   all seven parts, update dse-verify's numbers). Leave `e2e/run.mjs` and the e2e CI job alone.
2. Default behaviour of `npm run obsidian-lifecycle` (no env, no flag): resolve the pinned installer + asar from
   the launcher cache — `OBSIDIAN_CACHE` if set, else the same default dir e2e uses
   (`${XDG_CACHE_HOME:-~/.cache}/dse-e2e-obsidian`) — downloading them through obsidian-launcher when absent
   (print one line saying what is being downloaded, where to, and the size), then run with that binary + asar.
   The run must take NOTHING from `/usr/bin/obsidian` or `~/.config/obsidian` in this mode, and must not write
   into the user's real `~/.config/obsidian` (r1a §1 says how the asar is handed to the binary today and what
   HOME it touches; use a private HOME / user-data-dir under the run's temp dir as r1a's experiments did). Pass
   `--no-sandbox` to a launcher-supplied binary on Linux (comment: why). The existing start lines
   (`OBSIDIAN-LIFECYCLE asar: …`, `start: obsidian <version>`) must name the pin and where the files came from,
   and the existing "exit 2 when the running version differs from the pin" check must apply to the default pin too.
3. `--obsidian=installed` (same spelling as e2e's flag) keeps TODAY's behaviour exactly: `/usr/bin/obsidian` or
   `DSE_LIFECYCLE_BIN`, newest `~/.config/obsidian/obsidian-<x.y.z>.asar` or `DSE_LIFECYCLE_ASAR`. Setting
   `DSE_LIFECYCLE_BIN` or `DSE_LIFECYCLE_ASAR` without the flag also selects it (existing users and the skill's
   documented `DSE_LIFECYCLE_ASAR=1.15.1 …` command keep working) — print which mode was chosen and why.
4. Offline with the pin not cached: fail before launch (exit 2) with the exact command that fetches it. No
   silent fallback to the installed Obsidian.

### T3. Part table + drift guard

1. A small importable module (suggested `visual-harness/lifecycle-parts.mjs`; it must not launch anything at
   import) holding `LIFECYCLE_PARTS` — the seven id lists from r1a §4 — and a pure
   `checkParts(scenarioIds, parts)` returning the problems: an id in no part, an id in two parts, a part id
   that is not a scenario, an empty part. Unit-test that function in jest (follow the repo's conventions for
   testing `.mjs` helpers; if jest cannot import `.mjs` here, say how you solved it).
2. The harness calls `checkParts` against its real SCENARIOS on EVERY run (any mode), before launching
   anything; a problem is exit 2 with the offending ids. Flags: `--part=N/T` selects part N and exits 2 unless
   T equals the number of parts and 1 ≤ N ≤ T; `--check-parts` prints the table (part, count, ids) and exits 0
   or 2 without launching; `--part` with `--only` is exit 2; `--part 3/7` with a space must not silently run
   everything (today `--only A,B` with a space does — make a bare `--part` / `--only` / `--obsidian` token
   without `=` a usage error, exit 2; check no documented command relies on the space form).
3. Prove the guard: on a scratch copy, add a dummy scenario id to SCENARIOS only → `--check-parts` and a
   `--part=1/7` run both exit 2 naming it; remove an id from the table → same; duplicate one → same.

### T4. Local proof

All seven parts through the DEFAULT path (`npm run obsidian-lifecycle -- --part=N/7`, N = 1..7), serial, under
the host lock (`/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock …`; check `uptime` first), the
first one with a PRIVATE empty `OBSIDIAN_CACHE` so the cold download path is exercised, the rest with the
default cache dir. Required: 64/64 across the parts, each `OBSIDIAN-LIFECYCLE done: n/n ok, 0 failed`; report
seconds per part and loadavg. Each part is under 10 minutes: one blocking foreground call per part, log + rc
file each. Then one `--obsidian=installed --only=G-S108,G-S112,G-S115` run (Scott's system Obsidian: Electron
21 + the 1.16.1 Insiders asar; expected 3/3, about 200 s) to prove the old path still works with the fixed
harness. If any scenario is red: rerun it ALONE 3 times, report the counts and FAIL lines, and STOP for that
scenario — do not loosen an assertion and do not add a retry.

### T5. CI

In `.github/workflows/plugin-ci.yml` (keep the diff small; do not touch the `e2e` job; in `test` add only one
step):

1. `test` job: a step `Lifecycle part table covers every scenario` running the `--check-parts` command (no
   Obsidian needed).
2. Job `lifecycle-part`: `runs-on: ubuntu-24.04`, `permissions: contents: read`,
   `strategy: { fail-fast: false, matrix: { part: [1, 2, 3, 4, 5, 6, 7] } }` — NO scenario ids in the YAML —
   concurrency like the e2e job but with `matrix.part` in the group name (otherwise the cells cancel each
   other), job timeout 20, lifecycle step timeout 15. Steps: checkout; setup-node 24 + npm cache; `npm ci`;
   resolve the pin (read app + installer versions from the pin file with node, and the obsidian-launcher
   version as the e2e job does) and set `OBSIDIAN_CACHE` to a lifecycle-specific dir; `actions/cache/restore`
   with key `dse-lifecycle-obsidian-<os>-<arch>-<app>-<installer>-launcher-<v>`;
   `npm run obsidian-lifecycle -- --part=${{ matrix.part }}/7`; the same "save the cache only when the download
   is complete and it was not a hit" pattern as e2e (seven cold cells will race to save one immutable key —
   that must not fail a job: confirm how `actions/cache/save` reports "already exists" and handle it); on
   failure/cancel upload the kept temp dir's FAIL screenshots + the step log as
   `lifecycle-out-part${{ matrix.part }}-${{ github.run_attempt }}` (14 days).
3. Job `lifecycle`: `needs: lifecycle-part`, `if: ${{ always() }}`, one step that fails unless
   `needs.lifecycle-part.result == 'success'`. Comment: this is the ONE check to make required; the matrix cells
   have names that change with the number of parts.
4. No retries, no `continue-on-error`. Short factual comments (why the pin file, why `--no-sandbox` is the
   harness's business, why an aggregate job).

### T6. Prove on GitHub

Branch `gh323-probe-lifecycle` = your `gh323-lifecycle` HEAD + ONE probe-only commit (never on `gh323-lifecycle`)
that adds `gh323-probe-lifecycle` to `on.push.branches` of `plugin-ci.yml`. Force-push it, find the run, wait
with blocking foreground calls (≤ 9 minutes each). Fix what the runner shows (sandbox, Xvfb, missing libraries,
cache) in real commits on `gh323-lifecycle`, rebuilding the probe branch each time; note every run id. When one
run is fully green, run it TWO more times (`gh run rerun <id>` — whole run) and report for all three: per-cell
conclusion and wall-clock (job total and the lifecycle step), the `done:` line of each cell, cache hit/miss, and
for any red cell the FAIL line + whether it passed on the other runs. Do not rerun only-failed jobs to turn a
run green; a red is a data point. `test` and `e2e` also run; report their conclusions (e2e has a ~14 % flake
record on runners — report failing ids, do not chase).

### T7. Hand-back for integration (only if r2b has finished)

Check `git -C /home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements log --oneline -8` and
whether a report `gh323-r2b-shots-freeze-impl.md` exists in the ledger dir. Do NOT integrate yourself in this
round either way; just report the list of your commits (oldest first) and the files each touches, so the owner
can order the integration.

## Gates before you report

`npm run tsc` clean · `npm run lint` 0 errors (1 warning) · `npm run lint:review` 0 errors (42 warnings at
`230514d0`; new warnings only in `visual-harness/`, say how many) · `npx jest` 15587 passed / 2 skipped on a
fresh clone PLUS your new tests · lifecycle 64/64 as in T4. Shots/freeze/parity/e2e are not yours this round
(you change no product code and no stylesheet; say so, and confirm `git diff 230514d0 --stat` touches only
`visual-harness/`, `.github/`, tests and package files).

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r3-lifecycle-impl.md` — executive
summary (≤10 lines): commits, local 64/64 with seconds per part, the `--obsidian=installed` run, drift-guard
proof, GitHub run ids with per-cell result + minutes for each of the three runs, anything red or stopped. Then
details and artifact paths. Final text: raw facts + paths. `Drive-by fixes:` / `Follow-ups:` listed separately.
