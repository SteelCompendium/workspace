# gh323 r6: docs (contributors can run lifecycle, shots and freeze; maintainer docs describe the CI jobs and the in-repo baseline)

**Executive summary**
1. DONE_WITH_CONCERNS (two things the docs could not state as measured, below). Docs only: no code, workflow, test or baseline changed.
2. Plugin commits on `gh323-ci-gates` (not pushed): `547c3bae` (CONTRIBUTING.md, PR template, `.repo-docs/{ci-cd,development,troubleshooting,index}.md`, `e2e/README.md`), `68ec9824` (`visual-harness/README.md`, `AGENTS.md`). Head now `68ec9824` on top of `b2905b84`. Superproject commit `ab298399` on `gh323-ci-gates` (dse-verify SKILL.md, PROJECT.md, HANDOFF.md, ledger copy in `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/`, 2.6 MB, no file over 1 MB). The `draw-steel-elements` gitlink is NOT staged. `origin/main` had not moved (no rebase needed).
3. Commands run on the docs' claims: `--check-parts` (`parts ok: 7 parts, 64 scenarios`), `--part=7/7` (3/3 ok, rc 0, pinned 1.15.1 cache hit), `npm run freeze` (`freeze OK (320/320 ...)`), `--allow-missing`, `--print-lines` (summary to stderr, 0 lines on stdout), `npm run emoji-font`, `npm run host-css` (`pinned-cache, Obsidian 1.13.7`), and freeze on a 2-file shots dir: rc 1 `318 missing`, with `--allow-missing` rc 0, missing dir rc 2. Shots/freeze numbers reused from r4.
4. Gates after the doc edits: tsc rc 0 clean; lint rc 0 (0 errors, 1 warning); lint:review rc 0 (0 errors, 42 warnings); jest rc 0, 341 suites passed + 1 skipped, 15630 passed + 1 skipped (= r4). Relative links in the edited plugin markdown all resolve.
5. Not stated as measured: (a) macOS/Windows behaviour of `shots` is from the code (`NOT PORTABLE` line, `file://` URL), not from a run on those systems; the docs say so. (b) Stability numbers: the ledger had no owner stability table, so the docs cite r2b/r2c/r3 job minutes; the aggregate going red, failure uploads, the asar fetch step and the part-1-only cache save are noted as unproven on GitHub.
6. The creating-handoffs cold-start subagent test was NOT run (no subagent tool available to me); the handoff entry follows the existing per-effort entry format of HANDOFF.md.
7. Full text of CONTRIBUTING.md's checks section is in the body below.

## Files changed

Plugin (`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`): `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.repo-docs/ci-cd.md` (jobs, caches, artifacts, minutes, required check names, `--check-parts` step), `.repo-docs/development.md` (table rows, stale "lifecycle not part of CI, about 15 minutes" bullet replaced, Linux notes), `.repo-docs/troubleshooting.md` (offline pin, part-table exit 2, emoji unavailable, "freeze fails after I changed nothing"), `.repo-docs/index.md`, `e2e/README.md` (CI section pointer), `visual-harness/README.md` (one "Lifecycle gate" section; Fonts; split into "Freeze" and "Strict mode" sections; Use block gains freeze/lifecycle; history on Chrome 106), `AGENTS.md` (Quick Start +3 lines, one sentence on vendored fonts).

