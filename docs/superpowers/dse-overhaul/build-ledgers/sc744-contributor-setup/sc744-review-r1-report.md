# SC-744 independent review, round 1

**Verdict: FIX FIRST** (a small doc-only fix round; no BLOCKER or HIGH, CI change is correct).
Counts: BLOCKER 0 / HIGH 0 / MEDIUM 4 / LOW 9 / INFO 8.
- Reviewed dse `036f6fe0..9987b824` (5 commits) and superproject `4cd71524`. Worktree left as found (status diffed before and after).
- CI step is correct: YAML parses, step order is npm ci > tsc > Lint > lint:review > Test. Errors only: innerHTML gives rc 1, a restricted disable gives rc 1, warnings only gives rc 0. A fresh clone with no build output prints the same 42-warning output as the worktree, so lint:review does not depend on build output.
- Stale `main.js` reproduced end to end, and the documented `rm -f main.js styles.css` fix works. The exit-code trap claims also reproduced (plain bash and devbox).
- MEDIUMs: (1) the development.md jest pass criterion passes a run where a suite failed to load. (2) The AGENTS.md pointer states contributor rules to every agent, which conflicts with maintainer work (CHANGELOG in feature commits, branches with several commits). (3) "Don't edit package.json" is a blanket ban, but dependency PRs must edit it. (4) troubleshooting says a jest timeout is "usually load"; the source says the opposite.
- Branch is 2 commits behind origin/develop (`80332f81`). It rebases cleanly in scratch, and tsc/lint/lint:review stay rc 0 after the rebase (warnings 1 / 42).
- All five ticket bullets are covered. No Linear keys or AI attribution in dse commits. No src/test/e2e or CHANGELOG change. The skill edit is only step 2b and one pointer paragraph.

Paths below: `P` = `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements`,
`R` = `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-rev-q7m2`.

## MEDIUM

### M1. The jest pass criterion in development.md passes a run where a suite failed to load
- `P/.repo-docs/development.md:95`: "Every suite passes: the summary shows `Tests: ... passed` and no `failed`." `P/CONTRIBUTING.md:51` points at the same line ("no `failed` in the `Tests:` summary"), but it also says "exit code 0", which saves it there.
- **Probe** (`R/clone-jestsuite.sh`, log `R/jest-suitefail.log`): a test file whose import fails, run beside a passing file, printed `Test Suites: 1 failed, 1 passed, 2 total` / `Tests:       7 passed, 7 total`, rc 1. The `Tests:` line has no `failed` in it. A broken import, a syntax error or a stale-bundle crash at import time all fail this way.
- **Scenario:** a contributor follows development.md, reads only the `Tests:` line, and opens a PR while a suite is red. Commit 9987b824 moved the CONTRIBUTING wording to this same `Tests:` line.
- **Fix:** development.md:95 → "Every suite passes: neither the `Test Suites:` line nor the `Tests:` line contains `failed`, and the exit code is 0. A few `skipped` tests (and one skipped suite) are normal." CONTRIBUTING.md:51 → "no `failed` in the `Test Suites:` or `Tests:` summary lines, exit code 0".

### M2. The AGENTS.md pointer states contributor-only rules to every agent, maintainer agents included
- `P/AGENTS.md:9-11`: "Pull requests target `develop` (not `main`), one commit each, linked to its issue; run the checks and leave `CHANGELOG.md` and versions to the maintainer. Read CONTRIBUTING.md before changing or proposing anything."
- **Scenario:** AGENTS.md is the instruction file the maintainer's own agents read. The maintainer's workflow edits `CHANGELOG.md` in feature commits (develop history: `5e6d6994` SC-733, `147961a3` SC-393, `5221cd39` SC-693, `80332f81`). Its branches also land several commits, and this branch has 5. A maintainer-side agent that reads this unscoped rule may refuse to write the Unreleased entry, or squash work it should not.
- **Fix:** scope it to outside contributors, for example: "**Outside contributors:** pull requests target `develop` (not `main`), one commit each, linked to an issue; leave `CHANGELOG.md` and versions to the maintainer. See [`CONTRIBUTING.md`](CONTRIBUTING.md). (Maintainer work follows its own flow and is not bound by these PR rules.)"

