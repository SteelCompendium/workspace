# gh323 r5 — independent adversarial review of branch `gh323-ci-gates` (execute and probe; you fix nothing)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger (the task verbatim + decisions D1–D6 + round log) and the EXECUTIVE SUMMARIES of the
reports it names (r1a, r1b, r1c, r2a, r2b, r2c, r3, r4). You authored none of this work. Your job is to find what
is wrong with it by running it, not by reading the authors' proofs — one of those proofs was already vacuous
once (r2b: a malformed XML comment made fontconfig reject the new config and silently use the host's, so
"all identical" compared the host with itself).

## What you review

Plugin repo draw-steel-elements, branch `gh323-ci-gates`, pushed to origin at the sha the owner gives you in the
dispatch message (`REVIEW_SHA`), base develop `230514d0`. `git diff 230514d0..REVIEW_SHA`. Work in YOUR OWN clone:
`git clone` from GitHub into `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r5-review/dse`, check out
`REVIEW_SHA` detached, `npm ci` there (devbox `-c <that path>`). Do not write in the effort worktree (a docs
worker is committing there). You may push throwaway branches named `gh323-probe-red-*` to origin for the red-path
probes below (probe-only commits that never go anywhere else); no pull request, no comments; list every branch
you pushed so the owner can delete them.

What the change claims (verify each claim; do not assume):

1. **Shots bytes are portable.** `visual-harness/shoot.mjs` launches Chromium under a harness-owned fontconfig
   (12 vendored files in `visual-harness/fonts/` + Noto Color Emoji fetched pinned by sha256 into
   `visual-harness/dist/`), with a start-up self-check. Claimed: 656/656 PNGs identical between Scott's machine
   and two GitHub runner VMs, identical to the pre-change local bytes, and the host's fontconfig cannot leak in.
2. **Freeze is in the repo.** `npm run freeze` + `visual-harness/freeze/baseline.sha256` = the 280 machine-local
   lines unchanged (`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/freeze-baseline.sha256`, READ ONLY)
   + 40 additions. A full run fails on a listed-but-absent file; `--allow-missing` for narrowed runs.
3. **Strict shots** (`DSE_SHOTS_STRICT=1`) exits non-zero when any in-run gate is skipped or degraded
   (app.css source not hash-pinned, emoji font unavailable, a `SKIPPED` sweep, host-copy pin `PARTIAL`).
4. **Lifecycle on a pinned public Obsidian** (app + installer 1.15.1 via obsidian-launcher; pin file
   `visual-harness/obsidian-lifecycle.pin.mjs`; `--obsidian=installed` keeps the old path), a part table
   (`visual-harness/lifecycle-parts.mjs`) with `checkParts` on every run, `--part=N/T`, `--check-parts`.
5. **Two harness fixes**: G-S52 cell (d) (sub-pixel bound instead of integer equality on rounded heights) and
   `t.ev` (per-call objectGroup + `Runtime.awaitPromise`). Claimed: no weakening; no retry.
6. **CI**: `test` gains a `--check-parts` step; new jobs `shots-freeze`, `lifecycle-part` (matrix 1..7),
   `lifecycle` (aggregate). `e2e` untouched. No retries, no `continue-on-error`.
7. No product code, no stylesheet: `main.js` / `styles.css` identical to develop.

The task's rules (ledger, verbatim): "Do not weaken or delete scenarios/baselines to get green." · "CI has no
retries by policy; do not add a blanket retry." · "do not rebaseline to make CI pass without saying exactly what
changed and why." · "check that the part lists cannot silently drift from the SCENARIOS list (a scenario in no
part must fail CI, not be skipped)." · "keep the workflow change small enough that [the nine open contributor
PRs] only need a rebase".

## Probes to run (minimum; add your own)

