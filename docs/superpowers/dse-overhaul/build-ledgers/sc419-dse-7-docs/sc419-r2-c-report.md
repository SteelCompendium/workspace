# SC-419 R2 lane C report: character sheet, compendium, settings

**Executive summary**

1. All 11 owned pages done in 12 commits on `sc419-lane-c`, head `fd399fc5` (base `15afbf93`). Two new pages: `compendium-links.md`, `reference-vs-snapshot.md`.
2. Elements (characteristics, skills, values row, counter) follow the exemplar: at-a-glance table, jump cards, "Make one in 30 seconds", Use it, Set it up (YAML tip box verbatim, annotated fragments, `/ds` example), field tables, "What works and what doesn't yet", See also.
3. mkdocs WARNING lines: 8 before, 20 after. All 14 new ones are links to lane B pages (`compendium-reference.md` x10 lines, `rolling.md` x4 lines). Two old roamlinks warnings are gone (the `[[...]]` text). The two new pages are listed as INFO "not in nav" only (no WARNING).
4. Deferred-word grep: empty. Colour-word grep: empty. No `[[` anywhere. All complete examples parse and use only fields the element reads (script, scratch).
5. Code-vs-docs corrections found: the Values row `name:`+`value:` form documented before does NOT work (code needs `name:`+`effect:`); the reference insert writes `ds-sb`/`ds-feature`/`ds-featureblock` for those three kinds, not always `ds-scc`; `/ds` writes the FIRST alias (`ds-char`, `ds-vr`, `ds-ct`).
6. Needs integration: nav lines below; B must carry the `ds-scc` and rolling facts I removed (list below); 6 follow-ups in other lanes' files.

## Pages done

| Page | Result | Commit |
|---|---|---|
| `characteristics-element.md` | Template rewrite | 7b1c444f |
| `values-row-element.md` | Template rewrite; `ds-value-row` alias documented | e6f7b286 |
| `counter.md` | Template rewrite; SC-672 facts kept | 357413ef |
| `skills-element.md` | Template rewrite; sidebar-leaf text gone; `#layouts-style` anchor kept | b8a7a22f |
| `canvas-character-sheet.md` | Guide: build steps, pieces, limits; absorbs canvas text from advanced-usage | e7683f4f |
| `reference-vs-snapshot.md` (new) | The one home for reference or copy | 8efb77ed |
| `compendium-links.md` (new) | Inline `scc.v1:` links, split from compendium-sync | fe0a375c |
| `compendium-sync.md` | Sync only; ds-scc/links/snapshot moved out | 2b0ae2b5 |
| `settings.md` | Rolling replaced by a link; Reset rows documented; labels as on screen | 54f30025, fd399fc5 |
| `styling-statblocks.md` | Numbered steps; valid per-block fragment | 13db4d9c |
| `advanced-usage.md` | The one home for per-block `prefs:`, print, narrow panes | 854f11f4 |

## Facts moved or cut

**From `compendium-sync.md`**
- Inline `scc.v1:` links section (format, clicking, modifier keys, Live Preview editing difference, four "can't do yet" items) -> `compendium-links.md`. Reworded: "Only Reading view draws the cards" -> cards draw in Reading view and in Live Preview when the cursor is outside the block.
- Snapshot paragraph ("Copying an entry to homebrew from") -> `reference-vs-snapshot.md`.
- `ds-scc` section: **left on the page only as a pointer** (headings `Referencing a compendium entry in your notes` and `What renders, and what doesn't yet` kept so the anchors other lanes link to still resolve). The facts below are NOT on any lane C page and must live on lane B's `compendium-reference.md`:
  - the body is the entry's code and nothing else; the `scc.v1:` prefixed form works; anything that isn't a code shows a short message;
  - the card shows the currently synced version; a code not in the vault gives a link to steelcompendium.io and a nudge to sync (I kept the vault/link fact on `reference-vs-snapshot.md` too);
  - "what it looks like is not a promise" (kept in short form on `reference-vs-snapshot.md`);
  - the whole "what renders" list: statblocks (incl. retainers, summons, companions), features and featureblocks, kits... treasures, the prose entries (skills, skill groups, saints, gods, projects, movement, negotiation, monster-group lore), chapters (compact with an **Open chapter** link), and the "has no renderer in this plugin" card.
