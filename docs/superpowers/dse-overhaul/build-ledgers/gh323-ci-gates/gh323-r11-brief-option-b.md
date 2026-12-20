# gh323 r11 — option B: hold the lifecycle CI jobs, correct the docs, rebase, gates, push

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger — especially the ruling dated 2026-12-20 at the top of "Rulings", the TALLY entry, the
"OWNER DECISION (2026-12-20)" entry and the "STATE AT PARK" entry — and the owner's posted ask
`gh323-comment-323-ask.md` (it is the wording standard for the facts below). You are a fresh worker.

## The ruling (ledger, verbatim)

Scott: "lets go with option B."

Dispatcher, with it: "Land everything on PR #326 except the two lifecycle CI jobs (the `lifecycle-part` matrix and
the `lifecycle` aggregate). Keep the pinned-Obsidian lifecycle runner, the parts + drift guard, shots, freeze and
the docs, so contributors can run lifecycle locally from day one." · "The small workflow commit that removes the
lifecycle jobs from plugin-ci.yml (keep whatever makes re-adding them a small diff; note in the issue/docs how to
add them back)." · "Fix the docs round you flagged: the real stability tally (28 runs / 6 red, the four scenarios
and their issues #331, #254, #237, #332), the chosen landing shape (B), and 'lifecycle is not a CI job yet' in
CONTRIBUTING and the dse-verify skill / handoff." · "Rebase on current origin/develop" · "no AI attribution or
co-author trailers".

The follow-up issue for re-adding the jobs is **#333** ("Add the lifecycle jobs to Plugin CI once the four flaky
scenarios are fixed"). It says: revert the ONE commit that removed the jobs, titled exactly
`ci: hold the lifecycle jobs until the flaky scenarios are fixed (#323)`, which touches only
`.github/workflows/plugin-ci.yml`. Your T1 commit must match that description exactly.

## Where

- Plugin: `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch `gh323-ci-gates`,
  HEAD `90442d73` = `origin/gh323-ci-gates` (draft PR #326). `git -C <path> status` clean first.
- Superproject worktree: `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates`, branch `gh323-ci-gates`, HEAD
  `259078ba` (three docs commits, not pushed; the `draw-steel-elements` gitlink shows modified and stays
  UNSTAGED — the owner stages it at landing).
- Never write under `/home/scott/code/steelCompendium/workspace/` except your report in the ledger dir.

## T0. Rebase first

`git -C <plugin> fetch origin`. The dispatcher is merging contributor PRs into `develop` while you work, so
`origin/develop` may have moved from `230514d0`. Rebase `gh323-ci-gates` onto the current `origin/develop`
(`git -C <plugin> rebase origin/develop`). Expected: no conflicts (none of those PRs touches a file this branch
touches — verified by a reviewer and by cherry-pick probes of all twelve). A conflict that is not a trivial
"both sides added different lines" is a STOP: abort the rebase, report the paths and hunks. Record the develop
sha you rebased onto and the list of commits it brought in (`git log --oneline 230514d0..origin/develop`).
If `package.json` / `package-lock.json` changed in develop: `npm ci` again (devbox, script file, log + rc).
Same for the superproject: `git -C <superproject worktree> fetch origin`; if `origin/main` moved, rebase the
superproject branch onto it BEFORE editing docs (do not stage the gitlink; if the rebase stops on a docs
conflict that is not a plain "keep both", STOP and report).

## T1. The workflow commit (ONE commit, ONLY `.github/workflows/plugin-ci.yml`)

Remove the two jobs `lifecycle-part` and `lifecycle` from `plugin-ci.yml`, with their comments. Keep everything
else byte for byte: the `test` job INCLUDING its `Lifecycle part table covers every scenario` (`--check-parts`)
step, the `e2e` job, the `shots-freeze` job (it reads the lifecycle pin for its asar step — unchanged). Leave a
short comment where the jobs were: lifecycle is not a CI job yet, why in one line (red in 6 of 28 runs on GitHub
on four flaky scenarios: #331, #254, #237, #332), and that issue #333 tracks adding the jobs back by reverting
this commit. Commit message exactly: `ci: hold the lifecycle jobs until the flaky scenarios are fixed (#323)`
with a body of two or three plain lines (what, why, #333). Prove: `git show --stat HEAD` lists only that file;
`git revert --no-commit HEAD` on a scratch branch or `git diff HEAD~1 HEAD -R` shows the two jobs come back
identical to `90442d73`'s (compare the job blocks); the YAML parses (`node -e` with the repo's `yaml`
dependency if present, or python's `yaml` module); `git diff 230514d0 HEAD -- .github/workflows/plugin-ci.yml`
still leaves the `e2e` job untouched.

## T2. Docs — plugin repo (separate commit(s) from T1)

Read each file whole before editing; match its voice; plain literal sentences; no history in `AGENTS.md`.
Facts to state, wherever the current text says or implies that lifecycle runs in CI:

- **Lifecycle is not a CI job yet.** CI runs `test`, `e2e` and `shots-freeze` on every pull request and on pushes
  to `develop` / `main`. `npm run obsidian-lifecycle` is run locally. Issue #333 tracks adding it to CI.
- Why: on GitHub's runners the lifecycle jobs went red in 6 of 28 runs for reasons unrelated to the change —
  `G-S7a` twice (#331), `G-S61` twice (#254), `G-S115` cell (g) once (#237), `G-S83` `form lp` once (#332) — and
  CI has no retries. `shots-freeze` was 0 red in 29 runs.
- Files to check and correct (grep `lifecycle` in each): `CONTRIBUTING.md` (the checks section: all eight
  commands are still to be run locally before a PR; CI now runs seven of them — everything except
  `obsidian-lifecycle` — so say in the PR that you ran it and its result, or that you could not (macOS/Windows);
  fix "CI runs all eight on every PR, so nothing goes unchecked" and the first bullet of "What changes"-style
  text if any; keep the section short), `.github/pull_request_template.md`, `.repo-docs/ci-cd.md` (job list,
  check names, what uploads on failure — remove the lifecycle jobs' rows or mark them "held, #333"),
  `.repo-docs/development.md`, `.repo-docs/troubleshooting.md` (add: the four scenarios above have failed on
  GitHub's runners without a product cause; if exactly one of them fails locally and your change does not touch
  that area, run that part once more — `npm run obsidian-lifecycle -- --part=N/7`, parts 1, 4, 7, 5 respectively —
  and report both results in the PR; cite the issues), `e2e/README.md` CI section, `visual-harness/README.md`
  (the lifecycle section: `--part=N/7` is how the parts are run; "CI runs it as a matrix" becomes "CI will run it
  as a matrix, #333"), `AGENTS.md` (one-line facts only).
- Nothing else changes in these docs: the pin, the parts, the drift guard (the jest test and the `--check-parts`
  step still run in CI's `test` job), shots, freeze, fonts are all as documented.

## T3. Docs — superproject worktree

- `.claude/skills/dse-verify/SKILL.md` (very long lines: `grep -n`, read through `cut`, exact-string edits):
  battery row 4 and the CI bullets: lifecycle is local-only for now (#333), with the measured CI behaviour kept
  as "measured while the jobs were on the branch" (cell minutes, the red-path proofs with run ids); replace the
  early "3 of 3 green" stability table everywhere with the real tally — unplanted runs on GitHub, all heads:
  `lifecycle` 28 runs / 6 red (the four scenarios + issues, about 202 cell-runs / 6 red; runners not slower in
  the red runs; all six between 01:00 and 02:30 UTC 2026-12-20), `shots-freeze` 29 / 0, `e2e` 17 / 0 (but 8 / 57
  the week before, #325), `test` 17 / 0; the proving technique for a flake fix (a throwaway branch whose workflow
  runs one part as a matrix of 40–60 copies); required checks to set (Scott's step): `test`, `shots-freeze` now;
  `e2e` his call; `lifecycle` (aggregate only) when #333 lands. CURRENT block: head = your final plugin sha
  (the owner corrects it at landing if a later rebase changes it), "option B, lifecycle jobs held (#333)", gate
  numbers from this round; remove "land-ready pending review".
- `.claude/orchestrate/PROJECT.md` §4: the gates that run in CI are `test`, `e2e`, `shots-freeze`; lifecycle
  stays a required LOCAL gate for landing any `draw-steel-elements` change (unchanged rule) and is not in CI
  yet (#333).
- `docs/handoffs/HANDOFF.md` #323 entry: rewrite to the state after this round — option B chosen by Scott
  2026-12-20 ("lets go with option B."), what lands, what is held and where (#333), the tally, the issues filed
  (#324, #325, #330, #331, #332, #333) and commented (#254, #237, #199), required checks to set, that the four
  flake issues are to be worked by separate agents after landing, that all probe branches are deleted. Leave
  the landed shas as `<set at landing>` for the owner.
- Refresh the ledger copy under `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/` LAST (text + small
  PNGs + the two `gh323-stability-*` JSON folders; nothing over 1 MB).
- Do not stage the `draw-steel-elements` gitlink.

## T4. Gates on the final plugin HEAD (state every number)

`npm run tsc` clean · `npm run lint` 0 errors · `npm run lint:review` 0 errors (report warning counts; a count
that differs from 1 / 42 because of commits develop brought in is fine — say which) · `npx jest` 0 failed
(before the rebase: 15636 passed / 1 skipped; report yours and attribute any difference to develop's commits) ·
`npm run obsidian-lifecycle -- --check-parts` ok.
- If the rebase brought in ANY commit from develop (product code may have changed): run all seven lifecycle
  parts on the default pin, serial, under the host lock (`/home/linuxbrew/.linuxbrew/bin/flock
  /tmp/dse-full-gate.lock`), one blocking call per part with `--part=N/7`: expected 21 / 16 / 9 / 4 / 7 / 4 / 3 ok,
  0 failed. This is now the only lifecycle evidence for the landing. A red scenario: rerun that PART once alone,
  report both results and the FAIL line verbatim, and say whether it is one of the four known flaky scenarios;
  never loosen anything. Also run `DSE_SHOTS_STRICT=1 npm run shots` (private HOME with the 1.15.1 asar, as in
  r4/r7; detached + poll the rc file) and `npm run freeze` — expected rc 0 and `freeze OK (320/320 …)`; a
  `FREEZE VIOLATED` after a develop commit is a STOP (report the names; it means a merged contributor change
  moved print bytes) — and `npm run parity` LAST.
- If the rebase was a no-op (develop still `230514d0`): lifecycle, shots, freeze and parity carry from r4/r7;
  say so, and prove `npm run build-no-check` still gives `main.js`
  `a1ded33f20fc27fe4d3b61e34d447e108b8104452309ecef47892642c3a5b3af` and `styles.css`
  `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536`.

## T5. Push

`git -C <plugin> push --force-with-lease=gh323-ci-gates:90442d73245b7d9f850d794207e15fe429569fc2 origin gh323-ci-gates`
if you rebased (history rewritten), else a plain push. Authorized: this one branch only. This starts PR #326's
run for your HEAD; report the run id (`gh run list -R SteelCompendium/draw-steel-elements --branch gh323-ci-gates
--limit 3`). Do not wait for it, do not rerun anything, do not comment on or edit the PR or any issue, do not
push the superproject, do not touch `develop`.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r11-option-b.md` — executive summary
(≤10 lines): the develop sha rebased onto + commits brought in, final plugin sha, the T1 commit sha and its
proof, docs commits (plugin + superproject shas), every gate number, pushed sha + run id. Include in the body
the full new text of CONTRIBUTING.md's checks section and the exact diff of `plugin-ci.yml` for T1
(`git show <sha> --stat` + the comment you left). Final text: raw facts + paths. `Drive-by fixes:` /
`Follow-ups:` listed separately.
