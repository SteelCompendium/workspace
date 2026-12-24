# SC-745 round 1 review of aa742516

## Executive summary

- Verdict: **CHANGES** (doc text only, one small fix round). HIGH 0, MEDIUM 9, LOW 12.
- The rewrite is largely true. The file tree, the 22-element table, every alias, the held-back list, the diagram boxes and the leftovers list match the code.
- Five MEDIUMs are in text this commit wrote or edited and are not yet in the ledger: M1 to M5. M6, M7 and M9 are already ruled FOLD. M8 is older text.
- The add-an-element steps work. I followed steps 1 to 7 in a scratch copy: tsc clean, and the element registered and mounted with no error card. Step 8 is incomplete (M3).
- Links: 143 checked with my own script, 0 dead links or anchors. No true and useful fact was lost.
- Scope is clean: 11 `.md` files, no ADR body changed, no AI attribution, #266's text intact.
- Gates confirmed from the logs, all taken at aa742516. Worktree left clean.

Paths below are relative to `draw-steel-elements/`. "Known" means the implementer reported it or the ledger already rules on it.

## MEDIUM

### M1. `.repo-docs/troubleshooting.md:168`: wrong error stage for an element's own parsing (new text)
The page says stage `parse` covers "the YAML or the element's own parsing". Only the YAML read is tagged `parse` (`src/framework/pipeline.ts:376`). `def.parse` runs under `runStage('render', ...)` on all three paths (`pipeline.ts:432`, `:436`, `:438`).

Failure: an element's `parse` throws "max_value must be a number". The card says `(render)`, and the reader following this page looks in the view.

Replace the line with:
> **Cause:** The error card names the stage that failed: `parse` (the block is not valid YAML), `schema` (the YAML does not match the element's schema), `reference` (a reference could not be resolved) or `render` (the element's own `parse`, `createView` or `onMount` threw).

### M2. `.repo-docs/architecture.md:588-592`: pipeline steps in the wrong order (lines edited by this commit)
The diagram resolves references (step 4/5) before `def.parse()` (step 6) for both kinds. For `def.resolveRefs` the order is the reverse: `parse` runs first and `resolveRefs` receives the model (`pipeline.ts:430-433`; signature in `src/framework/registry.ts`). The initiative tracker works this way. No registered element sets `autoResolveRefs: true`, so the drawn order is the one nothing uses.

Replace the step 4/5 and step 6 lines with:
```
        ├── Step 4/5: def.parse() → model, then def.resolveRefs(model)    │ → renderErrorCard
        │            if declared. (With autoResolveRefs: true, references │   (stage-tagged; a
        │            in the raw data are resolved before def.parse().)   ─┘   parse() throw is `render`)
```

### M3. `.repo-docs/development.md:95-98`: step 8 leaves out required work (new text)
- "If the element has controls ... cover them in `e2e/`" is too narrow. Every element that is not `hidden` gets an `insert-<id>` command. `test/dom/e2eCensus.test.ts:1161-1165` requires that command in `e2e/manifest/authoring-commands.ts`, and the e2e coverage gate fails until a scenario drives it (`e2e/driver/authoringTrips.ts`, `e2e/specs/authoring/insert-commands.e2e.ts`). This applies to a static element with no controls too.
- "Add the new id where they fail" understates it. In my run 13 tests failed in 7 suites, and several need a table row or a changed count: `insertMatrix` (13, 21), `experimentalGate` (13), `e2eCensus` (15, 23), `chromeRollout` (a summary row), `persistedAnchorPassthrough` (persisted elements).

Failure: a contributor adds a static element, fixes jest, skips e2e as told, and the `e2e` job goes red.

Replace step 8 with:
> 8. Add tests under `test/`. Several existing tests list or count every element (for example `test/dom/framework/plugin-wiring.test.ts` and `test/dom/authoring/insertMatrix.test.ts`); run `npx jest` and add the new id, row or count where they fail. Cover the element in `e2e/` (see [`e2e/README.md`](../e2e/README.md)): its insert command needs a row in `e2e/manifest/authoring-commands.ts` and a scenario that runs it, even if the element has no controls. If it has controls, give each a `data-dse-control` id, a manifest row and a scenario.

