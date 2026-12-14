# SC-736 r2 implementer report

## Executive summary

- Verdict: DONE. F2, F3, F3a and F5 implemented as ruled. Plugin HEAD `e0fbe811` (on `2822d4ab`, 7 commits); superproject worktree HEAD `b3420614` (unchanged since r1; CHANGELOG only). Nothing pushed, no tag.
- F2: `previewScrollPin.ts` is byte-identical to `2822d4ab` again (`doc.createElement('style')`). Stop condition did not fire: 0.6.0 neither flags that form nor raises `no-forbidden-elements` on it. Its `prefer-create-el` warning is not visible to the 0.6.0 mirror (0.6.0 only matches a literal `document`), but the review reports it.
- F3: `eslint-plugin-obsidianmd` pinned to `0.6.0` for both `npm run lint` and `lint:review`; `package-lock.json` hand-merged to the semantic changes only.
- F3a: the repo's `obsidianmd/ui/sentence-case` override is gone from `eslint.config.mjs`, with a comment saying why; the plugin default (off) applies. The deep import of `prefer-create-el` in the mirror is gone too (0.6.0 registers it).
- F5: `.eslintignore` deleted; the `ESLintIgnoreWarning` no longer prints.
- tsc (incl. `-p e2e`) clean. `npm run lint` clean, exit 0, no output. `npm run lint:review` **0 errors**, 41 warnings, exit 0.
- jest **15477 passed / 1 skipped**, rc 0 (unchanged from r1). shots **656**, freeze **280/280, 0 FAILED**, parity **0 gap / 0 undeclared / 24 declared**, rc 0.
- build: `main.js` sha256 `eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082`; `styles.css` `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1` (= 7.0.0 build). `main.js` differs from r1's `291fedc1...` only by the previewScrollPin revert.
- Lifecycle and full e2e NOT run (ruled to the r3 reviewer). `src/framework/host/previewScrollPin.ts` changed back to its 7.0.0 text since r1's lifecycle/e2e run; nothing else in `src/`, `main.ts` or `e2e/` changed.

## Commits (plugin, since r1 `2712e512`)

- `8a8c543d` previewScrollPin back to the 7.0.0 form (F2) + delete `.eslintignore` (F5). One commit because the `git rm` was staged when I committed; message covers both.
- `e0fbe811` 0.6.0 bump + sentence-case override dropped (F3, F3a): `package.json`, `package-lock.json`, `eslint.config.mjs`, `eslint.review.config.mjs`.
- `test/unit/build/reviewLintGuards.test.ts` needed no change (no 0.3.0 or sentence-case reference); it still passes.

## F3 findings worth knowing

- Under 0.6.0 the only new `npm run lint` errors were 18 `ui/sentence-case` in `src/` (0.6.0 checks the `text:` of `createEl/createSpan/createDiv`); resolved by F3a, no text changed. No other new error in `src/`, `main.ts`, `visual-harness/` or `e2e/`.
- 0.6.0 `recommended` skips `e2e/` and test paths for most `obsidianmd/*` and `import/*` rules, so the review's e2e findings (23 `node:*` imports, 23 `hardcoded-config-path`, 14 console, 3 bare timers) no longer appear in `lint:review`. The review printed them, so it is not running stock 0.6.0 `recommended`. They are the ones O5 leaves anyway.
- 0.6.0 bundles its own `eslint-comments` rules (restricted list: `obsidianmd/*`, `no-console`, `no-restricted-globals`, `no-eval`, `no-explicit-any`, `no-deprecated`, ...), applied under the `eslint-comments/` name on the same files; the repo has no directive that trips them, and this repo's own guard (`@eslint-community/eslint-comments/`, all directories) stays.
- Clean `2822d4ab` tree under the 0.6.0 mirror: same 5 errors (6 counting both timer sites), 101 warnings (`lr-before060.json`).

## `lint:review` under 0.6.0, current tree

Errors: 0. Warnings (41) by dir | rule:

| dir | rule | n |
|---|---|---|
| e2e | `@typescript-eslint/await-thenable` | 9 (left, O5: wdio chainables) |
| e2e | `@typescript-eslint/no-unsafe-argument` | 5 (mirror-only) |
| e2e | `@typescript-eslint/no-unsafe-assignment` | 5 (mirror-only) |
| e2e | `@typescript-eslint/no-unsafe-member-access` | 17 (mirror-only) |
| main.ts | `obsidianmd/prefer-file-manager-trash-file` | 1 (expected, SC-653 D2) |
| visual-harness | `obsidianmd/prefer-active-doc` | 3 (mirror-only) |
| visual-harness | `obsidianmd/prefer-create-el` | 1 (the shim `Notice`, left per ledger) |

## Gates

| gate | result |
|---|---|
| `npm run tsc` (+ `-p e2e`) | clean, rc 0 |
| `npm run lint` | clean, no output, rc 0 |
| `npm run lint:review` | 0 errors / 41 warnings, rc 0 |
| `npx jest` | 15477 passed / 1 skipped, rc 0 |
| `npm run build` | rc 0 |
| `npm run shots` | 656, rc 0 |
| freeze | `freeze OK (280/280 frozen print PNGs byte-identical ...)`, rc 0 |
| `npm run parity` | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 |
| lifecycle, full e2e | not run (r3 reviewer) |

## Follow-ups

None new. Open items from r1 that are not mine: dse-verify skill rows (F6).

## Artifacts (`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r2-impl/`)

`lint-a.log` (18 sentence-case errors that triggered the stop), `lr-a.json` (mirror under 0.6.0 before F3a), `lr-before060.json` + `lr-before060-summary.txt` (clean `2822d4ab` tree, 0.6.0), `tsc-b.log`, `lint-b.log`, `lr-b.log`, `lr-b.json`, `jest.log`, `build.log`, `sha.log`, `shots.log`, `freeze.log`, `parity.log`, `lock-merged.json`, `npm-060.log`.
