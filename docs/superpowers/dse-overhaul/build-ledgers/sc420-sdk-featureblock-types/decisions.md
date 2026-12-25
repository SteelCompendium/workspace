# SC-420 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc420-sdk-featureblock-types (branch sc420-sdk-featureblock-types)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 8b14cf1. Baseline: 16/16 suites, 548 tests.

## Ticket ask (verbatim, SC-420 description; no comments on the ticket)
"The featureblock schema's `richFeature` entries ... carry fields that `steel-compendium-sdk`'s `Feature` / `FeatureDTO` TypeScript declarations
don't model at all: `power_roll`, `sections`, `enhancements`, `intro`, `body`, `trailing`, `level`"
"That data survives at runtime only because `Feature.fromDTO` spreads `...dto` onto the model."
"**Ask:** add a proper typed model for these fields (a `RichFeature` model, or optional fields on `Feature`) in a future SDK release. Check the
plugin's featureblock code for untyped reads it could then drop."

## Session note (dispatcher, 2026-12-25)
Scott is unavailable; owner makes the calls and flags what he may veto. Never deploy, tag, release, npm publish, or push v2.

## Facts measured by owner (2026-12-25)
Unified corpus: 156 featureblocks (dynamic terrain included), 513 features. Feature-level counts: body 292, sections 169,
power_roll 167 (67 of them without `formula`; all have low/mid/high), level 151, intro 61, trailing 9, enhancements 0. No empty values.
These keys appear on no feature outside a featureblock (elsewhere `level` is only in metadata or top-level on statblocks).
On WRITE all seven are dropped today: FeatureDTO.partialFromModel copies a fixed list. So this is a data loss too, not only missing types.

## Owner rulings (2026-12-25)
- Optional fields on `Feature` and `FeatureDTO`, NOT a separate RichFeature class. Why: `Featureblock.features` is already `Feature[]`, so this is
  purely additive; a subclass would change what fromDTO builds and force consumers to narrow. (Scott may veto.)
- Plain exported interfaces for the nested shapes, exactly as the schema: FeaturePowerRoll {formula?; tiers: {low?; mid?; high?}},
  FeatureSection {label; text}, FeatureEnhancement {cost; text}. Snake_case names, same on model and DTO.
- toDTO writes them, each when !== undefined (the Feature convention). Same reasoning as SC-747: a declared field must survive a round trip.
- sc-md untouched. Schemas untouched (already declare the fields). No version bump.
- OUT OF SCOPE: Featureblock's own `kind`, `role`, `terrain_type`, and `type: dynamic-terrain` being rewritten to `featureblock`. See follow-ups.
- No attribution trailers in commits (Scott's global CLAUDE.md overrides any harness default).

## Plugin survey (owner, 2026-12-25; dse develop, SDK 3.1.0)
- Two untyped reads: `level` (featureblock/view.ts `featureLevelOf`), which this SDK change makes droppable; and block-level `kind`
  (view.ts, compendiumInsert.ts), which it does not. No plugin code reads the other six fields.
- "Insert full block" uses toDTO(), so pasted featureblocks lose `level` and their advancement bands (151 features, 53 blocks; SDK run, not
  reproduced in Obsidian). -> FILED dse GitHub #369: fixed by the plugin's next SDK bump, which must also trim the six copies.
- Featureblock's own kind/role/terrain_type and the dynamic-terrain type -> FILED SC-805 (Backlog). Out of scope here.
- Plugin is not edited here: it cannot use the types until an SDK release is published (Scott's action).

## Round 1 (2026-12-25)
- Implementer (Sonnet) committed 59343cb on 8b14cf1. Build 0, 16/16 suites, 555 tests. Corpus: all seven kept in full (0 at base), no other key moved.
- Follow-up `ability` on Feature -> DROPPED: already recorded in the 3.1.1 changelog.
- Reviewer (Opus, different identity) dispatched at 59343cb.

## Review (2026-12-25, inline return): LAND, 2 low
Reviewer (Opus) rebuilt both: 548 -> 555 tests, 16/16 suites. Own corpus script: all seven fields kept in JSON and YAML, no other key moved,
sc-md output identical, no new validation errors; plugin source type-checks against head with 0 errors.
Owner rulings:
- L1 (two type loosenings no test catches) -> DROPPED: guards a hypothetical later edit; the current types are right.
- L2 (a non-featureblock Feature given these keys now writes them) -> ACCEPTED: follows the ruling, no published record does it.
- Note: written featureblocks never pass their schema (`type`/`feature_type` on features; same at base) -> added to SC-805.
- Note: demo-vault dirt in the main checkout -> expected (adapter §5).
LAND-READY at data-sdk-npm 59343cb (one commit, base v3 8b14cf1). Superproject pointer bump left for landing.
