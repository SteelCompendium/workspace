# GH379 r1 implementer report

## Executive summary
- DONE_WITH_CONCERNS. Base `426b9cee` (origin/develop unmoved). Head `82681bb9`. Not pushed. Tree clean.
- Commits: `44186b93` (schemas, tests, e2e, docs, CHANGELOG), `82681bb9` (class `recoveries` not finite is unavailable).
- jest 16553 passed / 2 skipped (base 16529 + 24 new). tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42.
- e2e `stamina-recoveries` spec 26/26, run at `797d50b8` (differs from head by one jest test title).
- Concern 1: inline `class:` cannot reach the loop, a class NOTE can. Changed `deriveHeroStats.ts` under D3, in a separate commit.
- Concern 2: e2e not re-run after the title-only rewrite.

## Commits
- `44186b93c78734bbec7ced53530debc5adfef97d` fix(stamina): refuse a recoveries_max that is not finite (#379)
- `82681bb9a29231429292794f43d6186b76e05d11` fix(hero): a class recoveries that is not finite is unavailable (#379)

No attribution lines.

## Red on base (source untouched, new tests only)
`gh379-jest-red-base.log`: 11 failed, 13 passed, 72 filtered out (`-t 'GH #379'`). Drawing capped at 2000 markers.
- stamina bar: `.inf`, `1e999` fail with "more than 2000 recovery markers"; `-.inf`, `.nan` already pass.
- ds-hero: `.inf`, `1e999` hit the cap; `-.inf`, `-3` draw the sheet; `.nan` is a schema card with "must be integer".
- `deriveRecoveriesMax`: `.inf`, `-.inf`, `.nan` fail.
- class note with `recoveries: .inf`: hits the cap. Inline class: passes.

With the schema change only (`gh379-jest-schema-only.log`): 4 failed (3 unit, 1 class note), 20 passed.
With the whole fix (`gh379-jest-green-focused.log`): 24 passed.

## Task 3
- An inline `class:` object with `recoveries: .inf` does NOT reach the loop: `resolve.ts` resolves string refs only, so `resolved.class` is undefined and the pool is `unavailable`.
- A class note (`class: <code or slug>`) does reach it: frontmatter goes through `Class.modelDTOAdapter` with no schema check.
- The brief says to leave the file alone if the inline form cannot reach it. D3 names "inline or homebrew class" and the note path is a real crash, so I changed it. `82681bb9` can be dropped alone (it holds the code, the 3 unit tests and the 2 class rows).

## Task 4: no unchecked path found
- Note (Reading, Live Preview, embed, hover): `prepareModel` validates before `def.parse` (`pipeline.ts`, step 3).
- Sidebar refresh: `SidebarPanel.ts` calls the same `prepareModel`.
- Edit form preview: `FormModal.normalise()` validates; `renderPreview` returns while Save is disabled. Raw mode (unchecked) applies only to a definition with no schema or no fields; neither element is one.
- Whole-block reference: `RefUnwrapView` serves only `withReference` definitions, and `TYPE_ADAPTERS` map no type to stamina bar or hero. Both have `autoResolveRefs: false` and no `resolveRefs`.

## Jest accounting (+24)
- `staminaRecoveries.test.ts` +9: 4 refused values, 4 unchanged shapes, 1 `recoveries: .inf`.
- `heroSheet.test.ts` +12: 5 refused values, 5 drawn (0, 10, 10.0, absent, `state.recoveries: .inf`), 2 class forms.
- `deriveHeroStats.test.ts` +3.
- No existing assertion changed. `e2eCensus.test.ts` does not mount the Stamina notes, so no cap there.

## Gates at head `82681bb9`
- tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings.
- jest: 353 suites passed, 1 skipped; 16553 passed / 2 skipped.
- build: `main.js` `42d25e6f96bb3d7eb20bc507db46485edac80391e85b243c2148580f43325c9f`; `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (unchanged).
- e2e (at `797d50b8`, under the host lock): 26/26 ok, 0 failed, 0 known-bug, coverage 30/564 (partial run, gate skipped). `STAM-W01` ok. Selected with `--only` listing all 26 ids of the spec.
- Not run: full e2e, lifecycle, shots, freeze, parity.

## Drive-by fixes:
None.

## Follow-ups:
- The CHANGELOG bullet does not mention the class-note case fixed in `82681bb9`.
- A class note's other numbers (`starting_stamina`, `stamina_per_level`) are not checked for finiteness either; `.inf` there gives an infinite max Stamina on the sheet. I found no loop on it in this work and did not test it.

## Evidence
In `/tmp/claude-1000/s/281410877227/scratchpad/gh379-r1-impl/`: `gh379-jest-red-base.log`, `gh379-jest-schema-only.log`, `gh379-jest-green-focused.log`, `gh379-jest-full.log` (at `797d50b8`), `gh379-jest-full-head.log`, `gh379-static.log`, `gh379-static-head.log`, `gh379-build.log`, `gh379-build-head.log`, `gh379-e2e.log`, `gh379-npmci.log`.
Coverage file: `/home/scott/code/steelCompendium/worktrees/gh379/draw-steel-elements/e2e/.out/coverage.json`.
