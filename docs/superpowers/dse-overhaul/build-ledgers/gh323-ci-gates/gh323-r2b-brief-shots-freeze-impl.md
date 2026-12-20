# gh323 r2b — implement: portable shots bytes, an in-repo freeze check, and a `shots-freeze` CI job

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger, and the executive summaries of `gh323-r1b-shots-freeze-survey.md` (read its §1, §3
and §5 in full — they are your map of `shoot.mjs`, the in-run gates and the font findings) and
`gh323-r1c-runner-probe.md`.

You work in the effort worktree's plugin, `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`,
branch `gh323-ci-gates` (cut at develop `230514d0`; `git -C <that path> fetch origin` and confirm
`origin/develop` is still `230514d0`; if it moved, do NOT rebase — report the new sha and carry on).
Commit after every coherent step (plain messages citing `(#323)`, no attribution trailers). Another worker
(r2a) is running single lifecycle scenarios from a scratch bundle; it does not write in the worktree. Do not
run lifecycle or e2e yourself.

## What is established (do not re-derive)

- `npm run shots` at `230514d0` is deterministic run to run on Scott's machine (656 PNGs, 656 identical; hash
  list `gh323-r1b-shots-run1.sha256` in the ledger dir) and on one GitHub runner (656/656; hash list
  `gh323-r1c-runner-run1.sha256`), but the two machines disagree: of the 280 baseline lines the runner matches 134.
- Cause (r1b §3, measured): Chromium's bundled fontconfig reads the HOST config. Subpixel `rgba` moves every
  screen-media text glyph; the choice of system fonts (DejaVu Sans via `system-ui`, `'Arial'` → Arimo /
  Liberation Sans, mono digits) moves the rest. With `FONTCONFIG_FILE` pointing at a small font set (DejaVu +
  Liberation + FreeFont + TLWG + Noto Color Emoji, distro conf.d rules, no user fonts, no `rgba`) r1b's
  4-element subset kept ALL of its baseline bytes on Scott's machine (experiment B: 0 of 124 files moved); the
  same set plus `rgba=rgb` reproduced the RUNNER's bytes exactly (experiment E: 124/124). r1b's configs and
  comparisons: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1b-survey/r1b-fc-*.conf`, `r1b-fcexp-*.cmp.txt`,
  `r1b-fontprobe-default.json` (which platform fonts each page really used).
- The freeze baseline exists only on Scott's machine: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/freeze-baseline.sha256`
  (280 lines) with `check-freeze.sh` beside it. READ ONLY — never edit either file.
- develop produces 320 frozen-class PNGs (`*--steel-print.png`, `*--steel-realprint.png`); 40 have no baseline line.

## Owner decisions for this round (ledger D3–D5)

- **D3 — make the bytes portable instead of rebaselining.** The harness supplies its OWN fontconfig (font files
  vendored in the repo + an explicit config), chosen so that Scott's existing 280 baseline hashes do not move.
  The rule from the task (verbatim): "do not rebaseline to make CI pass without saying exactly what changed and
  why." Target: ZERO of the 280 existing lines change. If you cannot reach that, STOP and report (see Stop rules).
- **D4 — the freeze check moves into the plugin repo** with a committed baseline, so CI and a Linux contributor
  run the same `npm run freeze`. The existing 280 lines are copied byte for byte; the 40 unbaselined frozen-class
  files are ADDED (a widening: additions only).
- **D5 — CI job `shots-freeze`**, its own job on `ubuntu-24.04`, running `npm run shots` in strict mode and then
  `npm run freeze`. No retries, no `continue-on-error`.

## Tasks, in order

### T1. Hermetic fonts for `shoot.mjs`

