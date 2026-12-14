# SC-736 r4 implementer report

## Executive summary

- Verdict: DONE. M1, L1, L3, INFO 2, INFO 3 implemented as prescribed; L2, L4, INFO 1/4/5/6 untouched. The wider restricted list tripped no existing disable anywhere, so no stop.
- Plugin HEAD `8a2771d6` (was `e0fbe811`); superproject worktree HEAD `221e04e6` (was `b3420614`). Nothing pushed, no tag.
- `main.js` is unchanged: sha256 `eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082`; `styles.css` `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1`. No `src/` or `main.ts` change, so shots, freeze, parity and lifecycle were NOT re-run.
- tsc (incl. `-p e2e`) clean; `npm run lint` clean, exit 0; `npm run lint:review` 0 errors, 41 warnings (same table as r2); jest 15477 passed / 1 skipped (net 0: -2 plugin-wiring tests, +1 loadYaml, +1 guard test).
- e2e, every spec that reaches `loadYaml` (60 spec files in 8 dirs, run as 8 whole `--element` runs): 770 ok, 0 failed, 7 known-bug in total (per-run lines in the table).

## What changed

- **M1.** `RESTRICTED_DISABLES` in `eslint.config.mjs` and `eslint.review.config.mjs` is now eslint-plugin-obsidianmd 0.6.0's own list (`obsidianmd/*`, `!obsidianmd/no-misused-promises`, `no-console`, `no-restricted-globals`, `@typescript-eslint/no-restricted-imports`, `no-alert`, `@typescript-eslint/no-deprecated`, `@typescript-eslint/no-explicit-any`, `@microsoft/sdl/no-document-write`, `no-eval`, `@microsoft/sdl/no-inner-html`, `obsidianmd/no-nodejs-modules`), written as plain JSON. The mirror's `BLOCKING` set now includes 0.6.0's own `eslint-comments/no-restricted-disable`, so it is an error there, not a warning. `test/unit/build/reviewLintGuards.test.ts`: the disable scan reads the list from `eslint.config.mjs` (wildcard and `!` negation handled), and a new test asserts the two config files hold the identical list and that the mirror treats 0.6.0's spelling as blocking.
  Probe (temporary file, removed): `// eslint-disable-next-line no-console -- probe` in `visual-harness/`: `npm run lint` error "Disabling 'no-console' is not allowed", rc 1; `lint:review` 2 errors (both spellings), rc 1; guard jest test fails. Probe logs: `probe-*.log`.
- **L1.** `e2e/driver/loadYaml.ts`: `undefined` only for `''`; whitespace-only and comment-only text is `null` (as js-yaml); docstring corrected, tag / merge-key / bare-date gap noted. New `test/unit/build/loadYaml.test.ts` (1 test).
- **L3.** Workspace `CHANGELOG.md` (worktree superproject): blank line after the 7.0.1 bullet removed. New commit `221e04e6`. ("(prepared, not released)" is still in the bullet, to be dropped at release.)
- **INFO 2.** `.eslintrc` deleted. It was read by two plugin-wiring tests (`T-10`: "declares import/no-restricted-paths ...", "carries a not-yet-devDependency note"), which are removed; the third T-10 test (package.json gains no eslint import plugin) stays under a renamed describe. `.repo-docs/conventions.md` line 14 now points at `eslint.config.mjs`. The comment mentioning the legacy rc file in `eslint.config.mjs` is gone. Note: the OD-8 `import/no-restricted-paths` boundary in that file was inert (nothing ever ran it).
- **INFO 3.** `eslint.review.config.mjs` header now says visual-harness and test get the disable-comment guard only.

## Gates

| gate | result |
|---|---|
| `npm run tsc` (+ `-p e2e`) | clean, rc 0 |
| `npm run lint` | clean, no output, rc 0 |
| `npm run lint:review` | 0 errors / 41 warnings, rc 0 |
| `npx jest` | 15477 passed / 1 skipped, rc 0 |
| `npm run build` | rc 0; shas above |
| e2e `--element=authoring` | 150/150 ok, 0 failed, 0 known-bug |
| e2e `--element=conditions-modal` | 69/72 ok, 0 failed, 3 known-bug |
| e2e `--element=counter` | 46/50 ok, 0 failed, 4 known-bug (includes CTR-W14, the loadYaml `undefined` case) |
| e2e `--element=initiative` | 125/125 ok, 0 failed |
| e2e `--element=minion-pool` | 43/43 ok, 0 failed |
| e2e `--element=montage` | 153/153 ok, 0 failed |
| e2e `--element=negotiation` | 98/98 ok, 0 failed |
| e2e `--element=stamina-bar` | 86/86 ok, 0 failed |
| e2e total of the 8 runs | 770 ok, 0 failed, 7 known-bug (partial runs: coverage gate skipped, as designed) |

Specs chosen by grep for `expectNoteBlock`, `sameDataAsJest`, `blockOf`, `noteConditionRaw` (the only callers of `loadYaml` through `dse.ts`, `authoringTrips.ts`, `conditions.ts`, `montage.ts`, `negotiation.ts`): list in `specfiles.txt`.

## Artifacts (`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r4-impl/`)

`tsc.log`, `lint.log`, `lr.log`, `lr.json`, `jest.log`, `build.log`, `sha.log`, `e2e-<element>.log` x8, `specfiles.txt`, `probe-lint.log`, `probe-lr.log`, `probe-jest.log`.
