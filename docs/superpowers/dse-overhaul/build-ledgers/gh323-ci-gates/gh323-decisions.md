# gh323 decisions ledger (GitHub draw-steel-elements#323)

Effort: `gh323-ci-gates`. Worktree: `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates`
(dse submodule branch `gh323-ci-gates`, cut at develop `230514d0`).
Issue: https://github.com/SteelCompendium/draw-steel-elements/issues/323 (filed by the owner 2026-12-19;
related #199 lifecycle pin, #187, #126). Tracker for this effort is GitHub issues, not Linear.

## Rulings (verbatim, dated)

### 2026-12-19 — task from the dispatcher (relaying Scott's goal; not a Scott comment on the issue)

> Goal (Scott's words: "I want the lifecycle, shots and freeze in CI"; "I want any contributors to these
> repos to be able to (and required to) run the full suite"): Plugin CI must run the three gates that are
> maintainer-only today, on every pull_request and on pushes to develop/main, and a contributor must be
> able to run each locally from documented commands:
> 1. lifecycle: `npm run obsidian-lifecycle` (real Obsidian, 64 scenarios)
> 2. shots: `npm run shots` (with its host-leak / capture-clip checks)
> 3. freeze: the byte-level freeze check as the dse-verify skill defines it
> Today CI runs tsc, lint, lint:review, jest, build, parity and the full e2e.

> What is already known:
> - develop is at 230514d0 and lifecycle is 64/64 there on Obsidian 1.16.1 (SC-719 / issue #287 just
>   landed; ledger in workspace docs/superpowers/dse-overhaul/build-ledgers/sc719-gs112-crlf-hover/).
> - Lifecycle part runtimes locally: 183 / 324 / 403 / 294 / 391 / 292 / 203 s, about 35 min serial,
>   seven `--only=` parts (ids in the skill). A matrix of parallel jobs is the obvious shape; check that
>   the part lists cannot silently drift from the SCENARIOS list (a scenario in no part must fail CI, not
>   be skipped).
> - Lifecycle host needs: Xvfb, an Obsidian binary (`/usr/bin/obsidian` or `DSE_LIFECYCLE_BIN`), at least
>   one `~/.config/obsidian/obsidian-<x.y.z>.asar`; `DSE_LIFECYCLE_ASAR=<x.y.z>` pins the version; no
>   network use by the harness. It currently runs whatever is newest on the machine; e2e pins 1.14.4
>   through wdio-obsidian-service / obsidian-launcher with a cached download (see the e2e job). CI needs a
>   pinned, cached, reproducible Obsidian for lifecycle; reuse the e2e download machinery if it can supply
>   binary + asar. Decide the pinned version with evidence: lifecycle is measured green only on 1.16.1
>   (part 7 also on 1.15.1). The pin must live in the repo so a contributor gets the same version locally.
> - On 1.16+, G-S112 cannot see whether the 1.13–1.15 hover path still works; a part-7 run pinned to
>   1.15.1 can. Consider adding that as one extra matrix cell and say what it costs.
> - shots uses a cached copy of Obsidian's app.css (`npm run host-css`); find out what it needs in CI
>   (network? committed baseline?) and whether results are deterministic on GitHub's runner versus Scott's
>   machine (fonts, GPU). If freeze or shots baselines are machine-dependent, that is the main finding:
>   report it with measurements before forcing anything green, and do not rebaseline to make CI pass
>   without saying exactly what changed and why.
> - Known flake notes: lifecycle G-S91 can fail on a loaded host from timing alone (see skill); e2e
>   INIT-W10 (SC-654). CI has no retries by policy; do not add a blanket retry. If a gate is not stable
>   enough on GitHub runners to be required, say so with numbers (run it several times) rather than
>   hiding it.

> Deliverables:
> - The workflow changes, proven by green runs on GitHub for the PR/branch (several runs for stability),
>   with wall-clock per job.
> - CONTRIBUTING.md "Run these checks" table and the relevant docs updated so a contributor on Linux can
>   run all three locally (what to install, how the pinned Obsidian is fetched), and what a macOS/Windows
>   contributor does.
> - dse-verify skill + handoff updated in the workspace. Docs are part of done; nothing in machine-local
>   memory.
> - The exact names of the CI jobs/checks that should later be made required on develop and main.

> Constraints:
> - Work in an isolated worktree (`just wt-new <name>` via devbox); never edit the shared main checkout.
> - DSE integration branch is develop; main is released code only. Never create a tag or release.
> - Do NOT change repository settings (branch protection, rulesets, required checks, Actions settings);
>   that step is not yours. Do not weaken or delete scenarios/baselines to get green.
> - No Claude/AI attribution or co-author trailers in commits, PR text or issue comments.
> - Nine contributor PRs are open against develop; keep the workflow change small enough that they only
>   need a rebase, and note if any will go red from the new gates for reasons that are not their fault.
> - You may land on develop when reviewed and green (via the land-stack flow); say plainly in your report
>   whether you landed.

> Report: what was added, the pinned Obsidian version and why, per-job timings and stability numbers,
> anything machine-dependent, required-check names, what a contributor must install, whether landed, and
> what was not verified.

### 2026-12-20 — Scott's answer to the #323 ask (given in session, relayed verbatim by the dispatcher)

> "lets go with option B."

Dispatcher's instructions with it (verbatim):

> Land everything on PR #326 except the two lifecycle CI jobs (the `lifecycle-part` matrix and the `lifecycle`
> aggregate). Keep the pinned-Obsidian lifecycle runner, the parts + drift guard, shots, freeze and the docs, so
> contributors can run lifecycle locally from day one.
> Do, in order:
> 1. The small workflow commit that removes the lifecycle jobs from plugin-ci.yml (keep whatever makes re-adding
>    them a small diff; note in the issue/docs how to add them back).
> 2. Fix the docs round you flagged: the real stability tally (28 runs / 6 red, the four scenarios and their
>    issues #331, #254, #237, #332), the chosen landing shape (B), and "lifecycle is not a CI job yet" in
>    CONTRIBUTING and the dse-verify skill / handoff.
> 3. Rebase on current origin/develop, get test + e2e + shots-freeze green on the PR, then land on develop via the
>    land-stack flow, and push the workspace docs + pointer bump.
> 4. Post the outcome on #323 (no AI attribution). Leave #323 open or file a follow-up for "add lifecycle jobs to
>    CI once #331/#254/#237/#332 are fixed", whichever you judge cleaner; say which.
> Unchanged constraints: no repository settings, no tag or release, no AI attribution or co-author trailers.
> Other work is in flight on develop at the same time: I am merging contributor PRs (#313–#322, #327–#329) into
> develop while you work, so expect develop to move; rebase rather than merge, and tell me if a conflict is not
> trivial. Separate agents will be started on the four flake issues only AFTER you report landed, so say clearly
> when develop has your commit and give its sha.
> Report: landed sha on develop, workspace sha, CI run result on develop, and anything left.

This supersedes the "landing is the dispatcher's move" default for this effort: the dispatcher assigned the
landing to the owner.

## Facts established by the owner at start (2026-12-19)

- No existing issue covered this; #323 filed. #199 ("lifecycle runs whatever Obsidian is installed, not the
  pinned 1.14.4") is the nearest and is resolved by this work if lifecycle gets a repo pin.
- The freeze check is NOT in the plugin repo: `check-freeze.sh` and `freeze-baseline.sha256` (280 lines,
  `*--steel-print.png` + `*--steel-realprint.png`) live in the workspace main checkout's gitignored
  `.superpowers/sdd/`. PROJECT.md footgun 6 already says the baseline is machine-local ("screenshot bytes
  are not portable across machines"). CI and contributors cannot run freeze until something is in the repo.
- Local caches on this machine: `~/.config/obsidian/obsidian-{1.15.1,1.16.1}.asar`;
  `~/.cache/dse-e2e-obsidian` holds installer + asar 1.14.4 only (launcher layout
  `obsidian-installer/linux-x64/Obsidian-<v>/obsidian`, `obsidian-app/obsidian-<v>.asar`).
- Open PRs against develop (9): #313 #314 (hunkyukang), #315 #316 #318 #319 #320 #321 #322 (LegendaryGatz);
  none touches `.github/`, `package.json`, `visual-harness/` or `CONTRIBUTING.md`.

## Owner decisions

(appended as made)

- **D1 (2026-12-19): the lifecycle pin is Obsidian app 1.15.1 + installer 1.15.1 (Electron 43.8.9), NOT 1.16.1.**
  Evidence (r1a): 1.16.1 is an Insiders (beta) build — `desktop-releases.json` says `latestVersion` 1.15.1,
  `beta.latestVersion` 1.16.1; the 1.16.1 asar has no public asset; `obsidian-launcher download app -v 1.16.1`
  exits 1 "Obsidian Insiders account is required". CI on fork PRs gets no secrets and a contributor would need a
  paid account, so 1.16.1 cannot be "the same version for everyone". 1.15.1 is the newest public release, its
  launcher asar is byte-identical to Scott's self-updated 1.15.1 (sha256 `42bf7f34…b2eb`), part 7 is 3/3 on it.
  Not 1.14.4 (e2e's pin): older than what users run, only part 1 measured. e2e's pin stays 1.14.4 (moving it
  needs its own full e2e measurement; out of scope). CONDITION: a full 64/64 on launcher 1.15.1/1.15.1 — the
  owner's local run `F1151p1..p7` (logs `scratchpad/gh323-r1a-survey/r1a-life-F1151p*.log`) and the GitHub runs.
  Consequence to report: the 1.16 hover slice of G-S112 is then covered in CI only by jest's slice model; a 1.16
  cell cannot run in CI until 1.16 is public. Scott's local default changes unless `--obsidian=installed` exists.
- **D2 (2026-12-19): part table in the harness, `--part=N/T`, `checkParts()` on every run, `--check-parts` step
  in the `test` job; matrix `part: [1..7]` with no scenario ids in YAML** (r1a §4). Pins in one repo file read
  by CI and by the harness; local default auto-downloads through obsidian-launcher into the e2e cache dir.

- **D3 (2026-12-19): freeze in CI by making the shots bytes PORTABLE, not by rebaselining.** r1b found the cause
  of the machine dependence: Chromium's bundled fontconfig reads the host config — subpixel `rgba` (the runner
  resolves rgb, Scott's machine none) and the choice of system fonts. Experiment B (small font set, no rgba) kept
  Scott's baseline bytes (0 of 124 moved); experiment E (same + `rgba=rgb`) reproduced the runner's bytes on
  Scott's machine (124/124). So `shoot.mjs` gets its own fontconfig with vendored fonts and explicit settings,
  chosen so that 0 of the 280 existing baseline lines change. Rejected: (a) a runner-generated baseline
  (contributors and Scott could not reproduce it), (b) base-vs-head in one job (+9 min per run, a sanction file
  mechanism, and it stops being "the freeze check as the skill defines it"; kept as the fallback if D3 fails),
  (c) Docker. If D3 cannot hold all 280 lines on both machines, STOP and take it to Scott — no rebaseline.
- **D4 (2026-12-19): the freeze check and its baseline move into the plugin repo** (`npm run freeze`,
  `visual-harness/freeze/baseline.sha256`): the 280 existing lines byte for byte + the 40 unbaselined frozen-class
  files as a widening (additions only, which the skill allows without sanction). Tightening: in a full run a
  baseline line with no produced file FAILS (`--allow-missing` for narrowed runs). Unbaselined frozen-class files
  stay non-fatal (by design: new fixtures) but are counted and warned. CONSEQUENCE FOR SCOTT'S FLOW (to state in
  the report and update in dse-verify + PROJECT.md §7): a sanctioned rebaseline becomes a commit to that file in
  the plugin repo instead of the dispatcher editing the machine-local file; his explicit sanction is still
  required before any existing line changes. The machine-local `check-freeze.sh` + baseline become legacy.
- **D5 (2026-12-19): CI shape.** Jobs: `shots-freeze` (shots in strict mode, then freeze; one job because the
  PNGs are 273 MB), `lifecycle-part` matrix 1..7 plus an aggregate job `lifecycle` (`needs` the matrix,
  `if: always()`, fails unless every cell succeeded) so that ONE stable check name can be required and the
  number of parts can change later without orphaning a required check. Required-check names to hand over:
  `test`, `e2e`, `lifecycle`, `shots-freeze`. Strict shots (`DSE_SHOTS_STRICT=1`) fails on skipped sweeps /
  app.css fallback; host-copy `PARTIAL` is decided in the lifecycle round (CI can place the pinned 1.15.1 asar).

- **D6 (2026-12-19): emoji stay drawn in the review shots; the 11 MB Noto Color Emoji font is NOT committed but
  fetched pinned by sha256 into `visual-harness/dist/`** (same pattern as the app.css pin). r2b's hermetic set had
  no emoji font, so 10 non-frozen `featureblock*--steel-dark/light.png` drew ⭐ / ❇ as missing-glyph boxes on
  every machine. Rejected: accept the boxes (these are the shots visual work is reviewed from), vendor 11 MB,
  subset (a new emoji in a fixture would silently box), host pass-through (non-portable). Strict mode fails when
  the font is unavailable; default mode warns. Strict also accepts `installed-pinned` (hash-verified app.css).

## Round log

(appended as dispatched)
- r1a (reviewer a248091758ef176b7): lifecycle-in-CI survey, brief `gh323-r1a-brief-lifecycle-survey.md`,
  report `gh323-r1a-lifecycle-survey.md`. Dispatched 2026-12-19. Read + measure only.
- r1b (reviewer a855b627bbd9ef944): shots + freeze survey, brief `gh323-r1b-brief-shots-freeze-survey.md`,
  report `gh323-r1b-shots-freeze-survey.md` + two hash lists. Dispatched 2026-12-19. Read + measure only.
- r1c (implementer a9c47874fefd84dbc): GitHub-runner shots probe on throwaway branch `gh323-probe` (own scratch
  clone, a probe workflow triggered by push to that branch only; no PR). Brief `gh323-r1c-brief-runner-probe.md`,
  report `gh323-r1c-runner-probe.md`. Dispatched 2026-12-19. OWNER DECISION: pushing a throwaway branch to origin
  is within the task ("proven by green runs on GitHub for the PR/branch"); the branch is deleted at the end.
- chore (a408a66551d843449) DONE: of the last 60 Plugin CI runs (2026-12-14..19; 57 completed, 2 action_required,
  1 in progress), 8 failed, ALL in the `e2e` job, none in `test`. Failing ids per run: 50107678663 SYNC-E10,E11
  (PR #321) · 50094165514 SYNC-G03 (PR #318) · 49805015820 AUTH-K21, SET-X03, SET-X04 (PR #314; coverage 562/564)
  · 49715243934 COND-C04 (PR branch fix/non-latin-condition-slug-114; next sha green — may be a real failure of
  that PR) · 49623960350 NEGO-R08 (push develop) · 49623749414 CENSUS-35..41 (push develop) · 49623707420 CTR-W12
  (push develop) · 49385888061 SET-X03, SET-X04 (PR). No same-sha rerun exists for any, so "flake" is inferred
  from unrelated test ids, not proven. Logs: scratchpad `gh323-chore-cifail/`. This is the EXISTING e2e check's
  record on GitHub runners: 8 red of 57 (14%), at most 1 plausibly caused by the PR under test.
- r1a DONE: report `gh323-r1a-lifecycle-survey.md`. Launcher supplies binary + asar (17 s, 365 MB, no token;
  always pass `-i`, the CLI default installer is the EARLIEST, 1.5.8). Local part runs on launcher files, private
  HOME: part 7 on 1.15.1 3/3 200 s; part 7 on launcher bin + Scott's 1.16.1 asar 3/3 200 s; part 1 on e2e-cache
  1.14.4 21/21 179 s. Scott's `/usr/bin/obsidian` is installer 1.1.16 = Electron 21 / Chrome 106: every earlier
  local lifecycle number was measured on Chrome 106; CI will run Chrome 150. Unverified on GitHub: launcher
  `chrome-sandbox` is not setuid, ubuntu-24.04 AppArmor userns restriction → expect to need `--no-sandbox`.
- owner run (background by637urnu): full seven parts on launcher 1.15.1/1.15.1 under the host lock, started 2026-12-19.
- r1c DONE: report `gh323-r1c-runner-probe.md`, run 50524097825 (branch `gh323-probe` @ `d34414b2`, left on origin,
  to be deleted at the end). **MAIN FINDING: the frozen bytes are machine-dependent.** Runner (ubuntu-24.04 image
  20261129.29.1, Playwright 1.61.1 / chromium-1228, 4 cores): 656 PNGs, run 1 == run 2 on one VM (identical hash
  lists), both rc 0, 550 s and 554 s per run, job 20m08s. Frozen class on the runner = 320 PNGs vs the 280-line
  baseline: 134 identical (9 print, 125 realprint), 146 different (131 print, 15 realprint: `montage*`,
  `negotiation*`, `roll`), 0 missing, 40 produced-but-unbaselined (20 fixtures added since the baseline was last
  widened: `prose*`, `initiative-*`, `*-provenance`, `*-narrow`). Pixel diffs are anti-aliasing-level, equal
  dimensions. Fonts: local `Arial` → Arimo (Ubuntu 22.04, 526 fonts); runner `Arial` → Liberation Sans (90 fonts).
  Same Chromium build on both. Cross-VM identity on GitHub: NOT measured (one run). In-run gates on the runner:
  28 OK lines, 0 FAIL; `host-copy pin PARTIAL` (no installed Obsidian) — rc 0. Shots fetches app.css (1.13.7,
  pinned by sha256) from the network itself on a cold checkout.
- owner run DONE (2026-12-19, load 1.3–2.8, host lock): full seven parts on launcher installer 1.15.1 (Electron
  43.8.9 / Chrome 150) + asar 1.15.1, develop `230514d0` bundle: **62/64**. Parts 1,2,5,6,7 green (178 / 301 / 372
  / 289 / 199 s). Part 3 8/9 (377 s): `G-S52 FAIL: (d) the host's scrollTop did not take the growth above the
  viewport: 7510 -> 7620, embed 3190 -> 3299 px`. Part 4 3/4 (259 s): `G-S62 FAIL: (a) + in a callout:
  Runtime.evaluate: Promise was collected | (c) the callout's own controls: Runtime.evaluate: Promise was
  collected`. Logs `scratchpad/gh323-r1a-survey/r1a-life-F1151p{1..7}.log`. So D1's condition is NOT met yet.
- r2a (reviewer a0e4e4574e047fa1d): investigate G-S52 / G-S62 on Electron 43 vs 21 vs the e2e cache's installer
  (deterministic or flaky; product or harness; prescribed fix). Brief `gh323-r2a-brief-electron43-reds.md`, report
  `gh323-r2a-electron43-reds.md`. Dispatched 2026-12-19. Read + measure only.
- r1b DONE: report `gh323-r1b-shots-freeze-survey.md` + `gh323-r1b-shots-run{1,2}.sha256`. Local shots 707 s / 703 s,
  rc 0, 656 PNGs, 656/656 identical run to run; scratch copy of check-freeze `280/280`. Cause of machine
  dependence = host fontconfig (rgba + font choice), see D3. Gates that pass rc 0 with an input missing:
  host-copy pin `PARTIAL` (no asar ≥ 1.15.0), app.css `installed-fallback` / sweeps `SKIPPED` offline with no
  cache, freeze ignoring missing + unbaselined files. Only network fetch: `obsidian-1.13.7.asar.gz` (8.8 MB,
  sha256-pinned) from the obsidian-releases GitHub release. Today's in-run numbers at `230514d0`: button host-leak
  165 kinds / 990, modal host-leak 46 / 276, capture clip 152 + 42 (the skill's 163/978, 40/240, 592 are stale).
  Follow-ups it listed: stale `visual-harness/README.md` statements; `shoot.mjs:51` builds `file://C:\…` on
  Windows; pin the host-copy check to an exact Obsidian version.
- r2b (implementer af1ee492d60c0fb01): hermetic fontconfig for shots, in-repo `npm run freeze` + baseline (280 + 40),
  `DSE_SHOTS_STRICT`, CI job `shots-freeze`; proves on `gh323-probe` (two VMs). Brief
  `gh323-r2b-brief-shots-freeze-impl.md`, report `gh323-r2b-shots-freeze-impl.md`. Dispatched 2026-12-19.
- r2a DONE: report `gh323-r2a-electron43-reds.md`. BOTH reds are harness problems, not product bugs.
  G-S52 (d): deterministic on Chrome 150 (A launcher 1.15.1 0/3, C e2e-cache 1.14.4 binary 0/2 — the e2e installer
  is ALSO Chrome 150 — B Electron 21 2/2). Cause: integer scrollTop compared with ROUNDED heights; real growth
  109.546875 px; Chrome 106 lands Δ109, Chrome 150 Δ110; the reader's reference line moves 0.45 px. The product
  hold is still needed (control bundle with `holdEmbedsOf` disabled fails on both engines). Fix: unrounded
  heights, `|Δscroll − growth| < 1`, reference `≤ 1` px. G-S62: flaky on Electron 43 only (A 3/8 pass), CDP
  `Promise was collected` in `t.ev` (`openLP` setViewState), product cells pass whenever setup survives. Fix:
  per-call `objectGroup` + `Runtime.awaitPromise` (not a retry). With both: part 3 9/9 (376 s), part 4 4/4 (289 s),
  G-S62 8/8 on A. OWNER RULING: accept both fixes. The G-S52 change replaces an exact-integer equality that was
  only true by rounding on Chrome 106 with a sub-pixel bound; it still fails without the product's hold. To be
  stated plainly in the report (it is the one assertion this effort relaxes).
- Follow-up rulings (r1a/r1b/r2a): FILED #324 (lifecycle FAIL screenshot taken after cleanup). FILED #325 (e2e
  on runners 8/57 red; out of scope here, cited as out-of-scope in briefs). FOLD into the docs round: skill +
  `visual-harness/README.md` say lifecycle's history was measured on Chrome 106 and that README's stale freeze
  statements are fixed; skill CURRENT gets today's shots counts. DROP: `resolveXvfb()` running `devbox install`
  (only when Xvfb is missing; runner has it). DEFER to the end, as a comment on #199: e2e's pin (1.14.4) and
  lifecycle's pin (1.15.1) stay separate. Windows `file://C:\` in `shoot.mjs:51`: fold into the docs wording
  ("shots is not supported on Windows"), no code change here.
- r3 (implementer a59bf4aed9ee3bc6c): lifecycle implementation in its own clone
  `scratchpad/gh323-r3-impl/dse`, branch `gh323-lifecycle`, probes on `gh323-probe-lifecycle`. Brief
  `gh323-r3-brief-lifecycle-impl.md`, report `gh323-r3-lifecycle-impl.md`. Dispatched 2026-12-19.
- r2b DONE_WITH_CONCERNS: report `gh323-r2b-shots-freeze-impl.md`; 8 commits `230514d0..efade940` on `gh323-ci-gates`
  (not pushed). Hermetic fontconfig, 12 vendored files, 5,511,752 B (DejaVu Sans / Sans Mono / Serif + Liberation
  Sans / Serif, from the Ubuntu packages). LOCAL strict shots rc 0, 692 s, 656 PNGs: frozen 320/320 == r1b run 1,
  old check-freeze copy `280/280`, `npm run freeze` `320/320`; all-656: 646 identical, 10 differ (featureblock
  dark/light, emoji → D6). RUNNER run 50538586831 attempt 2: 656/656 == local, frozen 320/320, 280/280 old lines;
  attempt 1 (other VM) `freeze OK (320/320)` by log only (artifact lost). Runner's rgb came from
  `/etc/fonts/conf.d/10-sub-pixel-rgb.conf`. Real workflow on `gh323-probe` run 50541697177 attempts 1+2 all green:
  `shots-freeze` 11m19s / 10m08s, `test` 4m12s / 5m38s, `e2e` 9m28s / 11m05s. Baseline: 280 old lines unchanged +
  40 added (names in `gh323-r2b-baseline-additions.names`). NOTE: r2b's first proof was vacuous (an XML comment
  with `--` made fontconfig reject the file and fall back to the host silently); fixed, with a start-up self-check
  that the browser really resolves the vendored fonts — the reviewer must attack exactly this.
  Gates: tsc clean, lint 0/1, lint:review 0/42, jest 15609 / 1 skipped (21 new), host-leak 165/990, modal 46/276,
  clip 152+42, parity 0 GAPs.
- r2c (implementer, fresh): emoji pinned fetch + strict accepts `installed-pinned` + cache step + README; brief
  `gh323-r2c-brief-emoji-font.md`, report `gh323-r2c-emoji-font.md`. Dispatched 2026-12-19.
- r3 DONE: report `gh323-r3-lifecycle-impl.md`; 5 commits on `gh323-lifecycle` in clone `scratchpad/gh323-r3-impl/dse`
  (`8c22205b` G-S52, `b88e16e6` t.ev, `3105eec1` pin + launcher + parts + flags + jest, `1cb324eb` CI, `67e8c212`
  README). LOCAL default path (launcher 1.15.1/1.15.1), host lock, load 0.1–2.7: 64/64 — 21/16/9/4/7/4/3 in
  197 / 320 / 376 / 289 / 373 / 289 / 201 s; `--obsidian=installed` part 7 (Electron 21 + 1.16.1 asar) 3/3 204 s.
  Drift guard proven (dummy id, removed id, duplicate, unknown id, empty part, `--part 3/7`, `--part=3/8`,
  `--part`+`--only` → exit 2). GITHUB run 50541906688 on `gh323-probe-lifecycle` @ `7ca04eb4`, 3 attempts (1 cold,
  2 cache hits): 21/21 cell-runs green + `lifecycle` aggregate + `test` + `e2e` (1017/1030, 0 failed, 564/564) each
  time. Job minutes per cell (attempts 1/2/3): p1 4.2/4.1/3.8 · p2 6.4/6.1/6.2 · p3 7.7/7.5/7.3 · p4 6.0/6.1/5.6 ·
  p5 7.6/7.3/7.0 · p6 5.9/6.2/5.9 · p7 4.8/4.7/4.5. Gates: tsc clean, lint 0/1, lint:review 0/42, jest 15596 / 4
  skipped (11 new). NOT verified by r3: that `--no-sandbox` is needed; the aggregate going red; the failure
  artifact upload. → review round probes these with a deliberately red cell on a probe branch.
- Follow-up rulings (r3): FOLD into r4 — cache save from part 1 only; declare `obsidian-launcher` as a direct
  devDependency. ACCEPT — unknown flags are now a usage error. Already filed — FAIL screenshot timing (#324).
- r4 brief written (`gh323-r4-brief-integrate.md`): integrate r3 onto `gh323-ci-gates`, the two folds above, the
  host-copy pin really running in CI (pinned 1.15.1 asar placed for the shots job; strict fails on PARTIAL),
  full local battery, push `gh323-ci-gates` (no PR — the owner opens the draft PR). Waits for r2c to finish.
- r2c DONE: report `gh323-r2c-emoji-font.md`; commits `efade940..1589482a` (`2f6ac54d` emoji pinned fetch + strict
  sources + tests, `70838031` CI cache step, `1589482a` README) on `gh323-ci-gates`, not pushed. Pin: noto-emoji tag
  v2.047, raw.githubusercontent URL, sha256 `39ee3c58…1817`, 10,643,852 B, OFL 1.1 (not byte-identical to the
  installed Ubuntu file; chosen because it draws the same pixels). LOCAL strict shots rc 0, 689 s, 656 PNGs:
  **656/656 identical to the pre-change bytes (r1b run 1)**, frozen 320/320, `npm run freeze` 320/320. Unavailable
  path: default warns rc 0, strict rc 1 naming `npm run emoji-font`. RUNNER run 50546387531 on `gh323-probe` @
  `80c0948b`, two attempts on different VMs, all jobs green, **656/656 == local on both**, frozen 320/320:
  `shots-freeze` 9m55s (cold cache) / 11m30s (hit), `test` 5m21s / 5m31s, `e2e` 11m20s / 8m33s (1017/1030, 0
  failed). Gates: tsc clean, lint 0/1, lint:review 0/42, jest 15619 / 1 skipped, host-leak 165/990, modal 46/276,
  clip 152+42, parity 0 GAPs / 24 declared. Owner eyeballed `gh323-r2c-featureblock-steel-dark-after.png`: the
  star (yellow), sparkle (green) and cyclone (blue) icons draw. Hash lists must be compared with `LC_ALL=C sort`.
- Follow-up rulings (r2c): ACCEPT + document — the emoji pin is a tag URL guarded only by sha256, and a
  raw.githubusercontent outage on a cold cache turns strict CI red (same exposure as the app.css fetch; both are
  cached by `actions/cache`). DROP — parity / docs-shots / shot-url still read host fonts (not byte-gated).
- r4 (implementer, fresh): dispatched 2026-12-19 on brief `gh323-r4-brief-integrate.md`.
- r4 DONE: report `gh323-r4-integrate.md`. `gh323-ci-gates` pushed to origin at `b2905b84` (19 commits on `230514d0`:
  r2b+r2c's 11, r3's 5 cherry-picked `a09a377a` `6ebd63ff` `698d3cfb` `9fcd3457` `c73a41da`, folds `0cf25245` cache
  save from part 1 only, `b3cc74e7` obsidian-launcher 3.3.0 direct devDependency (one line each in package.json and
  the lockfile), `b2905b84` shots-freeze fetches the pinned app asar + strict fails on host-copy PARTIAL). `e2e` job
  byte-identical; baseline no removed lines. LOCAL battery at HEAD: tsc clean · lint 0/1 · lint:review 0/42 · jest
  15630 passed / 1 skipped · lifecycle 64/64 (21/16/9/4/7/4/3; 179 / 301 / 376 / 289 / 373 / 289 / 201 s; load
  1.3–4.5) · strict shots rc 0, 735 s, 656 PNGs, host-leak 165/990, modal 46/276, clip 152+42, `host-copy pin OK`
  against Obsidian 1.15.1 · freeze 320/320 · 656 hashes == r2c's · parity 0 GAPs / 24 declared. `main.js`
  `a1ded33f…b3af` and `styles.css` `0e8d6e3c…d536` identical to a clean `230514d0` build (so e2e carries locally; CI
  runs it). Untested on GitHub before the PR: the asar-fetch step, the part-1-only cache save. Follow-up ruling:
  FOLD (fix round) — cache the 25 MB asar in shots-freeze only if it is a trivial reuse of the lifecycle cache
  key; otherwise DROP (3 s download).
- OWNER: opened draft PR #326 (`gh323-ci-gates` → develop) with body `gh323-pr-body-draft.md`; stability script
  (background bhm3vpmty) records 3 attempts of the PR run at `b2905b84` into `scratchpad/ci-gates-owner/stab-b2905b84/`.
- r5a (reviewer ae2e395cd11ff1ed9): review A (fonts/shots), B (freeze), E (scope), red-path probes 2 + 4; report
  `gh323-r5a-review.md`. r5b (reviewer a7df89ba769d42b85): review C (lifecycle), D (workflow), red-path probes
  1 + 3; report `gh323-r5b-review.md`. Brief `gh323-r5-brief-review.md`, REVIEW_SHA `b2905b84`. Probe branches
  `gh323-probe-red-a-*` / `gh323-probe-red-b-*`.
- r6 (implementer a7c2c86152b05f19d): docs round, brief `gh323-r6-brief-docs.md`, report `gh323-r6-docs.md`.
  Commits in the worktree (plugin + superproject), not pushed.
- r6 DONE: report `gh323-r6-docs.md`. Plugin docs commits `547c3bae`, `68ec9824` on `gh323-ci-gates` (not pushed at
  that point); superproject worktree commit `ab298399` (dse-verify, PROJECT.md, HANDOFF, ledger copy). Owner read
  the CONTRIBUTING checks section word for word: accurate. Gates unchanged (jest 15630 / 1).
- r5b DONE: `gh323-r5b-review.md` — APPROVE WITH FIXES, 0 BLOCKER / 0 HIGH / 0 MEDIUM / 4 LOW / 11 INFO at `b2905b84`.
  r5a DONE: `gh323-r5a-review.md` — APPROVE WITH FIXES, 0 BLOCKER / 0 HIGH / 2 MEDIUM / 6 LOW / 8 INFO.
- **r5 rulings + what the reviews proved (2026-12-19/20):**
  - Red paths PROVEN on GitHub. (1) a failing scenario: run 50555779604 (`gh323-probe-red-b-1`) — only
    `lifecycle-part (7)` red, six other cells ran to completion green, `lifecycle` red, artifact
    `lifecycle-out-part7-1` uploaded (log + FAIL png). (3) a scenario in no part: run 50555807434
    (`gh323-probe-red-b-3`) — `test` red at the JEST step (`lifecycleParts.test.ts:102`; the `--check-parts` step
    was skipped), all seven cells exit 2 in about 1 min, `lifecycle` red. (2) a moved print byte: run 50557048634
    (`gh323-probe-red-a-2`) — `shots-freeze` red at "Freeze check", `FREEZE VIOLATED (40 checksum mismatches, 0
    missing)`, artifact with the 40 PNGs + `freeze-lines.txt`, baseline never written, 11m52s. (4) a corrupted
    vendored font: run 50557051891 (`gh323-probe-red-a-4`) — `shots-freeze` red in 1m09s at the font hash check;
    `test` red too (4 `hermeticFonts.test.ts` cases).
  - First PR run 50555484638 attempt 1 exercised the two never-run steps: asar fetch 24,715,194 B + `host-copy
    pin OK`; part 1 saved the cache, parts 2–7 skipped the save with no annotations.
  - r5b measured: G-S52 passes on the real bundle and fails on the no-hold bundle in cells (a),(b),(c),(d),(f);
    `t.ev` 19 expression kinds behave (never-settling promise still times out at 30 s; rejections/throws
    surface); strace: default mode touches neither `/usr/bin/obsidian` nor `~/.config/obsidian`, writes nothing
    under `/home`; parts 4, 5, 7 green locally (289 / 372 / 201 s).
  - r5a measured: full strict sweep rc 0, 693 s, 656 hashes identical to r2c/r4/r1b-run1 and both runner lists;
    baseline = 280 old lines byte-identical + 40 additions; hostile FONTCONFIG_* / user fontconfig / ~/.fonts
    leave bytes unchanged; `main.js`/`styles.css` identical to develop; none of the 9 open PRs touches a changed
    file.
  - FIX in r7: r5a M1 (host locale moves bytes: `tr_TR` uppercases i to İ), M2 (self-check can pass without the
    harness fontconfig → sentinel family), L1 (unlisted font file loads), L2 (`--allow-missing` on an empty dir
    says OK), L4 (pin bump comment), L5 (Playwright bump = rebaseline event, docs), L6 (strict on non-Linux;
    truthful summary line); r5b LOW 1 (repeated flag), LOW 2 (misleading cache warning), LOW 3 (start-up exit
    message names the binary + cache dir).
  - FILED: r5a L3 → #330 (stale PNGs in the shots dir can pass a local freeze). DROPPED: r5b LOW 4 (truncated
    cached asar; harmless while app == installer version — L4 comment records the constraint). INFO for the
    report to Scott: G-S91 re-runs an inconclusive timing trial up to twice inside the scenario (predates this
    branch).
- **stability (PR #326 run 50555484638 at `b2905b84`, whole-run attempts):** attempt 1 all green — test 6m47s,
  e2e 10m21s, shots-freeze 11m38s, lifecycle cells 3m52s / 5m49s / 7m23s / 5m56s / 7m23s / 6m17s / 4m24s.
  Attempt 2 all green — test 4m38s, e2e 9m03s, shots-freeze 11m08s, cells 3m15s / 5m17s / 6m41s / 5m09s / 6m33s /
  5m22s / 3m54s. Attempt 3 in progress at the time of writing (owner appends).
- r7 (implementer, fresh): fix round on brief `gh323-r7-brief-fix-round.md`, report `gh323-r7-fix-round.md`; pushes
  `gh323-ci-gates`. Dispatched 2026-12-20.
- stability, continued: PR run 50555484638 attempt 3 all green — test 4m22s, e2e 7m26s, shots-freeze 10m15s, cells
  3m26s / 5m21s / 6m44s / 5m21s / 6m59s / 5m16s / 3m54s. So at `b2905b84`: 3/3 whole-run attempts green on the
  pull_request event (33/33 jobs). (The owner's script exited 1 after attempt 3 only because its last shell test
  was false; all three attempt files were written. JSON in `scratchpad/ci-gates-owner/stab-b2905b84/`.)
- r7 DONE: report `gh323-r7-fix-round.md`. Plugin `gh323-ci-gates` pushed fast-forward `b2905b84..90442d73` (12 commits
  on the docs head `68ec9824`: M1 `f69beb3f`, M2 `5511c112`, L1 `e02124a5`, L2 `96542c4c`, L6 `745245d5`, LOW 1
  `d521a201`, LOW 3 `7a074ea1`, L4 `9aaaf5fe`, L5 `37646a9e`, README `ee738794`, LOW 2 `c15556b9`, docs `90442d73`).
  Superproject worktree commits `4b29d0c7` (dse-verify, HANDOFF), `259078ba` (ledger copy), not pushed. Gates at
  `90442d73`: tsc clean · lint 0/1 · lint:review 0/42 · jest 15636 / 1 skipped · check-parts ok (7 parts, 64) ·
  lifecycle part 1 21/21 178 s, part 7 3/3 200 s · strict shots rc 0, 707 s, 656 PNGs, host-copy pin OK, host-leak
  165/990, modal 46/276, clip 152+42 · freeze 320/320 · 656 hashes == r4's (no byte moved) · `main.js`/`styles.css`
  unchanged · parity 0 GAPs / 24 declared. Drive-by: the self-check page's quoting bug (a `Times New Roman` row
  answered by the default font, passing by accident) fixed in the M2 commit. PR #326 run for this head:
  50561713181.
- r9 (reviewer ae2e395cd11ff1ed9, resumed r5a): scoped re-review of `b2905b84..90442d73`; report `gh323-r9-rereview.md`.
- r8 (implementer a10a232ec6337c44e): contributor-PR impact — nine throwaway branches `gh323-probe-pr-<n>` = head +
  PR commit(s) + probe-only commit (push trigger, top-level `permissions: contents: read`, `test`/`e2e` off);
  brief `gh323-r8-brief-pr-impact.md`, report `gh323-r8-pr-impact.md`. OWNER DECISION: running the contributors'
  code on upstream push events is acceptable only with the read-only token guard; their code already ran in
  upstream Actions through their own pull_request runs.
- OWNER: stability script (background bh9zbsgfd) records 4 whole-run attempts of PR run 50561713181 at `90442d73`
  into `scratchpad/ci-gates-owner/stab-90442d73/`.
- r9 DONE: `gh323-r9-rereview.md` — **APPROVE** for `b2905b84..90442d73`. M1, M2, L1, L2, L6, LOW 1 CLOSED by
  re-running the reviewer's own reproductions; LOW 2, LOW 3, L4, L5 closed by reading. No new BLOCKER/HIGH/MEDIUM/LOW;
  3 INFO. jest in the reviewer's /tmp clone 15634 / 3 skipped (same 15637 total; the 2 extra skips are
  `token-coverage`, which needs a workspace beside the clone). PR run 50561713181 attempt 1 at `90442d73`: every
  job green — test 3m55, e2e 7m51, cells 3m18–6m48, shots-freeze 12m39; shots log shows the sentinel self-check
  line, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`,
  `freeze OK (320/320 …)`.
- INFO rulings (r9): I1 `TZ` still passes through to the browser — DROP for this effort (no current shot depends
  on it; a one-line `TZ: 'UTC'` in `HERMETIC_LOCALE_ENV` later, with a full sweep to prove no byte moves; named in
  the final report as not done). I2, I3 — no action.
- r8 DONE (first batch): report `gh323-r8-pr-impact.md`. Nine PRs (#313 #314 #315 #316 #318 #319 #320 #321 #322), each
  one commit, all cherry-picked cleanly onto `90442d73`; read-only token confirmed in the log. EIGHT fully green on
  the new gates at the first run. #315 (run 50562091053): `lifecycle-part (7)` red, `G-S115 FAIL: (g) hover rv card
  top: values [5,5], want [6,5]; unexpected Notice [... the block changed on disk first.]`, 2/3 ok → `lifecycle` red.
  NOT the PR's fault (#315 changes only the compendium trash/sync flow; G-S115 is counter saves from hover
  previews); a single re-run of that job was green (3/3, 3.7 min). This is the known G-S115 (g) flake (issue #237),
  now seen on a GitHub runner. Freeze: 9/9 runs `freeze OK (320/320 …)`, no warnings. Stability samples from this
  batch: `shots-freeze` 9 runs 0 red (9.8 / 11.4 / 13.5 min min/median/max); 63 first-attempt cell-runs, 1 red;
  cell minutes medians 4.2 / 6.2 / 7.4 / 5.9 / 7.5 / 6.1 / 4.5. Nine runs finished in 37 min wall including queueing.
  Branches to delete: `gh323-probe-pr-{313,314,315,316,318,319,320,321,322}`.
- r8b (same worker, resumed): PRs #327, #328, #329 were opened after the task's list; probing them the same way.
- stability at `90442d73` (PR run 50561713181, whole-run attempts on the pull_request event):
  attempt 1 all green — test 3m55s, e2e 7m51s, shots-freeze 12m39s, cells 3m18s / 5m17s / 6m29s / 5m22s / 6m48s / 5m20s / 3m39s.
  attempt 2 all green — test 4m52s, e2e 8m41s, shots-freeze 12m30s, cells 3m23s / 5m33s / 6m29s / 5m05s / 6m40s / 5m30s / 3m45s.
  attempt 3 all green — test 5m56s, e2e 10m19s, shots-freeze 10m55s, cells 3m28s / 5m26s / 6m56s / 5m12s / 6m36s / 5m16s / 3m54s.
  **attempt 4 RED** — `lifecycle-part (4)` failed (5m21s), `lifecycle` red; every other job green (test 4m42s, e2e
  7m51s, shots-freeze 9m35s). FAIL line: `G-S61 FAIL: (d) LP callouts of two counters, X upper then Y middle: the
  recorder's disk read was torn in 5 frames in a row, so its stale-frame check did not run (0 frame(s) of 150 …) |
  (j1) LP callouts, middle then lower: the recorder's disk read was torn in 12 frames in a row …`; 3/4 ok. This is
  the known G-S61 torn-read flake (issue #254), now seen on a GitHub runner. NOT caused by the branch (same head
  green three times).
- **Lifecycle on GitHub is not flake-free.** Unplanted reds so far: 2 — G-S115 (g) (#237; r8, PR #315's probe) and
  G-S61 torn read (#254; PR #326 attempt 4). Tally of unplanted whole-run `lifecycle` results before the extra
  attempts: r3 3/3 green · PR `b2905b84` 3/3 · r5a probes 2/2 · PR `90442d73` 3/4 · r8 8/9 → 19 green of 21 (2 red).
  Cell-runs: 153, 2 red. `shots-freeze` unplanted: 22 runs, 0 red. `e2e` in this effort's runs: 0 red (but 8/57 red
  in the prior week, #325).
- OWNER: four more whole-run attempts (5–8) of run 50561713181 started (background ba73u6me4) to enlarge the sample.
- r8b DONE: #327, #328, #329 probed (branches `gh323-probe-pr-{327,328,329}`). #328, #329 fully green. #327 (run
  50565859970): `lifecycle-part (5)` red — `G-S83` `form lp`: `error: the pointer never hits ... .dse-chrome
  button[data-dse-chrome-item="edit"] ...`, 6/7 ok; not the PR's fault (#327 changes the migration offer in
  `main.ts` + sync tests); one re-run of that job green. Totals over the 12 PR probes: `shots-freeze` 12 runs 0
  red (9.8 / 11.2 / 13.5 min); 84 first-attempt cell-runs, 2 red; 12 `lifecycle` aggregates, 2 red; freeze
  `OK 320/320` 12/12, 0 warnings.
- stability at `90442d73`, attempts 5–8 (PR run 50561713181), 01:50–02:30 UTC 2026-12-20:
  attempt 5 RED — `lifecycle-part (4)`: `G-S61 FAIL: (i) two panes … the recorder's disk read was torn in 5 frames
  in a row, so its stale-frame check did not run`; other jobs green (test 6m07s, e2e 7m54s, shots-freeze 10m11s).
  attempt 6 RED — `lifecycle-part (1)`: `G-S7a FAIL: no Increase button on counter #1`, 3.2 s after `start:`,
  20/21 ok; other jobs green (test 4m46s, e2e 10m46s, shots-freeze 12m17s).
  attempt 7 all green — test 5m03s, e2e 8m56s, shots-freeze 10m06s, cells 3m21s / 5m23s / 6m44s / 5m13s / 6m37s /
  5m21s / 3m43s.
  attempt 8 RED — `lifecycle-part (1)`: `G-S7a FAIL: no Increase button on counter #1`, 6.0 s after `start:`,
  20/21 ok; other jobs green (test 5m04s, e2e 7m59s, shots-freeze 12m29s).
  Failing-cell logs: `scratchpad/ci-gates-owner/stab-90442d73/attempt-{5,6,8}-fail.log`.
- **TALLY (unplanted, whole runs, all heads): `lifecycle` 28 runs, 6 red (G-S7a ×2, G-S61 ×2, G-S115 (g) ×1, G-S83
  ×1); first-attempt cell-runs about 202, 6 red. `shots-freeze` 29 runs, 0 red. `e2e` in this effort's runs: 17
  runs, 0 red. `test`: 0 red unplanted.** All six lifecycle reds fall between about 01:00 and 02:30 UTC; every
  earlier unplanted run was green. **OWNER JUDGMENT: as measured, `lifecycle` is NOT stable enough to be a
  required check with no retries.** G-S7a (a start-up failure 3–6 s after start) may be a defect of the new
  pinned default path introduced by this effort → must be understood before land-ready.
- r10 (reviewer a7df89ba769d42b85, resumed r5b): investigate the four reds — G-S7a first (ours?), G-S61 (#254)
  second, G-S115 (g) / G-S83 briefly, and whether the 01:00–02:30 UTC runners were measurably slower. Report
  `gh323-r10-runner-reds.md`. Read + measure only.
- r10 DONE: `gh323-r10-runner-reds.md` (evidence `scratchpad/gh323-r5b-review/r10/`, 217 cell logs). G-S7a: cause
  likely not proven; NOT introduced by this branch or head (same readiness code on develop and in both modes; 0/9
  vs 2/20 is chance 47 %); 0 of 30 local repro runs failed (quiet, one CPU, one CPU + 3 busy loops); prescribed fix
  `obsidian-lifecycle.mjs:1109-1112` (`clickIncrease` waits up to 5 s for its own button, then clicks once), part 1
  21/21 with it, unproven against the red. G-S61 (#254): proven by reading — harness-only (the recorder reads the
  note synchronously while Obsidian's non-atomic writeFile is half done); prescribed fix at `:7456-7480` (take the
  disk reference from the write, cross-check at recStop). G-S115 (g) / G-S83: fixed waits ending early. Runners
  were NOT slower after 01:00 UTC (frame counts, part totals, npm ci, launch time all match) → quote 6/28.
- **OWNER DECISION (2026-12-20): stop and put the landing shape to Scott; do NOT fix the four flaky scenarios
  inside this round.** Reason: even with G-S7a and G-S61 fixed (both unproven, no local repro), two more
  scenarios remain at about 1/29 each, so `lifecycle` would still not be required-grade under the no-retry policy;
  the task says to report instability with numbers rather than hide it. NOT land-ready as a whole: `lifecycle` is
  not reliably green. Options put to Scott on #323 (comment `gh323-comment-323-ask.md`, label `needs review`
  added): A land everything, lifecycle not required; **B (recommended) land everything except the two lifecycle CI
  jobs, add them after the flakes are fixed and a 40–60 run sample is clean**; C hold the PR.
- Tracker actions by the owner: FILED #331 (G-S7a start-up), #332 (G-S83 form lp); COMMENTED #254 (G-S61 runner
  data + root cause + prescribed fix), #237 (G-S115 (g) runner datapoint); PR #326 body replaced with
  `gh323-pr-body-final.md` (still draft); #323 ask posted + `needs review`.
- Cleanup by the owner: deleted the 18 throwaway branches on origin (`gh323-probe`, `gh323-probe-lifecycle`,
  `gh323-probe-red-{a-2,a-4,b-1,b-3}`, `gh323-probe-pr-{313,314,315,316,318,319,320,321,322,327,328,329}`); their
  workflow runs remain readable by run id. Only `gh323-ci-gates` (@ `90442d73`, PR #326) remains.
- **STATE AT PARK (2026-12-20):** plugin branch `gh323-ci-gates` @ `90442d73` pushed, reviewed (r5a/r5b APPROVE WITH
  FIXES → r7 → r9 APPROVE). Worktree superproject `gh323-ci-gates` @ `259078ba` (docs, NOT pushed; gitlink
  unstaged). KNOWN STALE in the worktree docs, to fix in the round after Scott answers: dse-verify CURRENT/CI
  bullet and the HANDOFF #323 entry carry the early 3/3 stability table and say "land-ready pending review" —
  they must get the real tally (lifecycle 6/28 red, shots-freeze 0/29), the four flake issues, the chosen landing
  shape, and (if B) the workflow without the lifecycle jobs; plugin `.repo-docs/troubleshooting.md` should name
  the known-flaky scenarios if the lifecycle jobs land (A). Next round on A: docs touch only. On B: one workflow
  commit removing `lifecycle-part` + `lifecycle` (keep the `--check-parts` step and the jest drift test), docs
  touch, one PR run, scoped re-review (owner may review that infra-only diff), then land-ready. Flake fixes
  (#331, #254 first) are their own work: prove with a part-N matrix of 40–60 copies on a throwaway branch.
  Stability JSON: `gh323-stability-b2905b84/`, `gh323-stability-90442d73/` in this dir.
- 2026-12-20: Scott ruled **option B** (see Rulings). OWNER: filed #333 ("Add the lifecycle jobs to Plugin CI once
  the four flaky scenarios are fixed"; re-add = revert the workflow-only commit `ci: hold the lifecycle jobs until
  the flaky scenarios are fixed (#323)`). OWNER DECISION: #323 will be CLOSED with the outcome comment at landing;
  #333 carries the remaining step (cleaner than leaving #323 half-done).
- r11 (implementer a9708cdf8939a01b9): rebase onto current origin/develop, the workflow-only removal commit, docs
  (plugin + superproject) with the real tally and "lifecycle is not a CI job yet", gates (full lifecycle + shots +
  freeze locally if develop moved), push. Brief `gh323-r11-brief-option-b.md`, report `gh323-r11-option-b.md`.
  After it: owner reviews the infra/docs-only delta (allowed for small infra-only diffs), waits for PR CI
  (`test`, `e2e`, `shots-freeze`), then lands via land-stack (assigned to the owner by the dispatcher).
- r11 DONE: report `gh323-r11-option-b.md`. Rebased onto origin/develop `83eb1fb9` (5 commits since `230514d0`: #313,
  #320, #322, #319, #321), no conflicts. T1 `3e4d88f8` `ci: hold the lifecycle jobs until the flaky scenarios are
  fixed (#323)` (only `plugin-ci.yml`, +6 / −133; reverse patch restores `90442d73`'s workflow byte for byte; jobs
  now `test`, `e2e`, `shots-freeze`; `e2e` identical to develop's; `--check-parts` step kept). Plugin docs
  `5e15472c` = final plugin HEAD (35 commits on develop), pushed force-with-lease `90442d73...5e15472c`; PR run
  50639552039. Superproject worktree docs `aa72166b` (not pushed, gitlink unstaged). GATES at `5e15472c`: tsc clean
  · lint 0/1 · lint:review 0/42 · jest 15659 / 1 skipped (+23 from develop) · check-parts ok · lifecycle 64/64
  (21/16/9/4/7/4/3; 187 / 307 / 375 / 289 / 372 / 290 / 200 s; part 1 at load 7–10) · strict shots rc 0, 685 s, 656
  PNGs, all hashes == `gh323-r7-shots.sha256` (develop's five commits moved no screenshot byte) · freeze 320/320 ·
  parity 0 GAPs / 24 declared. e2e not run locally (CI runs it on the PR).
- OWNER REVIEW of the r11 delta (infra + docs only; allowed for the owner): T1 diff and comment read — correct;
  CONTRIBUTING / PR-template diff read word for word — accurate. Follow-up rulings: stale comment in the `test`
  job and two source comments naming the held jobs — DROP (true again once #333 reverts T1). `.repo-docs/ci-cd.md`
  listing `e2e` among checks to require — acceptable (required set is Scott's step; the ask names it).
- OWNER: waiting for PR run 50639552039 (`test`, `e2e`, `shots-freeze`) — watcher bk1m2oyl5 — then land-stack.
- PR run 50639552039 at `5e15472c`: green (test 5m17s, e2e 9m50s, shots-freeze 10m55s). develop then moved to
  `b9cb1a46` (4 more contributor commits; no overlap with this branch's files). OWNER rebased (clean) →
  `5eca7d82` (hold commit now `26f9e1fa`), force-with-lease push. PR run 50640783146 at `5eca7d82`: green (test
  6m45s, e2e 8m16s, shots-freeze 13m20s). Owner's local pre-landing gates at `5eca7d82` under the host lock: tsc
  clean · jest 15682 passed / 1 skipped · check-parts ok · lifecycle 64/64 (179 / 301 / 376 / 289 / 372 / 290 /
  200 s; load under 2). Logs `scratchpad/ci-gates-owner/land/`.
- **LANDED 2026-12-20 (owner, land-stack flow, assigned by the dispatcher).** Pre-flight: `.gitmodules` branch
  `develop`, FF-safe, gitlink scope = dse only, no predicted conflicts, origin/main unchanged since the fork
  (`58b63292`), no vault dirt in the main checkout's dse (no stash needed). Worktree superproject commits before
  finishing: `8b3d215d` (landed shas + at-landing numbers in dse-verify CURRENT and the handoff), `9017e4c3`
  (pointer bump). `just wt-finish gh323-ci-gates` → "Landed and pushed." Post-conditions verified: **dse
  `origin/develop` = `5eca7d82`** (`5eca7d8215f784346e446e49de9ee3911e7c67ce`); **workspace `origin/main` =
  `8173aa27`** (`merge gh323-ci-gates into main`), pin on main = `5eca7d82`; main checkout level with origin; PR
  #326 shows MERGED. Plugin CI run on develop for the landed commit: 50644771148 (watcher armed).
- Plugin CI on develop at the landed commit: run 50644771148 (push) — green: test 6m21s, e2e 8m17s, shots-freeze 13m30s.
- Tracker, after landing (owner): outcome comment on #323 (`gh323-comment-323-outcome.md`), `needs review` removed,
  **#323 CLOSED**; follow-up is **#333** (body now names the revert: `git revert 26f9e1fa`); PR #326 body replaced
  with `gh323-pr-body-landed.md`; **#199 CLOSED** (resolved by the pin).
- **DONE.** Left open on purpose: #333 (blocked by #331, #254, #237, #332), #324, #325, #330. Required checks are
  Scott's step: `test`, `shots-freeze` now; `e2e` his call; `lifecycle` (aggregate) with #333.
  Not done / not verified: shots on macOS/Windows (docs from code reading); `TZ` not pinned in the shots browser;
  strict shots + freeze + parity were last run LOCALLY at `5e15472c` (one rebase before the landed head; CI ran
  shots-freeze green on `5eca7d82` on the PR and on develop).
