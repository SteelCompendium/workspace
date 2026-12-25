# SC-805 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields (branch sc805-sdk-featureblock-lost-fields)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 59343cb. Baseline: 16/16 suites, 555 tests.

## Ticket ask (verbatim, SC-805 description; no comments on the ticket)
"add the three as optional fields on the model and DTO, as SC-747 did for statblock `cost` and `flavor`, and make written featureblocks pass the schema."
"**Needs two small decisions first:**
* How to keep `dynamic-terrain`. The SDK uses `type` to pick the model class, so either the block remembers the type it was read with, or dynamic
  terrain gets its own type constant.
* Whether the schema should allow `type` and `feature_type` on a featureblock's features, or the SDK should stop writing them there. The schema has
  a second copy in `steel-etl/schemas/`."

## Session note (dispatcher, 2026-12-25)
Scott is unavailable; owner makes sensible calls, records them, and flags what he may veto. Never deploy, tag, release, npm publish, or push v2.

## Facts measured by owner (2026-12-25)
Unified corpus: 156 featureblocks (121 `featureblock`, 35 `dynamic-terrain`), 513 features. kind on 64 (malice 63, feature 1); role and terrain_type
on 39 (35 dynamic-terrain + 4 featureblock). Block keys present: name, type, features, metadata, flavor, kind, level, stats, role, terrain_type.
No published feature carries `type`, `feature_type` or `ability_type`. One feature has no `effects`.
FeatureDTO.partialFromModel writes `feature_type` from the feature's shape (isTrait()), never from what was read, and the reader infers it the same way
when it is absent. So on a featureblock feature the key holds nothing that is not derivable.
`SteelCompendiumIdentifier.identifyModelType` does not know `dynamic-terrain`: identifying published dynamic terrain returns null.

## Owner rulings (2026-12-25), both open to Scott's veto
1. The block REMEMBERS its type. `Featureblock.type` is a declared field, default `featureblock`, `dynamic-terrain` when read with that type; any other or
   missing type still becomes `featureblock`, as today. toDTO writes it. `modelType()` stays `featureblock` (it names the model class). No separate class:
   the schema says "Dynamic terrain is a featureblock at the schema level".
   Consequence: the identifier must map `dynamic-terrain` to Featureblock, or the SDK could not identify its own output (it can today, as `featureblock`).
2. The SDK STOPS WRITING `type` and `feature_type` on a featureblock's own features. The schema is not changed. Why: published data has neither, the
   keys are derivable (above), the output then equals the published record, and neither schema copy moves. Standalone Feature and Statblock features
   keep both keys; their schemas require them.
- kind, role, terrain_type: optional strings on model and DTO, written when !== undefined (SC-420 convention).
- sc-md readers/writers untouched; they do not carry these fields. Schemas untouched in both copies. No version bump.
- No attribution trailers in commits (Scott's global CLAUDE.md overrides any harness default).

## Round 1 (2026-12-25)
- Implementer (Sonnet) committed e8bf236 on 59343cb. Build 0, 16/16 suites, 572 tests. Corpus: 155/156 equal source (the other gains an empty `effects`), 156/156 pass
  the schema when written (0 at base), 0 of 2120 feature/statblock records changed.
- It edited fixtures: 6 dto-json (type/feature_type dropped from block features) and refreshed 2 corpus-yaml copies from data-unified. Reviewer to check no coverage was lost.
- Reviewer (Opus, different identity) dispatched at e8bf236.

## Review (2026-12-25, inline return): LAND at e8bf236, 2 low
Reviewer (Opus) rebuilt both; own corpus and probe scripts confirm the implementer's numbers. Both design rulings held (140 feature_type cases, 0 differences).
Owner rulings:
- L1 (no test reads a feature with an explicit feature_type; matters now that the SDK stops writing it but old files carry it) -> FOLD into fix round.
- L2 (a `type` assigned after construction is written unchecked) -> FOLD into fix round.
- sc-md-shaped blocks (featureblock_type, ev, stamina, size, feature trigger) fail the schema, 0/6 fixtures, as at base -> FILED SC-806 (Backlog). Out of scope here.
- `parse(format, "dynamic-terrain")` / `sc-convert --type dynamic-terrain` unknown -> DROPPED: `--type featureblock` reads it and keeps its type.
- Plugin effects at the next SDK bump (1 jest test, stale comments) -> comment on dse GitHub #369, which already tracks that bump.
- Fix round: c414811 on e8bf236 (L1 + L2), 576 tests, corpus unchanged. Scoped re-review sent to the reviewer (not the author).

## Re-review (2026-12-25): LAND at c414811, no new findings
576 tests, 16/16 suites; both mutations now caught; corpus identical to the e8bf236 run. Ticket comment posted; dse GitHub #369 commented.
LAND-READY at data-sdk-npm c414811 (two commits, base v3 59343cb). Superproject pointer bump left for landing.