1. Add a harness-owned fontconfig: a directory (suggested `visual-harness/fonts/`) holding the font FILES and a
   `fonts.conf` that (a) lists ONLY that directory (no `/usr/share/fonts`, no `~/.fonts`, no `~/.local/share/fonts`,
   no system `conf.d` include), (b) sets rendering parameters explicitly (`antialias` true, `rgba` none, `hinting`
   / `hintstyle` / `lcdfilter` as Scott's machine resolves them today — measure with `fc-match -v` under his
   default config), (c) reproduces the family aliases the frozen pages depend on (`system-ui`, `sans-serif`,
   `serif`, `monospace`, `Arial`, `Helvetica`, and whatever else `r1b-fontprobe-default.json` shows being asked
   for) so each resolves to the same font FILE it resolves to on Scott's machine today, and (d) gives fontconfig a
   cache dir it can write (`<cachedir>` under the OS temp dir or `visual-harness/dist/`, never `$HOME`).
   `fonts.conf` needs an absolute `<dir>`: generate the effective config at run time into `visual-harness/dist/`
   (gitignored) from a template, or use fontconfig's `prefix="relative"` — your choice, but the committed file
   must contain no machine path.
2. Vendor the minimal set of font files that makes ALL 656 PNGs byte-identical to `gh323-r1b-shots-run1.sha256`
   on this machine (required: the 320 frozen-class files; strongly wanted: all 656). Take each file from a
   pinned upstream release (preferred) or copy it from this machine's packages; record for every file: family,
   version, source URL/package, sha256, licence — in a `visual-harness/fonts/README.md`, with the licence texts
   beside the fonts (DejaVu: Bitstream Vera / public-domain changes; Liberation: OFL 1.1; Arimo: Apache 2.0;
   Noto: OFL 1.1). No proprietary fonts. If the set exceeds about 6 MB in the repo, stop and report the size
   and what drives it (emoji fonts are the likely driver; say which pages need them) before committing it.
3. Make `shoot.mjs` launch its Chromium with that config (`FONTCONFIG_FILE`, and anything else needed such as
   `FONTCONFIG_PATH`/`XDG_CACHE_HOME`) on Linux — unconditionally, not opt-in: a contributor's plain
   `npm run shots` must be the portable one. Print one line at start naming the config and the number of font
   files (e.g. `shots fonts: harness fontconfig (N files, rgba none)`), and FAIL (non-zero) if a vendored file is
   missing or its sha256 differs from the README's/manifest's (a silently substituted font is exactly the
   failure this removes). On macOS/Windows (no fontconfig in Chromium) print that the bytes are not portable
   there and carry on. Do not change what `parity`, `obsidian-shots`, `docs-shots` or `shot-url` do.
4. PROVE locally: one full `npm run shots` (expect rc 0, 656 PNGs, roughly 700 s — longer than a tool call: start
   it detached with output to a unique log + an rc file written by the script, and poll THAT rc file), then
   hash every PNG and compare with `gh323-r1b-shots-run1.sha256`: report identical / different counts for all
   656 and for the 320 frozen-class files, and run a scratch COPY of `check-freeze.sh` + baseline: required
   `freeze OK (280/280 …)`. Then prove it is really hermetic: run a narrowed set (`--element=` for the four r1b
   used: statblock, skills, initiative, roll) under a HOSTILE host config — `FONTCONFIG_FILE` exported in the
   calling environment pointing at r1b's `r1b-fc-rgb.conf`, and separately `r1b-fc-nodejavu.conf` — and show the
   frozen-class bytes do not move (the harness's own config must win over the caller's environment).

### T2. Prove it on GitHub's runner (before building anything on top)

