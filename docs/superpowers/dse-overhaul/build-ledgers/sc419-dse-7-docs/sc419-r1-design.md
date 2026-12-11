# SC-419 R1: DSE 7.0.0 docs. Audit, information architecture, style guide, exemplar

**Executive summary**

1. **Inventory.** 13 public elements ship in 7.0.0. 26 user pages exist today: 6 keep, 16 rewrite (one already done, the exemplar), 2 split (`compendium-sync`, `advanced-usage`), 1 retire-or-rewrite (`hero-suite`), 1 generated and left alone. Every Media file is in use, but all were last regenerated on 10-16 and at least one is stale (§6).
2. **IA.** Diátaxis applies at the site level: *Start here* = tutorials, *Guides* = how-tos. It does **not** apply inside an element: one element = one page, because non-coders look for "the thing on my screen". Explanation goes in short primers and "why" boxes. File names stay the same (no redirects plugin), and nav titles carry the reader's words.
3. **Template.** One page per element, in two labelled halves: **Use it** (the rendered element, task by task, with screenshots) and then **Set it up** (YAML step by step, with numbered code annotations). Field-reference tables and a **What works / What doesn't yet** section close the page. Content tabs are used only for true alternatives, never for the two halves.
4. **Exemplar.** It is live in the worktree: `docs/initiative-tracker.md`, plus an explicit `nav:`, 10 Material built-in features and 8 extensions. No new pip package, so the CI install list is unchanged. mkdocs WARNINGs: baseline 8, branch 8. Jest: 14805 passed / 2 skipped (the fresh-worktree expected value).
5. **The rewrite found 4 errors in the old page**, checked against `src/`: Reset turns *does* clear Triggered; `statblock:` objects are never read; the Stamina window stages changes until you press Apply; and a 4th alias was undocumented. It also found doc-wide problems: README/index/getting-started say "Reading mode only", but blocks render and save in Live Preview; deferred sidebar text leaks onto 4 pages; one Media file is stale.
6. **Plan.** 5 more rounds (R2–R6). The YAML primer and the Live Preview answer come first, then pages grouped by element family. Media is regenerated in the last round.
7. **Questions for Scott (4):** Live Preview support claim; naming deferred features; confirming the template from the exemplar; whether Reset turns should keep Triggered (a code bug or a docs bug).

Worktree: `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`, branch `sc419-dse-7-docs` (dse develop `44bab481`, unchanged on fetch).

---

## 1. Inventory

### 1a. Elements that ship in 7.0.0 (13 public; `deferred`/`hidden` excluded)

Aliases are read from `src/elements/*/definition.ts`. **Bold** = an alias the current docs never mention.

| Element | Block names | Documented on |
|---|---|---|
| Statblock | `ds-statblock`, `ds-sb` | `statblock.md` |
| Feature / ability card | `ds-feature`, `ds-ft`, `ds-feat` | `Features.md` |
| Featureblock | `ds-featureblock`, `ds-fb` | `featureblock.md` |
| Compendium reference | `ds-scc` | `compendium-sync.md` § Referencing (no page of its own) |
| Horizontal rule | `ds-hr`, `ds-horizontal-rule` | `horizontal-rule.md` |
| Initiative tracker | `ds-initiative`, `ds-it`, `ds-init`, **`ds-initiative-tracker`** | `initiative-tracker.md` (alias now added) |
| Negotiation tracker | `ds-negotiation`, `ds-nt`, **`ds-negotiation-tracker`** | `negotiation-tracker.md` |
| Montage test tracker | `ds-montage` | `gm-trackers.md` (file name is a SC-407 leftover) |
| Stamina bar | `ds-stamina-bar`, `ds-stamina`, `ds-stam` | `stamina-bar.md` (+ `hero-suite.md` pointer) |
| Characteristics | `ds-characteristics`, `ds-char` | `characteristics-element.md` |
| Skills | `ds-skills` | `skills-element.md` |
| Values row | `ds-values-row`, `ds-vr`, **`ds-value-row`** | `values-row-element.md` |
| Counter | `ds-counter`, `ds-ct` | `counter.md` |

