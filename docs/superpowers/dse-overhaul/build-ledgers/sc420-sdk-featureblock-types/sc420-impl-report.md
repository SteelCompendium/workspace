# SC-420 implementer report

- Status: DONE. Commit 59343cb79f0eb7e88fb6e3ab74b6d0aef9599ff7 on sc420-sdk-featureblock-types (1 ahead of origin/v3 8b14cf1, which had not moved). Not pushed.
- Gates: `npm run build` exit 0; `npx jest` 16/16 suites, 555 passed (548 + 7), 0 failed.
- Corpus, kept at base: all seven 0. After: body 292, sections 169, power_roll 167, level 151, intro 61, trailing 9, enhancements 0, all deep-equal to source.
- Corpus, other output changes: 0. Problems: 0. Changed records: 156.
- Deviation: `npm ci` cannot run (no lockfile; package-lock.json is gitignored), so `npm install --no-audit --no-fund` was used.

## Files changed
- src/model/Feature.ts: exported FeaturePowerRoll, FeatureSection, FeatureEnhancement; seven optional fields with comment.
- src/dto/FeatureDTO.ts: same seven fields; partialFromModel copies each when `!== undefined`.
- src/__tests__/io/dto-field-parity.test.ts: header entry and 5 test cases (round trip filled/empty, unset keys, JSON/YAML Featureblock).
- src/__tests__/io/yaml/YamlFeatureblockReader.corpus.spec.ts: 1 test.each, 2 cases (one per fixture).
- CHANGELOG.md: one bullet at the top of Unreleased.
- Package root: src/index.ts -> model/index.ts -> `export * from './Feature'`; no index change. The test imports the three types from the root.
- Schemas, src/io/markdown, Featureblock(.DTO), `ability`, version: untouched.

## TDD
1. Tests only: parity suite failed to compile (missing exports and fields); both corpus cases failed at runtime.
2. Fields declared, no copying: 6 failed, 20 passed (the unset-keys guard passes by design).
3. Copying added: all pass.

The "empty" round-trip case (`""`, `0`, `[]`) is one more than the brief listed; it pins `!== undefined`.

Corpus fixtures hold intro, power_roll, sections and body only; level, trailing and enhancements are covered by the parity tests.

## Corpus check
- Records: featureblock 121, dynamic-terrain 35, feature 1593, statblock 527.
- Feature entries: featureblock 368 + dynamic-terrain 145 (= 513), feature 1593, statblock 2021.
- Base built from `git archive 8b14cf1`.
- Outputs compared recursively; only an added seven-key on a featureblock `features[i]` is accepted.

## Drive-by fixes
None.

## Follow-ups
- `Feature` / `FeatureDTO` still drop `ability` on write (already noted as a known gap in CHANGELOG 3.1.1).

## Artifacts
All under /tmp/claude-1000/s/281410877227/scratchpad/sc420-impl/:
sc420-corpus-check.js, sc420-corpus.sh, sc420-corpus.log, sc420-gates.sh, sc420-build.log, sc420-jest-full.log, sc420-jest-baseline.log, sc420-jest-red.log (from step 2), sc420-base/
