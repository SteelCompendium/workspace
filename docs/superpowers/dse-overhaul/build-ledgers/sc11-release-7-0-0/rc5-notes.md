**Pre-release for beta testers. Not the final 7.0.0.** Install it with [BRAT](https://github.com/TfTHacker/obsidian42-brat), not the community store. The store stays on 6.0.2.

**To install:** BRAT → "Add beta plugin" → `SteelCompendium/draw-steel-elements` → choose `7.0.0-rc.5`.

**Already on rc.1, rc.2, rc.3 or rc.4?** Update it through BRAT. If you chose a fixed version, choose `7.0.0-rc.5` instead.

**Before you upgrade:** 7.0.0 is a major release and needs Obsidian 1.13.0 or newer. If you're coming from 5.x or 6.0.x, read the [migration guide](https://github.com/SteelCompendium/draw-steel-elements/blob/326bc19c80d1afa5215252569ccffc820b912550/docs/migrating-to-7.md).

**Getting the final 7.0.0 later:** Update through BRAT, or remove the plugin from BRAT's list and install 7.0.0 from the community store once it ships.

## Changes since 7.0.0-rc.4

### Initiative tracker

- A creature written without an `amount` line no longer shows the error "is missing or has an invalid 'amount' field". It counts as one creature, or as many as its `instances` list holds, and your note keeps no `amount` line. An empty `amount:` is filled in with the number. A text `amount` is still an error.

### Negotiation tracker

- The negotiation's ⋮ menu has a new item, **Reset argument**, after **Reset negotiation**. It clears the argument in progress: the chosen motivation and pitfall, the three modifiers and the chosen tier. Interest, Patience and the motivations already appealed to are not changed. It is not offered on a read-only card.

Both changes are community contributions. Thank you.

### Known issues

- An embedded tracker (`![[Tracker note]]`) can show an old state after its note goes back to earlier text, for example after Undo. A click on the old card is refused and the note is not changed. Reopening the note that holds the embed fixes it.
- Live Preview doesn't draw a block inside a plain quote (a line starting with `>` that is not a callout). Use a callout, or Reading view.
- A block inside a list item draws, but a click on it can't be saved, and a notice says so. Move the block out of the list or into a callout.
- Picking a field name from the suggestion list while the cursor is in the middle of a word still doubles the rest of the word.
- On a Canvas, elements are read-only.
- Summoner minions can't be added to an initiative tracker yet.
- Field suggestions while you type exist only for the initiative tracker, the Stamina bar and Skills.

### Behind the scenes

- The docs pages for the initiative tracker and the negotiation tracker describe both changes, and the real-Obsidian tests cover the new menu item.