### M4. `.repo-docs/project.md:79`: fonts and sizes have no per-block override (new text)
The line reads "Settings for fonts, sizes and statblock layout, with per-block `prefs:` overrides". Font and size prefs carry no `attr`, and `src/framework/prefOverrides.ts:132` drops attr-less keys. `docs/known-limitations.md` says they are global only.

Replace with:
> - Settings for fonts, sizes and statblock layout; most layout settings can be overridden per block with `prefs:` (fonts and sizes cannot)

### M5. `.repo-docs/conventions.md:6`: the file-naming rule is not what the code does (new text)
"PascalCase where a file is named for its class" is contradicted by `src/framework/host/viewRegistry.ts` (`ViewRegistry`), `previewScrollPin.ts` (`PreviewScrollPin`) and `livePreviewScrollHold.ts` (`LivePreviewScrollHold`).

Replace the start of the bullet with:
> - **TypeScript files:** mostly PascalCase for a file that holds one main class (`CompendiumIndex.ts`, `ReadingModeBlockHost.ts`), camelCase otherwise (`pipeline.ts`, `renderFeature.ts`, `common.ts`); some class files under `src/framework/` are camelCase (`viewRegistry.ts`);

### M6. `.repo-docs/architecture.md:543`: "`parse(data)` builds the object" is not true of every model (new text; known, FOLD)
Confirmed. `NegotiationData` has only a constructor. `FeatureConfig`, `FeatureblockConfig` and `StatblockConfig` have a constructor and `readYaml(text)`. The implementer's suggested text is correct; use it.

### M7. `.repo-docs/ci-cd.md:139-159`: following the release steps gives an incomplete release (older text; known, FOLD)
The ledger covers "Manual release". The section above it has the same gap: `just release` is marked "(recommended)" but updates neither `versions.json` nor `package-lock.json` (`justfile`, `release`). `version-bump.mjs` explains the cost: without a row for the current version, a user on an older Obsidian can be offered a build that does not run there. No 7.x release used the recipe: 7.0.1 to 7.0.7 are all `chore(release): prepare <version>`, and the last "Prepares for release" commit is 6.0.0-rc1.

- Heading: drop "(recommended)".
- After recipe step 5 add:
> The recipe does not update `versions.json`, `package-lock.json` or `CHANGELOG.md`. Update them first; Obsidian reads `versions.json` to choose a build for older app versions.
- Manual step 1 becomes:
> 1. Update the version in `manifest.json`, `package.json` and `package-lock.json` (semver without `v` prefix), and add a `versions.json` row mapping it to `minAppVersion`

`index.md:33` also sends readers to `just release <version>`; point it at `ci-cd.md#release-process`.

### M8. `.repo-docs/project.md:24`: wrong description of a featureblock (older text)
"Used for class kits or ancestry features" does not match `docs/featureblock.md`, which names a Malice list, dynamic terrain, a fixture, or a set of options. Kits and ancestries are drawn by the display layouts (`src/elements/display/layouts.ts`).

Replace with:
> | **Featureblock** | A titled group of features with optional stats, for example a Malice list, a piece of dynamic terrain or a fixture. |

### M9. `.repo-docs/conventions.md:22`: line endings (older text; known, FOLD)
Confirmed: `.editorconfig` says CRLF, and `.gitattributes` (`* text=auto`) stores LF.

Replace with:
> - Line endings: `.editorconfig` says CRLF, but Git stores LF (`.gitattributes`)

## LOW