### M3. "Do not edit package.json" is a blanket ban, but dependency and script changes must edit it
- `P/.github/pull_request_template.md:15`: "I did not edit `CHANGELOG.md`, `package.json`, `manifest.json` or `versions.json`". `P/CONTRIBUTING.md:71`: "leave `package.json`, `manifest.json` and `versions.json` alone."
- **Scenario:** a contributor whose fix needs a new dependency or script cannot tick the box truthfully. Either they don't send the PR, or they tick a false box. The intent is the **version** field, per the brief: "Don't bump versions / manifest.json / versions.json".
- **Fix:** CONTRIBUTING.md:71 → "**Do not change versions**: leave the `version` field in `package.json`, and `manifest.json` and `versions.json`, alone." Template:15 → "I did not edit `CHANGELOG.md`, `manifest.json`, `versions.json` or the `version` in `package.json`".

### M4. troubleshooting says a jest timeout is "usually load"; the source says it is a real hang until proven otherwise
- `P/.repo-docs/troubleshooting.md:54`: "**Cause:** usually load."
- The source skill (`workspace/.claude/skills/dse-verify/SKILL.md`, "Jest timeouts under load"): "An 'Exceeded timeout of 30000 ms' is now a real hang until proven otherwise: re-run the suite alone first, do not blame load." The 30 s timeout was raised so that load no longer trips it, which is why the presumption was flipped.
- **Scenario:** a contributor sees a timeout, reads "usually load", and calls a real hang a flake. CI then fails the PR, or a reviewer spends time on it.
- **Fix:** replace the Cause line with "**Cause:** treat it as a real hang until proven otherwise. The 30 s timeout is about 6x what these tests take alone, so load alone rarely reaches it, though a very busy machine can." Keep the Fix paragraph as it is (re-run alone first).

## LOW

### L1. The base-branch UI steps do not match GitHub, and the create-time path is missing
- `P/CONTRIBUTING.md:11-12`: "click **Edit** next to its title, open the base-branch dropdown, choose `develop` and save."
- GitHub docs ("Changing the base branch of a pull request", fetched today): "Next to the pull request title, click **Edit title**", then pick from the base-branch dropdown, then "click **Change base**" in a confirmation dialog. There is no "save" step for the base. The doc also never says how to pick `develop` when opening the PR, which is the main path.
- **Fix:** "When you open the PR, set the **base** dropdown on the compare page to `develop`. If you already opened it against `main`: on the PR page click **Edit title** (or **Edit**) next to the title, choose `develop` in the base-branch dropdown, and confirm with **Change base**. With the GitHub CLI: `gh pr edit <number> --base develop`. If GitHub then reports conflicts, rebase your branch onto `upstream/develop`."

### L2. The documented branch command makes a bare `git push` fail, and git's hint then points at upstream
- `P/CONTRIBUTING.md:19`: `git switch -c my-change upstream/develop`. CONTRIBUTING.md:37-38 says "force-push" but gives no push command.
- **Probe** (`R/gitpush/`, local bare repos): after these exact commands, `git push` gave rc 128 with "fatal: The upstream branch of your current branch does not match the name of your current branch", and its first suggestion was `git push upstream HEAD:develop`. The branch tracks `upstream/develop`.
- **Fix:** use `git switch --no-track -c my-change upstream/develop`, then add `git push -u origin my-change` (first push) and `git push --force-with-lease` (after amending). Also move the "start a branch" snippet after Set up step 1, so the fork exists first. A fork made with GitHub's default "Copy the main branch only" has no `develop`, which is why the snippet uses `upstream`; one clause could say so.

