# SC-744 implementer report, round 1

**STATUS: DONE** (all three parts built; all gates green; nothing pushed; superproject dse pointer not staged)

Executive summary
- dse branch `sc744-contributor-setup` fast-forwarded to `036f6fe0` (D1; origin/develop still `036f6fe0`), then 5 commits, HEAD `9987b824`. Superproject commit `4cd71524` (dse-verify skill only; pointer unstaged).
- Part 1: `CONTRIBUTING.md`, `.github/pull_request_template.md`, pointers in `AGENTS.md` and `README.md` (Build + Release sentence).
- Part 2: `lint:review` step after `Lint` in `plugin-ci.yml` (errors only, no ratchet, comment explains why); `.repo-docs/ci-cd.md` rewritten overview; yq parses, actionlint not installed.
- Part 3: battery + what passing looks like in `.repo-docs/development.md`; stale main.js / exit-code trap / jest timeouts / npm ci / e2e exit 2 in `.repo-docs/troubleshooting.md`; `index.md` routing.
- Gates: tsc 0, lint 0 (0 errors, 1 warning), lint:review 0 (0 errors, 42 warnings), jest 15547 passed / 2 skipped / 0 failed, lifecycle union 63/64 (only G-S112), e2e 1015/1029 ok, 0 failed, 14 known-bug, 564/564 pairs.
- lint:review error-path probe: temp `innerHTML` file -> exit 1 (1 error); removed, tree clean.

## Commits

dse (`/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements`, base `036f6fe0`):
- `0e4c22c8` docs: add CONTRIBUTING and PR template (CONTRIBUTING.md, .github/pull_request_template.md, AGENTS.md, README.md)
- `9d569b8f` ci: run lint:review in Plugin CI (plugin-ci.yml, .repo-docs/ci-cd.md, eslint.review.config.mjs header comment)
- `b575a014` docs: contributor checks and troubleshooting in .repo-docs (development.md, troubleshooting.md, index.md)
- `b30f7ec6` docs: lint passes with warnings listed; say so (CONTRIBUTING.md, development.md)
- `9987b824` docs: CONTRIBUTING jest pass criterion matches jest's summary
(b30f7ec6 and 9987b824 are small corrections found while gating; the owner may squash 5 -> 3 at landing. No Co-Authored-By, no Linear keys in any dse commit.)

Superproject (`/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup`): `4cd71524` docs(dse-verify): lint:review is a CI gate; point at the contributor copy (SC-744). Changed only `.claude/skills/dse-verify/SKILL.md` (step 2b text; one "Contributor copy" paragraph before "Never edit draw-steel-elements/..."). `draw-steel-elements` pointer left modified/unstaged for the dispatcher.

## Files changed (dse)
`CONTRIBUTING.md` (new), `.github/pull_request_template.md` (new), `.github/workflows/plugin-ci.yml`, `.repo-docs/ci-cd.md`, `.repo-docs/development.md`, `.repo-docs/troubleshooting.md`, `.repo-docs/index.md`, `AGENTS.md`, `README.md`, `eslint.review.config.mjs` (comment only).