| # | Where | Problem | Replacement or fix |
|---|---|---|---|
| L1 | `integration.md:112-114` | Known, FOLD. The initiative `statblock:` field also takes a bare path or name (`resolveBarePath`, `src/framework/seams/refs.ts`). | Add: "The initiative tracker's `statblock:` also takes a bare path or note name (`Creatures/Goblin`)." |
| L2 | `architecture.md:109` | `resolveRefs.ts` also fills heroes (`resolveRefs.ts:136-144`). | "fills heroes and creatures from `statblock:` references" |
| L3 | `architecture.md:9-10` | "(see `decisions/`)" is attached to the processors' move, but the revert ADR's Outcome says 8 element types are still on legacy processors. | "Vue 3 was used from 2025-08 and removed in 2026-07 (see `decisions/`); the remaining hand-written processors moved onto the framework right after that." |
| L4 | `AGENTS.md:154-155` | The `authoring` slot also has `suggestSchema` (`registry.ts`). | "carries `example`/`sdkModel`/`fields`/`suggestSchema`" |
| L5 | `AGENTS.md:82`, `index.md:77` | The sidebar bullet and "form editor" in the tree are not marked held back where they appear. | "**Sidebar host (D8, held back behind `experimental`)**"; "form editor (held back)" |
| L6 | `integration.md:305` | "Five new elements (27→32)" is an old count; 22 are registered. | "Five elements implementing `D7-hero-suite-spec.md`:" |
| L7 | `integration.md:449` | "users must re-download compendium" describes the deleted downloader. | "note that users must run "Sync compendium" again" |
| L8 | `font-sizes.md:131` | "Three other size mechanisms" introduces four bullets. | "Four other mechanisms" |
| L9 | `index.md:120` | Known, FOLD. "Codebase migration" row; no migration is in progress. | Remove the row. |
| L10 | `architecture.md:41-42` | "Depends on" omits `src/prefs/*` and `src/utils/*`, both imported by `main.ts`. | Add both. |
| L11 | `development.md:93-94` | A new element gets no Steel card frame until its id is in the shared selector lists (`styles-source.css:7741-7755` and the later lists that name `counter`). | Add: "For the standard card frame, add the id to the selector lists that already name `counter`." |
| L12 | `architecture.md:69-96` | The host table has no rows for `host/previewScrollPin.ts`, `host/livePreviewScrollHold.ts` or `host/hoverLinks.ts`, all registered in `registerFrameworkElements.ts`. | Add one line naming the three. |

## Checks

1. **Truth.** I compared every changed statement in the diff with the code it names. Beyond the findings above, these hold: all ids, aliases, shapes, `deferred` / `hidden` / `noClickShield` flags; the leftovers section (no caller in `src/` for `parseEncounterData` or the static `parseYaml` methods); `LivePreviewBlockHost` is never constructed; `settingsVersion` 3; pref groups and defaults; sync flow and its error text; CI job steps; decision index dates and file names.
2. **Missed.** I read all eleven pages in full. A script also searched the code for every backticked identifier; the only names missing from it are ones the text gives as removed, not built, or defined in another repo.
3. **Lost.** Nothing true and useful. The sub-pixel text-shaping reason removed from `architecture.md` is still in `styles-source.css` and `CharacteristicsGrid.ts`.
4. **Add an element.** The two pages agree; `architecture.md` now points to `development.md`. Scratch element `tally`, copied from `counter`: tsc rc 0; the `aliases.json` and harness fixture tests pass; the 13 jest failures are the list and count tests in M3 (one is a knock-on failure in `plugin-wiring`).
5. **Links.** 143 relative links and anchors, 0 dead. Headings cited from code still exist.
6. **Scope.** Clean, apart from the held-back marks in L5.
7. **Gates.** Logs at aa742516: tsc rc 0; lint 0 errors / 1 warning; lint:review 0 / 42; build rc 0; jest 15886 passed / 2 skipped, rc 0.

**Hashes.** The two `main.js` hashes in the logs do not match each other, because the baseline build is of `76b5d63a`, before #266 changed source. The head build, `40e687ad...`, equals the hash recorded for develop 480d0381, and I re-hashed the file in the worktree. `styles.css` is `9209e985...` in both. I did not build 480d0381; the commit changes only `.md` files.

## Not checked

- Lifecycle, e2e, shots, freeze and parity were not run. The e2e half of M3 comes from reading the manifest, the driver and the gate.
- I did not re-prove the long older mechanics passages in `architecture.md` (host table rows, Initiative Stamina, SC-558/SC-102 notes, the SC-481 to SC-605 paragraphs) or the D7/D8 history in `integration.md`. I checked only that the names in them exist.
- Measured times and CI run numbers in `ci-cd.md`, and external URLs.

## Process notes

- The scratch jest run was started in the foreground; the harness moved it to the background after 180 s. I started no second copy.
- My first read-only command used `cd <worktree> && git ...`, against the brief. It wrote nothing.
- I deleted my scratch repo copy. Scripts and logs are in `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-review/`.
