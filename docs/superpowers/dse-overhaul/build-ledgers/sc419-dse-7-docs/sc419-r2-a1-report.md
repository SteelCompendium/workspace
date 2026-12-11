# SC-419 R2 Lane A1 (Foundations) report

**Executive summary**

1. All eight A1 files done on branch `sc419-lane-a1` (head `8ce89d4e`, 9 commits on top of `15afbf93`): `yaml-basics.md` (real), `glossary.md` (new), `getting-started.md`, `writing-blocks.md`, `index.md`, `README.md`, `common-element-fields.md`, `migrating-to-7.md`.
2. mkdocs WARNING lines: 8 before, 15 after. Every new one is a link to another lane's page (`compendium-reference.md`, `rolling.md`, `reference-vs-snapshot.md`). The old `../CHANGELOG.md` warning is gone. `glossary.md` is not in the nav (INFO, new page).
3. Deferred-word grep: empty. Colour-word grep: empty.
4. Finding that changes other lanes: only THREE elements have in-block field autocomplete (initiative tracker, Stamina bar, Skills). The other ten have none (`src/authoring/schemaSuggest.ts` reads `def.schema` or `authoring.suggestSchema`; only those three define one). `writing-blocks.md` now says so. `docs/advanced-usage.md:140` says every element has it, and `docs/initiative-tracker.md:673` says the initiative tracker has none. Both are wrong (see Follow-ups).
5. Six SC419-MEDIA markers, nav line for `glossary.md` given below, 6 cross-lane links listed.
6. No `src/` change, no jest run (docs only). No trailers on commits, nothing pushed.

## Pages done (commits)

| Commit | Page |
|---|---|
| `132abe6e` | `docs/yaml-basics.md`: real page |
| `eb60fe99` | `docs/glossary.md`: new, 27 terms |
| `4324aa8c` | `docs/getting-started.md` |
| `de068278` | `docs/writing-blocks.md` |
| `533fd8b3` | `docs/index.md` |
| `c3f8428f` | `README.md` |
| `81588c2c` | `docs/common-element-fields.md` |
| `127e0434` | `docs/migrating-to-7.md` |
| `8ce89d4e` | restores the `#per-block-appearance-overrides-advanced` anchor; clearer `render` stage text |

## What each page does

- **yaml-basics**: name/colon/space/value, lists, indentation, quotes (table), `>-` and `|` multi-line text, comments, a whole Counter block, then the error-card guide. Real card text (verified by running the real AJV schema for the Stamina bar through the same `path: keyword: message` formatting as `renderErrorCard`): title `<Element>: failed to render (<stage>)`; `The block did not match its schema:`; `max_stamina must be a whole, positive number.`; `max_stamina is required - please specify the maximum stamina value for this stamina bar`; `type: must be object` (three lines) for `max_stamina:20`. Every YAML example parsed with js-yaml; every "Doesn't work" example was confirmed to fail or misbehave as claimed.
- **glossary**: block, fence, alias, Reading view, Live Preview, Editing view, Source mode, compendium, SCC code, vault, Director, snapshot, reference, error card, element, element menu, and others.
- **getting-started**: Q1 applied (new step 2 "Look at your note two ways": Reading view = always drawn, Live Preview = drawn when the cursor is outside the block, Source mode = never drawn; a short "places Live Preview doesn't draw" note). Fixed "click the circle" (hero portrait; enemy group = the ring beside its name), Malice (− and + around the value, quick-add, log), "+ under a name" for conditions.
- **writing-blocks**: kept all SC-707 content (insert placement rules, several cursors, refusal inside a block or properties, nested autocomplete, no-suggestion cases) and the callout/list section. Removed "Send block to sidebar". Added a table of every Insert command (names read from `def.name`), `/ds` matching rules and the no-trigger-inside-a-fence rule, which `/ds` list entries show. Added the "only three elements" note.
- **index**: Material grid cards ("What do you want to do?", `md_in_html` is on) + catalog tables with every alias.
- **README**: Live Preview claim and Known limitations rewritten; every alias added; link to `compendium-reference.md`.
- **common-element-fields**: ASCII art replaced by a table of the one-line summary each element shows (from each `definition.ts` `summary`), plus a MEDIA marker. Added each element's own menu buttons, and a "What works and what doesn't yet" section.
- **migrating-to-7**: changelog link now `https://github.com/SteelCompendium/draw-steel-elements/blob/main/CHANGELOG.md`; link text "Common Element Fields" renamed to the page's new name. It had no "Reading mode only" claim (checked).

## Facts moved or cut

Moved:
- `writing-blocks.md` per-block `prefs:` section (code sample, "stripped before parse", "structural/typography settings are global only, warning in dev console") -> `advanced-usage.md` § Per-block appearance overrides (lane C owns it; I confirmed the facts at its lines 45 and 76 are already there). `writing-blocks.md` keeps a pointer under the same heading name so `settings.md`'s anchor still resolves.
- `index.md` and `README.md` "Compendium Sync" prose and the "what renders" link -> `compendium-reference.md` (lane B).
- `index.md`'s "Settings ... per-block `prefs:` override" bullet -> pointer to `advanced-usage.md`.