### L3. e2e: "The last line is OBSIDIAN-E2E done" is not true for a full run
- `P/.repo-docs/development.md:96`. The implementer's own full run (`.../sc744-impl-r1x7/gate-e2e.log`) ends with `OBSIDIAN-E2E coverage driven: 577 (control, kind) pair(s) -> .../coverage.json` after the `done` line. e2e/README also prints a "pointer NOT parked" warning after `done` when that happens.
- **Fix:** "The summary line reads `OBSIDIAN-E2E done: …` (near the end; one or two lines may follow it)."

### L4. The e2e exit-2 troubleshooting entry leaves out the cause a contributor is most likely to hit
- `P/.repo-docs/troubleshooting.md:73` lists no Xvfb, a build failure, or an unknown `--only` id. `e2e/run.mjs:11-14` and e2e/README also exit 2 on "`.skip` / `.only` / `xit` / `xdescribe` in a selected spec, which names `file:line`".
- **Fix:** append ", or a `.only` / `.skip` / `xit` / `xdescribe` left in a spec (the output names the `file:line`)".

### L5. lint:review scope is described as "the whole repo"
- `P/.github/workflows/plugin-ci.yml:39`: "It runs the stock obsidianmd rules over the whole repo". The script lints only `src main.ts e2e visual-harness jest.config.ts package.json`, and ignores `*.js/*.mjs/*.cjs`. `test/`, `tools/` and `scripts/` are not linted.
- **Probe** `R/probe4-testdir.log`: an `innerHTML` file in `test/` gave rc 0, still 42 warnings. That is fine as policy, but the comment is wrong. The config header also says 0.6.0's `recommended` skips e2e paths for most obsidianmd rules, so "catches what plain `lint` deliberately switches off (e2e/ …)" overstates it.
- **Fix:** "It runs the stock obsidianmd rules over src/, main.ts, e2e/ and visual-harness/ (scope: the header of eslint.review.config.mjs), ignoring the per-directory rule offs in eslint.config.mjs." Also, `P/.repo-docs/ci-cd.md:21` "Added in SC-744." means nothing to a contributor; drop it.

### L6. The install command differs across the contributor docs
- `P/README.md:163` "`npm i` to install deps" and `P/.repo-docs/index.md:23` "`npm i`". CONTRIBUTING and development.md say `npm ci`, and explain why.
- **Fix:** change both to `npm ci`.