- Command Palette section merged into "Sync, and check for updates". Added: Check for updates result notice, progress notice, `Sync compendium…` row in the search list, "Keep everything" / "Move old compendium to trash" button labels, one operation at a time, sync is manual.

**From `advanced-usage.md`**
- "Reference vs. snapshot, exactly" -> `reference-vs-snapshot.md` (+ `compendium-reference.md` for the `ds-scc` statements: body is a single code, code stable/card not, the three typed blocks accept a code, a `[[wikilink]]` or an `@` path).
- Third form (Shift, inline link) -> `compendium-links.md`.
- Canvas section (read-only, badge, sticky mini-header inert on a canvas) -> `canvas-character-sheet.md`.
- Rolling section -> link to `rolling.md`. **Lane B must carry** (copied from the old file): clicking a tier row rolls it (2d10 + modifiers, tiers, edges, banes, crits on a natural 19-20 for main-action power rolls); the Dice Roller plugin hand-off, native tier/edge/bane maths, automatic fallback; results are never written to the note, they live in memory for the session. I did not verify these.
- "Writing YAML by hand" (list of three authoring pages + trackers, autocomplete "always on", aliases pointer) -> cut. The page list is the `index.md` catalog (lane A1); the autocomplete claim was wrong for most elements (lane A1 found only initiative, Stamina bar and Skills have it).
- "Things that are deliberately not documented" -> cut. It hinted at undocumented internal blocks (Q2: deferred features stay unmentioned). Its one true statement (`ds-scc` is the supported way to render an entry) is on `compendium-reference.md` (B).
- Narrow panes, print list, per-block `prefs:` table and "can't be overridden and why" -> kept on the page. Corrected: the sticky mini-header drops the second line first and the stat pills only in a very narrow pane (CSS 34rem / 21rem); the old text said both go at once.

**From `settings.md`**
- Rolling bullets (dice icon in the header, compact strip with **Roll** and a collapsed **Modifiers** section, Reset modifiers, Roller/Dice Roller detail) -> `rolling.md` (B). The three setting names and the default (off) stay on the page.
- "Each page also has a Reset action" for five pages -> corrected to seven pages (Appearance..Rolling) plus **Reset all preferences**; Compendium, Links and Initiative tracker pages have no reset (src `settingsDeclarative.ts`, `SettingsTab.ts`).
- Tail "Overriding a setting for one block" now points to `advanced-usage.md` instead of `writing-blocks.md`.

**From the element pages**
- Skills: the "Changed in 7.0.0" aside (the old "Skill List" header is gone) -> cut as history; the still-true parts survive (`collapse_default: true` starts collapsed, `collapsible: false` removes the collapse button, the eye button stays). If you want the history, it belongs in `migrating-to-7.md` (lane A1); it isn't there today. "`list` renders exactly as before 7.0.0's overhaul" -> cut (history).
- Skills: "one column in a sidebar leaf" -> "one in a narrow pane" (CSS: `auto-fill, minmax(14em,1fr)`).
- Characteristics / values row / counter / skills: the boilerplate intros and the "Type" column of the field tables were dropped (no facts in them); defaults, required-ness and every note survived.
- Canvas page: the per-element images (`characteristics.png`, `counter.png`, `stamina-bar.png`, `values-row.png`, `skills.png`) are no longer embedded there (each is used on its own element page). `stamina-bar-modal.png` stays, captioned as an ordinary-note window.

## Corrections found against `src/`

- **Values row `name:` + `value:`** (documented before) does not work. `KVPair.parseAll` only uses the named form when an entry has `name` **and `effect`**; `name` + `value` falls through to "first key" and draws the word of the name as the value with `name` under it. The page now says so and shows `Name: value` as the form to use. (Drive-by in my own file.)
- **`/ds` and Insert write the first alias** in the definition (`buildScaffold` uses `def.aliases[0]`): `ds-char`, `ds-vr`, `ds-ct`, `ds-skills`. My "Putting it together" blocks use those fences and say both names work.
- **Reference insert fence**: `ds-sb` (statblock), `ds-feature`, `ds-featureblock`; `ds-scc` for everything else (`referenceAliasForType`).
- **Ctrl/Cmd copy** puts `scc:<code>` on the clipboard (`copyCode`), not `scc.v1:`.
- **Snapshot** keeps a trimmed `metadata:` (statblock: `scc`; feature: nine keys; featureblock: none) and the old text said it is dropped.
- Characteristics follow the global **Characteristics** and **Boxed first letter** settings; `value_height`/`name_height` only act in the default (**Value over label**) shape.
- Counter: typed value truncates decimals, clamps to the limits, empty/invalid reverts without a write; a stored value outside the limits is shown as stored and ± steps it back.
- Skills: names must be official (schema enum, case-insensitive, trimmed, unique); a custom `skill_group` that isn't one of the five official groups lands in **Custom Skills**; unknown top-level keys give an error card.

