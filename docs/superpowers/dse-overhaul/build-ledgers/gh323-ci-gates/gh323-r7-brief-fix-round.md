# gh323 r7 — fix round: the review findings the owner ruled "fix", then push

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger (decisions, round log, the "r5 rulings" entry) and BOTH review reports in full —
`gh323-r5a-review.md` and `gh323-r5b-review.md`. The findings in those reports, with their file:line, failure
scenarios, evidence and prescribed fixes, are your specification VERBATIM; this brief only says which ones to
fix and adds acceptance checks. You are a fresh worker; you authored none of the code.

You work in the effort worktree's plugin,
`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch `gh323-ci-gates`, HEAD
`68ec9824` (= reviewed code `b2905b84` + two docs commits; `git -C <path> status` clean first;
`git -C <path> fetch origin`: `origin/gh323-ci-gates` is `b2905b84`, `origin/develop` should be `230514d0` — if
develop moved, report the sha and do not rebase). Workspace docs live in the worktree's SUPERPROJECT
(`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/...`, branch `gh323-ci-gates`, HEAD `ab298399`), never
under `/home/scott/code/steelCompendium/workspace/`. One commit per finding (plain messages citing the finding
id and `(#323)`, no attribution trailers).

## Fix these (owner rulings)

From `gh323-r5a-review.md`:
- **M1** (shot bytes depend on the host locale) — apply the reviewer's fix (fixed `LANG`/`LC_ALL`/`LANGUAGE` in
  the browser env + `--lang=en-US`; consider `lang` on `visual-harness/index.html` only if it moves no byte).
  Acceptance: a FULL sweep under the default locale gives 656/656 identical to `gh323-r4-shots.sha256`, and a
  narrowed 4-element run under `LANG=tr_TR.UTF-8 LC_ALL=tr_TR.UTF-8` (generate the locale or use whichever
  hostile locale the reviewer used and how — see its report) is identical to the same narrowed run under the
  default locale. If the fix moves ANY byte under the default locale, STOP and report names.
- **M2** (the self-check passes without the harness fontconfig being loaded) — add the reviewer's sentinel: a
  family that exists only in the harness config, strongly bound to a vendored font that no host maps it to, and
  make the start-up self-check require it. Acceptance: reproduce the reviewer's bypass (broken template + a
  private HOME whose user fontconfig answers like the runner) and show the run now exits non-zero at the
  self-check; normal run unchanged; add/adjust the jest coverage for the generated config containing the sentinel.
- **L1** — an unlisted file in `visual-harness/fonts/` or in the emoji cache dir must not be loaded: either the
  generated config points at a directory that holds ONLY the verified files, or an unlisted file is a start-up
  failure. Reviewer's `zz-extra.bin` probe must now fail or be ignored (say which and why); README sentence true.
- **L2** — `npm run freeze -- --allow-missing` with ZERO baseline files present must not say OK: exit 2 with a
  message (nothing was checked). jest case.
- **L4** — `visual-harness/obsidian-lifecycle.pin.mjs` bump steps name the `shots-freeze` job's asar step (it
  reads this pin for the host-copy check) and state that app and installer versions must stay EQUAL (r5b LOW 4:
  a truncated cached asar silently falls back to the installer's built-in app, which is only harmless while
  they are equal). Comment only.
- **L5** — say in `visual-harness/README.md` (Freeze section) and in the header of
  `visual-harness/freeze/check.mjs` that a Playwright / Chromium bump moves frozen bytes and is therefore a
  rebaseline event needing the maintainer's approval, and that `npm ci` (the lockfile), not the `^` range in
  `package.json`, decides the browser build. Docs/comments only; do not change the dependency range.
- **L6** — under `DSE_SHOTS_STRICT=1` a non-Linux run (fonts not portable) fails with a clear message; the
  strict summary line states what actually happened to the host-copy pin (OK / not run because narrowed / not
  run because <reason>) instead of guessing.

From `gh323-r5b-review.md`:
- **LOW 1** — a repeated `--part=` or `--only=` (or `--obsidian=`) is a usage error, exit 2. jest case in the
  parts/args test if the parser is testable there; else prove by command.
- **LOW 2** — no "Obsidian download cache is incomplete" warning annotation when the cache directory does not
  exist at all (the harness exited before downloading). YAML only.