Reuse the throwaway branch `gh323-probe` and r1c's probe workflow (clone at
`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/dse`, file `.github/workflows/gh323-probe.yml`; its
steps hash every PNG and upload `probe-out/`). Build the probe branch as: your `gh323-ci-gates` HEAD + ONE extra
commit adding that probe workflow file (in the scratch clone: fetch your branch from the worktree path, check it
out as `gh323-probe`, add the file, commit; `git -C <clone> push --force origin gh323-probe`). This push is
authorized; nothing else is (no PR yet, no push of `gh323-ci-gates`). One shots run per job is enough now —
trim the probe to a single run plus `fc-match -v sans-serif | grep -E 'rgba|lcdfilter|hintstyle'` and
`ls /etc/fonts/conf.d` (this answers where the runner's subpixel setting came from). Wait with blocking
foreground calls (≤ 9 minutes each). Then download the artifact and report: runner frozen-class hashes versus
YOUR local hashes (required: 320/320 identical), versus the 280 baseline lines (required: 280/280), and all 656
versus local. Run the probe job TWICE (two separate runs = two runner VMs; `gh run rerun <id>` is fine for the
second) and report both.

### T3. In-repo freeze check

1. `visual-harness/freeze/baseline.sha256`: the 280 existing lines copied UNCHANGED from the machine-local
   baseline, plus the 40 unbaselined frozen-class lines from your T1 run, sorted as the existing file is sorted.
   Prove additions-only: `diff <(sort old) <(sort new)` shows only added lines, exactly 40, 0 duplicate names.
   Write the 40 names into your report.
2. `npm run freeze` → a small Node script (suggested `visual-harness/freeze/check.mjs`; no new dependencies)
   that checks `visual-harness/shots/` against the baseline and prints the same style of summary line the old
   script prints (`freeze OK (N/N …)` / `FREEZE VIOLATED (…)`, names of mismatches). Semantics:
   - a listed file whose bytes differ → FAIL (exit 1), names listed;
   - a listed file that is absent → FAIL in the default (full-run) mode, because the baseline and the fixtures
     are now versioned together; `--allow-missing` restores the old "not produced, not fatal" behaviour for
     narrowed `--element=` runs and says so in its summary line;
   - a produced frozen-class PNG with no baseline line → NOT a failure (unchanged, by design: new fixtures),
     but the summary line counts them and lists the names, and under GitHub Actions it also emits one
     `::warning::` line;
   - usage/environment problems (no shots dir, unreadable baseline, duplicate names in the baseline) → exit 2;
   - never writes the baseline. A separate explicit `--print-lines` (or similar) may print ready-to-paste
     `<sha256>  <name>` lines for mismatched / unbaselined files to stdout; it must not edit the file.
   Header comment: what the gate means, and "never edit the baseline to make a mismatch go away; a line that
   has to change needs the maintainer's explicit approval" (see dse-verify "Freeze semantics").
3. Unit-test the checker's decision logic in jest (pure function over name→hash maps: ok, mismatch, missing in
   both modes, unbaselined, duplicate names) following the repo's test conventions
   (`test/unit/...`; look at how other `visual-harness` helpers are tested).
4. Run it on your T1 shots: expected `freeze OK (320/320 …)`, exit 0. Then prove it can fail: flip one byte of a
   COPY of the shots dir (or point it at a copy with one file removed / one file altered) and show exit 1 and
   the named file, without touching the real shots dir or the baseline.

### T4. Strict mode for the in-run gates

