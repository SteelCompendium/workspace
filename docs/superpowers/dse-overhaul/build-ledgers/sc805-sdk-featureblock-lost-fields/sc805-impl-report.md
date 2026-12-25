# SC-805 implementer report

**Status: DONE_WITH_CONCERNS.** Commit `e8bf236dc993018c49bd929a579f603cacea941e` (data-sdk-npm, on base `59343cb`, not pushed; superproject pointer not committed).
Build clean. Jest 16/16 suites, 572 passed, 0 failed (555 + 17 new). origin/v3 is still `59343cb`.
Corpus: 155/156 featureblocks deep-equal source after JSON and after YAML; `monster/gnoll/gnoll-malice.json` gains `effects: []` on `features[0]`.
Schema pass when written: base 0/156, new 156/156. Feature + statblock: 0 of 2120 records changed.
Concern: only published-shaped blocks pass the schema. A block carrying `featureblock_type`, `ev`, `stamina`, `size` or a feature `trigger` (all 6 hand-authored fixtures) still fails it (pre-existing).

## Changes
- `src/model/Featureblock.ts`: `type`, `kind?`, `role?`, `terrain_type?`, `DYNAMIC_TERRAIN_TYPE`, static `normalizeType()` (shared by model and DTO constructors). `modelType()` unchanged.
- `src/dto/FeatureblockDTO.ts`: three fields; `type = ...` initializer removed so the value passed to `super()` stands; `partialFromModel` writes `model.type`, the three fields, and strips `type`/`feature_type` from block features.
- `src/io/SteelCompendiumIdentifier.ts`: `case 'dynamic-terrain'`.
- `CHANGELOG.md`: entry at the top of `## Unreleased`. README states nothing this makes false; unchanged.

## Existing tests and fixtures changed
- `data/featureblock/dto-json/*.json` (all 6): the expected output of `MarkdownFeatureblockReader.test.ts`; 46 lines removed, only `type`/`feature_type` on block features. That test file is unchanged.
- `data/featureblock/corpus-yaml/{goblin-malice,dart-trap}.yaml`: replaced with the current data-unified records (data-unified HEAD `9638b880c`). The old 2026-08-23 copies had no `effects`, so a written block gained `effects: []` and could not deep-equal its source. The additions are `effects` lists only (33 lines in the diff stat, a few of them diff realignment).
- `YamlFeatureblockReader.corpus.spec.ts`: two header comment lines updated for the above; new cases added.
- `dto-field-parity.test.ts`: header list updated; new cases added. No existing assertion edited.

## Test-first run (before the source change)
4 corpus round-trip cases failed; `dto-field-parity.test.ts` and `SteelCompendiumIdentifier.test.ts` failed to compile (missing fields). Runtime evidence for the identifier: base build identifies 0/35 dynamic-terrain records, new build 35/35.

## Corpus check (unified json)
Records: 121 featureblock, 35 dynamic-terrain, 1593 feature, 527 statblock. No build threw.
Published source passes the schema: 156/156. Base deep-equals source: 0/156. A second write of the re-read output is identical: 156/156 JSON and YAML.
Feature/statblock comparison is exact string equality of both JSON and YAML output, base against new.

## Drive-by fixes
None.

## Follow-ups
1. The schema rejects fields the model writes: `featureblock_type`, `ev`, `stamina`, `size`, and a block feature's `trigger` (measured on the 6 `dto-json` fixtures: 6/6 fail). By reading the schema, not measured: `ability_type`, and `crit` / nested `features` on an effect, would fail too.
2. `SteelCompendiumIdentifier.parse(format, "dynamic-terrain")` (so `sc-convert --type dynamic-terrain`) still returns Unknown; only `identify` was in scope. `--type featureblock` reads dynamic terrain and keeps its type.

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc805-impl/`: `sc805-corpus.js`, `sc805-corpus.log`, `sc805-build.log`, `sc805-jest.log`, `sc805-red-jest.log`, `sc805-base-jest.log`, `base/` (base build).

## Fix round (review findings L1 and L2)
Commit `c414811cdb10d6b80e2da9bb9890b3ba4712b296` on top of `e8bf236` (not amended, not pushed). Build clean; jest 16/16 suites, 576 passed, 0 failed (572 + 4). Worktree clean.
Diff: `dto-field-parity.test.ts` +27/-1, `FeatureblockDTO.ts` +1/-1. `Feature.ts` is identical to base.

- L2: `partialFromModel` writes `Featureblock.normalizeType(model.type)`. Before the fix, the two new cases failed (received `"statblock"` and `undefined`); 574 passed, 2 failed.
- L1: two cases (JSON, YAML) read `feature_type: subtrait`, and `trait` with a `distance`; they assert the model keeps both values and the rewrite has neither `type` nor `feature_type`. They pass on the real code. With `fromDTO` changed to always derive from the shape, exactly these two fail (574 passed, 2 failed); the mutation was reverted with `git checkout`.
- Corpus check re-run at `c414811`: same numbers as above.
- CHANGELOG unchanged: its "any other or missing type is `featureblock`" now also covers a type assigned after construction.
- Logs in the same scratch folder: `sc805-fix-red-jest.log`, `sc805-fix-mutation-jest.log`; `sc805-build.log`, `sc805-jest.log`, `sc805-corpus.log` were overwritten by the final runs.