## Facts I could not verify (left as carried or left out)

Carried from the old pages without re-checking in `src/`:
- compendium-sync: the "at least twenty files" migration threshold, trash/skip behaviour details, "changed Destination" paragraph (SC-706), what the migration dialog offers.
- compendium-links: the four "can't do yet" items (backlinks/graph, no alternative link style, code-span clickability in Live Preview/Source, brackets in link text) and the Live Preview "raw text follows on Ctrl/Cmd" rule.
- settings: sticky mini-header behaviours in a callout and at the end of a card; "preview can't show Sticky mini-header".
- advanced-usage: "Stamina bar wraps onto two lines at about 400 px" (CSS container query `dse-stamina-host 400px`, not run in a real pane).
- Live Preview behaviour of the four element pages follows the ruling's wording; not run in a real Obsidian.
- Canvas: "double-click the card to edit" and "add a card" are Obsidian behaviour, not plugin code.
- Counter in a callout: from CHANGELOG, not re-run.

Left out because unverifiable: nothing from the old pages was dropped for that reason.

## SC419-MEDIA markers

- `docs/skills-element.md:170`: `<!-- SC419-MEDIA: skills-style-chips.png | The Skills element with style: chips, a few skills marked as owned | kind: note, source: browser harness, body: a ds-skills block with style: chips and skills Heal, Sneak -->`
- `docs/skills-element.md:171`: `<!-- SC419-MEDIA: skills-style-list.png | The Skills element with style: list, a few skills marked as owned | kind: note, source: browser harness, body: a ds-skills block with style: list and skills Heal, Sneak -->`

Not in design §6 (new asks). Existing media only elsewhere. Possible extra captures the integration round may want: a Live Preview shot is already on the gap list; the counter GIF alt text was written from its frames (+ clicked up 10 to 13, then 17 typed).

## Nav lines for new pages