Shipped surfaces that aren't elements, with their current homes: insert commands, `/ds` and autocomplete (`writing-blocks.md`); the element menu and collapse (`common-element-fields.md`); rolling on ability cards (spread across `Features.md`, `settings.md` and `advanced-usage.md`); sync, migration, `scc.v1:` links and snapshot (`compendium-sync.md`, `migrating-to-7.md`); settings (`settings.md`, `styling-statblocks.md`); canvas and print (`canvas-character-sheet.md`, `advanced-usage.md`).

### 1b. Current pages: verdict and the main problem for a non-technical reader

| Page | Verdict | Main problem |
|---|---|---|
| `index.md` | rewrite | Duplicates the README. "Reading mode only" is now false. It is a catalog, not a landing page: no "what do you want to do?" entry. |
| `getting-started.md` | rewrite (light) | Good tutorial, but its premise is "only Reading view draws" (false since Live Preview rendering, see §8 Q1). It says "click the circle next to a name" (for heroes it's the portrait) and "Malice … arrows" (it's −/+). |
| `writing-blocks.md` | rewrite | Mixes a beginner how-to (`/ds`) with edge-case reference (cursor-in-block refusal, multi-cursor). It **leaks the deferred sidebar** ("Send block to sidebar", linked to `gm-trackers.md`). `prefs:` is duplicated here. |
| `common-element-fields.md` | keep (trim) | Clear. Table is the right shape. Move the ASCII "collapsed" sample to a screenshot. |
| `running-an-encounter.md` | rewrite (light) | Good tutorial. Wrong: "Triggered clears per round, the rest per turn" (both resets clear all four; nothing clears per turn). Also "click the circle by a name". |
| `customizing-a-monster.md` | keep | Already at the target style (table + steps + rules of thumb). |
| `hero-suite.md` | retire as a pointer → rewrite as tutorial *or* drop from nav | 12 lines that only point to `stamina-bar.md`. Either make it a real "Track your hero in a session note" tutorial (Stamina bar + Counter + Characteristics), or leave it out of the nav. |
| `canvas-character-sheet.md` | keep (light) | Fine. Captions are one word ("Displays skills"). |
| `styling-statblocks.md` | keep | Good how-to. Its per-block `prefs:` block duplicates §advanced. |
| `initiative-tracker.md` | **rewritten (exemplar)** | Was a 470-line wall that mixed YAML schema and UI, with errors (§7 of this report and the commit message). |
| `negotiation-tracker.md` | rewrite | Schema before use. Strawberries example has an odd blank line inside the YAML. "Solid teal seal, ringed in teal" is colour-led wording. "At sidebar width" leaks. |
| `gm-trackers.md` (Montage) | rewrite + retitle in nav | Dense paragraphs of bold-lead prose: the "wall of text" Scott named. No field table at all. |
| `stamina-bar.md` | rewrite | "Green means… red means…" (colour carries meaning). "Sidebar leaf" leaks. "Changed in 7.0.0" note belongs in the migration guide. |
| `statblock.md` | rewrite | Opens with a 150-line YAML wall. A stray blank line before the H1. "Required … the plugin does not enforce this" confuses. |
| `Features.md` | rewrite | "Yaml is incredibly sensitive". The field table says `type`/`usage` are required, yet the custom-roll example omits both. Rolling is split across 3 pages. |
| `featureblock.md` | rewrite (light) | Same shape as statblock, smaller. |
| `horizontal-rule.md` | rewrite (light) | 8 lines. Its example is an indented code block, not a copyable fence. |
| `characteristics-element.md` | rewrite (light) | Boilerplate intro ("a tool designed to parse"). Second example is an unlabelled fence. |
| `skills-element.md` | rewrite (light) | Long "Changed in 7.0.0" aside. "Sidebar leaf" leaks. |
| `values-row-element.md` | rewrite (light) | Boilerplate intro. The three value shapes are good; keep them. |
| `counter.md` | rewrite (light) | Boilerplate intro. Notes are good. |
| `compendium-sync.md` | **split** → sync / `ds-scc` element page / compendium links | Three topics on one page (228 lines). `ds-scc` deserves an element page like every other element. |
| `settings.md` | keep (light) | Reference-shaped and accurate (checked: card size 30–120 % matches `catalog.ts`). |
| `advanced-usage.md` | **split/merge** | Five unrelated topics. "Reference vs snapshot" is now in **4** pages and per-block `prefs:` in **4** pages; give each one home and link to it. |
| `migrating-to-7.md` | keep | Release artefact. Its `../CHANGELOG.md` link is the one non-roamlinks mkdocs WARNING. |
| `compendium-migration-map.md` | keep, do not edit | Generated by `tools/gen-migration-map.mjs`. Move it under *Upgrading* as a technical appendix. |
| `yaml-basics.md` | **new** (placeholder in R1) | The YAML primer every element page links to. |

