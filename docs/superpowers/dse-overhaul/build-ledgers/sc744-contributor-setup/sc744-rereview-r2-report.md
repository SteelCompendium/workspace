# SC-744 scoped re-review, round 2

**Verdict: LAND.** Counts: BLOCKER 0 / HIGH 0 / MEDIUM 0 / LOW 2 / INFO 4.
- All 16 ruled items (M1-M4, L1-L9, I1, I3, I7) are present and correct. None regressed.
- Rebase: the branch base is origin/develop `052e838a` (fetched today; it is also tag `7.0.3` and origin/main). The 3 commits change 10 files, all docs, CI or config comments. No src/test/e2e, CHANGELOG or version edits. No Linear keys or AI attribution in commit messages.
- Gates re-run here at `b5b8ebce`: tsc rc 0; lint rc 0 (1 warning); lint:review rc 0 (42 warnings). The fix round's logs match its report (jest 337 suites passed, 0 failed; e2e 1017/1030, 0 failed, 564/564; lifecycle 63/64, G-S112 only), and every log is newer than the commits.
- Probes: the M1 criterion now catches a suite that fails to load (`Test Suites: 1 failed` with `Tests: 2 passed`, rc 1). The documented git commands work end to end against bare repos (`push -u`, then `--force-with-lease`). `gh pr edit --base` exists. The CI YAML parses, with the step order unchanged.
- **Sha question (N1): cite `052e838a` (7.0.3), not `b5b8ebce`.** lint and lint:review output at `052e838a` is byte-identical to `b5b8ebce`, and `052e838a` is already on develop and main. This is a 2-token superproject edit, with no dse change and no re-review needed.
- N2 (LOW): troubleshooting.md:49 still gives `Tests: ... failed` alone as the summary to read, the half-criterion M1 fixed elsewhere.
- Superproject `4cd71524`+`29df2541` rebases cleanly onto origin/main `3268a3e3`, which edited the same SKILL.md.
- Worktree, superproject and main checkout `git status` are identical before and after.

`P` = `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements`;
`K` = `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/.claude/skills/dse-verify/SKILL.md`;
`R` = `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-rr2-k4p9`.

## Round-1 findings: status

| ID | Status | Where / evidence |
|---|---|---|
| M1 | verified | `P/.repo-docs/development.md:95`: neither the `Test Suites:` line nor the `Tests:` line may contain `failed`, and the exit code must be 0. `P/CONTRIBUTING.md:57` uses the same criterion. Probe `R/jest-suitefail.log`: `Test Suites: 1 failed, 1 passed` / `Tests: 2 passed, 2 total`, rc 1. The new wording fails this run; the old wording passed it. |
| M2 | verified | `P/AGENTS.md:9-12` starts with "**Outside contributors:**" and ends with "Maintainer work follows its own flow and is not bound by these PR rules." |
| M3 | verified | `P/CONTRIBUTING.md:79-80` bans only the `version` field in package.json, plus manifest.json and versions.json. Template `P/.github/pull_request_template.md:15` matches. |
| M4 | verified | `P/.repo-docs/troubleshooting.md:54`: "treat it as a real hang until proven otherwise", 30 s, "about 6 times"; this matches `testTimeout: 30000` at `P/jest.config.ts:59`. The Fix paragraph is unchanged. |
| L1 | verified | `P/CONTRIBUTING.md:10` (base dropdown on the compare page), `:12-15` (Edit / Edit title, **Change base**, `gh pr edit <number> --base develop`, rebase on conflict). `R/gh-help.log:20`: `-B, --base branch  Change the base branch for this pull request` (gh 2.23.0, rc 0). |
| L2 | verified | `P/CONTRIBUTING.md:24-32`: the branch is made after the fork/clone step, and the "Copy the main branch only" note is there. `--no-track` at `:31`; `push -u origin my-change` at `:42`; `--force-with-lease` at `:44`. Probe `R/gitpush.log` (git 2.34.1; the fork has only `main`): add/fetch/switch rc 0; `push -u` rc 0, upstream = `origin/my-change`; amend then `--force-with-lease` rc 0 (forced update); bare `git push` rc 0. The r1 name-mismatch fatal is gone. |
| L3 | verified | `P/.repo-docs/development.md:96`: "near the end of the output; a line or two may follow it". |
| L4 | verified | `P/.repo-docs/troubleshooting.md:74-75` lists `.only` / `.skip` / `xit` / `xdescribe` with `file:line`. Matches `P/e2e/run.mjs:126` (the scanner covers `.skip(`/`.only(` on it/describe/knownBug, plus `xit(`/`xdescribe(`). |
| L5 | verified | The `P/.github/workflows/plugin-ci.yml:38-41` comment names src/, main.ts, e2e/ and visual-harness/ and points at the config header. The overstatement is gone. `P/.repo-docs/ci-cd.md` no longer has "Added in SC-744." (no `SC-` in the file). |
| L6 | verified | `P/README.md:163` and `P/.repo-docs/index.md:23` both read `npm ci`. |
| L7 | verified | `P/CONTRIBUTING.md:61-62` and `P/.repo-docs/development.md:94` ask contributors not to add warnings in `src/`/`main.ts`. CI stays errors-only (D2). |
| L8 | verified | "we checked" appears 0 times in `P/.repo-docs/troubleshooting.md`. |
| L9 | verified | `P/CONTRIBUTING.md:65` and `P/.repo-docs/development.md:101`: "about 1 GB on disk, cached under `~/.cache/dse-e2e-obsidian`". |
| I1 | verified | `git fetch` today: origin/develop = `052e838a` = merge-base(HEAD, origin/develop) = tag `7.0.3`. `origin/develop..HEAD` = `6af15d12`, `7cabd664`, `b5b8ebce`. |
| I3 | verified (see N1 on the cited sha) | `K:32`, row 2: **0 errors**, 1 warning, `hardcoded-config-path` in `CompendiumDestination.ts`, from #311; blame confirms `1909ea69 … (#311)`. `K:33`, row 2b: 42 warnings, with 41 at `1c7300bd` kept (that sha is an ancestor of develop). Measured here: lint 1 warning, lint:review 42. |
| I7 | verified | `P/eslint.review.config.mjs:28-32`: "should be 0 too except" trash-file and, since #311, `hardcoded-config-path` in CompendiumDestination.ts. Measured: the only src/ or main.ts files in the lint:review output are `main.ts` and `src/model/CompendiumDestination.ts` (`R/wt-lintreview.log`). |
| I6 (applied lightly) | verified | `P/.repo-docs/development.md:107-109` names `npm run e2e`, `npm run dev` and `npm run obsidian-lifecycle` as other writers of `main.js`. |