```yaml
    - Compendium:
          - Sync the compendium: compendium-sync.md
          - Reference or copy?: reference-vs-snapshot.md
          - Compendium links: compendium-links.md
    - Settings:
          - Settings: settings.md
          - Per-block overrides, print and narrow panes: advanced-usage.md
```
(`compendium-reference.md` belongs in "Monsters and abilities" per the design; lane B's line.)

## Links to other lanes' pages (these are the new mkdocs warnings)

- `compendium-reference.md` (B): `compendium-sync.md` x3, `reference-vs-snapshot.md` x2.
- `rolling.md` (B): `settings.md`, `advanced-usage.md`.
- Existing pages (no warning) that other lanes rewrite: `hero-suite.md` (A2), `yaml-basics.md` (A1), `common-element-fields.md`, `writing-blocks.md#blocks-inside-callouts-and-quotes`, `getting-started.md`, `statblock.md`, `customizing-a-monster.md`, `migrating-to-7.md#your-links-to-compendium-notes-keep-working`, `initiative-tracker.md`.
- One new INFO, resolves after merge: `settings.md` -> `stamina-bar.md#change-recoveries` (A2's heading; their page keeps the old id too).
- Anchors other lanes link into my pages and that I kept: `compendium-sync.md#referencing-a-compendium-entry-in-your-notes`, `#what-renders-and-what-doesnt-yet` (pointer sections, so link text on index/README/migrating/common-element-fields still resolves; integration should retarget them to `compendium-reference.md`), `skills-element.md#layouts-style` (explicit id), `settings.md#element-defaults|links|rolling|statblock-display|featureblock-display|feature-display|initiative-tracker`, `advanced-usage.md#per-block-appearance-overrides`.

## Pages in other lanes that also explain reference-or-copy (not edited)

- `customizing-a-monster.md` (B): four-row table and "Pick on purpose"; B has already turned it into a link.
- `writing-blocks.md` (A1): "Insert content from the compendium", with the snapshot paragraph.
- `statblock.md` (B): "Use a creature from the compendium".
- Short mentions: `Features.md`, `featureblock.md` (B), `README.md`, `getting-started.md` (A1), `running-an-encounter.md` (A2).

## mkdocs

- Before my edits: 8 real WARNINGs (9 grep lines, the extra is the `NO_MKDOCS_2_WARNING` banner).
- After: 20 real WARNINGs (21 grep lines).
- Removed: 1 roamlinks "wikilink" and the one "..." (both from `[[...]]` text in my files).
- New (all lane B targets):
  - `AutoLinksPlugin unable to find compendium-reference.md` x5, `Doc file 'compendium-sync.md' contains a link 'compendium-reference.md'` x3, `Doc file 'reference-vs-snapshot.md' contains a link 'compendium-reference.md'` x2;
  - `AutoLinksPlugin unable to find rolling.md` x2, `Doc file 'advanced-usage.md' ... 'rolling.md'`, `Doc file 'settings.md' ... 'rolling.md'`.
- Unchanged old ones: 4 roamlinks wikilink + `MonsterName` (other lanes' files), `migrating-to-7.md` `../CHANGELOG.md` (lane A1).
- INFO: `compendium-links.md` and `reference-vs-snapshot.md` "not in nav".

## Checks

- Deferred words (`sidebar|ds-roll|ds-encounter|ds-party|ds-project|ds-conditions|ds-resource|ds-surges|ds-tokens|encounter builder`) over the 11 owned files: **no hits**.
- Colour words over the same files: **no hits**. Shapes carry meaning (solid vs hollow diamond; the **Read-only** badge by its label).
- `[[` in owned files: none. "Reading mode only" claims: none.
- Examples: script (scratch, not committed) extracted every complete `ds-*` block and every `Inside the block` fragment from the four element pages and the two `prefs:` fragments. All parse; keys are only fields the element reads; skill names are in the schema enum; style values valid.
- No jest run (no `src/` or `test/` change). Nothing under `src/`, `mkdocs.yml`, manifest, CHANGELOG touched.

## Drive-by fixes (my own files)

- Values row `name:`+`value:` shape corrected (see above).
- `styling-statblocks.md` per-block example was a fenced block with a literal `…` (not valid YAML); replaced with a valid fragment.
- `settings.md`: "Characteristics" setting options now carry the on-screen labels (**Value over label** / **One line**; **Off** / **Letter only** / **Letter and word**); British spellings ("honoured", "centred", "behaviour") made American; em dashes in bullets turned into colons/sentences.
- `[[wikilink]]`/`[[...]]` prose in compendium-sync and advanced-usage removed (two roamlinks warnings).

## Follow-ups (not made)

1. `docs/initiative-tracker.md` (exemplar): "This is the example `/ds` writes" shows ` ```ds-initiative`, but `/ds` writes the first alias `ds-it`; and "No autocomplete inside this block" (and line 673) is stale: `authoring.suggestSchema` is set for initiative on this branch (SC-707 landed). Lane A1's report says the same.
2. `docs/statblock.md` (B): "the generic `ds-scc` block ... is what **Insert Draw Steel: compendium reference** writes" is incomplete: for statblocks it writes `ds-sb`, for features `ds-feature`, featureblocks `ds-featureblock`.
3. `docs/writing-blocks.md` (A1): the snapshot paragraph says the copy leaves out the `metadata:` block; the code keeps a trimmed one. Its "Per-block appearance overrides (advanced)" section should become a link to `advanced-usage.md`.
4. `docs/migrating-to-7.md` (A1): no note that Skills lost its own "Skill List" header (still true: `collapse_default: true` and `collapsible: false` keep working). Add if wanted.
5. `index.md`, `README.md`, `common-element-fields.md`, `migrating-to-7.md` (A1): retarget `compendium-sync.md#referencing-...` and `#what-renders-...` to `compendium-reference.md` after B's page lands.
6. Other `ds-*` element pages: the same `/ds`-writes-the-first-alias point applies to `ds-it`, `ds-stam`, `ds-nt`, `ds-sb`, `ds-ft`, `ds-fb`, `ds-hr` in "Putting it together" text on lanes A2/B (A2's and B's pages should say which fence `/ds` writes).