- **LOW 3** — when a launcher-supplied Obsidian exits during start-up, the message names the binary path and
  the cache directory to delete to force a fresh download.

NOT in this round (owner rulings — do not expand scope): r5a **L3** (stale PNGs in the shots dir) is filed as
issue #330; r5b **LOW 4** (truncated asar detection) is dropped in favour of the L4 comment; the lifecycle FAIL
screenshot timing is #324; e2e flakes are #325. All INFO items: no action.

## Docs touch-ups in the same round (small, factual)

- Plugin `e2e/README.md` / `.repo-docs/ci-cd.md` / `visual-harness/README.md` and the superproject's
  `.claude/skills/dse-verify/SKILL.md` CI bullet: r6 wrote that four things were "never run on GitHub" (the
  `lifecycle` aggregate going red, the failure-artifact uploads, the asar-fetch step, the part-1-only cache
  save). All four are now proven (ledger "r5 rulings" entry has the run ids): replace those sentences with the
  facts. Also: a scenario in no part turns `test` red at the JEST step (`lifecycleParts.test.ts`), which skips
  the later `--check-parts` step — word it that way wherever the docs describe the drift guard in CI.
- dse-verify "Freeze semantics" + "In-run gates": one sentence each for M1 (the browser locale is fixed), M2
  (sentinel family), L5 (Playwright bump = rebaseline event).
- dse-verify CURRENT block and `docs/handoffs/HANDOFF.md` #323 entry: update the head sha to your final pushed
  sha, the jest count, and paste the stability table from the ledger ("stability" entry) if present.
- Refresh the ledger copy under `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/` (same rule: text +
  small PNGs, nothing over 1 MB) as the LAST superproject commit.

## Gates (full, on your final HEAD; state every number)

`npm run tsc` clean · `npm run lint` 0 errors (1 warning) · `npm run lint:review` 0 errors (42 warnings; new
ones only under `visual-harness/`, say how many) · `npx jest` 0 failed (r4: 15630 passed / 1 skipped; yours =
that + your new cases) · `npm run obsidian-lifecycle -- --check-parts` ok · lifecycle: you touch the harness's
argument parsing and one message — run parts 1 and 7 (`--part=1/7`, `--part=7/7`; expected 21/21 and 3/3, about
180 s and 200 s), plus the flag matrix from r5b's `flags.log` (every case exit code unchanged except the
repeated-flag ones) · `DSE_SHOTS_STRICT=1 npm run shots` FULL with a private HOME holding the 1.15.1 asar (r4's
report says how): rc 0, 656 PNGs, button host-leak 165 kinds / 990, modal 46 / 276, capture clip 152 + 42,
`host-copy pin OK` · `npm run freeze` `freeze OK (320/320 …)` · 656 hashes identical to `gh323-r4-shots.sha256`
(`LC_ALL=C sort`) · `npm run parity` LAST: 0 GAPs, 0 undeclared WARNs. `npm run build-no-check`: `main.js`
`a1ded33f20fc27fe4d3b61e34d447e108b8104452309ecef47892642c3a5b3af` and `styles.css`
`0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536` unchanged (no product code in this round).

## Push

`git -C <worktree plugin> push origin gh323-ci-gates` (a plain fast-forward push; authorized). This starts the
draft PR #326's CI run for your HEAD. Do NOT comment on or edit the PR, do not rerun anything on GitHub, do not
delete any branch. Do not push the superproject. Report the pushed sha and the run id that started
(`gh run list -R SteelCompendium/draw-steel-elements --branch gh323-ci-gates --limit 3`); you need not wait for it.

## Stop rules

Never edit an existing line of `visual-harness/freeze/baseline.sha256`. If any fix moves a shot byte under the
default locale, stop and report. No retries, no tolerance, no loosened assertion.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r7-fix-round.md` — executive
summary (≤10 lines): one line per finding (id → commit sha → proof), gate numbers, pushed sha + run id. Then the
details the re-reviewer needs: for M1, M2, L1, L2, L6 and LOW 1 the exact commands and outputs proving the
finding is closed. Local 656-hash list beside it as `gh323-r7-shots.sha256`. Final text: raw facts + paths.
`Drive-by fixes:` / `Follow-ups:` listed separately.
