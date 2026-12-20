# gh323 r11 report: option B (lifecycle jobs held), rebase, docs, gates, push

## Executive summary
- Rebased `gh323-ci-gates` (33 commits) onto origin/develop `83eb1fb9` (was `230514d0`), no conflicts. Develop brought in 5 commits: #313 (tests only), #320, #322, #319, #321 (product code); none touches `package.json`, `.github` or `visual-harness`, so no `npm ci`. Superproject origin/main unchanged (`58b63292`), no rebase there.
- T1 commit `3e4d88f8` `ci: hold the lifecycle jobs until the flaky scenarios are fixed (#323)`: only `.github/workflows/plugin-ci.yml` (6 insertions, 133 deletions). Reverse patch restores `90442d73`'s workflow byte for byte; YAML parses; `e2e` job identical to develop's; `test` and `shots-freeze` unchanged.
- Plugin docs commit `5e15472c` (8 files). Final plugin HEAD `5e15472c`, 35 commits on develop. Pushed (force-with-lease, `90442d73...5e15472c`); PR run **50639552039** (queued at push, not waited for).
- Gates at `5e15472c`: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15659 passed / 1 skipped (342 suites; +23 over 15636, from develop's commits); `--check-parts` ok; lifecycle 64/64 (21/16/9/4/7/4/3 ok, 0 failed; 187/307/375/289/372/290/200 s); strict shots rc 0, 656 PNGs, 685 s, all 656 hashes identical to r7's list; freeze `OK (320/320 ...)`; parity 0 gaps / 0 undeclared / 24 declared. No red scenario, no rerun.
- Superproject docs (dse-verify, PROJECT.md section 4, HANDOFF, ledger copy) in one commit on superproject branch `gh323-ci-gates` (sha at the end), not pushed; the `draw-steel-elements` gitlink is not staged.

## T0: rebase
- `git -C <plugin> fetch origin`; origin/develop = `83eb1fb9abb6f5a534b44e34fdd95c3b4c82542d`.
- `git log --oneline 230514d0..origin/develop`:
  - `83eb1fb9` fix(hero): write state: at the block's own indent when every line is indented (#255) (#321)
  - `cf68b3b9` fix(stamina-bar, hero): apply the Recoveries popover setting to blocks already open (#241) (#319)
  - `e7f6935c` fix(framework): keep the schema's value rewrites for a block pinned to the sidebar (#201) (#322)
  - `9fdc312d` fix(counter): leaving the number box untouched no longer rewrites the value (#257) (#320)
  - `7df328f5` test(sidebar): use fake timers for the persist debounce waits (#137) (#313)
- `git rebase origin/develop`: "Successfully rebased", 33/33, no conflict. `git diff --stat 230514d0 origin/develop -- package.json package-lock.json .github visual-harness` is empty, so no `npm ci`.
- Superproject: `git fetch origin`; origin/main = `58b63292` = the branch's merge-base; nothing to rebase.

## T1: the workflow commit
`git show --stat 3e4d88f8`:
```
3e4d88f8f99ba9519e7b29db0e4a63509738f8aa ci: hold the lifecycle jobs until the flaky scenarios are fixed (#323)

Removes the lifecycle-part matrix and the lifecycle aggregate from Plugin CI. On GitHub's runners
they were red in 6 of 28 runs on four flaky scenarios (#331, #254, #237, #332) and CI has no retries.
#333 adds the jobs back by reverting this commit; the --check-parts drift guard stays in the test job.

 .github/workflows/plugin-ci.yml | 139 ++--------------------------------------
 1 file changed, 6 insertions(+), 133 deletions(-)
```
The whole diff is one hunk, `@@ -369,136 +369,9 @@`: it deletes the `lifecycle-part` job (comment block + job) and the `lifecycle` aggregate (comment + job) at the end of the file and adds exactly this comment in their place:
```
  # ── Lifecycle is NOT a CI job yet (GitHub #323, #333) ───────────────────────────────
  # `npm run obsidian-lifecycle` is run locally. Its two CI jobs (the `lifecycle-part` matrix and the
  # `lifecycle` aggregate) were held back: on GitHub's runners they were red in 6 of 28 runs on four flaky
  # scenarios (G-S7a #331, G-S61 #254, G-S115 #237, G-S83 #332), and this workflow has no retries.
  # #333 adds them back by reverting the commit that removed them. The `test` job still runs the
  # `--check-parts` drift guard, and `shots-freeze` still reads the lifecycle pin.
```
Proofs (scratch folder `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r11-impl/`, files `t1-*`):
- The reverse patch (`git diff HEAD~1 HEAD -R`) applied to the new file equals `HEAD~1`'s file (`cmp` identical), and `HEAD~1`'s workflow equals `90442d73`'s workflow (sha256 `090b5b48...` both). So reverting the commit brings both jobs back identical to `90442d73`.
- YAML parse with the repo's `yaml` package under devbox: jobs `test,e2e,shots-freeze`; the `e2e` job is JSON-identical to `230514d0`'s and to `83eb1fb9`'s (`t1-yaml.log`, rc 0). `git diff 230514d0 HEAD -- plugin-ci.yml` has two hunks, `@@ -53,6 +53,11 @@` (the `--check-parts` step in `test`) and `@@ -260,3 +265,113 @@` (`shots-freeze` appended); nothing between lines 105 and 268 (the `e2e` job).
- The `test` job is untouched, including its `Lifecycle part table covers every scenario` step.

## T2: docs in the plugin repo (`5e15472c`)
Files: `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.repo-docs/ci-cd.md` (job-list row; the lifecycle section is now "not a CI job yet (held, #333)" with the tally, the measured behaviour of the held jobs and the revert instruction; check names `test`, `e2e`, `shots-freeze`, and the `lifecycle` aggregate when #333 lands), `.repo-docs/development.md`, `.repo-docs/troubleshooting.md` (new section: the four flaky scenarios with part numbers 1/4/7/5, issue numbers, "run that part once more and report both"; the drift-guard section no longer says seven cells fail), `e2e/README.md` (CI paragraph), `visual-harness/README.md` (lifecycle section), `AGENTS.md` (two one-line facts). 71 insertions, 29 deletions.

New text of CONTRIBUTING.md's checks section, then its macOS/Windows section (verbatim from the file at `5e15472c`):

~~~markdown
## Run these checks before you open the PR

Run all eight from the repo root. Each one must pass. The first four take a few minutes.
`npm run e2e` takes about 6 to 12 minutes, `npm run shots` about 12, `npm run obsidian-lifecycle` about 35,
`npm run freeze` a few seconds.

CI runs seven of the eight on every pull request (`test` runs the first four, `e2e`, and `shots-freeze` runs
`shots` and `freeze`). **`npm run obsidian-lifecycle` is not a CI job yet**, so nobody else runs it for you
(issue #333 tracks adding it): run it yourself and say in the PR that you ran it and its result, or that
you could not (macOS and Windows).

| Command | Passing looks like |
|---|---|
| `npm run tsc` | no errors, exit code 0 |
| `npm run lint` | `0 errors`, exit code 0 (a warning may be listed; it does not fail the check) |
| `npm run lint:review` | `0 errors`, exit code 0; warnings are allowed (see below) |
| `npx jest` (or `npm test`) | every suite passes: no `failed` in the `Test Suites:` or `Tests:` summary lines, exit code 0 |
| `npm run e2e` | `OBSIDIAN-E2E done: ... 0 failed ...` and `coverage: Y/Y pairs`, exit code 0 |
| `npm run obsidian-lifecycle` | `OBSIDIAN-LIFECYCLE done: 64/64 ok, 0 failed`, exit code 0. It is 64 scenarios and about 35 minutes. `npm run obsidian-lifecycle -- --part=N/7` runs one of its seven parts (N is 1 to 7; CI will run them as a matrix, #333); each prints `done: n/n ok, 0 failed` |
| `npm run shots` | exit code 0 and no `FAIL` line. It writes about 650 PNGs to `visual-harness/shots/` (gitignored) |
| `npm run freeze` | `freeze OK (N/N ...)`, exit code 0. Run it right after a full `npm run shots` |

`lint:review` mirrors the automated scan Obsidian runs on community plugins. Plugin CI runs
it and fails on errors only. Please do not add new warnings in `src/` or `main.ts` either:
the maintainer has to clear them before a release.

Do not judge a gate by piping it into `tail` or by echoing `$?` inside a wrapper: both can
report success for a failing run. [`.repo-docs/troubleshooting.md`](.repo-docs/troubleshooting.md)
explains this, the stale `main.js` that makes jest fail, and jest timeouts on a loaded
machine.

Four lifecycle scenarios have failed on GitHub's runners without a product cause, which is why it is not
a CI job yet. If exactly one of them fails for you and your change does not touch that area, run that
part once more and report both results in the PR. See
[`.repo-docs/troubleshooting.md`](.repo-docs/troubleshooting.md).


### macOS and Windows

Run `npm run tsc`, `npm run lint`, `npm run lint:review` and `npx jest`, and say in the PR
which of the other four you could not run. CI runs seven of the eight on every PR; the one it does not
run is `npm run obsidian-lifecycle`, so say in the PR that you could not run it.

- `npm run e2e` and `npm run obsidian-lifecycle` are written for Linux (Xvfb and a Linux Obsidian build).
  On macOS and Windows `npm run obsidian-lifecycle` stops with exit code 2 ("the pinned Obsidian
  is the Linux build").
- `npm run shots` is not supported on Windows (`visual-harness/shoot.mjs` builds a `file://`
  URL that is not Windows-safe; not tried on a Windows machine). On macOS it prints
  `shots fonts: NOT PORTABLE` and carries on, but the harness itself says the PNG bytes cannot match
  the Linux baseline, so `npm run freeze` means nothing there. Use CI's result.

~~~

## T3: docs in the superproject worktree
(see the end of this report for the commit sha)
- `.claude/skills/dse-verify/SKILL.md`: battery row 4 says lifecycle is NOT a CI job yet (option B, #333), a required LOCAL gate, red in 6 of 28 GitHub runs on G-S7a #331 / G-S61 #254 / G-S115 (g) #237 / G-S83 `form lp` #332; the "on every PR in CI" claim about the 1.15 hover slice now says "locally". The CI bullet block is rewritten: three jobs (`test`, `e2e`, `shots-freeze`); required checks `test` and `shots-freeze` now, `e2e` Scott's call, aggregate `lifecycle` when #333 lands; a "Lifecycle held (#333)" bullet with the real tally (lifecycle 28 runs / 6 red, about 202 cell-runs / 6 red, the four scenarios and issues, runners not slower, all six 01:00-02:30 UTC 2026-12-20; shots-freeze 29 / 0; e2e 17 / 0 and 8 of 57 the week before, #325; test 17 / 0), how to re-add (revert the one commit), and the proving technique (throwaway branch, one part as a matrix of 40-60 copies); a bullet with what the held jobs did as measured on GitHub (cell minutes, cache, red-path proof run ids 50555779604, 50555484638, 50555807434). The early 3/3 stability table is gone from CURRENT. CURRENT: head `5e15472c`, develop `83eb1fb9`, option B, this round's gate numbers; "land-ready pending review" removed.
- `.claude/orchestrate/PROJECT.md` section 4: CI runs `test`, `e2e`, `shots-freeze`; lifecycle stays a required LOCAL gate and is not in CI yet (#333); required-check names.
- `docs/handoffs/HANDOFF.md`: the #323 entry rewritten for option B (what lands, what is held and where, the tally, issues filed #324 #325 #330 #331 #332 #333 and commented #254 #237 #199, required checks, flake issues to be worked by separate agents after landing, probe branches deleted); landed shas `<set at landing>`.
- Ledger copy refreshed last under `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/` (nothing over 1 MB).

## T4: gates on the final plugin HEAD `5e15472c`
All run through devbox with script files that write their own rc (`gate.sh`, `part.sh`, `shots.sh`, `parity.sh` in the scratch folder). Every gate ran after the docs commit, on the final head `5e15472c` (the tree was clean, `git status` empty, before and after).

| Gate | Result | Log |
|---|---|---|
| `npm run tsc` | clean, rc 0 | `g-tsc.log` |
| `npm run lint` | `1 problem (0 errors, 1 warning)`, rc 0 | `g-lint.log` |
| `npm run lint:review` | `42 problems (0 errors, 42 warnings)`, rc 0 (same 1 / 42 as before the rebase) | `g-lintreview.log` |
| `npx jest` | `Test Suites: 1 skipped, 341 passed, 341 of 342 total`; `Tests: 1 skipped, 15659 passed, 15660 total`; rc 0; 194 s | `g-jest.log` |
| `npm run obsidian-lifecycle -- --check-parts` | `parts ok: 7 parts, 64 scenarios, each in exactly one part`, rc 0 | `g-checkparts.log` |
| lifecycle parts 1..7 (`--part=N/7`, default pin 1.15.1, serial, each under `flock /tmp/dse-full-gate.lock`) | 21/21 · 16/16 · 9/9 · 4/4 · 7/7 · 4/4 · 3/3 ok, 0 failed, all rc 0 = 64/64; wall (rc to rc, build + start-up included) 187 / 307 / 375 / 289 / 372 / 290 / 200 s | `life-p1..7.log`, `life-p1..7.rc` |
| `DSE_SHOTS_STRICT=1 npm run shots` (private HOME with the 1.15.1 asar, sha256 `42bf7f34...`) | rc 0, 09:35:39 to 09:47:04 = 685 s, 656 PNGs (none older than the start); button host-leak 165 kinds / 990; modal button host-leak 46 kinds / 276; capture clip 152 + 42; `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` | `g-shots.log` |
| `npm run freeze` | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`, rc 0 | `g-freeze.log` |
| `npm run parity` (last) | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 | `g-parity.log` |

- Jest: 15636 before the rebase, 15659 now (+23). Develop's five commits add 14 `it(` lines in test files plus parametrized cases; one skipped test, as before.
- Load: it was 20-34 at the start (other agents' jest and probe runs); it fell below 10 during part 1 (10.2 then 7.3) and was 0.1-0.8 for parts 2-7. No part was red, so no rerun.
- All 656 PNG hashes equal `gh323-r7-shots.sha256` (0 differing lines; list `r11-shots.sha256` in the scratch folder), so develop's five commits moved no screenshot byte, and the 320 print PNGs match the baseline.
- e2e was not part of this brief's gate list and was not run locally; it runs on the PR. `main.js` / `styles.css` hashes were not recomputed (develop moved, so the `a1ded33f` / `0e8d6e3c` carry no longer applies).

## T5: push
`git -C <plugin> push --force-with-lease=gh323-ci-gates:90442d73245b7d9f850d794207e15fe429569fc2 origin gh323-ci-gates` -> `+ 90442d73...5e15472c gh323-ci-gates -> gh323-ci-gates (forced update)`. `gh run list -R SteelCompendium/draw-steel-elements --branch gh323-ci-gates --limit 3`: run **50639552039** (`pull_request`, status `queued` at 14:47:47Z; the displayed title is the PR's old title). The previous runs listed are 50561713181 (red, old head) and 50555484638. Nothing else was touched on GitHub: no comment, edit or rerun; superproject not pushed; `develop`/`main` untouched; no branch deleted. No Co-Authored-By or Claude text in any of the 35 commits (`git log origin/develop..HEAD --format=%B | grep -ci 'co-authored\|claude'` = 0).

## Drive-by fixes
- None.

## Follow-ups (left alone)
1. `.github/workflows/plugin-ci.yml` line 56 (in the `test` job) still says "the seven parts the `lifecycle-part` job runs"; the brief said keep `test` byte for byte, so it was left. #333's revert makes it true again; until then it names a job that does not exist.
2. Stale comments in source files that name the held jobs: `visual-harness/obsidian-lifecycle.pin.mjs` line 4 ("the `lifecycle-part` job in .github/workflows/plugin-ci.yml") and `visual-harness/obsidian-lifecycle.mjs` line 247 ("CI runs one per job"). Not touched (code files, outside the docs scope).
3. The PR #326 title and body still describe lifecycle-in-CI; the owner edits them.
4. `.repo-docs/ci-cd.md` keeps `e2e` in "Check names to require"; whether to require it is Scott's call (stated in dse-verify and the handoff, not in that file).
5. Concurrent load from other agents (20-34 at the start) means part 1 ran at load 7-10; all parts were green, so no effect seen.

## Superproject commit
`aa72166b` on `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates` branch `gh323-ci-gates` (on top of `259078ba`; not pushed; only `.claude/orchestrate/PROJECT.md`, `.claude/skills/dse-verify/SKILL.md`, `docs/handoffs/HANDOFF.md` and the ledger copy; the `draw-steel-elements` gitlink is still unstaged `M`). The ledger copy contains this report without this section.