## Scope and hygiene
- `git diff --stat origin/develop..HEAD` shows 10 files: `.github/pull_request_template.md`, `.github/workflows/plugin-ci.yml`, `.repo-docs/{ci-cd,development,index,troubleshooting}.md`, `AGENTS.md`, `CONTRIBUTING.md`, `README.md`, `eslint.review.config.mjs`. Diffing `src test e2e CHANGELOG.md package.json manifest.json versions.json` gives empty output.
- Commit bodies (`git log --format=%B origin/develop..HEAD`) have no `SC-` keys, Co-Authored-By or AI lines.
- In the contributor docs (CONTRIBUTING, template, development, troubleshooting, ci-cd, AGENTS, README, index, config, CI YAML), `/home/scott`, `worktrees/`, `.superpowers` and "we checked" each appear 0 times. In added lines, bare `SC-` keys appear only in the CI YAML comment (`SC-744`, `SC-736`) and the eslint config header (`SC-744`), which is the existing file style. AGENTS.md keeps its existing `SC-` keys; none of them were added.
- Superproject: `4cd71524` (contributor-copy paragraph and row 2b) and `29df2541` (rows 2 and 2b) change only `.claude/skills/dse-verify/SKILL.md`. The dse pointer is modified and unstaged (`59292597` -> `b5b8ebce`). origin/main has moved to `3268a3e3`, and that commit edited the same SKILL.md (its "Current expected numbers" block). A scratch rebase of the two commits onto `3268a3e3` is clean (`R/super-rebase.log`, rc 0).

## New findings

### LOW

**N1. Skill rows 2/2b cite the branch sha `b5b8ebce`, which is not on develop. Cite `052e838a` (7.0.3).**
- `K:32` "(1 warning at `b5b8ebce`: …)" and `K:33` "42 at `b5b8ebce`, 41 at `1c7300bd`". `git merge-base --is-ancestor b5b8ebce origin/develop` returns false.
- **Scenario:** at landing, develop moves, or the dispatcher rebases or squashes the dse commits. The skill then names a sha that never reached origin; it is unfetchable and will be GC'd. Even if the commits land by fast-forward, the measured counts are a property of develop's source, not of this docs branch. The neighbouring citation `41 at 1c7300bd` and main's new "CURRENT — dse develop @ 052e838a … lint:review 0 errors / 42 warnings" block both cite develop shas.
- **Evidence the counts belong to the base:** in a scratch clone after `npm ci`, `052e838a` and `b5b8ebce` give the same results. lint: `1 problem (0 errors, 1 warning)` at both. lint:review: `42 problems (0 errors, 42 warnings)` at both, and the two outputs are byte-identical once paths are normalised (`R/base-lintreview.log` vs `R/head-lintreview.log`). This follows from the scope: the branch changes no file that lint:review scans (`*.mjs` is ignored, YAML/MD are not linted).
- **Fix:** in `K:32-33`, replace `` `b5b8ebce` `` with `` `052e838a` (7.0.3) `` in both rows. This is a superproject-only commit (or an amend of `29df2541`); dse is unchanged.

