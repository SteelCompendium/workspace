# SC-737 r1 implementer report

## Executive summary

- STATUS: DONE_WITH_CONCERNS. D1, D2, D6 done; D3 NOT done (all 12 pairs are required by a house test; left and reported).
- Plugin HEAD `530cd7b5` on `dse-review-warnings-701` (base `1c7300bd` = origin/develop, unchanged after fetch). Superproject worktree `21936894` (CHANGELOG only; the `draw-steel-elements` pointer bump is left unstaged for wt-finish).
- main.js: 1469661 -> 1424548 bytes; `require("fs")` 1 -> 0, `eval(` 1 -> 0, `new Function` 3 -> 1, `esprima` 2 -> 0. sha256 `53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96`. styles.css unchanged `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1`.
- Gates: tsc + lint clean, lint:review 0 errors / 41 warnings, jest 15481 passed / 1 skipped (+4 new), shots 656, freeze 280/280, parity 0 / 0 / 24, `npm run build` passes with the new guard.
- Release-notes conflict: `sc737-release-notes-7.0.2.md` says "A few duplicate style rules are removed". That is false for this branch (D3 left); owner must edit that line.

## Commits (plugin `draw-steel-elements`)

| sha | subject |
|---|---|
| `dc791253` | build: keep gray-matter out of main.js; fail the build on require("fs") or eval( (SC-737) |
| `3cfb8d6f` | deps: update fast-uri 3.1.3 -> 3.1.9 in the lockfile (SC-737) |
| `530cd7b5` | chore(release): prepare 7.0.2 (SC-737) |

Superproject: `21936894` docs(changelog): DSE 7.0.2 prepared under Unreleased (SC-737). No commit carries an attribution trailer (global CLAUDE.md rule). Nothing pushed, no tag, no release.

## D1 — gray-matter out of the bundle

Precondition proof (grep over `src/ main.ts e2e visual-harness tools scripts test`):

- Runtime imports of `steel-compendium-sdk` (non-type): `Feature, YamlReader` (`src/model/FeatureConfig.ts`), `Featureblock, YamlReader` (`FeatureblockConfig.ts`), `Statblock` (`StatblockConfig.ts`), `Ancestry, Class, Kit` (`src/elements/hero/resolve.ts`), `Kit, Ancestry, Culture, Career, Class, Title, Perk, Treasure, Complication, Condition` (`src/services/typeAdapters.ts`). Everything else is `import type`.
- Calls on them: `Feature.read(new YamlReader(Feature.modelDTOAdapter), text)`, `Featureblock.read(new YamlReader(...), ...)`, `Statblock.modelDTOAdapter(...)`, and `<Type>.modelDTOAdapter` for the ten frontmatter types. No `.toYaml/.toJson/.write` call on a model.
- Zero references anywhere to `AutoDataReader`, `SteelCompendiumIdentifier`, `MarkdownFeatureblockReader`, or any `Markdown*Reader/Writer` symbol, or `gray-matter` (only comments in `StatblockConfig.ts` / its test mention `MarkdownStatblockReader`).
- SDK side: gray-matter is `require`d only by `dist/io/markdown/MarkdownFeatureblockReader.js`, reachable only through the barrel and `SteelCompendiumIdentifier` (`getReader()` lazy factories), which DSE never touches. `SteelCompendiumModel.toJson/toYaml` require `JsonWriter/YamlWriter` only.
- Conclusion: no DSE runtime path calls it. No NEEDS_CONTEXT.

Changes:

- `src/utils/grayMatterStub.ts` (new): default export throws a clear error; no disable comments; clean under `npm run lint` and `npm run lint:review`.
- `esbuild.config.mjs`: `alias: { "gray-matter": <abs src/utils/grayMatterStub.ts> }` (applies to prod and dev/watch builds); `external` list untouched; production path imports and runs the new guard after the existing SC-328 guard.
- `scripts/check-no-fs-eval.mjs` (new): scans main.js for `require("fs")` / `require("node:fs")` (any quote style, whitespace tolerated, exact name only) and `eval(` (not preceded by `[\w$]`, so `retrieval(` is not flagged); exits 1 with offsets and context. `new Function` deliberately not flagged.
- Jest still resolves the real package (alias only in esbuild). No existing test changed.
- Negative proof: the guard run against the pre-change main.js (`main.before.js`) exits 1 and prints both hits (eval at byte 396379, require("fs") at 400045); against the new main.js exits 0.
- Dev build: `node esbuild.config.mjs` (watch) printed `[watch] build finished, watching for changes...`; killed by `timeout 15`.

main.js counts (before = clean `1c7300bd` build, reproduces the 7.0.1 release asset hash `eea54dfe…`):

| | size | sha256 | `require("fs")` | `require("node:fs")` | `eval(` | `new Function` | `esprima` |
|---|---|---|---|---|---|---|---|
| before | 1469661 | `eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082` | 1 | 0 | 1 | 3 | 2 |
| after D1 only | 1417442 | `ec4cdecbd26d1ea61cc5cf3c714bdab84f8d201c0823afa0b40692e730d36647` | 0 | 0 | 0 | 1 | 0 |
| final (D1+D2) | 1424548 | `53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96` | 0 | 0 | 0 | 1 | 0 |

The +7106 bytes between "after D1" and "final" is fast-uri 3.1.9 vs 3.1.3. The jest run rebuilt main.js (cssNesting test) to the identical hash, so the build is reproducible.

Tests added (4, in new `test/unit/build/checkNoFsEval.test.ts`, same subprocess pattern as `checkNoDynamicScript.test.ts`): require("fs") variants + non-matches; `eval(` + non-matches (`retrieval(`, `$eval(`, a string); `new Function` not flagged and offset/order reported; stub throws. The wired-in gate is exercised for real by `cssNesting.test.ts`'s production build (a hit exits 1).

## D2 — fast-uri

- `npm view fast-uri`: newest 3.1.x is 3.1.9; advisory range from `npm audit` is `3.0.0 - 3.1.8`.
- `npm update fast-uri --package-lock-only` in this devbox's npm rewrote ~50 unrelated lockfile lines (`"peer": true` flags, removed optional `@emnapi/*`). Reverted, and edited only the three `node_modules/fast-uri` fields by hand (version, resolved, integrity; integrity checked equal to `npm view fast-uri@3.1.9 dist.integrity`). Diff: 3 insertions, 3 deletions. `npm ci` after: ok; `npm ls fast-uri` -> `ajv@8.20.0 -> fast-uri@3.1.9`.
- `npm audit`: fast-uri lines 14 -> 0; total 69 -> 68 vulnerabilities (1 low / 43 moderate / 22 high / 2 critical after). Others listed, not chased: dev/test tooling mostly (`@wdio/*`, `webdriverio`, `jest` family, `@typescript-eslint/*`, `ts-jest`, `eslint-plugin-obsidianmd`, `obsidian`, `css`, `cross-spawn` (critical), `handlebars` (critical), `js-yaml`, `tar`, `ws`, `brace-expansion`, `minimatch`, `glob`, `serialize-javascript`, `steel-compendium-sdk` (low, direct), ...). Full lists: `audit-before.txt`, `audit-after.txt`, `audit-after.json`.

## D3 — CSS duplicate declarations: none changed

Every one of the 12 sites (433, 437, 10220, 10554, 10560, 10631, 10672, 10678, 10726, 11088, 11252, 11257) is a pair of the form "static value, then the `color-mix()` enhancement", all inside an `@supports (background: color-mix(...))` block. Note: the review flags the EARLIER (static) declaration in every case, not the later one. They look like plain overrides, but they are required by `test/unit/build/cssSupportFloor.test.ts` (SC-121 batch 3: "every color-mix() declaration is immediately preceded by a static same-property declaration in the same rule"; its scan is a source-text scan that does not model `@supports`; the comment at `styles-source.css:11246-11249` says the pair is repeated inside the block on purpose).

Experiment: I deleted the earlier declaration of all 12 pairs (single lines each) and ran `cssSupportFloor.test.ts`: 1 failed / 19 passed, 12 violations ("it is the first declaration in its rule — nothing precedes it" / "preceding declaration is `background`, not `border-bottom`"). Restored (`git checkout`, byte-compared). Per the brief ("not a plain override is reported and left"), all 12 are reported and left. No styles-source.css or styles.css change; freeze/parity trivially hold.

Deletion-candidate table (all NOT deleted; static value would be removed, enhanced value kept):

| line | selector | property | static value (would delete) | kept (color-mix) |
|---|---|---|---|---|
| 433 | `.dse-error-card` | border-color | `var(--background-modifier-border)` | `color-mix(in srgb, var(--dse-ec) 60%, var(--background-modifier-border))` |
| 437 | `.dse-error-card-title` | color | `var(--dse-ec)` | `color-mix(in srgb, var(--dse-ec) 65%, var(--text-normal))` |
| 10220 | `[data-dse-theme='steel']:not([data-dse-print="on"]) .dse-pr__row` | background-image | `linear-gradient(90deg, var(--tw), transparent 60%)` | same gradient with `color-mix(in srgb, var(--t) 8%, transparent)` |
| 10554 | `... .dse-sb[data-dse-role] > .dse-head` | background | `linear-gradient(180deg, var(--dse-surface-raised), var(--dse-surface))` | role color-mix gradient |
| 10560 | same | border-bottom | `1px solid var(--dse-role)` | `1px solid color-mix(... 38%, transparent)` |
| 10631 | `[data-dse-theme='steel'] .dse-sb[data-dse-role] > .dse-head::after` | box-shadow | `0 0 0 4px var(--dse-surface), 0 0 0 5px var(--dse-role)` | outer ring `color-mix(... 40%, var(--dse-surface))` |
| 10672 | `... .dse-fb > .dse-head` | background | `linear-gradient(180deg, var(--dse-surface-raised), var(--dse-surface))` | role color-mix gradient |
| 10678 | same | border-bottom | `1px solid var(--dse-role, var(--dse-role-leader))` | `1px solid color-mix(... 38%, transparent)` |
| 10726 | `[data-dse-theme='steel'] .dse-fb > .dse-head::after` | box-shadow | `0 0 0 4px var(--dse-surface), 0 0 0 5px var(--dse-role, var(--dse-role-leader))` | outer ring color-mix |
| 11088 | `... .dse-sb__band--villain` | background | `rgba(0, 0, 0, 0.16)` | `color-mix(in srgb, var(--dse-act-villain) 8%, transparent)` |
| 11252 | `... .dse-sb__sticky-inner` | background | `var(--dse-surface)` | `linear-gradient(180deg, color-mix(... 14% ...), var(--dse-surface))` |
| 11257 | `... .dse-sb__sticky-inner::before` | background | `var(--dse-surface)` | `color-mix(in srgb, var(--dse-role, var(--dse-metal)) 14%, var(--dse-surface))` |

(The brief said 11 sites; it lists 12, and the review lists 12.)

## D6 — 7.0.2 prep

- `manifest.json`, `package.json`, `package-lock.json` (root `version` and `packages[""].version`) 7.0.1 -> 7.0.2; `versions.json` `"7.0.2": "1.13.0"` (7.0.1 line kept, comma added).
- dse `CHANGELOG.md`: bare `## 7.0.2` above `## 7.0.1`, one `[INTERNAL]` bullet (SC-737), user-facing wording only (unused library no longer bundled, build fails if file-system require/eval returns, fast-uri updated, nothing changes for the user). It does not mention duplicate CSS rules.
- Workspace `CHANGELOG.md` (in this worktree, `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/CHANGELOG.md`): one bullet at the end of `## Unreleased`'s plain bullets (before `### Internal`), marked "prepared, not released".
- No tag, no release, no push.

## Gates (final tree `530cd7b5`; host load ~1.4 at start)

| Gate | Result |
|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | rc 0, clean |
| `npm run lint` | rc 0, clean |
| `npm run lint:review` | rc 0: 41 problems (0 errors, 41 warnings) = baseline |
| `npm run build` (tsc + production build + both guards) | rc 0: `check-no-dynamic-script OK`, `check-no-fs-eval OK` |
| `npx jest` (after `npm run shots`, after `rm -f main.js styles.css`) | 336 passed + 1 skipped suites; 15481 passed / 1 skipped / 15482 total (= 15477 + 4 new) |
| `npm run shots` | rc 0, 656 files |
| freeze | `freeze OK (280/280 frozen print PNGs byte-identical ...)` |
| `npm run parity` | rc 0: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` |
| lifecycle, full e2e | not run (reviewer's, per brief) |

## Drive-by fixes

None.

## Follow-ups

1. D3 cannot be done without changing a house rule. To clear the 12 "duplicate" warnings, `cssSupportFloor.test.ts`'s adjacency scan (`findFloorViolations`) would have to model `@supports` (accept a color-mix declaration inside a color-mix `@supports` gate whose same-selector static base twin exists outside it — `findUngatedColorMixViolations` already enforces that), and the 12 earlier declarations could then be deleted. That is a design choice (and a test change) for the owner; nothing here does it.
2. `sc737-release-notes-7.0.2.md` line "A few duplicate style rules are removed. Nothing looks different." is not true on this branch; remove it unless D3 is redone.
3. This devbox's npm (lockfile writer) churns ~50 unrelated lockfile lines (`"peer": true`, removed `@emnapi/*`) on any `npm update`/`npm install`; use a hand edit or the pinned npm for future lockfile changes.
4. `npm audit` still reports 68 vulnerabilities, mostly dev/test tooling; only fast-uri is runtime-bundled among those listed.

## Artifacts (scratch dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r1-impl/`)

`before-counts.txt`, `after-counts.txt`, `final-counts.txt`, `main.before.js`, `main.after.js`, `guard-neg.log`, `guard-neg.rc`, `dev.log`, `audit-before.txt`, `audit-after.txt`, `audit-after.json`, `npmls-fasturi.txt`, `cssfloor-del.log` (the failing-deletion experiment), `gate-build.log`, `gate-tsc.log`, `gate-lint.log`, `gate-lintrev.log`, `gate-jest.log`, `gate-shots.log`, `gate-freeze.log`, `gate-parity.log`, `styles-source.orig.css`.

---

# r3 fix round (LOW-1)

Summary:

- One commit on `530cd7b5`: the `check-no-fs-eval.mjs` pattern now also matches `require("fs/promises")`, `require("node:fs/promises")` and `require("original-fs")` (lookalikes `fs/promises-extra`, `original-fs-extra`, `node:path` still do not match). One new test (3 forms plus 3 non-matches).
- Negative proof (throwaway edit to `src/utils/grayMatterStub.ts`, plus a throwaway `original-fs` external for the third form; all reverted, tree clean): production build rc 1 for each of `fs/promises`, `node:fs/promises`, `original-fs`, each printing `FOUND 1 require("fs") / eval( hit(s)`. (First attempt for `original-fs` failed in esbuild resolution, not the guard, so it was redone with the external.)
- Gates: `npm run build` rc 0; main.js sha256 unchanged `53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96`, styles.css `cd9f2a2b…` unchanged (also identical after jest rebuild); tsc clean; lint clean; lint:review 0 errors / 41 warnings; jest 15482 passed / 1 skipped (15481 + 1 new).
- Artifacts: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r3-impl/` (`neg*.log`, `neg.rc`, `neg2.rc`, `gate-*.log`, `hashes*.txt`).
