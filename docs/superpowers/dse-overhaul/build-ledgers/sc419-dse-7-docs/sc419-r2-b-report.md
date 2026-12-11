# SC-419 R2 lane B report (Monsters and abilities)

**Executive summary**

1. DONE. Lane branch `sc419-lane-b`, head `4aaae9f8`, 12 commits on top of `15afbf93`. Docs only. Nothing pushed.
2. Pages: rewrote `statblock.md`, `Features.md`, `featureblock.md`, `horizontal-rule.md` to the exemplar template (tip box, annotated fragments, field tables, "What works and what doesn't yet"). Light edit of `customizing-a-monster.md`. New `compendium-reference.md` and `rolling.md`.
3. Golden examples: the Human Bandit Chief, Magma Titan and Angulotl Malice examples are deep-equal to `test/fixtures/**` after YAML parse (checked by script). The fence changed from `~~~` inside a plain fence to a ```` ````markdown ```` wrapper.
4. Every complete `ds-*` example (26 blocks and fragments) parses with the SDK parsers the plugin uses; ds-scc bodies checked against `SCC_CODE_RE`.
5. mkdocs: 8 real WARNINGs before (9 grep lines), 17 after (18 lines). All 12 new warnings are links to lane C pages (`reference-vs-snapshot.md`, `compendium-links.md`). 3 roamlinks warnings removed (no `[[...]]` in my prose now). Two new pages are not in nav (nav lines below).
6. Deferred-word check: empty. Colour-word check: empty. No `[[` in my files.
7. Corrections found in the old docs (checked against `src/`): see "Corrected" below. Biggest: `usage`/`type`/`feature_type` are not required; `icon` only shows in a featureblock; the compendium-reference command writes `ds-sb`/`ds-feature`/`ds-featureblock` for those three families, not `ds-scc`.
8. One deliberate deviation from the brief: `compendium-reference.md` does not carry the YAML tip box (the block has no YAML; the box's three rules would be false). It says "There is no YAML in this block" instead.

## Pages done

| Page | What | Commit |
|---|---|---|
| `rolling.md` (new) | Guide: turn on, roll, modifiers, rules, authoring a rollable card, Dice Roller, limits. No `ds-roll` | eb3cebd0, 10911979 |
| `compendium-reference.md` (new) | `ds-scc` element page: not-installed card, prose cards, refusal messages table, how to get a code | 1228769b, 4aaae9f8 |
| `Features.md` | Template rewrite. Golden Magma Titan + custom power roll kept. Coverage Strike (what `/ds` writes) is "Putting it together" | c771ba85, 5f789366 |
| `statblock.md` | Template rewrite. Golden Human Bandit Chief kept. Old anchor `#use-a-creature-from-the-compendium` kept (explicit id) because `compendium-sync.md` links to it | ebe31463, ae65136e |
| `featureblock.md` | Template rewrite. Golden Angulotl Malice kept | 6a87079e, 49ba7576 |
| `horizontal-rule.md` | Short template version | 62a3a892 |
| `customizing-a-monster.md` | Reference-or-copy table cut to two bullets + link; Live Preview wording; error card instead of "card disappears"; key styles; See also names | 8034c201 |

## Corrected against `src/` (old doc was wrong or misleading)

- `Features.md`: `type`, `feature_type`, `usage` marked Required. The parser fills `type`, infers ability/trait from the fields (`Feature.isTrait`, `actionTypeOf`), and nothing is required (the old custom-roll example already omitted them). `feature_type` does not change the card.
- `Features.md`: `icon` described as "the icon of the feature". Only a featureblock draws it (`featBlockIcon`).
- `statblock.md`: "ds-scc ... is what the Insert compendium reference command writes". The command writes `ds-sb` / `ds-feature` / `ds-featureblock` for those families, `ds-scc` for the rest (`referenceAliasForType`).
- `statblock.md`: the Required column said the plugin doesn't enforce it, which was right, but the Yes values implied otherwise. Now "Recommended" plus the real placeholder for each missing field (`view.ts`).
- `customizing-a-monster.md`: "If a card disappears ..." is an error card ("Statblock: failed to render (parse)").
- Statblock/Feature/Featureblock "keywords", "stamina"/"ev" quoting: both quoted and unquoted work (values are printed through template strings).

## Facts moved or cut

Moved to another page:
- Rolling section of `Features.md`, `settings.md` rolling bullets and `advanced-usage.md` Rolling section (all facts: off by default, dice icon, roll strip, collapsed Modifiers in words, Reset modifiers, Roller + Dice Roller fallback, Click ability to roll, 2d10 + modifiers, edges/banes, crit on natural 19-20 for main-action power rolls, results never written, memory only) -> `rolling.md`. `feature-roll.gif` moved there.
- `compendium-sync.md` "Referencing a compendium entry" (ds-scc body, `scc.v1:` prefix, short message for non-codes, command, Shift/Ctrl, re-resolves each render, web link + sync nudge, "not a promise", what renders list incl. SC-391 prose cards and chapters, "no renderer", typed blocks accept the same reference), `scc-reference.png` -> `compendium-reference.md`. (Lane C removes the original.)
- The `advanced-usage.md` "ds-scc renders whatever the code points at ... body is a single code ... code stable, card not" -> `compendium-reference.md`.
- `customizing-a-monster.md` "Reference or copy?" four-row table (what lands in your note / when the compendium updates / can you edit / use it for: "official content you just want to read" vs "homebrew, reskins, 'the same but nastier'") -> lane C's `reference-vs-snapshot.md`. A two-bullet summary and the link remain here. Lane C should carry the table from its own copy of `customizing-a-monster.md`.

Cut or reworded:
- `Features.md` "Yaml is incredibly sensitive": replaced by the tip box.
- `Features.md` `ability_type` "(Signature or Heroic)": cut. Not verified (code shows "Signature Ability" and "Villain Action N").
- `Features.md` cost examples "Signature": cut (a "Signature" cost isn't a thing in `src/`; `ability_type` carries it).
- `Features.md` third effect example ("Until the end of their next turn, the target halves incoming damage ...") replaced by a different no-name text effect.
- Type columns (string/integer/Feature[]) dropped from all field tables; the examples show the shapes.
- `statblock.md`: "Required by the Draw Steel Compendium's data schema": cut (not verifiable in `src/`).
- `horizontal-rule.md`: indented code block replaced by a copyable fence.

## Could not verify (kept as carried, or left out)

- Kept, carried from the old page, not checkable in `src/`: "`+2` is accepted for characteristics, and means the same as `2`" (depends on Obsidian's `parseYaml`; standard YAML). "A companion's card shows its skills and its level 1 abilities" (compendium data; skills box is in `view.ts`, the level 1 abilities part is not).
- Left out: statblock `melee_distance` / `ranged_distance` (in the SDK DTO, not rendered). Featureblock top-level `kind` (works, internal compendium field). Feature `metadata.subtype`. Roll `dice` parsing (parsed but not used by tiered rolls). `ds-scc` `#anchor` stripping.
- Not verified in a real Obsidian: Live Preview behaviour for these elements beyond the ruling's wording; the sticky mini-header text comes from `view.ts` plus `settings.md`.

## SC419-MEDIA markers

- `docs/compendium-reference.md:87`: `<!-- SC419-MEDIA: scc-not-installed.png | A ds-scc block that shows "Not installed locally." with the View on steelcompendium.io link and the sync hint | kind:'note' (body: an SCC code that is not in the demo vault) -->`
- `docs/rolling.md:22`: `<!-- SC419-MEDIA: rolling-settings.png | The Rolling settings page: Enable rolling, Roller and Click ability to roll | kind:'settings', page:'Rolling' -->`
- `docs/rolling.md:53`: `<!-- SC419-MEDIA: rolling-result-card.png | An ability card after a roll, with the result card, Reroll and Clear buttons under the lit tier row | kind:'note' (open the card with rolling enabled, then click the dice button) -->`
- `docs/rolling.md:73`: `<!-- SC419-MEDIA: rolling-modifiers-open.png | The roll strip with Modifiers open: characteristic stepper, Edges and Banes steppers, the two checkboxes and Reset modifiers | kind:'note' (card with rolling enabled, click the dice button, then open Modifiers) -->`

Stale media for the integration round: `docs/Media/statblock-side-by-side.png` is 760 px wide and looks the same as `statblock.png`, but the manifest entry says a 1200 px `columns-wide` shot. Regenerate it. I did not use it on `statblock.md` for that reason; `styling-statblocks.md` (lane C) still does.

## Nav lines (for `mkdocs.yml`, the integration round)

Under `- Monsters and abilities:` add, after the Featureblock line:
```
          - Compendium reference (ds-scc): compendium-reference.md
```
Under `- Guides:` add, after Style your statblocks:
```
          - Roll dice on ability cards: rolling.md
```
(Design §2 puts the Compendium reference entry between Featureblock and Horizontal rule.)

## Links to other lanes' pages (warn until merge)

- `reference-vs-snapshot.md` (lane C): from `compendium-reference.md` (x2) and `customizing-a-monster.md` (x2 lines).
- `compendium-links.md` (lane C): from `compendium-reference.md` (x2).
- `yaml-basics.md` (A1, exists as placeholder): every element page. `writing-blocks.md`, `common-element-fields.md`, `getting-started.md` not linked by anchor except `writing-blocks.md#blocks-inside-callouts-and-quotes` (exists today; lane A1 owns it, please keep that heading).
- Anchors I link into other lanes' pages: `settings.md#rolling`, `#links`, `#feature-display`, `#featureblock-display`, `#statblock-display` (all exist), `Features.md#field-reference` (mine).

## Pages in other lanes that explain reference-or-copy (for lane C's list)

`customizing-a-monster.md` (mine, now a link), `advanced-usage.md` ("Reference vs. snapshot, exactly"), `compendium-sync.md` ("Copying an entry to homebrew from"), `writing-blocks.md` ("Insert content from the compendium"), `statblock.md`/`Features.md`/`featureblock.md` (mine: now one short paragraph each plus a link to `compendium-reference.md`).

## Gates

- mkdocs build (venv reused, built into scratch, never into the repo):
  - before: 9 `WARNING` lines (8 real + the MkDocs 2 notice line). Log `.../sc419-r2-b-x7m3/mkdocs0.log`.
  - after: 18 lines (17 real). Log `.../sc419-r2-b-x7m3/mkdocs2.log`.
  - New warnings (all lane C links): `Doc file 'compendium-reference.md' contains a link 'reference-vs-snapshot.md'` x3, `... 'compendium-links.md'` x1, `Doc file 'customizing-a-monster.md' contains a link 'reference-vs-snapshot.md'` x2, and the matching `AutoLinksPlugin unable to find ...` lines (reference-vs-snapshot.md x5, compendium-links.md x1).
  - Removed: 3 `RoamLinksPlugin unable to find wikilink` (my old `[[wikilink]]` prose).
  - New INFO: `compendium-reference.md` and `rolling.md` are not in nav (the nav lines above).
  - Earlier INFO about `compendium-sync.md` -> `statblock.md#use-a-creature-from-the-compendium` is gone (explicit anchor kept).
- Deferred-word grep on my 7 files: empty. Colour-word grep: empty. `[[` grep: empty.
- Example validation script (scratch, not committed): `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r2-b-x7m3/validate-b7q.js`: 26 ok, 0 fail; 3 goldens IDENTICAL to fixtures.
- No jest run (no `src/` or test change).

## Drive-by fixes

- `statblock.md` / `customizing-a-monster.md`: `Ctrl/Cmd` key text moved to `++ctrl+p++` style; the "Reading mode" wording was not present on my pages.

## Follow-ups (not made)

- `src/elements/scc/definition.ts` comment says `collapsed: true` above the code "is refused, by design". `framework/blockBody.ts` (peelLeadingCollapseKeys) accepts it, and `common-element-fields.md` documents it. The comment is stale.
- `docs/Media/statblock-side-by-side.png` stale (above).
- `compendium-sync.md` (lane C) still links `statblock.md#use-a-creature-from-the-compendium`; the anchor is kept, but lane C will want to point it at `compendium-reference.md`.
- `settings.md` / `advanced-usage.md` (lane C) still carry rolling text to replace with a link to `rolling.md`.
- `docs/writing-blocks.md` (lane A1): its text says the compendium reference command writes a `ds-scc` block for everything; it writes the typed block for statblock/feature/featureblock.
- Statblock, feature, featureblock, scc and horizontal rule have no autocomplete schema. Pages say so plainly. (Same family as the initiative tracker's gap.)
- Roll line parsing: a characteristic in the `roll:` text hides a trailing flat bonus (`Power Roll + Reason + 2` drops the 2). Documented as a limit in `rolling.md`; may deserve a product look.