## 2. Information architecture

**Diátaxis, adapted.** Diátaxis sorts pages by the reader's *need*: learning (tutorial), doing (how-to), looking up (reference), understanding (explanation). Applied strictly, each element would scatter across four sections. A non-coder looking at an initiative tracker would then have to know that "editing health" is a how-to and "what `amount` means" is reference, and look in two places. These readers navigate by **the thing on their screen**. So:

- **At site level, Diátaxis is visible.** *Start here* holds the tutorials and primers (learning + the explanation every page needs). *Guides* holds goal-oriented how-tos that cross several elements ("Run an encounter", "Customize a monster").
- **Inside an element page, Diátaxis is the order of the sections**, not a split into pages: how-to (Use it) → how-to+reference (Set it up) → reference (Field tables) → limits. Explanation shows up only as short "why" boxes.
- **Each fact lives in one place.** Reference-vs-snapshot, per-block `prefs:` and rolling each get one home; other pages link to it.
- **URLs stay the same.** File names don't change (Material has no redirects without the `mkdocs-redirects` pip package); nav titles carry the reader's words. One exception is worth a redirect later: `gm-trackers.md` → montage.

**Proposed `nav:`** (★ = new page; ✎ = existing page rewritten; ✂ = split out of an existing page). R1 ships this nav minus the ★/✂ pages, except `yaml-basics.md` (a marked placeholder, because the exemplar links to it). The other new pages are left out until they exist, so nothing half-written gets published.

```yaml
nav:
  - Home: index.md                                   # ✎ landing: "what do you want to do?" cards
  - Start here:
      - Getting started: getting-started.md           # ✎
      - YAML in 5 minutes: yaml-basics.md             # ★ (placeholder in R1)
      - Writing and editing blocks: writing-blocks.md # ✎ /ds, Insert commands, autocomplete, callouts/lists
      - The element menu and collapsing: common-element-fields.md
      - Words used in these docs: glossary.md          # ★ block, fence, alias, Reading view, Live Preview, SCC code, vault, Director
  - Guides:
      - Run an encounter: running-an-encounter.md     # ✎
      - Customize a monster: customizing-a-monster.md
      - Track your hero: hero-suite.md                 # ✎ real tutorial, or drop (see 1b)
      - Build a character sheet in Canvas: canvas-character-sheet.md
      - Style your statblocks: styling-statblocks.md
      - Roll dice on ability cards: rolling.md         # ★ ✂ from Features/settings/advanced-usage
  - Running the game:
      - Initiative tracker: initiative-tracker.md     # ✎ (R1 exemplar)
      - Negotiation tracker: negotiation-tracker.md   # ✎
      - Montage test tracker: gm-trackers.md          # ✎
      - Stamina bar: stamina-bar.md                    # ✎
  - Monsters and abilities:
      - Statblock: statblock.md                        # ✎
      - Ability card (feature): Features.md            # ✎
      - Featureblock: featureblock.md                  # ✎
      - Compendium reference (ds-scc): compendium-reference.md  # ★ ✂ from compendium-sync
      - Horizontal rule: horizontal-rule.md            # ✎
  - Character sheet pieces:
      - Characteristics: characteristics-element.md   # ✎
      - Skills: skills-element.md                      # ✎
      - Values row: values-row-element.md              # ✎
      - Counter: counter.md                            # ✎
  - Compendium:
      - Sync the compendium: compendium-sync.md        # ✎ sync + snapshot only
      - Compendium links: compendium-links.md          # ★ ✂ from compendium-sync
      - Reference or copy?: reference-vs-snapshot.md   # ★ the one home (today in 4 pages)
  - Settings:
      - Settings: settings.md
      - Per-block overrides, print and narrow panes: advanced-usage.md  # ✎ the one home for prefs:
  - Help:
      - What works and what doesn't yet: known-limitations.md  # ★ collects every page's section
      - Something isn't working: troubleshooting.md     # ★ grey code instead of a card, error cards, YAML mistakes
  - Upgrading:
      - Migrating to 7.0.0: migrating-to-7.md
      - Compendium migration map (technical): compendium-migration-map.md
```