**A. Fonts / shots**
- Prove the harness config is REALLY in force, your own way (not the authors' self-check): e.g. remove or
  corrupt one vendored file, break the generated XML, point the template at an empty dir, export hostile
  `FONTCONFIG_FILE` / `FONTCONFIG_PATH` / `XDG_CONFIG_HOME` / a `~/.fonts.conf`-style user config in a private
  HOME — each must either leave the frozen bytes unchanged or exit non-zero, never silently render with host
  fonts. Narrowed runs (`--element=` for 3–4 elements) are enough; compare against the committed baseline with
  `npm run freeze -- --allow-missing`.
- Can the self-check pass while the page still uses a host font for some family the check does not cover? Read
  which families it tests versus which families the stylesheets ask for (`styles-source.css`,
  `visual-harness/vars.css`, vendored theme vars); name any uncovered family and try one.
- Emoji pin: hash mismatch, truncated download, concurrent first-run (two shots at once writing the cache),
  offline — strict and non-strict.
- Licences: every vendored file has its licence text and provenance; nothing proprietary; sizes as claimed.
- One full `DSE_SHOTS_STRICT=1 npm run shots` + `npm run freeze` on your clone: expect rc 0, 656 PNGs,
  `freeze OK (320/320 …)`, all 656 hashes equal to `gh323-r2c-shots.sha256` (compare with `LC_ALL=C sort`).
  (About 700 s: detached + poll the rc file.) Strict needs an Obsidian asar ≥ 1.15.0 under `$HOME/.config/obsidian`
  for the host-copy pin (Scott's machine has one; r4's report says how CI provides it).

**B. Freeze checker**
- Baseline: prove the 280 old lines are byte-identical and exactly 40 were added; no duplicates.
- Try to make `npm run freeze` say OK when it should not: altered byte, missing file (both modes), empty shots
  dir, a baseline with CRLF / trailing spaces / duplicate names / a name with a path separator, an extra
  frozen-class PNG, zero-length PNG. Exit codes 0/1/2 as documented. Under `GITHUB_ACTIONS=true` too.

**C. Lifecycle**
- G-S52: is the new bound honest? Run `--only=G-S52` on the default pin with (i) the real bundle (pass), and
  (ii) r2a's control bundle with the product's scroll hold disabled
  (`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2a-investigate/bundle-nohold/`, via `DSE_LIFECYCLE_BUNDLE`) —
  it MUST fail, on the cell that checks the hold. Is there any growth size for which a broken hold would slip
  under `< 1` px / `≤ 1` px? Say whether the other cells (a)–(c), (e), (f) were touched.
- `t.ev`: a promise that never settles must still time out; a rejecting promise must still surface its error; a
  non-promise object result and a primitive result still come back by value; exceptions thrown synchronously
  still surface; the object group is released on every path. Probe with a scratch copy of the harness or a tiny
  scenario; do not trust reading alone.
- Pin + launcher: default mode takes nothing from `/usr/bin/obsidian` or `~/.config/obsidian` and writes
  nothing into the real `~/.config/obsidian` (check mtimes / a listing before and after one part-7 run); the
  offline-uncached path exits 2 with the command; a pin file naming a version that does not exist; a corrupt /
  truncated cached asar or installer (does it re-download, fail loudly, or run something else?); two runs
  starting at once on a cold cache.
- Flags: `--part=0/7`, `--part=8/7`, `--part=3/8`, `--part=x`, `--part 3/7`, `--only G-S1`, `--part` + `--only`,
  `--obsidian=bogus`, an unknown flag; each exit code and message. Does any OLD documented command now break
  (grep the dse-verify skill and the repo docs for `obsidian-lifecycle` invocations and try each form)?
- Drift guard: on a scratch copy, a scenario in no part / in two parts / a part id that is no scenario → exit 2
  for `--check-parts`, `--part`, `--only` and the bare full run.
- Run parts 4 and 5 once each on the default pin from your clone (the load-sensitive scenarios G-S61, G-S59,
  G-S91 live there): report pass/fail, seconds, loadavg.

**D. CI workflow — read every line, then prove the red paths on GitHub**
- Static: permissions, triggers, concurrency groups (can matrix cells or the three jobs cancel each other? can
  a push to develop be dropped?), timeouts (step below job; does a step timeout still reach the upload?), cache
  keys and save conditions (a partial download saved under an immutable key; fork pull requests, which get a
  read-only token and cannot save caches — does any step FAIL for a fork PR, e.g. a cache save or an artifact
  upload?), artifact names unique per matrix cell and attempt, `if:` conditions, what `lifecycle` reports when a
  cell fails / is cancelled / is skipped / times out, and whether a required `lifecycle` check could ever stay
  pending forever or pass without the cells having run. Is the `e2e` job byte-identical to develop's? Is
  anything left over from the probe commits (a probe branch name in `on.push.branches`, a hash-upload step)?
- Red paths, on throwaway branches `gh323-probe-red-*` = `REVIEW_SHA` + ONE probe-only commit that adds the
  branch to `on.push.branches` and plants the defect:
  1. one lifecycle scenario made to fail (edit an assertion in the probe commit) → that cell red, the other six
     still run to completion, `lifecycle` red, the failure artifact is uploaded and contains something useful
     (download it and say what is in it);
  2. a frozen print byte moved (e.g. a one-property print CSS change in `styles-source.css`) → `shots-freeze` red
     on the freeze step with the moved names listed, artifact with the mismatched PNGs + ready-to-paste lines,
     and NOTHING in the job rewrites the baseline;
  3. a scenario added to SCENARIOS but to no part → `test` red at the check-parts step AND every lifecycle cell
     red (exit 2) → `lifecycle` red;
  4. (if cheap) a vendored font file corrupted → `shots-freeze` red at the self-check, not at freeze.
  Wait with blocking foreground calls (≤ 9 minutes each). Report run ids and what each job did.
- Wall-clock of every job on your probe runs (they double as extra stability samples for the unbroken jobs).

**E. Scope and smallness**
- `git diff --stat 230514d0..REVIEW_SHA`: anything outside `visual-harness/`, `.github/`, `test/`, package files,
  docs? `main.js` / `styles.css` identical to develop's build (build both, compare sha256)?
- Would an open contributor PR conflict on rebase? (`gh pr list --state open --json number,files` is a read and
  is allowed; compare touched paths with this diff's paths.) Do not test the PRs' code; a later round does that.
- jest: which tests are skipped in CI versus locally and why (the reports show 4 skipped on the runner, 1
  locally); is any NEW test among the skipped ones, i.e. not actually running in CI?

## Output

Findings by severity (BLOCKER / HIGH / MEDIUM / LOW / INFO), each with file:line, the failure scenario, the
evidence (command + output or run id), and a prescribed fix. Separate section "Claims verified" with the numbers
you measured yourself. Verdict line: APPROVE / APPROVE WITH FIXES / REJECT.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r5-review.md`, opening with
an executive summary of at most 10 lines (verdict, counts by severity, the one-line statement of each BLOCKER /
HIGH, the probe branches you pushed). Final text: raw facts + paths.

Budget: this is a large review; aim for about 150 tool calls. If you are running long, finish A–D first and
say what of E you skipped.