### L7. "Warnings are allowed" with no request to avoid adding new ones in shipped code
- CONTRIBUTING.md:50 and development.md lint:review row. The config header (`P/eslint.review.config.mjs:28-29`) says warnings in `src/` and `main.ts` must be 0 before a release (except the documented trash-file one). A community PR (#311/#312) has already added one: `src/model/CompendiumDestination.ts:85 obsidianmd/hardcoded-config-path`. D2 (errors-only CI) stands; this is about guidance only.
- **Fix (owner's call):** one sentence: "Don't add new warnings in `src/` or `main.ts`; the maintainer has to clear them before a release."

### L8. Tone: "(we checked)"
- `P/.repo-docs/troubleshooting.md:37`. **Fix:** drop the parenthetical.

### L9. The e2e download size undersells the local disk use
- CONTRIBUTING.md:58 and development.md say "about 530 MB". e2e/README (Cache) says "~1 GB per version set" locally. This machine's `~/.cache/dse-e2e-obsidian` is 998 MB. 530 MB is the CI cache figure.
- **Fix:** "downloads a pinned Obsidian on the first run (about 1 GB on disk, cached under `~/.cache/dse-e2e-obsidian`)".

## INFO

- **I1 Rebase needed at landing.** origin/develop is `80332f81` (+`f3b8408d` #310, +`80332f81` changelog), and the branch is on `036f6fe0`. In a scratch clone the branch rebased cleanly (`R/rebase.log`). Gates on the rebased clone: tsc rc 0, lint rc 0 (1 warning), lint:review rc 0 (42 warnings, 21 s).
- **I2 lint:review needs no build output.** In a fresh clone (no `main.js`, `styles.css` or `visual-harness/dist`), the output after `npm ci` matched the worktree's byte for byte, once paths were normalised (`R/clone-lintreview.log` vs `R/wt-lintreview.log`).
- **I3 Skill re-baseline follow-up (outside this diff).** dse-verify rows 1/2 still say lint is "clean (no output)", but lint now prints 1 warning. Row 2b still says "41 at `1c7300bd`", and it is now 42. The implementer already listed this.
- **I4 Node engines.** jest (jest.config.ts through ts-node, which is installed) and a DOM suite pass on Node 22.22.3 (`R/node22.log`). Exactly 22.15 was not tested.
- **I5 e2e on macOS/Windows, not runnable here.** `e2e/run.mjs` has no platform branch. `resolveXvfb()` tries `XVFB_BIN`, then `which Xvfb`, then the repo's devbox profile, then `devbox install`. If all fail it throws `EnvError('Xvfb not found …')`, which is exit 2. That supports "written for Linux" and "exits 2 when there is no Xvfb"; behaviour beyond that on macOS (for example, XQuartz's Xvfb on PATH) is unverified.
- **I6 Stale main.js has other sources too.** `npm run e2e` (run.mjs:479 runs `build-no-check`), `npm run dev` and `obsidian-lifecycle` all write `main.js`. e2e is last in the check order, so going back to jest after e2e is the common case. The general "delete a built main.js before running jest" note covers it. Optionally name e2e there.
- **I7 eslint.review.config.mjs drive-by.** The new header text is accurate (CI gate, errors only). The pre-existing sentence on lines 28-29 ("Warnings in src/ and main.ts must be 0 too except …") is now false on develop because of the CompendiumDestination warning. That is a release-time concern, not this diff's.
- **I8 Main checkout dirt that is not mine.** `workspace` status shows ` M draw-steel-elements` and `?? docs/superpowers/dse-overhaul/build-ledgers/release-7.0.3/`; the session's start snapshot was clean. I wrote only this report there.

## Coverage of the ticket bullets
target `develop` (CONTRIBUTING:6-9, template, README:165, ci-cd) ✓; fixing a PR opened against `main` ✓ (wording: L1); one commit per PR ✓ (CONTRIBUTING:37); linked issue ✓ (CONTRIBUTING:39, template `Fixes #`); don't edit CHANGELOG ✓ (CONTRIBUTING:70, README:189, template); the five checks with pass criteria ✓ (criterion fix: M1); releases maintainer-only ✓ (CONTRIBUTING:72, README:189). Part 3 content (battery, stale main.js, exit-code trap, jest timeouts) ✓, with no freeze, parity, camera, landing or workspace paths.

## Scope and hygiene
- dse diff: 10 files, docs/CI/config comment only; no src/, test/, e2e/ or CHANGELOG change; no default-branch change.
- dse commit bodies: no `SC-` keys, no Co-Authored-By or AI lines (`git log --format=%B 036f6fe0..HEAD`).
- Superproject `4cd71524` changes only `.claude/skills/dse-verify/SKILL.md`: 3 insertions and 1 deletion (the step 2b row and one "Contributor copy" paragraph).
- Grep of the added lines: no `/home/`, `worktrees/`, `.superpowers`, Linear, Fable, dispatcher or orchestration terms. `SC-` keys appear only in the CI YAML and config comments, as in the existing file style and each with an explanation, and in ci-cd.md:21 (L5). devbox is always presented as optional, with a plain-Node path.

## Probe results (all through `devbox run -c P -- bash <script>`, rc captured inside the script)
| Probe | Result | Log |
|---|---|---|
| worktree `npm run tsc` | rc 0 | `R/wt-tsc.log`, `.rc` |
| worktree `npm run lint` | rc 0, `1 problem (0 errors, 1 warning)` | `R/wt-lint.log`, `.rc` |
| worktree `npm run lint:review` | rc 0, `42 problems (0 errors, 42 warnings)` | `R/wt-lintreview.log`, `.rc` |
| fresh clone: `npm ci` > tsc > lint > lint:review | rc 0/0/0/0; no build artifacts present; output identical to worktree | `R/clone-npmci.log`, `R/clone-tsc.log`, `R/clone-lint.log`, `R/clone-lintreview.log`, `R/clone-artifacts-before.txt` |
| lint:review + `innerHTML` in src | rc 1, `44 problems (1 error, 43 warnings)`, `no-unsanitized/property` | `R/probe1-innerhtml.log` |
| lint:review + `x: any` only | rc 0, `43 problems (0 errors, 43 warnings)` | `R/probe2-warnonly.log` |
| lint:review + `eslint-disable-next-line no-console` | rc 1, `Disabling 'no-console' is not allowed` | `R/probe3-disable.log` |
| lint:review + `innerHTML` in test/ | rc 0 (outside scope) | `R/probe4-testdir.log` |
| stale main.js A: no main.js | rc 0, 18 passed | `R/stale-A-nomain.log` |
| stale main.js B: current production bundle | rc 0, 18 passed (a fresh bundle is harmless) | `R/stale-B-freshmain.log` |
| stale main.js C: source changed after build, relative `../main` import | rc 1, `Expected "function" / Received "undefined"` (jest loaded main.js) | `R/stale-C-stalemain.log` |
| stale main.js D: `rm -f main.js styles.css`, re-run | rc 0, 1 passed | `R/stale-D-afterfix.log` |
| jest summary when a suite fails to load | rc 1; `Test Suites: 1 failed`; `Tests: 7 passed, 7 total` | `R/jest-suitefail.log` (M1) |
| exit-code trap, plain bash | `false \| tail` 0; `false \| tee` 0; pipefail 1; redirect-then-echo 1 | `R/trap-plain.log` |
| devbox `bash -c 'false; echo rc=$?'` | prints `rc=0`, outer 0 | `R/trap-devbox-echo.log` |
| devbox `bash -c 'false'` bare | outer rc 1 | `R/trap-devbox-bare.log` |
| devbox `bash -c 'npm run nonexistent \| tail -1'` | outer rc 0 | `R/trap-devbox-pipe.log` |
| jest on Node 22.22.3 | rc 0, 25 passed | `R/node22.log`, `R/node22.rc` |
| plugin-ci.yml parse (yq) + test-job step order | rc 0; npm ci, Type check, Lint, Lint (Obsidian review mirror), Test, Bundle must build, … | `R/yaml-steps.log` |
| actionlint | not installed; not run | n/a |
| rebase onto origin/develop 80332f81 (scratch) | clean; tsc 0, lint 0, lint:review 0 (42 warnings, 21 s) | `R/rebase.log`, `R/rebased-*.log`, `.rc` |
| `git push` after the documented `git switch -c … upstream/develop` | rc 128, name-mismatch fatal | `R/gitpush/` (L2) |
| implementer logs spot-check | jest `15547 passed, 2 skipped`, rc 0; e2e `1015/1029 ok, 0 failed, 14 known-bug, 564/564`, rc 0; lifecycle p1-p6 rc 0, p7 2/3 (G-S112 only) | `.../sc744-impl-r1x7/` |
| worktree status before/after | identical (` M draw-steel-elements` in superproject, plugin clean); HEAD 9987b824 | `R/status-before-*.txt`, `R/status-after-*.txt` |

Scripts: `R/wt-gates.sh`, `R/clone-ci.sh`, `R/clone-lintprobes.sh`, `R/clone-stalemain.sh`, `R/clone-jestsuite.sh`, `R/trap-plain.sh`, `R/clone-node22.sh`, `R/clone-rebased-lint.sh`. The scratch clone `R/clone/` is rebased onto 80332f81 and has its probe files removed.