## 3. Element page template

**Decision: one page, two clearly separated halves, "Use it" first.** The exemplar renders it.

| Option | For | Against | Verdict |
|---|---|---|---|
| **One page, two halves** | Screenshot and the YAML that makes it are one scroll apart. One URL to share. Browser Ctrl+F finds everything. Search lands on the right heading. | Long pages (the initiative page is ~21 k CSS px, the old one 17 k) | **Chosen.** Length is handled by jump cards at the top, the right-side TOC (`toc.follow`), `???` collapsibles for rarely needed detail, and back-to-top. |
| Material content tabs (Use / Set up) | Short scroll | Hidden panes don't show up in browser find. Readers miss the second tab. Search hits inside an inactive tab are disorienting. Screenshot and YAML get split apart. | Tabs **only for true alternatives** ("From the compendium" vs "From a note"; Windows vs Mac) |
| Two pages per element | Each page short | 13 nav entries become 26. "Which page is health editing on?" Facts drift between two files. | Only if one half outgrows a page, e.g. a future statblock schema page |

**Why "Use it" comes first:** `/ds` writes a working block in seconds, so the reader's first question is "what do I do with this thing?", not "what is `amount`?". For content elements with little interaction (statblock, feature, featureblock, HR, characteristics, values row), the "Use it" half shrinks to collapse/rolling/canvas notes. Those pages lead with "Make one" plus the screenshot, and the setup half carries the weight.

**Skeleton** (as rendered in `docs/initiative-tracker.md`):

```markdown
# <Element name>
<1–2 sentences: what it is, in table words>
![<GIF or screenshot; alt text says what happens, never "the red …">](Media/<x>)

| | |                               ← at-a-glance table
| Block name | `ds-x` (+ aliases) |
| Fastest way to make one | `/ds` → <name> |
| Where your changes go | … |   (trackers only)
| Needs the compendium? | … |

<div class="grid cards" markdown>  ← 4 jump cards: Use it / Set it up / Field reference / What works
</div>
<one line: the matching Guide>

## Make one in 30 seconds          ← 3 numbered steps (/ds, Reading view)
---
## Use it <at the table | in a note>
<screenshot + "from top to bottom" numbered tour of the element>
### <Task verb phrase>              ← one H3 per task: "Mark who has acted", "Change Stamina"
  steps / short bullets / a table for button meanings / screenshot after the steps
  ??? note "<edge case>"            ← rare detail collapsed
---
## Set it up
!!! tip "Never written YAML before?"   ← 3 rules + link to yaml-basics.md (same box on every page)
### 1. <first thing>                ← numbered build-up; each step one ```yaml title="Inside the block"
                                      with # (1)! annotations; tabs only for alternatives