Superproject (`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates`): `.claude/skills/dse-verify/SKILL.md` (rows 4, 5, 6; "Which Obsidian each gate uses"; new CI bullet; stale host-leak 165/990, modal 46/276, clip 152+42 added next to the old "as of" counts; "Freeze semantics" opening + outcomes + division of labour + new 2026-12-19 dated record; lifecycle notes G-S52 (d), `t.ev`, Chrome 106 history, SC-625 flag trap closed; new CURRENT, old CURRENT demoted to PREVIOUS), `.claude/orchestrate/PROJECT.md` (§4, §7, §8.6, §8.7, §10 step 5), `docs/handoffs/HANDOFF.md` (new #323 entry above the SC-719 one), ledger copy.

## Drive-by fixes
- PROJECT.md §8.7: the sentence "If the freeze tooling is gone, regenerate the FULL frozen class from a clean origin/develop clone (sc202 restore brief)" described the retired machine-local tooling; replaced by one sentence saying the tooling is now `npm run freeze` in the plugin repo. Local to a file the task edits.
- `.repo-docs/development.md`: "Real-Obsidian write-lifecycle gate ... takes about 15 minutes, not part of CI" was false before this change (35 min) and after; replaced.

## Follow-ups
1. The SC-719 entry in HANDOFF.md and the lifecycle row of dse-verify still carry historical text ("newest installed asar" etc.) in dated records; left as history, with the new text marked as superseding.
2. dse-verify CI bullet says what was NOT proven on GitHub; the owner should delete that bullet's last line once the PR's first run has exercised those steps.
3. CONTRIBUTING.md says `shots` writes "about 650 PNGs" and `freeze` expects "N/N"; those two numbers move with fixtures (the dse-verify CURRENT block carries exact ones).
4. The owner must correct the sha/"branch" wording in the new CURRENT block and the HANDOFF entry at landing (the docs say so).
5. `npx playwright install --with-deps chromium` and the Debian/Ubuntu `sudo apt install xvfb` line were not run (need sudo); they are the standard forms and match plugin-ci.yml / devbox.json.

## Artifacts
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r6-docs.md`
- Verification logs: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r6-docs/` (`v-*.log|.rc`, `life7.log|.rc`, `n{1,2,3}.log|.rc`, `g-{tsc,lint,review,jest}.log|.rc`, edit scripts `skill_edit{1,2}.py`).

## Full text: CONTRIBUTING.md, "Run these checks before you open the PR" and its sub-sections (as committed in `547c3bae`)

## Run these checks before you open the PR

Run all eight from the repo root. Each one must pass. The first four take a few minutes.
`npm run e2e` takes about 6 to 12 minutes, `npm run shots` about 12, `npm run obsidian-lifecycle` about 35,
`npm run freeze` a few seconds.

| Command | Passing looks like |
|---|---|
| `npm run tsc` | no errors, exit code 0 |
| `npm run lint` | `0 errors`, exit code 0 (a warning may be listed; it does not fail the check) |
| `npm run lint:review` | `0 errors`, exit code 0; warnings are allowed (see below) |
| `npx jest` (or `npm test`) | every suite passes: no `failed` in the `Test Suites:` or `Tests:` summary lines, exit code 0 |
| `npm run e2e` | `OBSIDIAN-E2E done: ... 0 failed ...` and `coverage: Y/Y pairs`, exit code 0 |
| `npm run obsidian-lifecycle` | `OBSIDIAN-LIFECYCLE done: 64/64 ok, 0 failed`, exit code 0. It is 64 scenarios and about 35 minutes. `npm run obsidian-lifecycle -- --part=N/7` runs one of the seven parts CI runs (N is 1 to 7); each prints `done: n/n ok, 0 failed` |
| `npm run shots` | exit code 0 and no `FAIL` line. It writes about 650 PNGs to `visual-harness/shots/` (gitignored) |
| `npm run freeze` | `freeze OK (N/N ...)`, exit code 0. Run it right after a full `npm run shots` |

`lint:review` mirrors the automated scan Obsidian runs on community plugins. Plugin CI runs
it and fails on errors only. Please do not add new warnings in `src/` or `main.ts` either:
the maintainer has to clear them before a release.

Do not judge a gate by piping it into `tail` or by echoing `$?` inside a wrapper: both can
report success for a failing run. [`.repo-docs/troubleshooting.md`](.repo-docs/troubleshooting.md)
explains this, the stale `main.js` that makes jest fail, and jest timeouts on a loaded
machine.

### What `e2e`, `obsidian-lifecycle`, `shots` and `freeze` need (Linux)

- **Node and npm**: Node 22.15 or newer (see Set up), then `npm ci`.
- **Xvfb**, the virtual display `e2e` and `obsidian-lifecycle` start for themselves; they stop
  with an error without it. Use `devbox shell` (the repo's `devbox.json` provides it) or install your
  distribution's package (`sudo apt install xvfb` on Debian and Ubuntu).
- **Playwright's Chromium**, for `shots` (and `parity`): `npx playwright install --with-deps chromium`.
  `--with-deps` installs system libraries with apt. Without apt, run `npx playwright install chromium`
  and install the libraries yourself.
- **Downloads on the first run.** None needs an account or a token. They are cached, so a
  second run does not download them again.
  - `npm run e2e` drives a real Obsidian and is written for Linux. It downloads Obsidian 1.14.4 (about 1 GB on disk) under `~/.cache/dse-e2e-obsidian`.
  - `npm run obsidian-lifecycle`: Obsidian 1.15.1, app and installer (365 MB), under the same
    `~/.cache/dse-e2e-obsidian`, fetched for you with `obsidian-launcher`. 1.15.1 is the newest
    public Obsidian release. It is pinned in `visual-harness/obsidian-lifecycle.pin.mjs`, so you,
    the maintainer and CI all run the same Obsidian whatever is installed on your machine. It does not read or
    change your installed Obsidian. `npm run obsidian-lifecycle -- --obsidian=installed` uses the
    Obsidian installed on your machine instead (`/usr/bin/obsidian` and the newest
    `~/.config/obsidian/obsidian-<x.y.z>.asar`); CI never does, so use it to investigate, not as
    your result.
  - `npm run shots`: Obsidian's `app.css` (8.8 MB) and the Noto Color Emoji font (10.6 MB), each
    checked against a pinned sha256, into `visual-harness/dist/` (gitignored).
    `npm run host-css` and `npm run emoji-font` fetch them ahead of time, while you are online.
    `shots` draws text with the fonts in `visual-harness/fonts/`, not your machine's, so the
    PNG bytes are the same on any Linux machine.
- **Disk**: `shots` leaves about 273 MB of PNGs in `visual-harness/shots/`.

`npm run freeze` compares the print PNGs from the last `npm run shots` with
`visual-harness/freeze/baseline.sha256`. After a narrowed shots run
(`npm run shots -- --element=...`) use `npm run freeze -- --allow-missing`.

### macOS and Windows

Run `npm run tsc`, `npm run lint`, `npm run lint:review` and `npx jest`, and say in the PR
which of the other four you could not run. CI runs all eight on every PR, so nothing goes unchecked.

- `npm run e2e` and `npm run obsidian-lifecycle` are written for Linux (Xvfb and a Linux Obsidian build).
  On macOS and Windows `npm run obsidian-lifecycle` stops with exit code 2 ("the pinned Obsidian
  is the Linux build").
- `npm run shots` is not supported on Windows (`visual-harness/shoot.mjs` builds a `file://`
  URL that is not Windows-safe; not tried on a Windows machine). On macOS it prints
  `shots fonts: NOT PORTABLE` and carries on, but the harness itself says the PNG bytes cannot match
  the Linux baseline, so `npm run freeze` means nothing there. Use CI's result.

The options of `npm run e2e` are in [`e2e/README.md`](e2e/README.md). The flags, caches and
what is frozen for `obsidian-lifecycle`, `shots` and `freeze` are in
[`visual-harness/README.md`](visual-harness/README.md).

### If `shots-freeze` fails on your PR

The check `shots-freeze` fails when a PR changes the bytes of a print screenshot
(`*--steel-print.png`, `*--steel-realprint.png`), which is intended: a change to print output has to be approved.

- If you did not mean to change print output, find the cause. The failed run's artifact
  `shots-freeze-out-<attempt>` holds the changed PNGs.
- If you did, do not edit `visual-harness/freeze/baseline.sha256`. Say in the PR that the
  print output changes and why. A maintainer decides, and updates the baseline.
- If your PR adds a fixture, its new print PNGs are not in the baseline yet. The check still
  passes and prints a warning. The maintainer adds the lines.

