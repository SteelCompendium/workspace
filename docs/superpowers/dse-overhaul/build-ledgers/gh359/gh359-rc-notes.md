**Pre-release for beta testers. Not the final 7.1.0.** Install it with [BRAT](https://github.com/TfTHacker/obsidian42-brat), not the community store. The store stays on 7.0.7.

**To install:** BRAT → "Add beta plugin" → `SteelCompendium/draw-steel-elements` → choose `7.1.0-rc.1`.

**Already on a 7.0.0 release candidate?** Update it through BRAT. If you chose a fixed version, choose `7.1.0-rc.1` instead.

**Before you upgrade:** It needs Obsidian 1.13.0 or newer, like 7.0.x. If you're coming from 5.x or 6.0.x, read the [migration guide](https://github.com/SteelCompendium/draw-steel-elements/blob/7.1.0-rc.1/docs/migrating-to-7.md) first.

**Use it on all your devices, or keep `squad_id` out of your notes for now.** Version 7.0.7 and earlier show an error for a note where a captain is tied to one squad by a `squad_id` (the new feature below).

**Getting the final 7.1.0 later:** Obsidian's built-in updater won't move you from this release candidate to 7.1.0. Update through BRAT, or remove the plugin from BRAT's list and install 7.1.0 from the community store once it ships.

## Changes since 7.0.7

### New

- **Initiative tracker: a captain can lead just one of two squads with the same name** (#238). Before, a captain of either squad led both, and both got its "With Captain" bonus. Now a squad can have a `squad_id`, and `captain_of` can name it. Making a captain from the tracker writes it for you when it is needed. Captains in saved notes still lead both until you pick a squad with the new buttons on the captain.

### Clicks and saving

- Quick clicks on one card are no longer lost while another card is still saving (#367).
- A click on a card's button right after another click now counts, with the mouse or Space (#342, #368).
- In an embedded note or a hover preview, a click no longer changes a different, identical card (#378).
- Identical cards in an embedded heading no longer stop saving (#376).
- The mouse wheel no longer changes a number box (#262).
- While you edit in Live Preview, the menu panel above a card stays under the pointer after + or - (#334).

### Initiative tracker and negotiation

- Clicking a creature in the initiative tracker no longer adds a `selectedInstanceKey:` line to your note (#200).
- A negotiation's options menu no longer says it reset when it did not (#249).

### Stamina and rolls

- A Stamina bar with `max_stamina: 0` no longer wipes out your current Stamina. The window says that max Stamina is not set and changes nothing (#181).
- The − and + in the Recoveries popover are easy to read in the Steel theme (#211).
- A Recoveries pool typed as `.inf` no longer crashes Obsidian. The block is an error card instead (#379).
- A roll line that ends in two numbers or a minus now adds up, such as `Power Roll + Reason + 2 + 1` or `Power Roll + Reason - 1`. If you made up for a missing number by hand, take it off, or it counts twice.

### Montage tests

- A limit typed as `.inf` no longer freezes Obsidian. It reads as no limit (#377).
- Enter works in the Add a hero and Set limits windows. It adds the hero, or saves the limits, like the window's main button (#236).
- A finished montage's folded line says "complete" instead of a round that does not exist (#372).
- A montage with a round number typed out of range can be reopened and reads sensibly (#246).

### Statblocks

- A narrow statblock shows all of its stats and characteristics (#356).
- Rival statblocks are labelled "Monster", not "Summon" (#360).
- Statblocks with the old `roles:` key show both words when "Retainer", "Companion" or "Champion" is listed with a role (#352).

### Compendium sync and migration

- Closing the migration window while files are moving acts like Stop: one notice says how many files moved and how many are left (#269).
- The Sync and migration windows close when you turn the plugin off (#270).
- The migration window's sync buttons no longer sync into a folder you switched to while the window was open (#278).
- Sync updates a moved compendium page even when your folder differs in capital letters, so you no longer get a second copy (#366).
- Sync no longer overwrites a note of yours at the new path of a page the migration did not move (#366).
- Finishing a stopped migration no longer lists the files already moved as having no 7.0.0 counterpart (#353).
- The migration report note no longer says your links were updated when they may not have been (#339).

The captain feature (#238) and the fixes for #211, #236, #269, #270 and #278 are community contributions by @LegendaryGatz. Thank you!

### Known issues

- In a note that embeds one heading, after a line or block is added or removed under that heading, a click on one of two identical cards can still be refused, with a notice (#376).
- With two identical stamina bars in a note, Undo on the "Caught breath" message, or Apply in an open Stamina window, can change the other bar. Both must read the same at that moment (#381).

## Links

- Every change, with before and after: https://github.com/SteelCompendium/draw-steel-elements/blob/7.1.0-rc.1/CHANGELOG.md
- Report a bug: https://github.com/SteelCompendium/draw-steel-elements/issues
