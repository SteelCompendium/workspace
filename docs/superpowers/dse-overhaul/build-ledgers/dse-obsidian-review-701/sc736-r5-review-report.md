# SC-736 r5: scoped re-review of the r4 fix round (dse `e0fbe811..8a2771d6`, superproject `b3420614..221e04e6`)

**Verdict: LAND-READY.** No BLOCKER, HIGH, MEDIUM or LOW findings; 2 INFO.
- M1, L1, L3, INFO 2 and INFO 3 are fixed as prescribed; probes measured below.
- The `.eslintrc` claims are **confirmed**: the two removed tests only read its text, and the OD-8 rule was inert.
- **Nothing else changed:** 8 plugin files, all within the folded items. In the superproject, only the `CHANGELOG.md` blank line was removed.
- **Gates on `8a2771d6`:** tsc (incl. `-p e2e`) clean · lint clean · lint:review 0 errors / 41 warnings · jest **15477 / 1 skipped** · build `main.js eea54dfe…` (unchanged), `styles.css cd9f2a2b…`.
- **Full e2e (landing run), under the gate lock, first run, no rerun:** **`OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`**, rc 0. Host load was 3.9 at start and 2.6 at end.
- `main.js` is byte-identical, so lifecycle (63/64), shots, freeze and parity carry over from my r3 runs on `e0fbe811`.
- The worktree is exactly as I found it. Probes ran on a scratch `git archive 8a2771d6` copy.

## 1. Folded findings

**M1: fixed.**
- `RESTRICTED_DISABLES` is now 0.6.0's list. It is identical in `eslint.config.mjs:36-49` and `eslint.review.config.mjs:47-60`, and a guard test compares the two.
- The mirror's `BLOCKING` set now includes `eslint-comments/no-restricted-disable` (`:40-45`).
- The guard test reads the list from the config, applying the `x/*` prefix and `!` negation rules.

Probes on a scratch copy:

| Probe | `npm run lint` | `lint:review` | Guard test |
|---|---|---|---|
| Control | n/a | n/a | 8/8 pass |
| `src/`: `// eslint-disable-next-line no-console -- probe` | **error**, rc 1 | **error** ×2, rc 1 | **FAIL** |
| `visual-harness/`: the same | **error**, rc 1 | **error** ×2, rc 1 | **FAIL** |
| `test/`: `@typescript-eslint/no-deprecated` disable | **error**, rc 1 | n/a (test/ is not a lint:review target) | **FAIL** |
| `visual-harness/`: block `/* eslint-disable obsidianmd/... */` plus inline `eslint-disable-line no-control-regex, no-alert` | **errors** for obsidianmd/... and no-alert | **errors** | **FAIL** |
| `visual-harness/`: `obsidianmd/no-misused-promises` (negated, so allowed) | not restricted (only "rule not found", as in any guard-only dir) | rc 0 | pass (correct) |
| `visual-harness/`: blanket `// eslint-disable-next-line -- reason` | **error** | **error** | pass (INFO-1) |

**L1: fixed.** `loadYaml` returns `undefined` only for `''`; otherwise it returns `doc.toJS()`.
- The probe compared it against js-yaml over the same 141 inputs: **136 identical** (r3: 133). Whitespace-only and comment-only input now give `null`, as js-yaml did.
- The 5 inputs that still differ are exactly the gap the new docstring records: a bare date, a `<<` merge key, and three blocks in `Counter/wrong-tagged.md` (`!!set`, `!!binary`, `!!omap`). None of those blocks is read through `loadYaml`.
- A new unit test covers the cases: `test/unit/build/loadYaml.test.ts`.

**L3: fixed.** In the superproject, `221e04e6` removes the blank line after the 7.0.1 bullet in `CHANGELOG.md`. That is its only change.

**INFO 2: fixed.**
- `.eslintrc` is deleted, and the legacy-rc sentence is gone from the `eslint.config.mjs` header.
- `.repo-docs/conventions.md:14` now names `eslint.config.mjs`.
- `git grep eslintrc` finds only the explanatory comment at `plugin-wiring.test.ts:399`.