r1b §1 lists the gates that pass with rc 0 when an input is missing. Add a strict switch (env
`DSE_SHOTS_STRICT=1`; off by default so today's local behaviour is unchanged) under which `npm run shots`
exits non-zero if the app.css source is anything but the pinned fetch or the pinned cache
(`installed-fallback`, `FETCH UNAVAILABLE`), or if any sweep prints `SKIPPED`. Leave the host-copy pin's
`PARTIAL` out of strict for now (the next round gives CI a pinned asar and then decides) — but print in the
strict summary that it was PARTIAL. One summary line at the end, e.g. `shots strict: OK (0 skipped gates)`.
Prove both directions on a narrowed run (strict OK normally; strict FAIL with the app.css cache moved aside
and the network blocked or the fetch URL env-overridden to an unreachable host — find the least invasive way,
and restore the cache afterwards).

### T5. The CI job

In `.github/workflows/plugin-ci.yml` add ONE job, id and name `shots-freeze`, modelled on the existing `e2e` job's
header (pinned `ubuntu-24.04`, `permissions: contents: read`, the same pull_request-only concurrency rule with
its own group prefix, job timeout 30, a step timeout below it). Steps: checkout, setup-node 24 + npm cache,
`npm ci`, the Playwright cache + `npx playwright install --with-deps chromium` steps (same cache key as the
`test` job), `npm run shots` with `DSE_SHOTS_STRICT=1`, `npm run freeze`, and on failure an artifact upload
(`shots-freeze-out-${{ github.run_attempt }}`, 14 days) of: the shots log, any `*--ERROR.png`, and for a freeze
failure the mismatched PNGs plus the ready-to-paste lines — NOT the whole 273 MB shots dir. Keep the comments
short and factual (why pinned image, why no retries, where the fonts come from, where the baseline lives). Do
not touch the `test` and `e2e` jobs. Cache `visual-harness/dist/obsidian-1.13.7.asar.gz` (the pinned app.css
source) with `actions/cache` keyed on the hash of `visual-harness/obsidian-app-css.pin.mjs` only if it is a
three-line addition; shots must still work on a cold cache.

Then rebuild the probe branch so the REAL workflow runs on it: `gh323-probe` = your `gh323-ci-gates` HEAD + ONE
probe-only commit that (a) removes `.github/workflows/gh323-probe.yml` if present and (b) adds `gh323-probe` to
`on.push.branches` in `plugin-ci.yml`. That probe-only commit lives ONLY on `gh323-probe` (made in the scratch
clone), never on `gh323-ci-gates`. Force-push `gh323-probe`. Run it twice (two VMs; `gh run rerun <id>` for the
second) and report per-job wall-clock for `shots-freeze`, the
`freeze OK (320/320 …)` line and the strict line from each run's log. The `e2e` and `test` jobs will run too;
report their conclusions and, if `e2e` is red, the failing test ids (it has a ~14 % flake record on runners;
do not chase it).

## Gates before you report (state the numbers you measured)

Expected at `230514d0` (dse-verify CURRENT): `npm run tsc` clean · `npm run lint` 0 errors (1 warning) ·
`npm run lint:review` 0 errors (42 warnings; a new warning from your files is acceptable only in
`visual-harness/`, say how many) · `npx jest` 15587 passed / 2 skipped on a fresh worktree, or 15588 / 1 once
shots has cached `visual-harness/dist/obsidian-app.css`, PLUS your new tests · `npm run shots` rc 0, 656 PNGs,
button host-leak 165 kinds / 990 comparisons, modal host-leak 46 / 276, capture clip OK 152 + 42 (r1b's
measurement at this sha) · `npm run freeze` 320/320 · `npm run parity` LAST: 0 GAPs, 0 undeclared WARNs,
exit 0. Run each through a script file that records its own rc; read the summary lines.

## Stop rules

- If T1 cannot make all 280 existing baseline lines hold on this machine after a bounded effort (about 6 full
  or narrowed attempts), STOP: report which names move, how many, and what font/config input you believe is
  responsible. Do not edit any baseline line.
- If T2 shows the runner differing from local on ANY frozen-class file, STOP after one diagnosis attempt and
  report names + counts + the `fc-match -v` evidence. Do not add tolerance, fuzz or retries.
- If the two runner VMs disagree with each other, STOP and report.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r2b-shots-freeze-impl.md` —
executive summary (≤10 lines): commits (shas), local 656/320/280 comparison numbers, runner comparison numbers
for each run id, vendored font set (files, bytes, licences), `shots-freeze` job wall-clock per run, gate numbers,
anything stopped. Then details, the 40 widened names, and artifact paths. Put your local hash list next to the
report as `gh323-r2b-shots-hermetic.sha256` and each runner list as `gh323-r2b-runner-<runid>.sha256`.
Final text: raw facts + paths. `Drive-by fixes:` / `Follow-ups:` listed separately.
