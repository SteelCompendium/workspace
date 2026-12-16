# SC-744 fix round 1 report

**STATUS: DONE**

Executive summary
- Rebased onto origin/develop `052e838a` (7.0.3 prep); package.json/lock changed only the version field, so no `npm ci` rerun.
- Squashed to 3 dse commits (one per part): `6af15d12`, `7cabd664`, `b5b8ebce` (HEAD). Superproject: new commit `29df2541` on top of `4cd71524`; dse pointer unstaged; nothing pushed.
- FIXED M1-M4; FOLDED L1-L9, I3, I7 (I1 = the rebase). Nothing declined.
- Gates (all via script files, real exit codes): tsc 0; lint 0 (0 errors, 1 warning); lint:review 0 (0 errors, 42 warnings); jest 0 (337 suites passed, 1 skipped, 0 failed; 15560 passed, 2 skipped, 0 failed); lifecycle 7 parts, union 63/64, only G-S112 non-ok; e2e 0 (1017/1030 ok, 0 failed, 13 known-bug, 564/564 pairs).
- Greps clean: no /home/scott, worktrees/, .superpowers, Linear/Fable/dispatcher in added lines; no SC- in commit messages; bare SC- keys only in the CI YAML and eslint-config comments (existing file style).

## Shas
dse (`/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup/draw-steel-elements`), base `052e838a`:
- `6af15d12` docs: add CONTRIBUTING and PR template (CONTRIBUTING.md, .github/pull_request_template.md, AGENTS.md, README.md)
- `7cabd664` ci: run lint:review in Plugin CI (plugin-ci.yml, .repo-docs/ci-cd.md, eslint.review.config.mjs)
- `b5b8ebce` docs: contributor checks and troubleshooting in .repo-docs (development.md, troubleshooting.md, index.md)

Superproject (`/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup`): `4cd71524` (round 1, unchanged) then `29df2541` docs(dse-verify): re-baseline lint and lint:review warning counts (SC-744). `draw-steel-elements` pointer left modified/unstaged.

## Findings -> what changed
Line numbers are post-fix (files in the dse worktree).

