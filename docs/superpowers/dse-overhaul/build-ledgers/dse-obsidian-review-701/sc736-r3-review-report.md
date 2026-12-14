# SC-736 r3 — independent review of dse `e0fbe811` (7.0.1 candidate)

**Verdict: LAND-READY.** 0 BLOCKER · 0 HIGH · 1 MEDIUM · 4 LOW · 6 INFO. None of these stops the landing; M1 is a hole in the guard against a repeat, not a defect in 7.0.1.
- Review mirror under eslint-plugin-obsidianmd 0.6.0: **0 errors / 41 warnings**. No disable of an `obsidianmd/*` rule or `no-explicit-any` anywhere in the repo, and no HTML-string write in anything the review lints (`src`, `main.ts`, `e2e`, `visual-harness/**/*.ts`, `jest.config.ts`).
- Runtime: an unminified bundle diff of 2822d4ab against HEAD shows exactly the expected changes and nothing else. Sync timers use `window.setTimeout` (the main window). The trash call is still `vault.trash(root, false)`. No SVG element was touched.
- Gates on HEAD `e0fbe811`: tsc incl. `-p e2e` clean · lint clean · lint:review 0/41 · jest **15477 / 1 skipped** · build `main.js eea54dfe…`, `styles.css cd9f2a2b…` (matches the expected value) · shots **656** · freeze **280/280, 0 FAILED** · parity **0 / 0 / 24**.
- **Landing runs:** lifecycle **63/64** (21+16+9+4+7+4+2/3; the only failure is G-S112 = SC-719) · e2e **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`**. Each ran once with no rerun, under the gate lock, at host load below 4.
- M1: the mirror reports a "Disabling 'X' is not allowed" finding from 0.6.0's own rule as a *warning*. The repo guard also restricts only 2 of the 11 rule names that 0.6.0 restricts. Probe: a `no-console` disable passes `lint:review` with rc 0, and in `visual-harness/` it also passes `npm run lint`.
- Owner judgment call (L4): the brief's rule says "any HTML-string write is a blocker". There are hits in `test/**` and `visual-harness/sc191|sc379/*.js`. They are outside the review's scope: 7.0.0 shipped them and the review printed none. I rated them non-blocking.

Worktree left exactly as found (superproject ` M draw-steel-elements` was there before I started; plugin clean). All probes ran on a `git archive HEAD` copy in scratch.

---

## 1. Does 7.0.1 pass the review?

- `npm run lint:review` = `eslint -c eslint.review.config.mjs src main.ts e2e visual-harness jest.config.ts package.json`. That covers every path the review reported. Installed versions: `eslint-plugin-obsidianmd` **0.6.0** (also 0.6.0 in package.json and the lockfile), eslint 9.39.4, typescript-eslint 8.64.0, TS 5.9.2, Node 24.12.0.
- Result: 417 files, **0 errors, 41 warnings**, rc 0. The warnings by directory and rule:
  - e2e: `await-thenable` 9, `no-unsafe-member-access` 17, `no-unsafe-argument` 5, `no-unsafe-assignment` 5.
  - main.ts: `prefer-file-manager-trash-file` 1. This is `warn` in 0.6.0 `recommended`, so it is non-blocking. Expected per SC-653 D2.
  - visual-harness: `prefer-active-doc` 3, and `prefer-create-el` 1 (the shim's `Notice`).
  - These match r2's numbers.
- Independent grep over all 826 tracked `.ts/.mts/.js/.mjs/.cjs` files, excluding `node_modules`, `main.js`, `docs/`, `demo-vault/` and generated output:
  - **`eslint-disable`: 9 hits, none restricted, all with a `-- reason`.** None is in 0.6.0's restricted list either.
    - `src/framework/host/livePreviewScrollHold.ts:395` (no-this-alias)
    - `src/framework/pipeline.ts:416` (only-throw-error)
    - `src/prefs/fontStacks.ts:56` (no-control-regex)
    - `test/dom/framework/scc-anchor-render.test.ts:39` (no-empty-object-type)
    - `test/setup/text-encoding-polyfill.ts:16`, `test/unit/build/cameraDataJson.test.ts:9`, `test/unit/build/docsDeferredGuard.test.ts:7`, `test/unit/build/fontSizeContract.test.ts:372`, `test/unit/parity/compare.test.ts:11` (no-var-requires / no-require-imports)
  - **`innerHTML`/`outerHTML`/`insertAdjacentHTML`:**
    - `src/`, `main.ts`, `visual-harness/**/*.ts`: **no writes**. The hits are comments only: `errorCard.ts:45`, `shim/obsidian.ts:41`.
    - `e2e/driver/artifacts.ts:53-54`: these *read* `.outerHTML` inside `browser.execute`. They are not writes.
    - `test/**`: about 200 writes (`document.body.innerHTML = ''`, fixture strings). See L4.
    - `visual-harness/sc191/mock{,2..6}.js:{80,94,107,140,176,254}` (`svg.innerHTML = ICON[name] || ''`), the matching `mount.innerHTML = ''` lines, and `visual-harness/sc379/mock.js:130`. See L4.
    - `visual-harness/shoot.mjs:570`: a read.

## 2. Runtime equivalence (`src/`, `main.ts`)

I built an unminified bundle from a clean `git archive` of 2822d4ab and another from HEAD, with identical esbuild options. The diff is `emit/bundle.diff` (219 lines). It contains exactly the following, and nothing else.

- **CompendiumSyncService timers.** `setTimeout(resolve, 0)` became `window.setTimeout(resolve, 0)` at both sites (now `:268`, `:468`). They use the main window, not `activeWindow`, so they survive a popout that closes. Both are one-shot promise yields with no handle and nothing to clear: no `clearTimeout`, `setInterval` or `activeWindow` appears anywhere in the file. ✔
- **`main.ts:892`** is still `await this.app.vault.trash(root, false)`. Only the comment changed, and nothing in main.ts reaches the bundle diff. ✔ (SC-653 D2)
- **`createEl` swaps.** I checked them against Obsidian 1.14.4's own implementation, read from the cached asar:
  - `Node.prototype.createEl` sets `parent=this` and calls the window's global `createEl`, which calls `document.createElement`.
  - `createDiv`/`createSpan` are `createEl('div'|'span')`.
  - `createEl` applies `className=cls`, then `setText` (skipped when the text is empty), then `setAttrs`. `parent` is appended at the end.

  | Site | Verdict |
  |---|---|
  | `errorCard.ts:59,60,73,74`, `DseSidebarView.ts:357,358`, `SidebarPanel.ts:430,431` | `card.createEl('div', o)` → `card.createDiv(o)`: same call. ✔ |
  | `undoNotice.ts:49-51` | Same tag, class and text. The attributes stay in the same order (class, then role/data-dse-control/tabindex set afterwards). Empty `what` gives no text node either way. The document differs: L2. |
  | `mdTableWrap.ts:40` | Same tag, class, parent and position (`insertBefore(wrap, table)` is unchanged). The document differs: L2. |
  | `rewriteSccAnchors.ts:40` | Same tag. Attributes stay in the same order (class then title). Text is the same; empty text gives no node either way. `replaceWith` is unchanged. The document differs: L2. |
  | `conditionColorHex.ts:20` | `doc.body.appendChild(doc.createElement('span'))` → `doc.body.createSpan()`. Same document: the prototype comes from `doc`'s own window. ✔ |
  | `conditionColorHex.ts:29` | The canvas is now a child of the hidden probe instead of detached. It is removed with the probe in `finally`. INFO-1. |
  | SVG | No SVG element was created or changed anywhere in the diff. ✔ |
- **`previewScrollPin.ts`** is byte-identical to 2822d4ab (`git diff --quiet` ✔). It uses `doc.createElement('style')` per F2. 0.6.0 raises neither `no-forbidden-elements` nor `prefer-create-el` on it. The review itself does print `prefer-create-el` for it, as a warning; that is accepted.
- **CompendiumSearchModal.** The only runtime change: the sentinel object no longer has an own `file: undefined` key. Nothing depends on that key:
  - `getSuggestions` returns `[syncCtaEntry()]` before `opts.filter`, so the filter never sees the sentinel.
  - `renderSuggestion` and `onChooseSuggestion` both branch on `isSyncCtaEntry` (`scc === SYNC_CTA_SCC`) before any field access.
  - `onChoose` receives only the narrowed `CompendiumEntry`.
  - Jest is green, and e2e AUTH/compendium specs pass in the full run. ✔
- **ReferenceResolver** has no runtime change; it does not appear in the bundle diff. ✔
- **Removed assertions.**
  - `.bind(x) as T` became `const b: unknown = …; const y = b as T`, which emits one extra `const` alias, at 4 sites.
  - `focus({…} as FocusOptions)` became a typed local passed to `focus`, at 4 sites.
  - Both are semantically identical. ✔

## 3. Build and dependencies

- **`esbuild.config.mjs`** builds its externals from `builtinModules` in `node:module`, plus the `node:`-prefixed spellings. The built bundle's `require()` set is unchanged: `fs`, `obsidian`, `@codemirror/*` and the ajv paths, as r1 recorded. My production build hash matches r2's (`eea54dfe…`).
- **`builtin-modules`** and **`js-yaml`**: both are gone from `package.json` and from the lockfile root (`packages[""]`), and so is `@types/js-yaml`. `node_modules/builtin-modules` is absent. `js-yaml` remains only as transitive dev dependencies: 4.3.0 at top level, plus two nested 3.15.0 copies. No tracked file imports either package; the remaining mentions are comments only.
- **Lockfile:** both version fields are 7.0.1. `package.json` and the lock root agree. `npm ci --dry-run` on a scratch copy returned rc 0 ("added 1068 packages"), so the hand-merged lock is in sync.
- **`e2e/driver/loadYaml.ts`:** I compared it with js-yaml 4 over 16 edge cases plus all 125 fenced block bodies in `e2e/vaults`. 133 of 141 are identical.
  - It matches on the inputs the brief named: an empty string gives `undefined`, `null` and `~` give `null`, and a plain mapping is the same.
  - It differs on: whitespace-only or comment-only input (js-yaml `null`, loadYaml `undefined`), `!!set/!!binary/!!omap/!!timestamp` tags, `<<` merge keys, and bare dates. See L1.
  - Today no test reads a block through `loadYaml` that hits these. The 4 fixture blocks that would differ (`Counter/comment-only-block.md`, `Counter/wrong-tagged.md` ×3) are asserted on raw `noteText`.

## 4. Guard tests are not vacuous (`test/unit/build/reviewLintGuards.test.ts`)

All probes ran on a scratch `git archive HEAD` copy with the worktree's `node_modules` symlinked in. The worktree itself was never touched.

| Probe | Guard test | `npm run lint` | `npm run lint:review` |
|---|---|---|---|
| Control (unmodified) | 6/6 pass, rc 0 | n/a | n/a |
| `src/probeA.ts`: `// eslint-disable-next-line obsidianmd/prefer-window-timers -- probe` | **FAIL** "no file … disables" lists `src/probeA.ts:2` | **error** ×2 (0.6.0's rule and the repo's rule) | **error** |
| `visual-harness/probeB.ts`: `/* eslint-disable @typescript-eslint/no-explicit-any -- probe */` | **FAIL**, listed | **error** | **error** |
| `test/probeC.ts`: undescribed `// eslint-disable-next-line no-console` | **FAIL** "-- reason" lists `test/probeC.ts:1` | **error** (`require-description`) | n/a |
| Shim plus `el.innerHTML = html` | **FAIL** "the harness shim writes no innerHTML" | n/a | **error** (`no-unsanitized/property`) |
| `// eslint-disable-next-line no-console -- probe` in `src/` and `visual-harness/` | **pass** | src **error**; visual-harness **passes** | **warning only, rc 0** → M1 |