### Putting it together            ← the full /ds example in a ```` fence, copy button
---
## Field reference                  ← one table per YAML level: Field | What it is | Needed? | Example
??? note "Fields the plugin writes for you"
---
## What works and what doesn't yet  ← **Works** / **Doesn't work yet, or works differently**
## See also
```

## 4. Style guide (one page)

**Reader.** Someone fluent in Obsidian who has never written code. Write for a GM at the table with one hand on the mouse.

1. **Reading level:** plain English, about 8th grade. Sentences ≤ 20 words. Paragraphs ≤ 3 sentences. Second person ("you"), with contractions. One idea per bullet.
2. **Structure beats prose.** Numbered lists for steps; bullets for options; a table when two or more things share the same attributes (buttons, fields). No bold-lead paragraphs strung together (the montage page's failure mode).
3. **Headings are tasks or nouns the reader would search for:** "Change Stamina", not "Stamina Management".
4. **Name controls by label, shape and position, never colour.** Write **Advance round** (the button next to the "Heroes" heading) and *the eraser icon in the tracker's menu*. Never write "the red button", "the green bar" or "the teal seal". A swatch's own label (Red, Amber, …) is fine, because it is a label. Bold = a label exactly as on screen; `code` = text you type or YAML.
5. **Spelling follows the UI:** American ("color"), because the controls say "Color".
6. **YAML for people who've never seen it:**
   - Every element page carries the same 3-rule tip box and links to **YAML in 5 minutes** (`yaml-basics.md`: key/value, lists, indentation, quotes and when you need them, the common mistakes and the error card each one produces).
   - Build examples up step by step, and label each one ```yaml title="Inside the block"```. Explain lines with code annotations (`# (1)!`), not with prose underneath.
   - Show the full fence once per page, in a 4-backtick ````` ````markdown ````` wrapper with ```` ``` ```` (the fence `/ds` writes), not `~~~`.
   - Examples must parse and render. Use real Draw Steel names; no Tolkien in new examples (the `/ds` example keeps its names, because that is what the user sees).
   - Avoid `[[…]]` in docs: roamlinks reports each one as a build WARNING. Write it with HTML entities inside `<code>` when it must appear.
7. **Option tables:** `Field | What it is | Needed? | Example`. "Needed?" = Yes / No / "Yes, unless X" / "Tracker" (the plugin writes it). Defaults go in "What it is". One table per YAML level. Managed fields go in a collapsed `???` box.
8. **Screenshots and GIFs:**
   - One GIF at the top of every interactive element.
   - Each screenshot goes **after** the steps it illustrates, never before the heading.
   - Alt text says what the picture shows and what happens, without colour.
   - Every image comes from `docs-manifest.mjs`; no hand captures.
   - No more than one image per H3.
   - Don't reuse a tutorial image as reference.
9. **Admonitions,** used sparingly, at most 1 per H2:
   - `!!! tip`: a shortcut or the YAML box.
   - `!!! info`: how it saves.
   - `!!! warning`: destructive or surprising behaviour.
   - `??? note`: collapsed detail the reader rarely needs.
   - Never `danger` (alarming). Never for core steps.
10. **What works / what doesn't yet (SC-135):**
    - Every element page ends with this section: **Works** first, then **Doesn't work yet, or works differently than you might expect**. Each item is a bold one-line claim plus the workaround.
    - Each item is checked against `src/`.
    - `known-limitations.md` collects them all.
    - Deferred features follow §8 Q2.
11. **Never document what the code doesn't do.** Check `src/` when unsure, and record a fact you couldn't verify for review instead of guessing. Ticket IDs and internal names (SC-xxx, `ElementView`) stay out of user docs.
12. **Keyboard:** `++ctrl+e++ (++cmd+e++ on a Mac)` via `pymdownx.keys`.

## 5. mkdocs features (all built in; CI `pip install` list unchanged)

Turned on in R1 (`mkdocs.yml`, commit `870f4f10`):

| Feature / extension | Why, for this audience | Package |
|---|---|---|
| `admonition`, `pymdownx.details` | tip / warning boxes; `???` collapsibles for rare detail | pymdown (ships with material) |
| `pymdownx.tabbed` (`alternate_style: true`) + `content.tabs.link` | "From the compendium / From a note" alternatives; a choice sticks page-wide | pymdown |
| `attr_list`, `md_in_html` | grid cards (`<div class="grid cards" markdown>`), image attributes | Python-Markdown |
| `pymdownx.highlight`, `pymdownx.inlinehilite` | code titles (`title="Inside the block"`), YAML highlighting | pymdown |
| `content.code.copy` | copy button on every example: paste straight into a note | material |
| `content.code.annotate` | numbered (+) notes inside YAML, explaining each line in place | material |
| `navigation.sections`, `navigation.top`, `navigation.footer`, `navigation.tracking`, `toc.follow` | labelled nav groups, back to top, prev/next, shareable section URLs, the TOC follows the scroll | material |
| `search.suggest`, `search.highlight` | search as you type; highlights the hit on the page | material |
| `tables` | explicit (also a mkdocs default) | Python-Markdown |

Considered, not turned on:

- **`navigation.instant`**: it rewrites page loads, and the existing `extra_javascript` (mathjax, mermaid, tablesort) would need re-init hooks.
- **Image lightbox**: needs `mkdocs-glightbox` as a new pip line in `.github/workflows/ci.yml`. Worth it only if tall statblock images become a complaint.
- **`mkdocs-redirects`**: only needed if files are renamed (they aren't).
- **`pymdownx.emoji`** icons: Material doesn't bundle Lucide (Obsidian's icon set), so the icons would *differ* from what readers see. Name icons in words instead.

## 6. Media

**Use map** (every file in `docs/Media` is referenced; none unused): canvas-character-sheet.png → index, canvas, advanced · characteristics.png → characteristics, canvas · compendium.png → compendium-sync, getting-started · counter.gif → counter · counter.png → canvas, counter · favicon.ico → mkdocs.yml logo+favicon · featureblocks.png → featureblock, index · feature.png → Features, index · feature-roll.gif → Features · horizontalRule.png → horizontal-rule · initiative-tracker-add-conditions.png → initiative, running · initiative-tracker-conditions.gif → initiative, running · initiative-tracker.gif → README, initiative · initiative-tracker.png → getting-started, running, index, initiative · initiative-tracker-stamina-modal.png → initiative, running · minion-stamina-pool-modal.png → initiative, running · montage.gif / montage.png / montage-sheet-modal.png → gm-trackers · negotiation.gif → negotiation · negotiation.png → index, negotiation · sample.png → README, index · scc-reference.png → compendium-sync · settings-index.png → settings · settings-statblock.png → styling, settings · simple_feature_power_roll.png → getting-started, Features · skills.png → skills, canvas · stamina-bar.gif → stamina-bar · stamina-bar-modal.png → stamina-bar, canvas · stamina-bar.png → canvas, index, stamina-bar · statblock.png → index, statblock · statblock-side-by-side.png → styling, statblock · tutorial-command-palette.png / tutorial-compendium-search.png / tutorial-reading-mode.png / tutorial-source-mode.png → getting-started · tutorial-snapshot-yaml.png → customizing · values-row.png → values-row, canvas.

**Staleness:** every PNG was last regenerated by SC-407 (`113e3664`, 10-16). `initiative-tracker-stamina-modal.png` is **provably stale**: it shows **Spend Recovery** (greyed out) on a hero, but SC-432 (`ce7d614c`, 10-20) relabelled that to **Heal Recovery Value**. The exemplar text describes the current UI. A full `npm run docs-shots` belongs in R6, and that one image can be regenerated sooner (`--only=initiative-tracker-stamina-modal.png`).

**Gap list** (what the new pages need; ✔ = an existing manifest kind can produce it with a new entry; ⚙ = needs a camera/runner change first):

| Need | For | Route |
|---|---|---|
| GIF: damage a hero through the Stamina window (type 7 → Damage → "Lose 7 Stamina") | initiative "Change Stamina" | ✔ `kind:'gif', source:'obsidian'`, `body: INITIATIVE_COMPACT` (same pattern as `stamina-bar.gif`) |
| GIF: minion pool, damage kills 2 → pick which → apply | initiative "Minion squads" | ✔ obsidian gif with `INITIATIVE_WITH_SQUAD` |
| GIF: open a creature, Make captain, badge reads "Captain +N Sta" | initiative "Captains" | ✔ obsidian gif; body needs a squad + captain + `with_captain_stamina` |
| GIF: hover the tracker, menu panel appears, Reset turns | initiative "End a round"; common-element-fields "The menu" | ✔ gif `hover:` step (PNG kinds have no hover: ⚙) |
| PNG: condition cog editor open (Icon / Duration / Color / Effect) | initiative "Conditions" | ✔ `kind:'modal'`, body with a hero that has `conditions: [bleeding]`, `then:` the cog |
| PNG: Malice log open with capped entries | initiative "Malice" | ⚙ a `pre:` click on `kind:'note'` (today only `modal` has `pre`), or ✔ as a 1-frame gif |
| PNG: collapsed one-line elements (replaces ASCII in common-element-fields) | common-element-fields | ✔ `kind:'note'` bodies with `collapsed: true` |
| PNG: error cards (bad indentation, unknown reference, missing field) | yaml-basics, troubleshooting | ✔ `kind:'note'` bodies with broken YAML |
| PNG: a block in **Live Preview** | getting-started, yaml-basics (after §8 Q1) | ⚙ `openNote(..., 'source')` opens whatever the vault's editing mode is; add a `livePreview` option that sets `state.source:false` |
| PNG: settings pages Typography, Rolling, Element defaults | settings, rolling | ✔ `kind:'settings', page:` |
| PNG: `ds-scc` "not installed" card | compendium-reference | ✔ `kind:'note'` with an unknown code |
| GIF: montage cell correction / end / back a round | montage | ✔ obsidian gif (montage.gif covers log/end only) |
| GIF: negotiation end state ("Negotiation over" banner) | negotiation | ✔ browser gif |

Nothing was captured in R1: the exemplar uses only existing media.

## 7. Implementation plan

| Round | Pages | Size | Depends on |
|---|---|---|---|
| **R2: Foundations** | `yaml-basics.md` (real, with error-card images), `glossary.md`, `getting-started.md` (Live Preview per Q1; fix "circle"/"arrows"), `writing-blocks.md` (remove sidebar leak; one home for insert/autocomplete/callouts), `index.md` (landing + catalog), README catalog sync (aliases), `common-element-fields.md` (collapsed PNGs) | M | Scott: Q1, Q3 |
| **R3: Running the game** | `negotiation-tracker.md`, `gm-trackers.md` (montage, full rewrite + field table), `stamina-bar.md`, `running-an-encounter.md` (Triggered fix per Q4), `hero-suite.md` decision, initiative GIFs/PNGs from §6 | L | R2 (YAML box, glossary) |
| **R4: Monsters and abilities** | `statblock.md`, `Features.md`, `featureblock.md`, `horizontal-rule.md`, ★`compendium-reference.md`, `customizing-a-monster.md` touch-up, ★`rolling.md` | L | R2. Note: `test/unit/model/sdk-boundary.test.ts` treats the statblock/feature/featureblock examples as golden inputs (comment only, not file reads), so keep those examples semantically identical or update the fixture deliberately |
| **R5: Character sheet, compendium, settings** | characteristics / skills / values-row / counter, `canvas-character-sheet.md`, `compendium-sync.md` split → ★`compendium-links.md` + ★`reference-vs-snapshot.md`, `settings.md`, `styling-statblocks.md`, `advanced-usage.md` (the one home for `prefs:`) | L | R4 (compendium-reference exists to link to) |
| **R6: Help, media, polish** | ★`known-limitations.md` (aggregate), ★`troubleshooting.md`, final nav, full `npm run docs-shots` + new manifest entries, mkdocs asset cleanup (follow-ups), link check, independent review | M | R2–R5 |

Every round: `mkdocs build` WARNING count ≤ 8, jest unchanged, before/after full-page shots.

## 8. Questions for Scott

1. **Do the docs say elements work in Live Preview?** README, index and getting-started say "Reading mode only; blocks show as plain code in Live Preview". But blocks render and save in Live Preview (AGENTS.md "Reading view and Live Preview"; e2e specs `stamina-bar/chrome-live-preview`, `counter/counter-focus-live-preview`; many CHANGELOG fixes "in Live Preview"). The release audit §4 still lists "Reading mode only". **Recommend:** document Live Preview as supported ("drawn when the cursor is outside the block"). Keep teaching Reading view (++ctrl+e++) in getting-started as "the view where it always draws", and list the known Live Preview gaps (plain quotes, the callout click-to-source).
2. **Should "What doesn't work yet" name deferred features?** Your SC-135 rule says to document what's delayed past 7.0.0. SC-407 removed every deferred feature's doc footprint, with the switch deliberately undocumented. **Recommend:** keep SC-407 (no mention of the sidebar, encounter builder, hero trackers or `ds-roll`). Apply SC-135 to *limits of shipped features*, on every element page and in one `known-limitations.md`.
3. **Is the exemplar's shape the one you want for every element?** That is: one page, "Use it" first, then "Set it up" with annotated YAML, tables at the end, and the GIF on top. See `sc419-r1-new-top.png` / `sc419-r1-new-full.png` vs `sc419-r1-old-full.png`. It is longer (21 k vs 17 k CSS px) but navigable. **Recommend:** yes. Content tabs stay for alternatives only.
4. **Reset turns (this round) clears Triggered: a bug or a docs bug?** The old page said Triggered survives Reset turns. The code (`clearTurnState`, shared by both resets) clears all four buttons. The exemplar documents the code. **Recommend:** keep the code (one clear rule) and fix `running-an-encounter.md` to match. If you want Triggered to survive a mid-round reset, that's a small product change and a ticket.

## Exemplar notes: facts moved, cut, corrected, added

- **Corrected:**
  - Triggered is cleared by Reset turns too (`src/elements/initiative/model.ts` `clearTurnState`).
  - `statblock:` "string or object … inline statblock object" is wrong: only strings are resolved (`resolveRefs.ts:110,151`).
  - The Stamina window *stages* changes; nothing is written until the bottom-right button, whose label states the change (`StaminaEditModal.ts` `updateActionButton`, "No Stamina Change").
  - The action checklist sits in the row's top-right corner as icon buttons, not "below its name".
- **Added (verified):**
  - the `ds-initiative-tracker` alias;
  - `image:` forms (vault path, `![[…]]` embed, http(s) URL, falling back to the default; `utils/Images.ts`);
  - double-click on a minion cell opens the pool (`view.ts:2033`);
  - Heal Recovery Value on heroes (SC-432);
  - the Advance round tooltip shows the Malice gain;
  - `round`;
  - condition object fields (`key/icon/color/duration/effect` with the `eot/save-ends/eoe` and effect vocabularies);
  - the managed `minion_stamina_pool_max` / `captain_bonus_active` / `captain_bonus_n`;
  - a compendium code in `statblock:` needs the `scc:`/`scc.v1:` prefix;
  - no autocomplete (the element has no schema; `schemaSuggest.ts:78`).
- **Condensed:** the title's "click away" list (another tracker part / another card / second pane / the note) became "click anywhere else".
- **Replaced:** the Aragorn "code block structure", the Gandalf hero example and the Goblin/Undead example became step-by-step examples covering the same fields. The Frodo quick start is now "Putting it together", identical to the `/ds` example.
- **Dropped:** internal ticket ids (SC-195).
- **Unchanged facts not re-verified in `src/`** (carried from the old page): the "Captain down" call-out text, the crown badge and frame, the pool-max rules for captain transitions, and the quick-add validation messages.
- **Stub decision:** the exemplar links to `yaml-basics.md`, so it exists as a marked placeholder and is in the nav. Other new pages are left out of the nav until written.
