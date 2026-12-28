# gh359 r1: implement

- Status: DONE (r1 + r1b + r3); head `f70afc0bacdb81e9f67093723236c83f86370e85`, rebased on `28e575db`, not pushed
- Commits: `9c28b541`, `0c1666af`, `61ae2e0a` (r1/r1b rebased), `b534f141` (CHANGELOG #236, #211), `f70afc0b` (review fixes)
- jest: `28e575db` 16805 passed / 2 skipped / 0 failed; head 16814 / 2 / 0
- Head: tsc clean; lint 0 errors, 1 warning; lint:review 0 errors, 42 warnings; build OK
- `main.js` and `styles.css` sha256 at head equal those at `28e575db`
- M1 and L2 proven in throwaway clones, each with a failing control on the old code
- The r1 / r1b sections below carry pre-rebase shas and hashes

## Shas
- `8a3c4869f34ed42d302be4e22ac6c8919c158aa7` chore(release): prep_release writes all four version files, and just release is gone (#359)
- `a6bf36f2aeae9351103027107a1bd5b69f36ad03` docs(changelog): entries for a captain of one squad and the sync windows (#238, #269, #270, #278)

Diff `58b9c13a..a6bf36f2`: 9 files, +286 / -51. No AI attribution in either message.

## Gates
| gate | result |
|---|---|
| `npm ci` | rc 0 |
| `npm run tsc` (head) | rc 0 |
| `npm run lint` (head) | rc 0; 0 errors, 1 warning (`hardcoded-config-path`) |
| `npm run lint:review` (head) | rc 0; 0 errors, 42 warnings (not measured at base) |
| `npx jest` base `58b9c13a` | rc 0; suites 357 passed + 1 skipped; tests 16792 passed, 2 skipped, 16794 total |
| `npx jest` head `a6bf36f2` | rc 0; suites 358 passed + 1 skipped; tests 16801 passed, 2 skipped, 16803 total |
| `npm run build` base and head | rc 0 |

- `main.js` base = head `a9d302a85cbcadb90f7fe1998f649ae2d083afce1e373d591438c0566303e8cc`
- `styles.css` base = head `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed`
- `token-coverage.test.ts` did not fail; no rerun.
- No lifecycle, e2e, shots or freeze.

## Recipe proof (just 1.42.3, node v24.4.1, npm 11.4.2, stub `gh` first on PATH)
Each case in its own clone; `origin` = scratch bare repo (checked with `git remote -v`).

| argument | rc | four files | HEAD / tags |
|---|---|---|---|
| `7.1.0` | 0 | written | unchanged / 59 to 59 |
| `7.0.10` (extra: numeric compare) | 0 | written | unchanged |
| `7.1.0-rc.1`, `v7.1.0`, `minor` | 1, "is not x.y.z" | unchanged, status clean | unchanged |
| `7.0.7`, `7.0.6` | 1, "not higher" | unchanged, status clean | unchanged |
| `7.1.0;touch x`; extra `7.1.0'; touch x; '` and `$(touch x)` | 1 | unchanged, status clean, no file x | unchanged |
| `just release 7.1.0` | 1, "Justfile does not contain recipe `release`" | unchanged | unchanged |

Bare-repo refs identical before and after. No `gh.log` (gh never called).

`git diff HEAD` after `7.1.0`:
```
manifest.json       -  "version": "7.0.7",   +  "version": "7.1.0",
package.json        -  "version": "7.0.7",   +  "version": "7.1.0",
package-lock.json   -  "version": "7.0.7",   +  "version": "7.1.0",     (top level)
package-lock.json   -  "version": "7.0.7",   +  "version": "7.1.0",     (packages[""])
versions.json       -  "7.0.7": "1.13.0"     +  "7.0.7": "1.13.0",  +  "7.1.0": "1.13.0"
status:  M  manifest.json /  M package-lock.json /  M package.json / M  versions.json
```
Full diff is in `proof/run.log`.

## Concerns
- `npm version --no-git-tag-version` still runs package.json's `version` script, which does `git add manifest.json versions.json`. So the recipe stages those two and leaves `package.json` and the lockfile unstaged. Nothing is committed. `ci-cd.md` says so. Removing the `git add` from that script would change it; not in the brief.
- The recipe has no automated test (no `just` in CI, per the brief the test file covers the check script only).

## Choices inside the brief
- The test has two cases beyond the list: an all-bumped copy is green; direct run prints one OK line or exits 1.
- `.repo-docs/index.md`: the justfile's "Release automation recipes" comment now names the recipes (mention of the removed recipe).
- `ci-cd.md`: the "done locally via the justfile" sentence replaced; the rc section states the maintainer-only / explicit-go rule too.

## Drive-by fixes
None.

## Follow-ups
- `README.md` "### Release" (about line 189) is a second, older step list: no `prep_release`, no release-then-`main` order, no `--target`. It names neither recipe, so left alone. Could be replaced by a pointer to `.repo-docs/ci-cd.md`.
- The `version` script's `git add` (see Concerns).

## Side effects outside the submodule
- `devbox run -c /home/scott/code/steelCompendium/worktrees/gh359` created that env's devbox virtualenv. The env superproject shows only ` M draw-steel-elements` (pointer not committed; not asked).
- `node_modules` now installed in the submodule worktree.

## Logs (under `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r1/`)
`base-ci.log`, `base-jest.log`, `pre1.log`, `head-gates.log`, `head-jest.log`, `proof/run.log`, `proof/run.sh`

## r1b
Commit `755155178d0678597c4e5ce9e51b2d8dee09a580` chore(release): npm version stages and tags nothing; the README points to the release steps (#359). 5 files, +10 / -15. No AI attribution.

- `package.json`: `version` script is `node version-bump.mjs`.
- `.npmrc`: `git-tag-version=false` added; file now ends with a newline.
- `version-bump.mjs`: header comment corrected ("before committing" was wrong).
- `.repo-docs/ci-cd.md`: step 1 gives `npm version <version>`, staging sentence gone; rc sentence reworded.
- `README.md` "### Release": first sentence, docs-shots bullet, one bullet linking `.repo-docs/ci-cd.md#release-process`.

### Proof (fresh clones of `75515517`, scratch bare origin, stub `gh`; just 1.42.3, npm 11.4.2)
| command | rc | status after | staged | HEAD / tags |
|---|---|---|---|---|
| `just prep_release 7.1.0` | 0 | four files ` M` | 0 | unchanged / 59 to 59 |
| `npm version 7.1.0` (clean tree) | 0 | four files ` M` | 0 | unchanged / 59 to 59 |

The four files are byte-identical between the two clones. Bare-repo refs unchanged; `gh` never called.
The r1 refusal cases were not rerun (`justfile` unchanged).

### Gates on `75515517`
| gate | result |
|---|---|
| `npm run tsc` | rc 0 |
| `npm run lint` | rc 0; 0 errors, 1 warning |
| `npm run lint:review` | rc 0; 0 errors, 42 warnings |
| `npx jest` | rc 0; 358 suites passed + 1 skipped; 16801 passed, 2 skipped, 16803 total |
| `npm run build` | rc 0 |

`main.js` `a9d302a85cbcadb90f7fe1998f649ae2d083afce1e373d591438c0566303e8cc`, `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (both equal to r1).

The gates ran as one command; it passed 180 s and was moved to the background, then exited 0.

Logs: `r1b-gates.log`, `proof-r1b/run.log`, `proof-r1b/run.sh` (same scratch folder).

Follow-ups from r1: both closed by r1b. Drive-by fixes: none.

## r3
`git fetch origin`; rebase onto `28e575db` (no conflict). Shas after rebase, oldest first:
- `9c28b54150c38760b140152836d64b2341ecf1a1` (was `8a3c4869`)
- `0c1666af9e6852f302869b79ba8e2ef1d2c16120` (was `a6bf36f2`)
- `61ae2e0aae34a11cbd5b1caef3aae9d639de9448` (was `75515517`)
- `b534f141bfec57360b8042d629b80969e2beddf8` docs(changelog): entries for Enter in the montage windows and the Recoveries popover (#236, #211)
- `f70afc0bacdb81e9f67093723236c83f86370e85` chore(release): review fixes for prep_release and the release steps (#359)

No AI attribution / trailers. No CHANGELOG entry for #206 (D11).

### Review fixes
- M1: `checkVersions.test.ts` `beforeEach` sets the current version's row too (reviewer's snippet).
- L1: `conventions.md` says LF.
- L2: `justfile` passes `--ignore-scripts=false`.
- L3: `ci-cd.md` rc steps print the rc manifest version; title `"<x.y.z-rc.N> (beta, BRAT only)"`. Also the Versioning line "Tag name = release name = version string" gained "(an rc adds a suffix to the name)", as the finding says it must if the suffix is kept.
- Info: "Publish it" step 4 also checks `releases/latest`.

### Proofs (throwaway clones of `f70afc0b`, scratch bare origin, stub `gh` never called)
| case | result |
|---|---|
| M1: `minAppVersion` 1.14.0 + `npm version 7.1.0`, fixed test | check-versions OK; jest 9 passed |
| M1 control: test from `HEAD~1` | 1 failed, 8 passed (Expected length 3, received 4) |
| L2: `ignore-scripts=true` in `.npmrc` | rc 0, four files modified, 0 staged, no commit/tag |
| L2: `npm_config_ignore_scripts=true` | same |
| L2 control: `justfile` from `HEAD~1` | rc 1, 3 problems, only `package.json` and lockfile modified |

### Gates on `f70afc0b` (each a separate foreground call)
| gate | result |
|---|---|
| `npm run tsc` | rc 0 |
| `npm run lint` | rc 0; 0 errors, 1 warning |
| `npm run lint:review` | rc 0; 0 errors, 42 warnings |
| `npx jest` | rc 0; 358 suites passed + 1 skipped; 16814 passed, 2 skipped, 16816 total |
| `npm run build` | rc 0 |

At `28e575db` (worktree detached, then back on `gh359`): build rc 0; jest 357 suites + 1 skipped, 16805 passed, 2 skipped.
`main.js` `e89a16b2b76e99ce5671450eb182a7bf2a439721b2739850d0d557f543eafde3`, `styles.css` `bd055e86e67b52e15da0945365d6054d88d6e2666e3b669c95aecac6670ab22b`, at both `28e575db` and head.

Logs under `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r3/`: `base-build.log`, `base-jest.log`, `tsc.log`, `lint.log`, `lint-review.log`, `jest.log`, `build.log`, `proof/m1.log`, `proof/l2.log`.

Follow-up: with `ignore-scripts=true`, a bare `npm version <version>` (the "without just" command in `ci-cd.md`) still skips `version-bump.mjs`; jest then goes red. Only the recipe is covered. Drive-by fixes: none.