## 5. Version and changelog

- `manifest.json`, `package.json` and both `package-lock.json` version fields say 7.0.1. `versions.json` has `"7.0.1": "1.13.0"` and `minAppVersion` is 1.13.0. ✔
- The dse `CHANGELOG.md` has a bare `## 7.0.1` heading directly above `## 7.0.0`, with one `[INTERNAL]` bullet. ✔
- The workspace `CHANGELOG.md` entry is in the **worktree** superproject (`b3420614`, on top of `d517c72f`) under `## Unreleased`, line 11. ✔ The main checkout's CHANGELOG is unchanged. There is a cosmetic nit: LOW-3.
- No commit in the range carries a Co-Authored-By trailer or any Claude attribution. ✔
- **F3a is config-only:** `e0fbe811` touches only `eslint.config.mjs`, `eslint.review.config.mjs`, `package.json` and `package-lock.json`. No user-visible string changed. ✔

## 6. Gates (HEAD `e0fbe811`, Node 24.12 via devbox)

| Gate | Result |
|---|---|
| `npm run tsc` (incl. `-p e2e`) | clean, rc 0 |
| `npm run lint` | clean, no output, rc 0 |
| `npm run lint:review` | 0 errors / 41 warnings, rc 0 |
| `npx jest` (after `rm -f main.js styles.css`, shots cache present) | **15477 passed / 1 skipped**, 334 suites, rc 0 |
| `npm run build` | rc 0; `main.js` `eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082`; `styles.css` `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1` ✔ |
| `npm run shots` | 656 PNGs, rc 0 |
| freeze | `freeze OK (280/280 …)`, 0 FAILED, rc 0 |
| `npm run parity` | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 |
| lifecycle, 7 `--only` parts under `flock` | 21/21 · 16/16 · 9/9 · 4/4 · 7/7 · 4/4 · 2/3 = **63/64**; the only failure is G-S112 (SC-719 signature, the CRLF hover slice). The SC-725 folders were not present. |
| `npm run e2e`, full, under `flock` | **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`**, rc 0, pointer parked, first run with no rerun |

---

## Findings

### MEDIUM

**M1. The mirror reports 0.6.0's "Disabling 'X' is not allowed" as a warning, and the repo guard restricts a narrower list than 0.6.0.**
- **Where:**
  - `eslint.review.config.mjs:36-40`: `BLOCKING` names only `@eslint-community/eslint-comments/no-restricted-disable`, so `downgrade` turns 0.6.0's own `eslint-comments/no-restricted-disable` into `warn`.
  - `eslint.config.mjs:32`: `RESTRICTED_DISABLES` covers only `obsidianmd/*` and `no-explicit-any`.
  - `test/unit/build/reviewLintGuards.test.ts:40`: the regex covers the same two.
- **What 0.6.0 restricts:** `recommended` (config #22) restricts `obsidianmd/*`, `no-console`, `no-restricted-globals`, `@typescript-eslint/no-restricted-imports`, `no-alert`, `@typescript-eslint/no-deprecated`, `@typescript-eslint/no-explicit-any`, `@microsoft/sdl/no-document-write`, `no-eval`, `@microsoft/sdl/no-inner-html` and `obsidianmd/no-nodejs-modules`.
- **Failure scenario:** a later change adds `// eslint-disable-next-line no-console -- debug` in `visual-harness/` (or `@typescript-eslint/no-deprecated` anywhere outside `src`/`main.ts`).
  - `npm run lint` passes, because visual-harness is guard-only.
  - The guard test passes.
  - `npm run lint:review` prints a *warning* "Disabling 'no-console' is not allowed" and exits 0.
  - A 0.6.0-based review then rejects the release with exactly the 7.0.0 error class. Probe measured; see §4, last row.
- **Not a 7.0.1 defect:** no such disable exists in the tree.
- **Fix:**
  - Add `"eslint-comments/no-restricted-disable"` to `BLOCKING` in `eslint.review.config.mjs`.
  - Extend `RESTRICTED_DISABLES` and the guard-test regex to 0.6.0's list, or read the list from `obsidianmd.configs.recommended` so it follows the plugin.
  - This is a small, config- and test-only change. Fold it in or file a follow-up, owner's call.

### LOW

**L1. `e2e/driver/loadYaml.ts:4-11`: the docstring says something about js-yaml that is not true, and the parser diverges on some input classes.**
- **What happens:** the docstring says js-yaml gave `undefined` for an "empty or comment-only document". In fact js-yaml 4 gives `undefined` only for a zero-length string; whitespace-only and comment-only input give `null`. `loadYaml` returns `undefined` for both. Tags (`!!set/!!binary/!!omap/!!timestamp`), merge keys and bare dates also differ, because `yaml` uses the core schema and js-yaml its default schema. Measured: 8 of 141 inputs differ.
- **Failure scenario:** a future `dse.expectNoteBlock('Counter/comment-only-block.md', 'ds-counter').toEqual(null)` fails, where under js-yaml it passed. No current test does this.
- **Fix:**
  - Use `if (text === '') return undefined;` followed by `return doc.toJS();`, which gives `null` for comment-only input as js-yaml did.
  - Correct the docstring.
  - Optionally note the tag and merge-key gap.

**L2. Three `createEl` swaps now create nodes in the main window's document, where 7.0.0 used the node's own document.**
- **Where:** `src/framework/mdTableWrap.ts:40`, `src/refs/rewriteSccAnchors.ts:40`, `src/framework/kit/undoNotice.ts:49-51`. 7.0.0 used `el.ownerDocument` / `anchor.ownerDocument` / `activeDocument`. Now the global `createDiv` / `createSpan` / `createEl` / `createFragment` run in the plugin's realm, which means the main `document`.
- **Failure scenario:** in a popout window, the wrap, span and notice nodes are created in the main document and adopted when inserted. They render the same. But their JS prototypes come from the main window, unlike 7.0.0. Today this has no observable effect: `src/` has 0 `instanceof HTML*` checks, and lifecycle (incl. G-S15 popouts) and e2e are green.
- **Fix (optional, keeps the popout behaviour and stays lint-clean):**
  - mdTableWrap: `const wrap = parent.createDiv({ cls: MD_TABLE_WRAP_CLASS }); parent.insertBefore(wrap, table);`. This creates the node in the parent's own document and then moves it into place.
  - rewriteSccAnchors: `anchor.parentElement!.createSpan({...})`, then `anchor.replaceWith(span)`.
  - Or accept as is.

**L3. Workspace `CHANGELOG.md:11-12`: the new bullet is followed by a blank line.**
- **What happens:** the blank line splits the `## Unreleased` list into a loose list. None of the other bullets in that section have blank lines between them.
- **Fix:** delete line 12. Also remember to drop "(prepared, not released)" when 7.0.1 is released.

**L4. HTML-string writes that the brief's rule names and that are outside the review's scope.**
- **Where:**
  - `test/**`: about 200 writes, for example `test/dom/e2eCensus.test.ts:181`, `test/dom/rewriteSccAnchors.test.ts:17`, `test/mocks/obsidian-core.ts:1301`.
  - `visual-harness/sc191/mock{,2..6}.js` (`svg.innerHTML = ICON[name] || ''`, `mount.innerHTML = ''`) and `visual-harness/sc379/mock.js:130`.
- **Why I did not rate them BLOCKER:** all were present at 7.0.0, and the review printed no finding for any of them. It would certainly have flagged `svg.innerHTML = ICON[name]` as "Unsafe assignment to innerHTML" if it linted `.js`, and the `test/` writes if it linted `test/`. So by evidence the review does not lint them. The brief's literal rule ("any HTML-string write is a blocker") would make them BLOCKERs, so this is your call.
- **Fix if you want zero exposure:** delete the SC-191 and SC-379 design mocks (`visual-harness/sc191/`, `visual-harness/sc379/`; they are design-exploration artifacts, not harness code). Leave `test/` as it is.

### INFO

1. `conditionColorHex.ts:29`: the 1×1 canvas now lives inside the hidden probe span, which is attached to `doc.body`, instead of being detached. The pixels are the same, and it is removed with the probe in `finally`. There is one extra DOM mutation under `<body>` per call that reaches step 2.
2. A legacy `.eslintrc` is still tracked; F5 removed only `.eslintignore`. ESLint 9 ignores it, and `eslint.config.mjs:1-2` still calls it "the existing legacy .eslintrc". It is a candidate for the same cleanup.
3. `eslint.review.config.mjs:5`: the header says "visual-harness/ and test/ are not linted at all", which is stale. `npm run lint` now lints both with the directive guard.
4. `visual-harness/entry.ts:2289-2314`: the `as any` casts became `as never`. This is a type escape hatch the linter does not see. It is in test tooling and is a common stub idiom; I am noting it only because F2 was rejected for dodging a rule by pattern.
5. `npm run lint` reports a restricted disable in `src/` twice: once from 0.6.0's `eslint-comments/no-restricted-disable` and once from the repo's `@eslint-community/eslint-comments/no-restricted-disable`. This is cosmetic.
6. `lint:review` ignores `**/*.{js,mjs,cjs}` (`eslint.review.config.mjs:73-75`). That matches the evidence that the review lints only `.ts` (L4). G-S112 left its lifecycle temp dir `/tmp/dse-obsidian-lifecycle-ut4DHZ` (it keeps it because of the FAIL screenshot).

## Artifacts

Scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r3-review/`

- Gates: `versions.log`, `tsc.log`, `lint.log`, `lr.log`, `lr.json`, `lr-summary.txt`, `jest.log`, `build.log`, `sha.log`, `shots.log`, `shots-count.log`, `freeze.log`, `parity.log`, `lc-1.log` … `lc-7.log`, `e2e.log`, `g3-times.log`, `g4-times.log`
- Equivalence: `emit/bundle.diff` (unminified 2822d4ab→HEAD bundle diff), `emit/base.js`, `emit/head.js`, `emit-compare.mjs`
- Guard probes: `probe-0-control.log`, `probe-1-mutated.log`, `probe-2-lint.log`, `probe-3-lintreview.log`, `probe-4-shim.log`, `probe-5-lintreview-shim.log`, `probe-6-mirror-noconsole.log`, `probe-7-lint-noconsole.log`, `probe-8-jest-noconsole.log`
- YAML: `yaml-probe.ts`, `yaml-probe.log`
- Lockfile: `npmci.log`
- Rule severities: `sev.mjs`
