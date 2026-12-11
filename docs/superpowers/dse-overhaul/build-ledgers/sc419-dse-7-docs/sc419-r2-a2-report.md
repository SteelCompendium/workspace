# SC-419 R2 Lane A2 (Running the game) report

**Executive summary**

1. All five pages done, five-plus commits on `sc419-lane-a2` (head `b6b9d728`): `negotiation-tracker.md`, `gm-trackers.md` (montage, full rewrite with field tables), `stamina-bar.md` and `hero-suite.md` ("Track your hero" tutorial) follow the exemplar shape; `running-an-encounter.md` is a light rewrite.
2. mkdocs WARNING count: 8 before, 8 after, zero new warning lines (the 8 are the pre-existing roamlinks and `../CHANGELOG.md` ones in other lanes' files).
3. Deferred-word grep and colour-word grep on the five files: both empty.
4. Every `yaml` and `ds-*` example parses as a mapping. Compendium codes in `running-an-encounter.md` were checked against `data/data-unified` (`goblin-runner`, `crucible-dragon` exist).
5. Corrected from the code: `current_stamina` does NOT default to `max_stamina` (it defaults to 0); `style: sheet` on the Stamina bar shows a "not implemented" notice; the Montage and Negotiation modifier / button labels now match the UI; Triggered is cleared by both Reset turns and Advance round.
6. 4 SC419-MEDIA markers (below). No Media files added or edited.
7. Follow-ups for other owners at the bottom (initiative Full Heal row, montage example `_dse_anchor`, stale modal image).

## Pages done

| Page | What changed |
|---|---|
| `docs/negotiation-tracker.md` | Rewritten to the template. `ds-negotiation-tracker` alias documented (confirmed in `definition.ts`). "At sidebar width" text removed. Real UI labels (Reset negotiation, the three modifier names, Mark spent / Spent, Complete Argument). Tier table in a collapsed note. |
| `docs/gm-trackers.md` | Montage tracker, full rewrite to the template. Title is now "Montage Test Tracker" (file name unchanged). Field tables for the block, heroes and the managed fields. |
| `docs/stamina-bar.md` | Rewritten to the template. "Sidebar leaf" text removed (narrow-pane layout kept, stated as a pane width). Colour-led wording removed. |
| `docs/running-an-encounter.md` | Triggered sentence fixed; hero turn = portrait, enemy group = ring beside the name; Malice is − / +; links to `initiative-tracker.md` instead of repeating it. |
| `docs/hero-suite.md` | Real tutorial, "Track your hero": note, Characteristics, Stamina bar with Recoveries, Counter, try it. |

## Facts moved or cut

Moved:
- Stamina bar "Changed in 7.0.0" note (header gone, `collapsible: false` now honoured): already present in `migrating-to-7.md` lines ~241-248, so cut from `stamina-bar.md`.
- Stamina bar "Interaction" bullets: split into "Change Stamina", quick-button table, "Change Recoveries", "Catch Breath" (same page).
- Montage "Test tiers" / "Running a montage test" panels: described on the page (what they hold), not reproduced as tables, because the in-app panels carry them.
- hero-suite old text (Stamina bar writes state back; conditions live in the initiative tracker): kept inside the tutorial.

Cut / rewritten:
- Stamina: "green always means stamina you have / red means how far past zero" and "frame's colour / colour of the numeral" removed (colour carries meaning). Replaced with shapes: shield, shield with alert mark, skull; state word.
- Stamina: "In print and PDF export it falls back to the badge beside the markers": not verified in `src/`, cut.
- Stamina: "`current_stamina` defaults to the value of `max_stamina`": WRONG per `StaminaBar.parse` (`raw.current_stamina ? ... : 0`). Now says it starts at 0.
- Negotiation: the long "Reset adds no key / keeps `current_*` keys" paragraph condensed to: Reset returns to the `initial_*` values, or Interest 2 / Patience 5 if you didn't write them, and clears the banner unless the starting values are themselves an ending.
- Negotiation old Frodo "Code Block Structure" template and the Greed/Dragon example replaced by the step-by-step examples (same fields) plus the verbatim `/ds` example.
- Negotiation old sentence "The cards have no appeal or mention controls" dropped (implied by the new tour).
- Montage: the "tally under the outcome banner is the block's own kept total, never recounted" fact kept (outcome band section).
- Running an encounter: "Triggered clears per round, the rest per turn" removed (wrong).
- Corrected labels: old negotiation page said "Reuses Motivation", "NPC Caught a Lie", "Same Argument Used", "Reset Negotiation"; UI says "Reuses a Motivation that has already been appealed to", "NPC caught a lie and is offended", "Argument has already been made (w/o Motivation)", "Reset negotiation".

## Facts I could not verify (left out)

- Stamina bar print/PDF fallback of the Winded/Dying badge (above).
- That `height` has any effect under every theme (kept, described only as "a multiplier for how thick the bar is"; the schema says it's used with the default style).
- Strike-through styling on a spent motivation's name (only the hollow diamond and the **Spent** label are in the code I read; the old page claimed strike-through).
- Exact lucide icon for each montage menu item beyond the code's icon names (`plus`, `user-plus`, `user-minus`, `hourglass`, `rotate-ccw`): described in words as plus / person with plus / person with minus / hourglass / circular arrow.

## SC419-MEDIA markers

- `docs/negotiation-tracker.md:174`: `<!-- SC419-MEDIA: negotiation-over.gif | the last Patience seal is clicked, the Negotiation over banner appears under the Interest list and Complete Argument switches off | gif/browser/body: negotiation fixture-ended style, Patience at 1 -->`
- `docs/gm-trackers.md:134`: `<!-- SC419-MEDIA: montage-correct-and-back.gif | clicking a logged cell opens the Correct window, the result is changed and saved, then Back to round 2 is pressed | gif/obsidian/body: a montage in round 3 with logged actions -->`
- `docs/stamina-bar.md:95`: `<!-- SC419-MEDIA: stamina-bar-modal.png | the Stamina window for a bar that tracks Recoveries, so the quick button reads Spend Recovery | modal/obsidian/body: a stamina bar with recoveries and recoveries_max -->` (the existing `stamina-bar-modal.png` is referenced above it and shows **Spend Recovery** on a bar with no Recoveries, which the code now labels **Heal Recovery Value**; the caption avoids naming that button, but the image should be regenerated)
- `docs/hero-suite.md:7`: `<!-- SC419-MEDIA: hero-session-note.png | a note headed Aria with a Characteristics row, a Stamina bar with a row of Recovery markers, and a counter named Victories | note/obsidian/body: the finished note from this tutorial -->`

## Nav lines

No new pages, so no new nav lines. Nav titles for the five files are already set in `mkdocs.yml`. Suggested retitle if the owner wants: `gm-trackers.md` stays "Montage test tracker"; `hero-suite.md` stays "Track your hero".

## Links to other lanes' / existing pages

All targets already exist in the worktree, so no new broken-link warnings: `yaml-basics.md` (A1 replaces the placeholder), `getting-started.md`, `writing-blocks.md#blocks-inside-callouts-and-quotes` (A1 owns it: if it renames that heading the anchor breaks), `common-element-fields.md`, `canvas-character-sheet.md`, `characteristics-element.md`, `counter.md`, `settings.md#element-defaults` (C), `initiative-tracker.md#conditions`. No links to files that don't exist yet.

Inbound link note: `settings.md:154` (lane C's file) links to `stamina-bar.md#recoveries-and-winded`. That heading no longer exists, so I put an `<a id="recoveries-and-winded"></a>` before "Change Recoveries" so the link keeps working. Lane C can retarget it to `#change-recoveries` later; the id is harmless.

## mkdocs

- Before: 8 WARNING lines. After: 8. Both logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r2-a2-x7k3m/mkdocs-before.log` and `mkdocs-after.log` (same directory).
- New warning lines: none (diff of the WARNING lines is empty).
- One INFO appeared after the rewrite (broken anchor from `settings.md`) and was fixed by the id above; the final build has none.

## Checks

- Deferred-word grep (`sidebar|ds-roll|ds-encounter|ds-party|ds-project|ds-conditions|ds-resource|ds-surges|ds-tokens|encounter builder`) over the five files: no hits.
- Colour-word grep (`red|green|blue|purple|teal|orange|yellow|amber`): no hits.
- YAML examples: all 18 fenced `yaml` / `ds-*` blocks parse to mappings (PyYAML from the mkdocs venv). `/ds` examples for negotiation (verbatim `example.yaml`), montage (the `example.yaml` minus its `_dse_anchor` line, stated on the page) and stamina bar (verbatim) match the plugin's own examples.

## Drive-by fixes

None outside my own files.

## Follow-ups (not done)

- `docs/initiative-tracker.md` (exemplar, not mine): the **Full Heal** row says "Sets Stamina back to the maximum" but `StaminaEditModal` also removes all temporary Stamina on Full Heal (`pendingTempStaminaChange = -currentTempStamina`). I documented that on `stamina-bar.md`; the initiative page should match.
- `docs/Media/initiative-tracker-stamina-modal.png` and `stamina-bar-modal.png` show **Spend Recovery** for blocks with no Recoveries; the code now shows **Heal Recovery Value** there (already known for the first image).
- `src/elements/montage/example.yaml` ends with `_dse_anchor: 4c19ff`, so `/ds` writes that internal line into users' notes (also `project`/`party`, which are not public). The montage page tells readers to ignore/leave it. Product decision: drop it from the example. Out of docs scope.
- `src/` comments mention "docs/gm-trackers.md's own guide text" (`montageReopenable`): harmless, but the file name is a historical leftover; a redirect from `gm-trackers.md` to a montage-named file was already proposed in the R1 design.
- `docs/settings.md:154`: retarget `stamina-bar.md#recoveries-and-winded` to `#change-recoveries` when convenient (lane C).