Cut:
- `writing-blocks.md`: the "sidebar" bullet (deferred, Q2).
- `writing-blocks.md` autocomplete: the sentence "suggests the fields that element accepts" is now limited to the three elements that have it (see above). The old claim was wrong for ten elements.
- `common-element-fields.md`: the ASCII collapsed-line sample (replaced by a table and a MEDIA marker, every line's content kept). The `collapsed: true` statblock example was kept.
- `getting-started.md`: nothing dropped.
- `index.md`: the three duplicate image embeds (`statblock.png`, `feature.png`, `featureblocks.png`, `initiative-tracker.png`, `negotiation.png`, `stamina-bar.png`, `canvas-character-sheet.png`) were removed from the landing page in favour of the catalog table. They remain used on their own element pages.

## Not verified (left out)

- Exact wording of a `parse`-stage message: it comes from Obsidian's `parseYaml`, which I can't run. The page says only that the wording is Obsidian's and varies.
- How to move the cursor into a drawn block in Live Preview (arrow keys, click at an edge, an edit button). `getting-started.md` says "when your cursor is inside it" and does not say how to get there.
- The "reference" stage message text (page describes the stage in general terms).
- Whether elements other than the Stamina bar ignore a misspelled field. Verified: no shipped element schema sets `additionalProperties: false`; elements with no schema parse in their own model. The page says "usually" and demonstrates only the Stamina bar.
- Live Preview gaps (plain quote, callout click, list-item save) are carried from the existing `writing-blocks.md`, not re-measured.

## SC419-MEDIA markers

- `docs/yaml-basics.md:181` `yaml-error-missing-space.png` | Stamina bar error card, `type: must be object` three times, for `max_stamina:20` | kind:'note', source:browser
- `docs/yaml-basics.md:197` `yaml-error-wrong-type.png` | Stamina bar error card "max_stamina must be a whole, positive number." | kind:'note', source:browser
- `docs/yaml-basics.md:215` `yaml-error-missing-field.png` | Stamina bar error card, max_stamina is required | kind:'note', source:browser
- `docs/yaml-basics.md:232` `yaml-error-parse.png` | Stamina bar parse-stage error card (crooked indentation) | kind:'note', source:browser
- `docs/getting-started.md:45` `getting-started-live-preview.png` | a statblock drawn in Live Preview with the cursor outside | kind:'note', source:obsidian; needs the `livePreview` camera option (design §6 gap)
- `docs/common-element-fields.md:36` `common-fields-collapsed.png` | four collapsed one-line elements | kind:'note', bodies with `collapsed: true`

The markers are HTML comments, so they appear in the built HTML source (not on screen) until the integration round replaces them with images.

## Nav lines

`glossary.md` is new. Add to `mkdocs.yml` under "Start here" (design §2):

```yaml
          - Words used in these docs: glossary.md
```

No other new pages.

## Links to other lanes' pages (these warn until merge)

- `index.md` -> `compendium-reference.md` (x2, B), `rolling.md` (B)
- `writing-blocks.md` -> `reference-vs-snapshot.md` (C)
- `README.md` -> `docs/compendium-reference.md` (B)
- Links to existing pages whose anchors another lane might rename: `skills-element.md#layouts-style` (writing-blocks), `initiative-tracker.md#captains`, `#malice`, `#minion-squads` (glossary), `settings.md#element-defaults` (common-element-fields), `advanced-usage.md#per-block-appearance-overrides` (writing-blocks, index text). All resolve today.

## Gate numbers

- mkdocs WARNING lines (`^WARNING`): before 8, after 15. Baseline logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r2-a1-7f3k/mkdocs0.log` and `mkdocs2.log`.
- New warning lines (all links to another lane's page): AutoLinksPlugin unable to find `compendium-reference.md` (x4 lines), `rolling.md` (x2), `reference-vs-snapshot.md` (x1); `index.md` -> `compendium-reference.md` (x2), `index.md` -> `rolling.md`; `writing-blocks.md` -> `reference-vs-snapshot.md`. Removed: `migrating-to-7.md` `../CHANGELOG.md`. Also one INFO: `glossary.md` not in nav.
- Deferred-word grep: no hits in the 8 owned files.
- Colour-word grep: no hits in the 8 owned files.
- No jest (no src/test change).

## Drive-by fixes (my own files)

- `migrating-to-7.md`: link text "Common Element Fields" -> "The element menu and collapsing" (the page's real title).
- `README.md`: section "Hero tracker" -> "Your hero" (matches index and nav wording).

## Follow-ups (not made)

- **`docs/initiative-tracker.md:673-674`** (exemplar, owner's file): "No autocomplete inside this block" is wrong since SC-707; the initiative tracker has field suggestions, including inside heroes and creatures. Replace the bullet, and `writing-blocks.md` already says it.
- **`docs/advanced-usage.md:140-141`** (lane C): "autocomplete inside a block ... Obsidian suggests the ones that element accepts" is true only for the initiative tracker, Stamina bar and Skills. Link to `writing-blocks.md#autocomplete-inside-a-block` instead of explaining.
- **Other element pages' "what doesn't work yet"**: the ten elements with no field suggestions (statblock, ability card, featureblock, negotiation, montage, characteristics, values row, counter, compendium reference, horizontal rule) could each list "no autocomplete yet; copy the examples". Integration round / `known-limitations.md`.
- **`docs/skills-element.md`** anchor `#layouts-style` is used by `writing-blocks.md`; if lane C renames that heading the link breaks.
- `docs/settings.md:191` links `writing-blocks.md#per-block-appearance-overrides-advanced`; I kept that heading, but lane C should point it at `advanced-usage.md` per the one-home rule.
- `docs/index.md` has no link to `known-limitations.md` / `troubleshooting.md` (integration round creates them); add a card when they exist.
- Design note: the nav in `mkdocs.yml` labels `getting-started.md` "Getting started" etc.; the design's proposed "Words used in these docs" entry needs adding (above).