## Gates (run in worktree via `devbox run -c <plugin dir> -- bash <script>`; code unchanged vs develop, last two commits are markdown-only and came after the gates)
- `npm run tsc`: exit 0, clean. Log `.../gate-tsc.log`
- `npm run lint`: exit 0, `1 problem (0 errors, 1 warning)`: `src/model/CompendiumDestination.ts:85:2 obsidianmd/hardcoded-config-path` (arrived with #311/#312; see Follow-ups)
- `npm run lint:review`: exit 0, `42 problems (0 errors, 42 warnings)` (brief expected ~41; +1 from #311/#312)
- `npx jest`: exit 0, `Test Suites: 1 skipped, 337 passed, 337 of 338 total`; `Tests: 2 skipped, 15547 passed, 15549 total` (fresh worktree, no shots cache, so 2 skipped as dse-verify predicts); 0 failed; 103 s
- `npm run obsidian-lifecycle`, 7 `--only` parts, all rc as recorded: p1 21/21 rc0; p2 16/16 rc0; p3 9/9 rc0; p4 (G-S57 G-S62 G-S61 G-S56) 4/4 rc0; p5 7/7 rc0; p6 4/4 rc0; p7 (G-S108 G-S112 G-S115) 2/3 ok rc1, the single non-ok is `G-S112` (known bug SC-719: "the hover's part does not start with the heading line's LF"). Union 63/64, only G-S112. Its kept temp dir `/tmp/dse-obsidian-lifecycle-U2zTrw` was mine and was deleted by literal path.
- `npm run e2e`: exit 0, `OBSIDIAN-E2E done: 1015/1029 ok, 0 failed, 14 known-bug, coverage: 564/564 pairs` (develop reference ~1014/1029, 15 known-bug; one more ok / one fewer known-bug, 0 failed). No "pointer NOT parked" warning.
- Shots / freeze / parity: not run (D4).

## lint:review CI step verification
- Baseline exit 0, 0 errors, 42 warnings (`lintreview-base.log`).
- Error-path probe: temp file `src/sc744-lint-probe.ts` (`el.innerHTML = html`), exit **1**, `44 problems (1 error, 43 warnings)`, `no-unsanitized/property` (`lintreview-probe.log`). File deleted by literal path; `git status` clean afterwards, never committed.
- YAML: `yq` v4.46.1 (workspace devbox) parses `plugin-ci.yml` (rc 0) and lists the test job steps in order: ... Lint, Lint (Obsidian review mirror), Test, Bundle must build ... `actionlint` is not installed and python has no pyyaml; not run. Live CI check happens on the first develop push (D4).

## Claims verified before writing (troubleshooting.md)
- Pipe masks exit code: `bash -c 'false | tail -1; echo $?'` printed 0; with `pipefail` printed 1 (plain bash).
- devbox: `devbox run -- bash -c 'false; echo EXIT=$?'` printed `EXIT=0`; `devbox run -- bash -c 'false'` returned rc 1; script-file-through-devbox recorded real rc (my gate scripts: probe rc=1).
- Stale main.js: `jest --showConfig` lists `moduleFileExtensions` with `js` before `ts`; `visual-harness/entry.ts` imports `'../main'` relatively (the `^main$` mapper only catches bare `main`); `test/unit/build/cssNesting.test.ts` runs `node esbuild.config.mjs production` in `beforeAll`, which writes `main.js`/`styles.css`. I did not construct a failing stale-bundle run end to end.
- Jest `testTimeout: 30000` top-level in `jest.config.ts`; `taskset -c 0 npx jest -w 11` repro is copied from dse-verify (SC-568 measurement), not re-measured.
- e2e is Linux/Xvfb: `e2e/run.mjs` header says exit 2 on "no Xvfb"; ~530 MB cache and 6-12 min on 4 cores are from `plugin-ci.yml` comments. I did not try e2e on macOS/Windows.

## Could not verify
- actionlint (not installed); the live CI run; e2e/Obsidian behaviour on macOS/Windows; the stale-`main.js` failure reproduced end to end; GitHub's UI wording for changing a PR's base ("Edit" next to the title, base dropdown) is from knowledge, not checked live.

## Drive-by fixes
- `eslint.review.config.mjs` header comment said "NOT a CI gate"; it is now false, so the comment was updated (comment only; jest/lint/lint:review green after). Not strictly listed in the brief; owner may drop it.
- `.repo-docs/ci-cd.md` said "CI handles documentation deployment only": stale since Plugin CI exists; overview rewritten with both workflows and the test/e2e steps (needed to list the new step truthfully). Branch Strategy bullets now say `main` = released code only, PRs target `develop`.
- `.repo-docs/development.md`: setup now `npm ci` (was `npm i`); devbox row now describes what `devbox.json` pins; old "Required to land any change (Scott, SC-408)" wording in the Testing section replaced by contributor wording.

## Follow-ups (left alone)
- `src/model/CompendiumDestination.ts:85` carries an `obsidianmd/hardcoded-config-path` warning (hardcoded `.obsidian`) that arrived with #311/#312; it shows in both `lint` (the only `lint` warning) and `lint:review`. Not an error, so it does not fail CI.
- `.repo-docs/index.md` front matter and `architecture.md`/`project.md` are stale (Vue 3, `updated: 2026-04-06`, "Last significant change v5.1.1", repo-structure tree); out of scope.
- `.repo-docs/ci-cd.md` "Release Process" still describes the manual flow with older steps; releases are maintainer-only, left as is.
- `.repo-docs/conventions.md` says commits use informal messages with no prefix, while the maintainer's own recent commits use conventional prefixes; CONTRIBUTING sets no message style.
- dse-verify skill: its step 4/4b rows and the "Current expected numbers" blocks will need the new lint:review warning count (42) and e2e numbers (1015/1029, 14 known-bug) at the owner's next re-baseline; I changed nothing else in the skill.
- No CHANGELOG entry added anywhere (D3).

## Evidence files (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-impl-r1x7/`)
`npmci.log`, `gate-tsc.log`/`.rc`, `gate-lint.log`/`.rc`, `gate-lintreview.log`/`.rc`, `lintreview-base.log`/`.rc`, `lintreview-probe.log`/`.rc`, `gate-jest.log`/`.rc`, `lifecycle-p1..p7.log`/`.rc`, `gate-e2e.log`/`.rc`, `yaml.log`, scripts `gate-npm.sh`, `gate-lintreview.sh`, `gate-lifecycle.sh`, `wait.sh`, `trap.sh`, `showcfg.sh`, `yaml.sh`.
