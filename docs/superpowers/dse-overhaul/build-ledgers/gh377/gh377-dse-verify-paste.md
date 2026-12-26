# dse-verify paste for #377

One exact replacement, in `.claude/skills/dse-verify/SKILL.md`. The old text occurs exactly once in the file as it stands at workspace `3d80bef4`. Replace only the quoted text; the rest of the line stays.

This assumes #377 lands on `ee569d82`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `ee569d82` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `426b9cee` (2026-12-26; GitHub #377 on `ee569d82`; a montage limit or tally that is not finite (`.inf`, `-.inf`, `.nan`) reads as 0, so `success_limit: .inf` no longer freezes Obsidian, `readAs` in `src/elements/montage/model.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16530 passed / 1 skipped** (353 suites passed + 1 skipped) with the shots cache (+63: 54 in `test/unit/model/montage-wrong-types.test.ts`, 8 in `test/dom/elements/montage-wrong-types.test.ts`, 1 in `test/dom/e2eCensus.test.ts` for the new vault note `Montage/inf-limit.md`); expect 16529 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1051/1058 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (+1: `MONT-W13`, `e2e/specs/montage/wrong-values.e2e.ts`; no new pair) · lifecycle **66/66** (no new scenario) · shots **656**, `shots strict: OK` with the ordinary HOME · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` (**changed**), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (unchanged). Every gate ran once on this commit, no reruns. A test that draws a card from a count typed as `.inf` must cap the drawing itself (throw after a few thousand elements), or a regression eats the machine's memory instead of going red; the montage block of `e2eCensus.test.ts` caps the track slots at 2000 for that reason. Known and left: a huge finite limit still draws one box each (1000: 0.17 s, 10000: 4.6 s, 100000: no answer for over 7 minutes, in real Obsidian). Open: #379, the same endless drawing from `recoveries_max: .inf`. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh377/`.

**PREVIOUS — dse develop @ `ee569d82` (2026-12-26;
````
