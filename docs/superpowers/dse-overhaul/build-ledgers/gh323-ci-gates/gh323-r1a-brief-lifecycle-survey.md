# gh323 r1a — survey: the lifecycle gate in CI (read + measure; NO repo edits, NO pushes)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. This round is a SURVEY with local experiments. Do not commit, do not push, do not edit tracked
files (throwaway patches in a scratch COPY are fine if you need one; say so).

## Question

How should Plugin CI (GitHub Actions, `ubuntu-24.04`, 4 vCPU / 16 GB) run `npm run obsidian-lifecycle`
(`visual-harness/obsidian-lifecycle.mjs`, 64 scenarios) with a pinned, cached, reproducible Obsidian, such that a
contributor on Linux gets the SAME Obsidian from a documented command? From the task (ledger, verbatim):

> CI needs a pinned, cached, reproducible Obsidian for lifecycle; reuse the e2e download machinery if it can
> supply binary + asar. Decide the pinned version with evidence: lifecycle is measured green only on 1.16.1
> (part 7 also on 1.15.1). The pin must live in the repo so a contributor gets the same version locally.

> A matrix of parallel jobs is the obvious shape; check that the part lists cannot silently drift from the
> SCENARIOS list (a scenario in no part must fail CI, not be skipped).

> On 1.16+, G-S112 cannot see whether the 1.13–1.15 hover path still works; a part-7 run pinned to 1.15.1 can.
> Consider adding that as one extra matrix cell and say what it costs.

## Answer these, each with evidence (file:line, command + output)

1. **How the harness finds Obsidian today.** Binary (`/usr/bin/obsidian`, `DSE_LIFECYCLE_BIN`), asar lookup
   (`~/.config/obsidian/obsidian-<x.y.z>.asar`, `DSE_LIFECYCLE_ASAR`), user-data-dir, how the asar is handed to
   the binary, what `HOME`/XDG it touches, whether anything in it reaches the network, what Xvfb it needs
   (`scripts/xvfb-owned.mjs`), and every other host dependency (`ws`? issue #142; flatpak wrappers; `/opt`).
   What is the Electron/installer version of `/usr/bin/obsidian` on this machine versus the asar versions
   (installer version and app version are separate things in Obsidian)?
2. **Can the e2e download machinery supply binary + asar?** e2e uses `wdio-obsidian-service` 3.3.0 /
   `obsidian-launcher` with cache `~/.cache/dse-e2e-obsidian` (layout in the e2e job comments of
   `plugin-ci.yml`; pin `const PINNED` in `e2e/run.mjs`). Find the launcher API/CLI that downloads a given app
   version + installer version WITHOUT wdio (e.g. `npx obsidian-launcher download ...` or the `ObsidianLauncher`
   class), what network hosts it hits, whether it needs `GITHUB_TOKEN`, and what installer version it picks
   for app 1.16.1 and for 1.15.1 on linux-x64. Then PROVE it locally: download 1.16.1 (and 1.15.1) into a
   PRIVATE cache dir under your scratch folder (not `~/.cache/dse-e2e-obsidian`), and run lifecycle part 7
   (`--only=G-S108,G-S112,G-S115`, expected 3/3, about 200 s) against the launcher-supplied binary + asar with
   NOTHING taken from `/usr/bin/obsidian` or `~/.config/obsidian` (e.g. a private `HOME` holding only the
   launcher's asar, `DSE_LIFECYCLE_BIN` at the launcher's binary). Run it once on 1.16.1 and once on 1.15.1.
   Report what had to be set, what failed first, and wall-clock. If the harness cannot take the launcher's
   files without a code change, specify the smallest change (e.g. a `DSE_LIFECYCLE_ASAR_DIR`, or the harness
   resolving the pin through the launcher cache like `e2e/run.mjs` does).
3. **Which version to pin, and where the pin lives.** Options to weigh with evidence: 1.16.1 (the only version
   with a measured 64/64), versus aligning with e2e's 1.14.4 (issue #199 asks for that; lifecycle has not been
   measured green there — do NOT spend a full run on it, but one cheap part on 1.14.4 from the existing e2e
   cache is useful evidence if it is cheap), and whether e2e's pin and lifecycle's pin should be one constant.
   Where does a pin constant belong so that CI reads it (like the `sed` on `e2e/run.mjs`) and a local
   `npm run obsidian-lifecycle` uses it by default without the contributor setting an env var? What should the
   local default be when the pinned version is not downloaded: auto-download (like e2e), or fail with the
   exact command? Keep in mind Scott's machine runs lifecycle today on the system Obsidian; say what changes
   for him.
4. **The part lists.** The seven `--only=` parts are documented only in the dse-verify skill (grep
   `part 6 is`, `seven parts`, `--only=` there) and maybe nowhere in the repo. Find where SCENARIOS is defined,
   list the current seven parts with ids and the measured seconds, and design the drift guard: the part
   assignment must live in the repo next to SCENARIOS, and a scenario in no part (or in two, or a part id that
   is not a scenario) must FAIL — in jest or in the harness itself (e.g. `--part=N/7` resolved by the harness
   from one table, plus a check that every scenario is in exactly one part). Recommend the shape that gives a
   GitHub matrix (`part: [1..7]`) with no id lists in the YAML. Note what `--only` with an unknown id does today.
5. **CI cost and layout.** Per-part local seconds are 183 / 324 / 403 / 294 / 391 / 292 / 203 on an idle
   machine (which CPU? note `nproc`). GitHub's runner has 4 vCPU. Does a part run more than one Obsidian at a
   time? Estimate per-job wall-clock including checkout, `npm ci`, cache restore, build (`build-no-check` runs
   inside `npm run obsidian-lifecycle` — in a 7-job matrix that is 7 builds; fine or share an artifact?).
   Timeouts to set per job and per step (copy the e2e job's reasoning). Cache key design shared with or
   separate from the e2e cache (`dse-e2e-obsidian-...`), given immutable keys and "save only when complete".
   What failure evidence does lifecycle leave (the `[shot <path>]` files; where) so the job can upload it.
6. **The 1.15.1 cell.** Cost (seconds, download MB, cache), and the exact command.
7. **Flake exposure.** From the skill and open issues (#294 G-S59 busy host, #254 G-S61 torn read, #267 G-S63,
   #237 G-S115 (g), #292 G-S97 after docs-shots, G-S91 history): which scenarios have a load-sensitive record,
   which part each is in, and whether a 4-vCPU runner running ONE part alone resembles the "loaded host" in
   those reports. This is a paper assessment; the real measurement happens on GitHub in a later round.
8. Anything else that would make the CI job differ from a local run (sandbox flags, `--no-sandbox`, AppArmor
   userns on ubuntu-24.04, GPU/`--disable-gpu`, fonts, locale, timezone, window size, `/dev/shm`).

## Budget

Bounded survey: aim for at most ~60 tool calls. At most three lifecycle part runs (1.16.1 part 7, 1.15.1 part 7,
optionally one cheap part on 1.14.4). No full lifecycle run. Downloads go to your private scratch cache.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r1a-lifecycle-survey.md` —
executive summary (≤10 lines) first: recommended pin + where it lives, whether the launcher can supply
binary + asar (proven yes/no), the smallest harness change needed, the matrix shape, the drift-guard shape,
estimated per-job minutes. Then the numbered answers. Return the raw facts and the path as your final text.
