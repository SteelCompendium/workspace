# SC-419 R4-Y review: everything else + the non-docs code diff

**Executive summary**

1. Verdict: **FIX-REQUIRED**. Counts: **HIGH 1, MEDIUM 8, LOW 12** (plus 2 product tangents for the owner to ticket).
2. HIGH: `running-an-encounter.md:48-49` tells the reader to copy the code out of a reference block into `statblock:`. That code has no `scc:` prefix, and an unprefixed `statblock:` is looked up as a vault path, so the tracker shows an error card. I confirmed this by probe. `troubleshooting.md:63` gives the same advice.
3. Build: mkdocs **0 WARNINGs**, no "not in nav" or anchor INFO lines. Nav covers all 34 pages. The removed assets (extra.css, mathjax/tablesort JS, arithmatex, mermaid URL) are really unused. All 52 Media files are referenced, none is missing, and all 7 SCC codes in docs+README exist in data-unified.
4. `docsExamples.test.ts`: 25/25 pass, and it catches mistakes. In a scratch worktree I broke 3 examples (missing space, mis-indented tier line, misspelled block name) and it reported 3 failures. It runs the real `prepareModel`, looks block names up in the real registry, and skips no example silently. It does not check README or compendium codes (LOW).
5. Code diff: `entry.ts` lifts the max-width only when `width > 760`. Every frozen/narrow/pref/scroll width in `entry.ts`/`shoot.mjs` is 300-660 and parity passes no width, so **no frozen shot or parity capture can move**. The deferred guard is **not weaker**: it adds `stack:` ids and its test. No manifest entry names a deferred element. The camera's `live`/`unthemed` changes are correct.
6. Getting started as a literal walkthrough: a non-coder can get to a working block. Two spots confuse (M4, M5). Policy: no deferred-feature leaks and no ticket IDs in docs or README. No "Reading mode only" text is left.
7. Working tree `git status --porcelain` was empty before and after; HEAD is still `d5901ce8`. The probe worktree is removed.

---

## HIGH

### H1. Copying the code out of a reference block breaks the initiative tracker
- **Where:** `docs/running-an-encounter.md:48-49`, "Run **Insert Draw Steel: compendium reference** … Drop the block it writes anywhere and copy the code out of it." The same trap is in `docs/troubleshooting.md:63`, "…copy the code with the **compendium reference** command".
- **Evidence:** `src/authoring/compendiumInsert.ts:31-32` writes the bare `entry.scc` (`mcdm.monsters.v1/monster.goblin.statblock/goblin-runner`, no prefix). `src/elements/initiative/resolveRefs.ts:56,97-104` sends only `scc:`/`scc.vN:` strings to the compendium. Anything else goes to `resolveBarePath`, a vault-path lookup (`src/framework/seams/refs.ts:95-151`), which fails for a code. Probe (`prepareModel` on `ds-it` with `statblock: mcdm.monsters.v1/…/goblin-runner`): `ERR(reference) Failed to resolve creature statblock reference at index 0 … Are there multiple instances of the '…' file in your vault?`. With `scc:` in front the same block parses. `initiative-tracker.md:429` is correct ("Must start with `scc.v1:` (or `scc:`)"), so the guide contradicts the element page.
- **Fix (running-an-encounter.md:48-51):**
  > - Run **Insert Draw Steel: compendium reference** from the command palette and search for the creature. Copy the line it writes, delete the block, and paste the line after `statblock: scc.v1:`. The `scc.v1:` in front is needed: without it the tracker can't find the creature.
  > - Or hold ++ctrl++ (++cmd++ on a Mac) when you pick a search result. That copies the code with `scc:` already in front, ready to paste after `statblock: `.
- **Fix (troubleshooting.md:63, "What to do" cell):** "Check the spelling and the full path. A compendium code must start with `scc.v1:` (or `scc:`). [Sync the compendium](compendium-sync.md), then hold ++ctrl++ (++cmd++) as you pick the creature in **Insert Draw Steel: compendium reference** to copy it with the prefix."

## MEDIUM