| ID | Change |
|---|---|
| M1 | `.repo-docs/development.md` jest row: pass = neither `Test Suites:` nor `Tests:` line contains `failed`, exit 0, notes that a suite that cannot load shows only on the `Test Suites:` line, "a few skipped tests and one skipped suite are normal". `CONTRIBUTING.md` check table jest row: "no `failed` in the `Test Suites:` or `Tests:` summary lines, exit code 0". |
| M2 | `AGENTS.md:7-11` scoped: "**Outside contributors:** ... See CONTRIBUTING.md. Maintainer work follows its own flow and is not bound by these PR rules." |
| M3 | `CONTRIBUTING.md` "Leave these to the maintainers": version-only ban (`version` field in package.json, manifest.json, versions.json). `.github/pull_request_template.md` checklist item: "`CHANGELOG.md`, `manifest.json`, `versions.json` or the `version` in `package.json`". |
| M4 | `.repo-docs/troubleshooting.md` jest-timeout Cause: "treat it as a real hang until proven otherwise ... about 6 times what these tests take alone, so load alone rarely reaches it, though a very busy machine can". Fix paragraph unchanged. |
| L1 | `CONTRIBUTING.md` "Base your PR on develop": set the base dropdown on the compare page; for an open PR click Edit/Edit title, pick `develop`, confirm **Change base**; `gh pr edit <number> --base develop`; rebase onto `upstream/develop` if conflicts. (From the reviewer's fetch of GitHub docs; not re-checked live.) |
| L2 | `CONTRIBUTING.md` Set up: step 2 adds `upstream`, `git fetch upstream`, `git switch --no-track -c my-change upstream/develop` (after the fork/clone step, with the "Copy the main branch only" note); commits section adds `git push -u origin my-change`, `git commit --amend`, `git push --force-with-lease`. |
| L3 | `development.md` e2e row: "The summary line reads `OBSIDIAN-E2E done: ...` (near the end of the output; a line or two may follow it)." |
| L4 | `troubleshooting.md` e2e exit 2 entry: adds "a `.only` / `.skip` / `xit` / `xdescribe` left in a spec (the output names the `file:line`)". |
| L5 | `.github/workflows/plugin-ci.yml` comment: scope now "src/, main.ts, e2e/ and visual-harness/ (scope: the header of eslint.review.config.mjs), ignoring the per-directory rule offs in eslint.config.mjs"; dropped the "catches what plain lint switches off" overstatement. `.repo-docs/ci-cd.md:21` dropped "Added in SC-744." |
| L6 | `README.md` Build: `npm ci`. `.repo-docs/index.md:23` `npm ci` (only that line of index.md touched besides the round-1 role/doc-table rows). |
| L7 | `CONTRIBUTING.md` lint:review paragraph: "Please do not add new warnings in `src/` or `main.ts` either: the maintainer has to clear them before a release." Same sentence in the `development.md` lint:review row. CI stays errors-only. |
| L8 | `troubleshooting.md`: "(we checked)" removed. |
| L9 | `CONTRIBUTING.md` and `development.md`: "about 1 GB on disk, cached under `~/.cache/dse-e2e-obsidian`". |
| I1 | Rebased onto origin/develop `052e838a` (no conflicts); squashed 5 -> 3. |
| I3 | Skill row 2: "**0 errors**, exit 0 (1 warning at `b5b8ebce`: `hardcoded-config-path` in `CompendiumDestination.ts`, from #311) ..."; row 2b: "(warnings allowed; 42 at `b5b8ebce`, 41 at `1c7300bd`)". Nothing else in the skill touched. |
| I7 | `eslint.review.config.mjs` header: "must be 0" -> "should be 0 too except the documented `prefer-file-manager-trash-file` (...) and, since #311, `hardcoded-config-path` in src/model/CompendiumDestination.ts (to be cleared)". Measured: the 42 warnings include `main.ts:906` (trash-file) and `src/model/CompendiumDestination.ts:85`. |
| I6 | Applied lightly: development.md main.js note now names `npm run e2e`, `npm run dev`, `npm run obsidian-lifecycle` as other writers of `main.js`. |
| I2, I4, I5, I8 | No action, per rulings. |

Out of scope, untouched: rest of `.repo-docs/index.md`, `project.md`, `architecture.md` (SC-745); any src/test/e2e code; other expected-number blocks in dse-verify.

## Gates (worktree plugin dir, `devbox run -c <dir> -- bash <script>`, run at HEAD `b5b8ebce`; `main.js`/`styles.css` removed before jest)
- `npm run tsc`: rc 0
- `npm run lint`: rc 0, `1 problem (0 errors, 1 warning)`
- `npm run lint:review`: rc 0, `42 problems (0 errors, 42 warnings)`
- `npx jest`: rc 0; `Test Suites: 1 skipped, 337 passed, 337 of 338 total`; `Tests: 2 skipped, 15560 passed, 15562 total` (0 failed on both lines)
- `npm run obsidian-lifecycle`, 7 `--only` parts: p1 21/21 rc0; p2 16/16 rc0; p3 9/9 rc0; p4 4/4 rc0; p5 7/7 rc0; p6 4/4 rc0; p7 2/3 rc1 (G-S112 FAIL, known bug SC-719). Union 63/64, same count as round 1. Kept temp dir `/tmp/dse-obsidian-lifecycle-OMFBHc` was mine, deleted by literal path.
- `npm run e2e`: rc 0, `OBSIDIAN-E2E done: 1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs` (develop's new commits added tests: +2 ok, +1 total, -1 known-bug vs round 1)
- Not rerun this round: the lint:review error-path probe (round-1 result rc 1 stands; the config's rule set is unchanged, only a header comment changed) and the YAML parse (only the comment lines in `plugin-ci.yml` changed; not re-parsed with yq).

## Notes for the owner
- The skill row-2/2b numbers cite `b5b8ebce`; if you squash or rebase the dse commits again, that sha is stale (counts remain valid).
- Not verified: GitHub UI wording for the base change (taken from the reviewer's fetch), actionlint (not installed), e2e on macOS/Windows.

## Evidence (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc744-impl-r1x7/fix1/`)
`gate-tsc.log/.rc`, `gate-lint.log/.rc`, `gate-lintreview.log/.rc`, `gate-jest.log/.rc`, `lifecycle-p1..p7.log/.rc`, `gate-e2e.log/.rc`, scripts `gate-npm.sh`, `gate-lifecycle.sh`, `start.sh` (wait script: `../wait.sh`).
