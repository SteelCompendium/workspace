# gh359 r2: independent review of `58b9c13a..755155178d0678597c4e5ce9e51b2d8dee09a580`

- Verdict: APPROVE WITH FIXES. 0 critical, 0 high, 1 medium, 4 low, 4 info. Nothing blocks 7.1.0-rc.1.
- M1: `checkVersions.test.ts` goes red on a CORRECT release that raises `minAppVersion` (reproduced; fix tested).
- L1: `.repo-docs/conventions.md:22` still says `.editorconfig` is CRLF; false since D6.
- L2: with npm `ignore-scripts=true` the recipe leaves a half bump, and a second run then refuses. Fix tested.
- L3: rc doc steps never check the uploaded manifest's version; title differs from all five 7.0.0 rcs. L4: rc-notes heading names "hero sheets", an experimental element.
- No one-command release path is left. Bare `npm version 7.1.0`: four files, nothing staged, no commit, no tag. `npm ci` / CI not affected by `.npmrc`.
- Gates on the head, fresh clone: tsc 0, lint 0 errors / 1 warning, lint:review 0 / 42, jest 0 failed of 16803, build hashes equal to r1.
- Reviewed head is based on `58b9c13a`; `origin/develop` is now `28e575db` (#382, #383, #384). The rebase and D11/D12 are not reviewed here.

## Findings

### M1 (medium): `test/unit/build/checkVersions.test.ts:60` and `:79`
`beforeEach` sets the copied manifest's `minAppVersion` to a fixed `1.13.0` but not the current version's row in the copied `versions.json`. The case "manifest.json left behind" keeps the current version, so its row is the real one.
- Failure: raise `minAppVersion` to `1.14.0`, run `npm version 7.1.0`. `check-versions` says OK (rc 0), but jest: 1 failed, 8 passed ("Expected length: 3, Received length: 4", the fourth being `versions.json row for "7.1.0" is "1.14.0", manifest.json minAppVersion is "1.13.0"`). Plugin CI is red on a correct release commit, and stays red after it.
- Not triggered by 7.1.0, whose `minAppVersion` stays 1.13.0.
- Fix (replaces line 60; tested: 9/9 with 1.14.0 and 9/9 on HEAD, tsc and eslint clean):
```ts
		let current = '';
		edit('manifest.json', (json) => { json.minAppVersion = '1.13.0'; current = json.version; });
		edit('versions.json', (json) => { json[current] = '1.13.0'; });
```

### L1 (low): `.repo-docs/conventions.md:22`
"Line endings: `.editorconfig` says CRLF, but Git stores LF (`.gitattributes`)" is false after D6.
- Fix: `  - Line endings: LF (Git stores LF too, see `.gitattributes`)`.

### L2 (low): `justfile:30`
With `ignore-scripts=true` in npm config (a common hardening setting), npm skips the `version` script. `package.json` and the lockfile become 7.1.0; `manifest.json` and `versions.json` stay 7.0.7. The check catches it (rc 1, 3 problems), but the two files stay modified, and a retry says "7.1.0 is not higher than the current version, 7.1.0". A bare `npm version` in that setup gives the same half bump silently, until jest.
- Fix: `npm version "$version" --no-git-tag-version --ignore-scripts=false`. Tested under `npm_config_ignore_scripts=true`: rc 0, all four files.

### L3 (low): `.repo-docs/ci-cd.md:198-199`
- Nothing checks `rc/manifest.json` before upload. If `jq` is missing or fails, the shell has already created an empty file and the next pasted line uploads it. Fix: add `jq -r .version rc/manifest.json   # prints <x.y.z-rc.N>` between the two lines.
- `--title <x.y.z-rc.N>`: all five 7.0.0 rcs (rc.1 to rc.5, `gh release list`) are titled `7.0.0-rc.N (beta, BRAT only)`. Owner's call; the suffix is a visible warning on the releases page. If kept, line "Tag name = release name = version string" under Versioning needs "(an rc adds a suffix to the name)".

### L4 (low): `gh359-rc-notes.md:33`
Heading "Stamina, hero sheets and rolls": `ds-hero` is `deferred: true` (`src/elements/hero/definition.ts:49`), an inert card unless `experimental` is on, and no bullet below it is about hero sheets. Fix: `### Stamina and rolls`.

### Info (no change needed)
- I1: two `check-versions.mjs:17` regex mutants survive: no `^` anchor, and leading zeros allowed. The recipe's own regex covers both (`v7.1.0`, `07.1.0` refused).
- I2: a dirty tree is accepted. Existing changes, staged or not, are untouched, but a later `git commit -a` would take them along. Neither the brief nor D3 asks for a refusal.
- I3: `npm_config_git_tag_version=true` in the environment still beats `.npmrc`: a bare `npm version` then commits a half bump and tags it locally (nothing is pushed). A `true` in the user's `~/.npmrc` does not beat it. The recipe's explicit flag beats both.
- I4: ci-cd.md "Publish it" step 4 checks pre-release and assets, not "Latest"; the 7.0.2 script also ran `gh release list -L 3`.

## Evidence

### 1. Recipe (throwaway clones, scratch bare origin, stub `gh`; just 1.42.3, node 24.4.1, npm 11.4.2)
| case | rc | result |
|---|---|---|
| `7.1.0` | 0 | four files ` M`, nothing staged, HEAD and tags (59) unchanged |
| replay: 7.0.7 on `e3815d85~1` | 0 | four files byte-identical to `e3815d85` |
| `7.1.0-rc.1`, `v7.1.0`, `minor`, empty, leading/trailing space, `07.1.0`, `7.1`, `7.1.0.0`, `--help`, `{{version}}` | 1 | "is not x.y.z", tree clean |
| `;touch x`, `$(touch x)`, backticks, `'; touch x; '`, `" ; touch x; "`, literal `\n`, real newline | 1 | same; no file x |
| `7.0.7`, `7.0.6`, `6.9.9` | 1 | "not higher", tree clean |
| `99999999999999999999.0.0` | 1 | npm "Invalid version", tree clean |
| 7.0.9 to `7.0.10`; then `7.0.9` | 0; 1 | numeric compare correct |
| from `e2e/` | 0 | same four files |
| no `node_modules` | 0 | every clone above had none |
| dirty tree | 0 | see I2 |
| `ignore-scripts=true` | 1 | see L2 |
| no argument; `just release 7.1.0` | 1 | usage; unknown recipe |

Bare `npm version 7.1.0`: diff identical to the recipe's, nothing staged, no commit, no tag (also from `e2e/`, and `npm version minor`). At `58b9c13a` the same command made a commit and a tag. Bare `npm version 7.1.0-rc.1` writes the rc; `check-versions` then exits 1. During these runs `gh` was never called and the bare origin's refs were unchanged.

### 2. Other release paths
Grep of justfile, devbox.json, package.json scripts, workflows and docs: only the two multi-step `gh release create` snippets in ci-cd.md. `devbox.json` parses and devbox runs with it ("no scripts defined in devbox.json"). CI publishes docs only.

### `.npmrc` and `npm ci` / CI
`npm ci` rc 0 with the old and the new `.npmrc`; `npm ls --all` identical (1069 lines). `git-tag-version` only affects `npm version`. No workflow reads `.npmrc`; cache keys hash `package-lock.json` and pin files, all unchanged.

### 3. Mutations of `check-versions.mjs`
11 of 13 red: rc rule off, `$` anchor off, each of the three version comparisons dropped, row rule off / missing only / wrong only, exit 0, argv ignored, main not run. Survivors: I1. In the repo itself, a hand bump of any one of the four files alone turns jest red.

### 4. Docs against practice
Order matches the 7.0.2 script (clean clone, `origin/develop` check, build, release with `--latest`, check, then `main`). The rc section matches `working-preferences.md`: `main` untouched, `--prerelease --latest=false`, version only in the uploaded copy, `releases/latest` check. Followed literally it does not put an rc in front of store users and does not move `main` before the release. Walked through in a clone: only the version line of `rc/manifest.json` differs, the stub got the right arguments, `git push origin <sha>:main` fast-forwarded the scratch origin. Default branch is `main`. The "once reached real users" sentence is true (6.0.0-rc1). README and development.md anchors exist. False statement found: L1 only.

### 5. CHANGELOG
+16 / -0, header still `## Unreleased`, entry format matches. All four entries agree with the code. #238: at 7.0.7 `captain_of: west` with `squad_id: west` throws "names a 'captain_of' minion ('west') that is not in this group"; a `squad_id` with `captain_of` by name parses there; both parse on HEAD.

### 6. rc notes
25 changelog entries, 25 bullets under "Changes since 7.0.7", each entry once. Nothing misstated except L4. Install, update and "getting the final" lines match rc.5 in substance; store on 7.0.7 is right; #376 and #381 are open and described correctly; the four credited changes are LegendaryGatz's. The two `7.1.0-rc.1` links resolve only once the tag exists.

### 7. Gates (own `npm ci` in a fresh clone of the head)
- tsc rc 0; lint rc 0 (0 errors, 1 warning); lint:review rc 0 (0 errors, 42 warnings).
- jest rc 0: 358 suites passed, 1 skipped; 16799 passed, 4 skipped, 0 failed, 16803 total. The 2 extra skips against r1's 16801 / 2 are `token-coverage`, which cannot find the token map from a scratch clone; with `DSE_TOKEN_MAP_PATH` that suite is 9/9.
- build: `main.js` `a9d302a85cbcadb90f7fe1998f649ae2d083afce1e373d591438c0566303e8cc`; `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed`. Both equal to r1's base and head.
- No file under `src/`, `main.ts`, `styles-source.css`, `e2e/`, `visual-harness/` or `docs/` changed, and the e2e, lifecycle, shots and freeze code reads none of the changed files at run time (grep; comments only). They do run through npm, whose only changed script is `version`. Skipping them is safe for this head; the rebase onto `28e575db` brings in product code and is a separate question.

## State
Worktree clean before and after, HEAD `75515517`. No AI attribution in the three commits. `gh` was used for reads only. Logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r2/`: `recipe.log`, `jest-head.log`, `gate-tsc.log`, `gate-lint.log`, `gate-lint-review.log`, `build.log`, `npmci-new.log`, `npmci-old.log`, and the scripts beside them.