### M1. The README says Reading view saves blocks inside list items. It doesn't.
- **Where:** `README.md:139-141`, "…and a block inside a list item can't save your clicks. Reading view has none of these limits."
- **Evidence:** the Reading view host is the one that refuses the write: `src/framework/host/ReadingModeBlockHost.ts:1316-1424` (`listShape` → `notifyUnsavableWrite`). `writing-blocks.md:165-168`, `getting-started.md:53-56` ("Reading view is fine for the first one") and `known-limitations.md:22` all say the list-item limit applies everywhere.
- **Fix:** "- Live Preview draws a block only when your cursor is outside it, and doesn't draw blocks inside a plain quote; Reading view has neither limit. A block inside a list item draws but can't save your clicks in either view. Each element's page ends with what works and what doesn't yet."

### M2. In a real block, a missing space after a colon gives a `parse` card, not "type: must be object"
- **Where:** `docs/yaml-basics.md:167-181` ("On a Stamina bar the card lists `type: must be object` three times. If you see `type: must be object`, look for a missing space after a colon.") and `docs/troubleshooting.md:61`.
- **Evidence:** probe. `max_stamina:20` on its own → 3× `type: must be object` (true). The same mistake in any block of two or more lines does something else. `max_stamina:20\ncurrent_stamina: 15\ntemp_stamina: 5` → `ERR(parse) Implicit keys need to be on a single line at line 1, column 1`. `max_stamina: 20\ncurrent_stamina:15` → `ERR(parse) Implicit map keys need to be followed by map values at line 2`. A reader following the page with a real block never sees the card it teaches.
- **Fix (yaml-basics.md, replace the paragraph at 177-179):** "Without the space, YAML reads `max_stamina:20` as one piece of text, not a name and a value. In a block of several lines that usually gives a `parse` card, often saying *Implicit keys need to be on a single line* or *Implicit map keys need to be followed by map values*, with a caret under the line. If the block has only that one line, a Stamina bar lists `type: must be object` three times instead (the picture below). Either way, look for a missing space after a colon." In `troubleshooting.md` add the parse wording to the `(parse)` row's "What it usually means" cell: "…a missing space after a colon (*Implicit keys need to be on a single line*), crooked indentation, or a Tab".

### M3. "A misspelled field name is ignored" is false for Skills
- **Where:** `docs/yaml-basics.md:251-255` ("The plugin doesn't complain about a line it doesn't recognize. It ignores the line…") and `docs/troubleshooting.md:71-75` ("A misspelled field name is **ignored**, not reported.").
- **Evidence:** probe on `ds-skills` with an unknown key → `SCHEMA ["skils_x: errorMessage: Skills object must not have extra properties.\nAllowed: only_show_selected, style, skills, custom_skills.\n"]`. `skills-element.md` and `known-limitations.md:166` say "A line the block doesn't know shows an error card." Stamina bar and Counter do ignore unknown keys (probe confirmed).
- **Fix (both places, add as the last sentence):** "The Skills block is the exception: it shows an error card that names the line it doesn't know."

