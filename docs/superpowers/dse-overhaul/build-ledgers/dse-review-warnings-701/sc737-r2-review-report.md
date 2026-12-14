# SC-737 r2 — independent review report

## Executive summary

- **Verdict: LAND-READY.** Plugin `530cd7b5` (branch `dse-review-warnings-701`, range `1c7300bd..530cd7b5`); superproject worktree `21936894`.
- Findings: 0 BLOCKER / 0 HIGH / 0 MEDIUM / 1 LOW / 4 INFO. The LOW does not block landing.
- D1 holds: no DSE runtime path reaches gray-matter. The main.js `require(` externals differ from a clean `1c7300bd` build only by `fs` (1 → 0). Two probes force the guard to fail: removing the alias gives rc 1, and injecting `require("node:fs")` or `window.eval` gives rc 1. The build is byte-reproducible at a different path. This is honest dead-code removal, not scanner gaming.
- main.js `53d6b11f41b6f7f6…afd96` (1424548 B). styles.css `cd9f2a2b0a5dff98…49d1` is byte-identical to the clean `1c7300bd` build and to 7.0.1. The clean base build reproduces the 7.0.1 asset `eea54dfe…`.
- Gates on `530cd7b5`: tsc + lint clean · lint:review 0 errors / 41 warnings (same set as base) · build guards OK · jest **15481 passed / 1 skipped** (after shots) · shots **656** · freeze **280/280** · parity **0 / 0 / 24** · lifecycle **63/64** over 7 `--only` parts (G-S112 = SC-719 only) · e2e **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`** (rc 0, gate lock, load 0.5–4).
- D2: `ajv@8.20.0 → fast-uri@3.1.9`. `npm audit` drops fast-uri only (69 → 68; base 23 high → 22). The lockfile diff is the 3 fast-uri fields plus 2 version fields.
- D6: 7.0.2 appears in all four files, and versions.json carries `"7.0.2": "1.13.0"`. No tag, no release, no remote branch, no push.

## D1 — gray-matter out of the bundle

### Reachability trace

These are DSE's only runtime (non-`import type`) SDK imports in `src/` and `main.ts`:

| File | Imports | Call sites |
|---|---|---|
| `src/model/FeatureConfig.ts:2` | `Feature, YamlReader` | `:15` `Feature.read(new YamlReader(Feature.modelDTOAdapter), text)` |
| `src/model/FeatureblockConfig.ts:1` | `Featureblock, YamlReader` | `:11` `Featureblock.read(new YamlReader(...))` |
| `src/model/StatblockConfig.ts:2` | `Statblock` | `:70` `Statblock.modelDTOAdapter(...)` |
| `src/services/typeAdapters.ts:10-11` | 10 model classes | `:278-287` `<Type>.modelDTOAdapter` only |
| `src/elements/hero/resolve.ts:18` | `Ancestry, Class, Kit` | adapters only |

- DSE has no reference to `AutoDataReader`, `SteelCompendiumIdentifier` or any `Markdown*Reader/Writer`. No `.toJson/.toYaml` call exists either. `MarkdownStatblockReader` appears only in comments.
- In the SDK, `SteelCompendiumModel.read(reader, src)` = `reader.read(src)`, and `YamlReader.read` = `adapter(yaml.parse(src))`. Nothing on those paths touches markdown.
- The only gray-matter user is `dist/io/markdown/MarkdownFeatureblockReader.js:7,19`. It calls `(0, gray_matter_1.default)(source)` inside `read()` only and never at module init.
- Importing `steel-compendium-sdk/model` instead would not avoid the alias. `SteelCompendiumModel.js:12,16` lazily `require("../io")`, which esbuild bundles anyway.

### Runtime probe

I bundled the SDK with the same alias, on `platform: node`, from the scratch clone (`r2-probes.log`):

- `Feature.read(new YamlReader(...))` returns OK.
- `toYaml()` loads the lazy io barrel and the stub without throwing.
- `Kit.modelDTOAdapter` is a function.
- `MarkdownFeatureblockReader.read()` throws "Draw Steel Elements does not bundle gray-matter…". Without the alias it does not throw.

The esbuild CJS interop is correct: `M$((vF(),To(yF))).default` is the stub (main.js offset ~357523).

### Bundle counts

Both builds are clean clones at a path different from the worktree (`r2-counts.txt`):

| | size | `require("fs")` | `require("node:fs")` | `eval(` | `new Function` | `esprima` | `js/function` | `/home/` paths |
|---|---|---|---|---|---|---|---|---|
| base `1c7300bd` (= 7.0.1 asset `eea54dfe…`) | 1469661 | 1 | 0 | 1 | 3 | 2 | 1 | 0 |
| head `530cd7b5` (`53d6b11f…`) | 1424548 | 0 | 0 | 0 | 1 (ajv compile, offset 56412) | 0 | 0 | 0 |

- `gray-matter` text appears once in each build. In head it is the stub's error string.
- `require(` externals diff, base → head: **only `fs: 1 → None`**. `obsidian` ×92, `@codemirror/view` ×5, `@codemirror/state` ×1, plus ajv codegen strings, are unchanged.
- **Reproducibility:** the head clone at a different absolute path gives the same `53d6b11f…` as the worktree. The absolute `alias` path does not leak into minified output, so Obsidian's "Build verification" stays byte-for-byte.

### Guard break probes

All probes ran in the scratch clone, and each one was reverted with `git checkout` (`r2-breakA..D.log`):

- **A.** Alias line removed: `build-no-check` rc **1**. The output was `FOUND 2 … eval( at 403485 … require("fs") at 407151`.
- **B.** `require("node:fs")` added to source: rc **1**.
- **C.** `window.eval(s)` added to `main.ts`: rc **1**.
- **D.** `require("fs/promises")` added: rc **0**, and the guard passes it. This is finding LOW-1.

### Dev/watch build

- `node esbuild.config.mjs` printed `[watch] build finished` and was killed by timeout.
- Dev main.js has 0 `require("fs")`, 0 `eval(`, and the stub present, so the alias applies in dev too. The guard runs on prod only, by design.
- e2e (`e2e/run.mjs:479`), lifecycle (`npm run obsidian-lifecycle`) and CI (`plugin-ci.yml` "Bundle must build") all go through `build-no-check`, the aliased production path. The gates therefore exercised the shipped bundle.

### Scanner-gaming judgment: honest dead-code removal

- The bundle really no longer contains the fs reader or the eval engine. Nothing is obfuscated or renamed to slip past a pattern.
- The alias is committed in `esbuild.config.mjs:109-116`, with a comment that names the reason. The stub explains itself and fails loudly. Obsidian's reproducible-build check rebuilds from that config.
- This is the opposite of the SC-736 F2 concern. F2 rejected rewriting real code into a form the rule cannot see. Here the code is gone.

## D2 — fast-uri

- `npm ls --all fast-uri` gives `ajv@8.20.0 → fast-uri@3.1.9` on the branch and 3.1.3 on base. `npm ci` from the lock succeeded in the clean head clone, which checks the hand-edited integrity.
- `npm audit`: base has 69 (1 low / 43 moderate / 23 high / 2 critical) and fast-uri listed. The branch has 68 (22 high) with no fast-uri lines. Set diff: removed `{fast-uri}`, added none.
- Lockfile diff: `node_modules/fast-uri` version, resolved and integrity, plus root `version` and `packages[""].version`. Nothing else.

## D3 (dropped) — styles.css

- `styles.css` sha `cd9f2a2b…` is the same on the worktree build, the clean base clone and the clean head clone.
- shots 656, freeze `280/280`, parity `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` (rc 0).

## D6 — 7.0.2 prep

- Version 7.0.2 appears in `manifest.json`, `package.json` and `package-lock.json` (root and `packages[""]`). versions.json carries `"7.0.2": "1.13.0"`, and `minAppVersion` is 1.13.0.
- The dse `CHANGELOG.md` entry follows the 7.0.1 pattern: bare `## 7.0.2`, one `[INTERNAL]` bullet, plain wording, and no duplicate-CSS claim.
- The workspace `CHANGELOG.md` bullet sits under `## Unreleased` and is marked "prepared, not released".
- No attribution trailers appear in the 3 dse commits or in `21936894`.
- Local tags: only `7.0.1` contains `1c7300bd`. `ls-remote`: no `7.0.2` tag and no `dse-review-warnings-701` branch on either remote. `develop` and `main` are still at `1c7300bd`. `gh release view 7.0.2` returns "release not found".

## Gates on `530cd7b5` (worktree, devbox, rc files recorded)

| Gate | Result | Evidence |
|---|---|---|
| `npm run tsc` (incl. `-p e2e`) | rc 0, clean | `r2-gate-tsc.log` |
| `npm run lint` | rc 0, clean | `r2-gate-lint.log` |
| `npm run lint:review` | rc 0, 0 errors / 41 warnings. The file/rule/message set is the same as the base clone's 41 | `r2-gate-lintrev.log`, `r2-lintrev-base.log` |
| `npm run build` | rc 0. `check-no-dynamic-script OK`, `check-no-fs-eval OK` | `r2-gate-build.log`, `.sha` |
| `npm run shots` | rc 0, 656 files | `r2-gate-shots.log` |
| freeze | `freeze OK (280/280 …)` | `r2-gate-freeze.log` |
| `npx jest` (after shots) | rc 0. 336 passed + 1 skipped suites; **15481 passed / 1 skipped** | `r2-gate-jest.log` |
| `npm run parity` | rc 0, 0 / 0 / 24 | `r2-gate-parity.log` |
| lifecycle p1 (21) | 21/21 ok, 11:31–11:34 | `r2-life-p1.log` |
| lifecycle p2 (16) | 16/16 ok | `r2-life-p2.log` |
| lifecycle p3 (9) | 9/9 ok | `r2-life-p3.log` |
| lifecycle p4 (4: G-S57,62,61,56) | 4/4 ok | `r2-life-p4.log` |
| lifecycle p5 (7) | 7/7 ok | `r2-life-p5.log` |
| lifecycle p6 (4: G-S92,96,97,99) | 4/4 ok | `r2-life-p6.log` |
| lifecycle p7 (G-S108,112,115) | 2/3. **G-S112 FAIL**: "the hover's part does not start with the heading line's LF". This is the SC-719 Obsidian 1.16.1 line-break signature | `r2-life-p7.log` |
| **lifecycle union** | **63/64**, only G-S112 = SC-719 | |
| `npm run e2e` (flock gate lock) | rc 0. `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`, pointer parked, 12:07–12:15, load 0.5–4.2 | `r2-e2e.log`, `e2e-out/` |

- The worktree main.js / styles.css after all gates are `53d6b11f…` / `cd9f2a2b…`, unchanged.
- `git status --porcelain --ignored` matches the pre-review snapshot. The e2e run's `e2e/.out/` was moved into scratch as evidence.
- The superproject status is unchanged: only the unstaged `M draw-steel-elements` pointer, left for wt-finish.

## Findings

### LOW-1: the fs guard misses `fs/promises` and Electron's `original-fs`

- **Where:** `scripts/check-no-fs-eval.mjs:25`. The pattern is `/\brequire\s*\(\s*(["'`])(?:node:)?fs\1\s*\)/g`.
- **Failure scenario:** a future dependency (or DSE code) does `require("fs/promises")`, `require("node:fs/promises")` or `require("original-fs")`. Probe D showed the production build passes with rc 0, and `require("fs/promises")` lands in main.js. Obsidian's "Direct Filesystem Access" check would plausibly flag it.
- The dse CHANGELOG line ("the build now fails if a file-system `require` … ever comes back") would then overclaim.
- Nothing ships such a require today: the head bundle has 0 of each.
- **Fix:** widen the name group to `(?:node:)?fs(?:\/promises)?|original-fs`, i.e. `/\brequire\s*\(\s*(["'`])(?:(?:node:)?fs(?:\/promises)?|original-fs)\1\s*\)/g`. Add these cases to `test/unit/build/checkNoFsEval.test.ts`'s first test: `require("fs/promises")`, `require('node:fs/promises')`, `require("original-fs")` should match, and `require("fs-extra/promises")` should not.
- **Disposition:** optional before landing. It hardens the guard and does not change main.js.

### INFO-1: one `new Function` remains (ajv), as D4 decided

- The ajv schema compiler at main.js offset 56412 is the only one left.
- Expect Obsidian's "Dynamic Code Execution" recommendation to stay on 7.0.2. "Direct Filesystem Access" should clear, since 0 `require("fs")` remain.
- Clipboard, Vault Enumeration and attestations (D5) stay too.

### INFO-2: the stub replaces only gray-matter's default export

- The SDK uses only `.default(source)` (`MarkdownFeatureblockReader.js:19`).
- If a future SDK version calls `matter.stringify` or `matter.read`, the caller gets a `TypeError … is not a function` instead of the stub's message.
- If it ever calls gray-matter at module init, the plugin would fail to load. Lifecycle and e2e would catch that on the SDK bump.
- No action is needed now. Re-check on any steel-compendium-sdk bump.

### INFO-3: placement of the workspace CHANGELOG bullet

- The 7.0.2 bullet is the last plain bullet before `### Internal`. The 7.0.1 bullet was the first under `## Unreleased` (`217fa407`).
- This has no effect on correctness. The bullet moves to a dated header at release anyway (`/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/CHANGELOG.md:24`).

### INFO-4: npm churn

- I confirm r1's note: this devbox's npm rewrites unrelated lockfile lines on `npm update`.
- The hand-edited 3-field change is verified by `npm ci` and by the integrity check from the clean clone.

## Evidence artifacts

All of these are in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r2-review/`:

- **Clean builds:** `clone-base/`, `clone-head/` (with `r2probe/`), `main.base.js`, `main.head.js`, `styles.base.css`, `styles.head.css`, `r2-clones.log`.
- **Bundle counts:** `r2-counts.txt`, `requires.base.txt`, `requires.head.txt`.
- **D1 probes:** `r2-probes.log`, `r2-breakA.log`, `r2-breakB.log`, `r2-breakC.log`, `r2-breakD.log`, `r2-dev.log`.
- **D2:** `r2-d2.log`, `r2-audit-base.txt`, `r2-audit-base.json`, `r2-audit-head.txt`, `r2-audit-head.json`.
- **Static gates:** `r2-gate-{tsc,lint,lintrev,build,shots,freeze,jest,parity}.log` and their `.rc` files, plus `r2-gate-build.sha`, `r2-lintrev-base.log`.
- **Lifecycle:** `r2-life-p1..p7.log`, `.meta`, `.rc`.
- **e2e:** `r2-e2e.log`, `r2-e2e.meta`, `r2-e2e.rc`, `e2e-out/`.
- **Tree state:** `status-before-plugin.txt`, `status-before-super.txt`.

---

# r4 — scoped re-review of the LOW-1 fix (`530cd7b5..bd07269a`)

## Summary

- **Verdict: LAND-READY.** Plugin `bd07269a`, one commit on `530cd7b5`. LOW-1 is closed. Findings: 0 BLOCKER / 0 HIGH / 0 MEDIUM / 0 LOW / 0 INFO.
- The delta touches 2 files: `scripts/check-no-fs-eval.mjs:23-26` (pattern and comment) and `test/unit/build/checkNoFsEval.test.ts:46-58` (+1 test, 3 forms that should match and 3 lookalikes that should not).
- **Detector matrix (my own, 22 cases):** 22/22 as expected.
  - Matches: `fs`, `node:fs`, `fs/promises`, `node:fs/promises` (with whitespace), `` `original-fs` ``, and two in one line.
  - No false positives on `fs/promises/x`, `fs/promisesX`, `fs/`, `original-fs2`, `original-fs/x`, `node:original-fs`, `myfs`, `fs-extra`, `./fs`, `fs/promises-extra`, mismatched quotes, `myrequire(`, `_require(`, `node:fs/promise`, `FS`, `requires(`.
- **Break probe:** I added `require("node:fs/promises")` to `main.ts` as a throwaway edit, then reverted it.
  - At `bd07269a` the build fails with rc **1** and prints `FOUND 1 … require("node:fs/promises")`.
  - The same edit at `530cd7b5` builds with rc **0**. That is the control, and it reproduces LOW-1.
  - After the revert, the clone rebuilds `53d6b11f…`.
- **Gates on `bd07269a`:** tsc rc 0, clean · lint rc 0, clean · lint:review rc 0, 0 errors / 41 warnings · `npm run build` rc 0, both guards OK · jest rc 0, **15482 passed / 1 skipped** (336 suites + 1 skipped).
- main.js `53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96` and styles.css `cd9f2a2b…` are unchanged after the build and after jest. No lifecycle or e2e run was needed, since the bundle is unchanged.
- **Working tree:** plugin `status --porcelain --ignored` and the superproject status match the pre-r4 snapshots.

## Evidence

All of these are in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r4-review/`:

- **Detector matrix:** `r4-matrix.mjs`, `r4-matrix.log`.
- **Break probe:** `r4-break.sh`, `r4-break.out`, `r4-break.log` (bd07269a, rc 1), `r4-break-control-530cd7b5.{log,out}` (rc 0), `r4-rebuild.log`.
- **Gates:** `r4-gate-{tsc,lint,lintrev,build,jest}.log` and their `.rc` files, `r4-gate-build.sha`, `r4-gate-jest.sha`, `r4-gates.out`.
- **Tree state:** `status-before-plugin.txt`, `status-before-super.txt`.
