# SC-313 round 1: implementer report

**Summary**
- Status: DONE_WITH_CONCERNS (the concerns are about how the plugin draws the result; see "Pictures").
- Commits: steel-etl `2c976a8` (base df253f3), superproject `e7d5beaf` (base 670a945d). Not pushed. All trees clean.
- 984 plain features/traits (972 from FeatureParser, 12 fixture coded members): 0 check failures, 984 valid against `feature.schema.json`.
- 273 changed `effects` (272 now have 2+ entries; Hear Ye has one entry with tiers); 710 one-paragraph bodies have the same entry as before.
- Full diff: only plain features/traits changed; `v2/docs` page bodies identical; API differs only in `generated`.
- Gates: build, vet, gofmt (touched files), `go test` 8/8 packages (cmd has no tests), `validate --scc-stable` all pass.
- Pictures: Studied Commander, Essence and Minions read better; 5th-Level Circle Feature is neutral to slightly worse.

## What changed
- `internal/content/feature_effects.go` (new): `featureEffects`, block-based, C3 to C9.
- `internal/content/effects_builder.go` (new): the tier-attachment rule, now shared by `ability.go`, `statblock_parse.go` and the feature path (`featureparse.go` keeps its own typed version). Ability, statblock and featureblock output is byte-identical in the full build.
- `internal/content/feature.go`: sets `fm["effects"]` when non-empty.
- `internal/output/sdk_transform.go`: `transformTrait` uses the list, else one `{effect: body}`; `metadata.content` added.
- `dse.go`: no change. `buildEffects` already takes `fm["effects"]`.
- Tests: `feature_effects_test.go` (new; table plus a lose-no-text test), one test in `sdk_transform_test.go`, `TestConformance_GrowingFerocity` updated (it asserted the single entry).
- Docs: `steel-etl/docs/statblocks.md`, two comments in `featureparse.go`, one CHANGELOG bullet.

At the base, with the new tests copied in: 17 failing content cases (16 table subtests and the lose-no-text test; "empty body" passes there) and 2 failing output tests (conformance, list-and-content).

## Diff, base against after (`sc313-r1-diff.txt`, script `sc313-r1-diff.py`)
No files added or removed (data-unified 37348, v2docs 7336, api 3114). Per tree, `books/` and `unified/` give the same counts:

| Format | Files | Change |
|---|---|---|
| json, yaml | 711 | `metadata.content` added |
| json, yaml | 273 | `metadata.content` added, `effects` changed |
| md, md-linked | 972 | frontmatter `effects` added |
| md-dse, md-dse-linked | 699 | frontmatter `effects`, ds-feature `metadata.effects` added |
| md-dse, md-dse-linked | 273 | the same, and ds-feature `effects` changed |
| v2/docs | 972 | frontmatter `effects` added; bodies identical |
| api | 2 | `generated` only |

Beyond the brief's expected list: ds-feature `metadata.effects` (the block mirrors the frontmatter, as for abilities), and `metadata.content` on the 12 fixture coded members (all one paragraph; `effects` unchanged). `clean/` is unchanged.

Links: no `scc:` link is left in any `effects` string of `md-linked` or `md-dse-linked`; 3875 relative `.md` links in each (per-book trees). The unified linked feature trees have no `scc:` link either.

## Checks (`sc313-r1-verify.txt`, script `sc313-r1-verify.py`)
```
984 plain features and traits (heroes 779, beastheart 113, summoner 92; 12 fixture members)
710 one-paragraph bodies, 710 with the same single entry as before
274 bodies with 2+ blocks
984 files valid against feature.schema.json; 984 unified copies match
entries per feature: 1:712  2:169  3:38  4:34  5:14  6:7  7:5  8:1  9:2  14:1  26:1
entry shapes: {effect}:1469  {effect,name}:40  {effect,tier1,tier2,tier3}:4
failures: 0
```
The two multi-block bodies with one entry are companion-rules (one list) and Hear Ye (prose plus its tier list).

Full `effects` of the six named features: `sc313-r1-six-features.json`. Entry counts: studied-commander 4, minions 26, essence (summoner) 8, 5th-level-circle-feature 2, companion-rules 1, runic-carving 5.

## Pictures (Steel dark, `md-dse` blocks, F4 harness with temporary local fixtures, since removed)
All eight looked at.
- **studied-commander** (704 to 1007 px): better. Before, two paragraphs ran together and the outcomes were plain bullets; after, each list is a coloured tier panel under its own lead-in.
- **essence** (987 to 1253 px): better. Before, five separate paragraphs under "Essence in Combat" ran into one block. Weakness: a heading now sits in the first paragraph's panel only, so the panels under it no longer look grouped with it.
- **minions** (2591 to 4549 px): much better to scan. Before, 17 labeled rules were one wall of text; after, each has a panel with a heading. Costs: 75% taller; "Minions in Combat" is a panel holding only a heading and looks like an empty box; the 8 linked labels (Turn, Stamina, and so on) are no longer links in the panel heads (C8).
- **5th-level-circle-feature** (481 to 498 px): neutral to slightly worse. The intro sentence and its table are now two boxes; before they read as one.

The heading-only panel and the grouping loss come from the plugin drawing one panel per entry. That is relevant to C4 if Scott wants to veto it.

## Choices where the spec was silent (none occurs in today's books)
1. A tier list that would stand alone without a header and all three tiers stays an ordinary list (a bare `{tier…}` entry would break `anyOf`).
2. So do a list mixing tier and other items, and a tier key with extra words ("17+ or a natural 19").
3. A Power Roll header with no usable tier list is ordinary text.
4. A tier list right after a table, quote or list attaches to that entry (C3, "the entry just before").
5. A list with blank lines between items stays one entry, blank lines kept.
6. A comment line becomes a blank line, so it would split a blockquote written around it.
7. Numbered lists and code fences are not recognized (their lines would join with spaces; no words lost).

## Environment notes
- `validate --scc-stable` with `pipeline.yaml` validates the Heroes input only, against the registry the after-build had just regenerated. The stronger evidence that no code moved is the API diff (only `generated`).
- Left in the worktree, all git-ignored: `data/data-unified` (after-build output), `steel-etl/classification.json`, `steel-etl/output/`.
- Plugin scaffolding (`node_modules`, `.devbox`, `visual-harness/dist`, fixtures, `entry.ts` edit) removed.
- Base and after outputs: `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r1-impl/{base,after}`.

## Drive-by fixes
None.

## Follow-ups
- DSE plugin: an entry holding only a heading draws as its own box, and a heading does not visibly group the panels after it (GitHub issue candidate).
- `steel-etl/AGENTS.md` "Content embedding patterns" says FeatureParser uses `findAbilityChild()`; it uses `collectAbilityChildren()` (pre-existing, file not touched).
- `gofmt -l internal/output` lists `aggregate.go`, `generator.go`, `json.go`, `yaml.go` (not touched by this change).