**INFO 3: fixed.** The `eslint.review.config.mjs:5-7` header now says visual-harness/ and test/ get only the disable-comment guard.

## 2. `.eslintrc` deletion: confirmed

- **The removed tests only read text.** The two T-10 tests (`plugin-wiring.test.ts`, at e0fbe811 lines 400-411) did `fs.readFileSync('.eslintrc')` and asserted three substrings and a "not yet a devDependency" note. Nothing else ever read the file. The remaining T-10 test (no eslint import plugin added to package.json) still passes.
- **Nothing ran the OD-8 rule.**
  - The file itself said "this rule is inert (nothing runs this config)".
  - ESLint is 9.39.4 and `eslint.config.mjs` exists, so flat-config mode never reads `.eslintrc`.
  - No `ESLINT_USE_FLAT_CONFIG` appears anywhere in the repo or in `.github/workflows/*`.
  - CI runs `npm run lint`, which uses the flat config.
  - `eslint-plugin-import` is installed today (via obsidianmd), but the flat config never enables `import/no-restricted-paths`.
- **The boundary still holds.** `src/framework/` has 0 imports from `src/elements/` today, and `kit-index.test.ts` enforces it for `framework/kit` only. That is the same coverage as before the deletion.

## 3. Nothing else changed

- The plugin diff touches 8 files: `.eslintrc` (deleted), `.repo-docs/conventions.md`, `e2e/driver/loadYaml.ts`, `eslint.config.mjs`, `eslint.review.config.mjs`, `test/dom/framework/plugin-wiring.test.ts`, `test/unit/build/loadYaml.test.ts` (new) and `test/unit/build/reviewLintGuards.test.ts`. Each change belongs to M1, L1, INFO 2 or INFO 3.
- There is no `src/`, `main.ts`, `package.json` or lockfile change, so the `main.js` sha is unchanged.
- The superproject diff touches `CHANGELOG.md` only, 1 line removed.

## 4. Gates on `8a2771d6`

| Gate | Result |
|---|---|
| `npm run tsc` (+ `-p e2e`) | clean, rc 0 |
| `npm run lint` | clean, rc 0 |
| `npm run lint:review` | 0 errors / 41 warnings, rc 0 |
| `npx jest` (after `rm -f main.js styles.css`) | 15477 passed / 1 skipped, 335 suites, rc 0 |
| `npm run build` | rc 0; `main.js` `eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082`; `styles.css` `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1` |
| `npm run e2e`, full, under `flock` | `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`, rc 0, pointer parked |

## Findings

### INFO

1. `reviewLintGuards.test.ts:61-64`: the guard test does not catch a blanket disable such as `// eslint-disable-next-line -- reason`, because its rule extraction yields no rule names for it. Both `npm run lint` and `lint:review` do catch it (probe 6). The r3 test had the same gap, so this is not a regression. Optional: count a directive with no rule names as offending.
2. `.repo-docs/conventions.md:15-19`: the "Key rules" list (no-unused-vars with args allowed, ts-comment allowed, empty functions allowed, no-prototype-builtins off) described the deleted `.eslintrc`. It is now stale documentation. This is cosmetic.

## Artifacts

Scratch folder: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r5-review/`

- Gates: `tsc.log`, `lint.log`, `lr.log`, `jest.log`, `build.log`, `sha.log`, `e2e.log`, `e2e-head.log`, `e2e-times.log`
- Probes: `p0-control-jest.log`; `p1-src-noconsole-{lint,lr,jest}.log`; `p2-vh-noconsole-*`; `p3-test-nodeprecated-*`; `p4-vh-block-multi-*`; `p5-vh-negated-allowed-*`; `p6-vh-blanket-*`; `probe.sh`
- YAML: `yaml-probe.ts`, `yaml-probe.log`