### M4. Getting started step 2 says Editing view shows text, right after saying Live Preview draws
- **Where:** `docs/getting-started.md:37-45`. "Here is the same note in both. In Editing view you see the text you wrote:" comes above a **Source mode** image. The **Live Preview** image (line 45) follows with no sentence at all. The bullet above it says Live Preview (Editing view's usual mode) draws the element. A reader in Live Preview sees a card, not the picture.
- **Fix:** replace lines 37-45 with:
  > Here is the same note three ways. In **Source mode** you see the text you wrote:
  > ![…source…](Media/tutorial-source-mode.png)
  > In **Reading view** you see what that text draws:
  > ![…reading…](Media/tutorial-reading-mode.png)
  > In **Live Preview**, with your cursor outside the block, it is drawn too. The small code button at its top-right corner takes you back to the text:
  > ![…live preview…](Media/getting-started-live-preview.png)

### M5. Getting started step 4 shows a card that `/ds` never writes
- **Where:** `docs/getting-started.md:88-95`. The text suggests `/dsstat` (statblock) or `/dsinit`, then says "Switch to Reading view (++ctrl+e++) and there it is:" above `simple_feature_power_roll.png`. That is a custom "A Simple Power Roll" trait (`docs-manifest.mjs:392` `SIMPLE_POWER_ROLL`). The `/ds` Statblock example is Human Bandit Chief (`src/elements/statblock/example.yaml`) and the Feature example is Coverage Strike (`src/elements/feature/example.yaml`). A first-time reader compares the picture with their screen and they don't match.
- **Fix:** either use `Media/statblock.png` (browser `statblock` default fixture; check that it is Human Bandit Chief) with "If you picked **Statblock**, you see this:", or keep the image and change the sentence to: "Switch to Reading view (++ctrl+e++) and the element is drawn. An ability card, for example, looks like this:".

### M6. The Track-your-hero tutorial shows different block names from the ones `/ds` writes
- **Where:** `docs/hero-suite.md:28-58,68-77`. Each step says "type `/ds` … pick X … Replace the numbers / Replace the contents", then shows ```` ```ds-characteristics ````, ```` ```ds-stamina-bar ````, ```` ```ds-counter ````.
- **Evidence:** `src/authoring/scaffold.ts:118` writes `def.aliases[0]`, which is `ds-char` (`characteristics/definition.ts:37`), `ds-stam` (`stamina-bar/definition.ts:29`) and `ds-ct` (`counter/definition.ts:27`). The R3 ruling ("name the block name /ds writes") was applied to the element pages but not here. "Replace the contents" plus a full fenced example invites pasting the fence lines inside the fence `/ds` already wrote.
- **Fix:** change the three fences to `ds-char`, `ds-stam`, `ds-ct`, and change step 3.2 / 4.2 to "Replace the lines **between** the two backtick lines so they read:" (same wording in step 2.2).

### M7. The collapse-fields table uses jargon and breaks the style guide
- **Where:** `docs/common-element-fields.md:86-90`. Columns are `Field | Type | What it does | Required | Default`, with `boolean` as the type. The R1 style guide §4.7 says `Field | What it is | Needed? | Example`, and `yaml-basics.md:212` tells readers to look for the **Needed?** column. "boolean" is not explained anywhere.
- **Fix:**

  | Field | What it is | Needed? | Example |
  |---|---|---|---|
  | `collapsible` | `false` removes the collapse control, so the element can't be folded. Default `true` | No | `collapsible: false` |
  | `collapsed` | `true` starts the element folded when you open the note. Default `false` | No | `collapsed: true` |
  | `collapse_default` | The older spelling of `collapsed`, kept so existing notes keep working | No | `collapse_default: true` |

### M8. compendium-sync says Check for updates is in the command palette
- **Where:** `docs/compendium-sync.md:76-80`. After describing **Sync** and **Check for updates**: "Both are also in the command palette:", then it lists Sync and **Migrate**.
- **Evidence:** the only compendium commands are `sync-compendium` "Sync compendium" and `migrate-compendium-layout` (`main.ts:605-623`). There is no check-for-updates command, so a reader searching for one finds nothing. Rated MEDIUM, not HIGH, because nothing breaks.
- **Fix:** "**Sync** is also in the command palette (++ctrl+p++ / ++cmd+p++), next to the migration command:" (keep the two bullets). Check for updates is only on the settings page.

## LOW

- **L1** `docs/yaml-basics.md:153`, "The card's title is **always** `<Element name>: failed to render (<stage>)`". A `ds-scc` block shows a plain-language notice instead (`src/elements/shared/withReference.ts:56-64` `friendlyErrors`; `RefUnwrapView.ts:395-415`). Fix: "Most error cards are titled…; a compendium reference block shows a plain message instead (see [Compendium reference](compendium-reference.md#when-you-see-a-message-instead-of-a-card))."
- **L2** `docs/running-an-encounter.md:129-131`, Reset encounter state. It also puts the round back to 1, empties the Malice log, sets Malice to **0** (not the `value:` you wrote), and clears the action buttons and minion pools (`src/drawSteelAdmonition/EncounterData.ts:628-677`). Fix: "It clears Stamina changes, conditions, turn marks and action buttons, puts the round back to 1, and sets Malice to 0 with an empty log. Your per-round Malice gain is kept. It asks you to confirm."
- **L3** `docs/rolling.md:100-103` ("The first of might, agility… in this line") and `:156-157`. The parser checks the names in a fixed order, Might → Agility → Reason → Intuition → Presence, not by where they sit in the line (`src/framework/roll/parse.ts`, the `for (const ch of CHARACTERISTICS)` loop). `Power Roll + Agility or Might` offers **Might**. Fix: "If the line names more than one, the stepper is the first in the order Might, Agility, Reason, Intuition, Presence."
- **L4** `docs/settings.md:158-159`, "unless the block sets `collapse_default:`". `collapsed:` is the canonical key (`src/framework/chrome/collapsedKey.ts:15-27`). Fix: "unless the block sets `collapsed:` (or its older spelling `collapse_default:`)".
- **L5** `README.md:142-144`, "[Reference entries by code](./docs/compendium-reference.md) if you want links that survive that". The page about links that survive a sync is compendium-links. Fix: link to `./docs/compendium-links.md` with the text "Link to entries by code".
- **L6** `docs/common-element-fields.md`: the table at :45 says "Kit: Panther" and the prose at :143 says "KIT: Panther" (pick one). Line :109-110 "the element renders exactly as it would have before this feature existed" is developer-speak. Replace with "the element draws with no menu at all."
- **L7** `docs/common-element-fields.md:95-100`. The example uses `...` as "and the rest", but in YAML `...` ends the document. A copied block silently draws a near-empty statblock (probe: parses to `name` only, no error). Fix: replace the `...` line with `# …the rest of the statblock…`.
- **L8** `mkdocs.yml:17-18`. The comment "no new pip package, so the CI `pip install` list … is unchanged" is now stale: CI pins `mkdocs-material==9.8.2` (`.github/workflows/ci.yml:30`). Reword to "…no new pip package (CI pins mkdocs-material 9.8.2)".
- **L9** Media cosmetics. `tutorial-source-mode.png` is two-thirds empty editor below three lines of text. `tutorial-compendium-search.png` shows a stray "keywords:" under the search list. `canvas-character-sheet.png`'s Read-only badge covers the Stamina "31" (product layout). None is wrong. Crop or leave.
- **L10** `docs/writing-blocks.md:89-91`. The "Nothing is suggested where…" list leaves out callout lines (`> ` in front), which also get no suggestions (`src/authoring/schemaSuggest.ts:37-38`). Add "or on a line inside a callout".
- **L11** `test/unit/docs/docsExamples.test.ts:120-124` reads only `docs/*.md`, not `README.md` (which has a ```` ```ds-scc ```` example at :106-110). Its stub reference service resolves every code (`:87-92`), so a mistyped compendium code in an example passes. I checked all 7 codes in docs+README by hand (all exist in data-unified: panther, vasloria, brutal-slam, angulotl-malice, goblin-runner, goblin-stinker, crucible-dragon). Optional: add `README.md` to the page list.
- **L12** `docs/writing-blocks.md:132` and `docs/reference-vs-snapshot.md:6`/`customizing-a-monster.md:12-14` shorten the command to "Insert compendium reference" / "Insert compendium block (snapshot)". The palette text is "Insert Draw Steel: compendium reference". Obsidian's fuzzy search still finds it, but a non-coder matching words on screen is helped by the exact name. Use the full name at least once per page.

## Product tangents (not docs; owner may ticket)
- `src/elements/shared/RefUnwrapView.ts:209`: the "Unknown SCC code" card says "Try **Draw Steel: Insert compendium reference**", but the command is "Insert Draw Steel: compendium reference".
- `src/elements/scc/definition.ts:233-236` code comment says `collapsed: true` above a code is refused. `blockBody.ts` peels it (probe: `ds-scc` with `collapsed: true` → `kind: ref`, `collapsed: true`). Stale comment only (the R2 ruling already DROPped a similar one).

## What I checked and found correct (no finding)
- **Aliases** in index.md / README.md / glossary vs every `definition.ts` `aliases:`. **Insert command names** (writing-blocks table, 15 rows) vs `insert.ts:36` + `compendiumInsert.ts:407,423` + def names. `/ds` filter (`suggest.ts:15,55`). Three elements have autocomplete (`def.schema`: stamina-bar, skills; `suggestSchema`: initiative). Shift = inline link and Ctrl/Cmd = copy `scc:<code>` (`compendiumInsert.ts:289-325`). Reference fence `ds-sb`/`ds-featureblock`/`ds-feature`/`ds-scc` (`typeAdapters.ts:320-345`). Snapshot limited to the 3 families.
- **Collapsed summary lines** (`summary:` in each def) vs the table. Menu buttons "Reset turns (this round)", "Reset encounter state", "Reset progress". `Collapse <name>` label. `collapsed` beats `collapse_default`.
- **yaml-basics error texts** (probe output matches each picture), the quotes table, the `|`/`>-` fragment, the Malice/heroes fragments (parse inside a full `ds-it`), the Counter example. **hero-suite**: a missing characteristic = 0, missing `current_stamina` = 0 (probe), "Lose N Stamina" (`StaminaEditModal.ts:881`), Catch Breath floor(max/3).
- **rolling**: setting labels/defaults (`prefs/catalog.ts:629-653`), Roll/Modifiers/Skill applies/Main action/Reset modifiers, edge/bane lines (`rollBar.ts:194-232`), ±5 stepper, cap-then-cancel, nat 19-20 tier 3, `Critical! · N`, "rolled with Dice Roller", "Rolled result — N"/"Not rolled", the breakdown format (`engine.ts:88-112`).
- **styling/settings/advanced-usage**: preset names, 9 preset members, 4 main + 3 Advanced, Feature display pair, scale ranges 60-140/30-120/80-120, per-block table = exactly the attr-bearing, non-`perBlock:false`, non-experimental keys. Typography and the 3 structure keys rejected with a console warning (probe). Authoring / Print preview hidden (`EXPERIMENTAL_PREF_KEYS`), so they are correctly left out. Settings index = 10 pages (image matches).
- **compendium-sync**: labels "No compendium synced yet.", "Keep everything" / "Move old compendium to trash", threshold 20 (`CompendiumMigration.ts:100`), the busy notice, Locale dropdown English only. **troubleshooting** messages all exist verbatim in src (Compendium not installed…, Not installed locally., View on steelcompendium.io, Unknown SCC code, Reference nesting too deep, Hero '…' is missing or has an invalid 'max_stamina' field., Invalid skill … official Draw Steel skills, both "not saved" notices).
- **Policy**: grep for sidebar / send to / encounter builder / party / project tracker / ds-roll / ds-hero / conditions / resource / surges / tokens / experimental / SC-NNN in docs/*.md + README → no hits (only the game term "Heroic Resource"). No "Reading mode only" text is left.
- **Rendered site**: built to scratch, 0 WARNINGs. Served and shot getting-started / rolling / common-element-fields. Annotations ("+" markers), admonitions, `++keys++`, card grid and code titles all render. Images match their alt text (checked: hero-session-note, canvas-character-sheet, stamina-bar-modal, settings-index, statblock-side-by-side, all 4 yaml-error PNGs, tutorial-snapshot-yaml, minion-stamina-pool-modal, plus every image on the three shot pages). No stale UI text found. Known: the focus ring on the last chevron in common-fields-collapsed.png (already a FOLD).

## Artifacts
- Report: this file.
- Screenshots (full page): `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r4-y-m3p8/shot-getting-started.png`, `…/shot-rolling.png`, `…/shot-common-element-fields.png`; crops in `…/crops/`; downscaled media in `…/media/` (incl. `_yaml-errors.png`).
- Logs: `…/mkdocs.log` (build), `…/docsExamples-clean.log` (25/25), `…/docsExamples-broken.log` (3 failed / 22 passed), `…/probe.log` + `…/probe2.log` (fact probes).
