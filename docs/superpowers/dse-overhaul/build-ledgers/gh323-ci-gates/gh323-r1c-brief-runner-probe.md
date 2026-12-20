# gh323 r1c — probe: what does `npm run shots` produce on GitHub's runner? (throwaway branch, no PR)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it, with these differences for this round: you do NOT work in the effort worktree (two survey workers
are using it), and you ARE authorized to push ONE throwaway branch, `gh323-probe`, to
`origin` of draw-steel-elements. No pull request, no issue/PR comments, nothing else pushed.

## Why

The freeze gate compares the frozen print PNGs byte for byte against a baseline that today exists only on
Scott's machine (`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/freeze-baseline.sha256`, 280
lines, `*--steel-print.png` + `*--steel-realprint.png`; READ ONLY — never edit it). Before any CI design is
chosen we need the measurement: are the bytes a GitHub `ubuntu-24.04` runner produces (a) identical run to
run, and (b) identical to Scott's baseline? From the task (ledger, verbatim):

> If freeze or shots baselines are machine-dependent, that is the main finding: report it with measurements
> before forcing anything green, and do not rebaseline to make CI pass without saying exactly what changed
> and why.

## Do

1. `git clone` draw-steel-elements into `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/dse` (use the
   same remote URL as `git -C /home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements remote get-url origin`).
   Create branch `gh323-probe` at develop `230514d0`. All git via `git -C <that absolute path>`.
2. Add ONE new file, `.github/workflows/gh323-probe.yml` (do not touch `plugin-ci.yml`), triggered only by
   `on: push: branches: [gh323-probe]`, `permissions: contents: read`, `runs-on: ubuntu-24.04`,
   `timeout-minutes: 40`. One job `shots-probe`:
   - checkout; setup-node 24 with npm cache; `npm ci`;
   - the Playwright cache + `npx playwright install --with-deps chromium` steps copied from the `test` job of
     `plugin-ci.yml`;
   - record the environment into `probe-out/env.txt`: `nproc`, `free -m`, `lsb_release -a`, the ImageVersion
     env of the runner, `npx playwright --version`, `ls ~/.cache/ms-playwright`, `fc-list | sort` (full list in
     its own file `probe-out/fc-list.txt`), `fc-match` for `serif`, `sans-serif`, `monospace`, `system-ui`,
     `ui-sans-serif`, and for every font family name the harness print CSS can fall back to (grep
     `font-family` / `--font-` / `--dse-font` in `styles-source.css`, `visual-harness/vars.css` and the
     vendored theme vars to build that list; record the list you used), `ls ~/.config/obsidian 2>&1`,
     `locale`, `date`, `echo $TZ`;
   - run `npm run shots` (time it: `date +%s` before/after into `probe-out/timing.txt`), full output to
     `probe-out/shots-run1.log`, and record its exit code in `probe-out/shots-run1.rc` WITHOUT failing the step
     (`set +e`); then `(cd visual-harness/shots && sha256sum *.png | sort -k2) > probe-out/run1.sha256`; copy
     every `*--steel-print.png` and `*--steel-realprint.png` into `probe-out/frozen-run1/`;
   - move `visual-harness/shots` aside and run `npm run shots` a second time the same way →
     `shots-run2.log`, `shots-run2.rc`, `run2.sha256`;
   - `diff probe-out/run1.sha256 probe-out/run2.sha256 > probe-out/run1-vs-run2.diff || true`;
   - note in `env.txt` whether `visual-harness/dist/obsidian-app.css` exists before run 1 and after it (this
     shows whether shots fetched Obsidian's app.css from the network by itself), with its sha256;
   - upload `probe-out/` with `actions/upload-artifact@v4` (`if: always()`, `include-hidden-files` not needed,
     retention 7 days). Final step: fail the job if either rc file is non-zero, so the run's colour is honest.
   Keep the YAML plain. No `continue-on-error`, no retries.
3. Commit (message `ci(probe): temporary shots determinism probe for #323 (not for merge)`; no attribution
   trailers), push `gh323-probe` to origin, find the run (`gh run list -R SteelCompendium/draw-steel-elements
   --branch gh323-probe`), and wait for it with blocking foreground calls of at most 9 minutes each
   (`gh run watch <id> --exit-status` with output redirected to a log, or poll `gh run view <id> --json status`).
   If the workflow itself is broken, fix and push again (note every run id).
4. Download the artifact (`gh run download <id> -n <name> -D <scratch>/artifact-<runid>`) and compute, with
   plain `sort` / `comm` / `join` on the hash lists:
   - PNG count on the runner; run1 vs run2: identical / different counts, and the names that differ;
   - the frozen class on the runner (names matching `--steel-print.png$` or `--steel-realprint.png$`): count,
     and against Scott's baseline (a COPY in your scratch folder): identical hash / different hash / in the
     baseline but not produced / produced but not in the baseline — counts and the name lists;
   - if the survey worker r1b has already written
     `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r1b-shots-run1.sha256` (ALL
     local PNGs), the same four-way comparison of ALL runner PNGs against it; if that file does not exist yet,
     say so and skip (do not wait for it);
   - the in-run gate lines from `shots-run1.log`: every line containing `OK`, `PARTIAL`, `FAIL`, `DRIFT`,
     `WARN`, `host-copy`, `host-leak`, `capture-clip` (trim to the informative ones), and both rc values;
   - shots wall-clock for each run, and the job's total.
5. If frozen PNGs differ from the baseline: for 3 differing names pick the runner PNG from
   `frozen-run1/` and Scott's local PNG of the same name if it exists at
   `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements/visual-harness/shots/` (written by
   r1b; check its sha256 equals the baseline line before using it) and report image dimensions of both
   (`file` or python PIL if present) and, if ImageMagick `compare` or python PIL is available, the count of
   differing pixels and the bounding box of the difference. Save the pairs in your scratch folder. Do not try
   to fix anything.
6. Leave the branch `gh323-probe` on origin (a later round reuses it for a lifecycle probe); report its sha.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r1c-runner-probe.md` — executive
summary (≤10 lines): run ids and conclusions, PNG count, run-to-run identical count, frozen class vs Scott's
baseline (identical / different / missing / extra), shots seconds, which in-run gates printed OK / PARTIAL /
FAIL on the runner. Then the details, the fonts found (`fc-match` table), and artifact paths. Copy the
runner's `run1.sha256` next to the report as `gh323-r1c-runner-run1.sha256`. Final text: raw facts + paths.