**N2. troubleshooting.md still names `Tests: ... failed` alone as the summary to read.**
- `P/.repo-docs/troubleshooting.md:49`: "also read the tool's own summary (`Tests: ... failed`, `N problems (0 errors ...)`, …)". M1 fixed this half-criterion in development.md:95 and CONTRIBUTING.md:57, but this sentence was not updated.
- **Scenario:** a contributor who follows this paragraph checks the `Tests:` line, which reads `2 passed`, while `Test Suites: 1 failed` (`R/jest-suitefail.log`). The same paragraph also says to read the exit code, which is 1, so the risk is low.
- **Fix:** change the example to "(`Test Suites:` / `Tests:` with no `failed`, `N problems (0 errors ...)`, `OBSIDIAN-E2E done: ... 0 failed ...`)".

### INFO
- **I-a.** The `P/CONTRIBUTING.md:56` (lint:review) and `:58` (e2e) rows do not mention "exit code 0", while the other three rows do. development.md:94/96 have the full criteria. Optional.
- **I-b.** `K:33` row 2b still says "(eslint-plugin-obsidianmd 0.6.0, whole repo)". This is the same overstatement L5 fixed in the CI comment, but it is pre-existing text and was outside the L5 ruling. Optional: "src/, main.ts, e2e/, visual-harness/".
- **I-c.** After landing on top of `3268a3e3`, the skill will say "tsc and lint clean" in main's CURRENT block (at `052e838a`), while row 2 says lint prints 1 warning. That wording is in main's text, not this branch. It is consistent if "clean" means 0 errors. Owner's call whether to align it at landing.
- **I-d.** The fix round did not re-parse the CI YAML. I parsed it here (yq, workspace devbox): rc 0, test-job steps `Install dependencies, Type check, Lint, Lint (Obsidian review mirror), Test, Bundle must build, …` (`R/yaml-steps.log`). The plugin devbox has no `yq`; the first attempt gave rc 127 for that reason. actionlint is not installed and was not run.

## Probes (rc captured inside the script; dse scripts via `devbox run -c P -- bash <script>`)
| Probe | Result | Log |
|---|---|---|
| worktree `npm run tsc` at `b5b8ebce` | rc 0 | `R/wt-tsc.log`, `R/wt-tsc.rc` |
| worktree `npm run lint` | rc 0, `1 problem (0 errors, 1 warning)` | `R/wt-lint.log`, `.rc` |
| worktree `npm run lint:review` | rc 0, `42 problems (0 errors, 42 warnings)` | `R/wt-lintreview.log`, `.rc` |
| scratch clone `npm ci` | rc 0 | `R/clone-npmci.log`, `.rc` |
| lint / lint:review at `052e838a` | rc 0 / rc 0; 1 warning / 42 warnings | `R/base-lint.log`, `R/base-lintreview.log`, `.rc` |
| lint / lint:review at `b5b8ebce` (clone) | rc 0 / rc 0; byte-identical to base and to the worktree after path normalisation | `R/head-lint.log`, `R/head-lintreview.log`, `.rc` |
| jest: a suite that fails to load beside a passing one | rc 1; `Test Suites: 1 failed, 1 passed, 2 total`; `Tests: 2 passed, 2 total` | `R/jest-suitefail.log`, `.rc` |
| CONTRIBUTING git flow against local bare repos | every step rc 0; tracking `origin/my-change`; forced update accepted | `R/gitpush.log`, `R/gitpush/` |
| `gh pr edit --help` | rc 0; `-B, --base` present | `R/gh-help.log`, `.rc` |
| plugin-ci.yml parse | rc 0; step order as above | `R/yaml-steps.log`, `.rc` |
| superproject skill commits rebased onto origin/main `3268a3e3` | clean, rc 0 | `R/super-rebase.log` |
| fix-round log spot-check | tsc/lint/lint:review/jest/e2e rc 0; jest `337 passed … 0 failed`, `15560 passed`; e2e `1017/1030 ok, 0 failed, 13 known-bug, 564/564`; lifecycle p1-p6 rc 0, p7 2/3 (G-S112). Log mtimes 00:01:40 to 00:47:41 are all after the commit time 00:01:17. | `…/scratchpad/sc744-impl-r1x7/fix1/` |
| status before and after (plugin, superproject, main checkout) | identical; HEADs `b5b8ebce` / `29df2541` | `R/status-{before,after}-{plugin,super,main}.txt` |

Scripts: `R/wt-gates.sh`, `R/clone-probes.sh`, `R/gitpush.sh`, `R/gh-help.sh`. The scratch clones `R/clone/` (it holds the jest probe files) and `R/super/` stay in scratch.
