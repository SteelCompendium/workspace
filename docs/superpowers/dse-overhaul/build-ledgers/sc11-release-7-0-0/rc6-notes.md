**Pre-release for beta testers. Not the final 7.0.0.** Install it with [BRAT](https://github.com/TfTHacker/obsidian42-brat), not the community store. The store stays on 6.0.2.

**To install:** BRAT → "Add beta plugin" → `SteelCompendium/draw-steel-elements` → choose `7.0.0-rc.6`.

**Already on rc.1 to rc.5?** Update it through BRAT. If you chose a fixed version, choose `7.0.0-rc.6` instead.

**Before you upgrade:** 7.0.0 is a major release and needs Obsidian 1.13.0 or newer. If you're coming from 5.x or 6.0.x, read the [migration guide](https://github.com/SteelCompendium/draw-steel-elements/blob/2822d4ab4666b396d322fd228ab8deab06ee3670/docs/migrating-to-7.md).

**Getting the final 7.0.0 later:** Update through BRAT, or remove the plugin from BRAT's list and install 7.0.0 from the community store once it ships.

## Changes since 7.0.0-rc.5

### Initiative tracker

- A summoner minion under **Enemy groups** whose entry has its own `max_stamina:` (a whole number above 0) is now tracked like any enemy minion, as the Summoner book describes for a minion the Director converts into an enemy. That number is each minion's Stamina, the squad's pool is that number times `amount`, and a captain's bonus applies.
- Without that line, a summoner minion is still refused, and the message now says to give it its own `max_stamina`. Companions, champions, retainers and summons are still refused. The encounter builder still leaves summoner minions out.

### Known issues


- An embedded tracker (`![[Tracker note]]`) can show an old state after its note goes back to earlier text, for example after Undo. A click on the old card is refused and the note is not changed. Reopening the note that holds the embed fixes it.
- Live Preview doesn't draw a block inside a plain quote (a line starting with `>` that is not a callout). Use a callout, or Reading view.
- A block inside a list item draws, but a click on it can't be saved, and a notice says so. Move the block out of the list or into a callout.
- Picking a field name from the suggestion list while the cursor is in the middle of a word still doubles the rest of the word.
- On a Canvas, elements are read-only.
- A summoner minion can't be tracked on the hero side of an initiative tracker yet. A Director can still track one as an enemy by giving it its own `max_stamina`.
- Field suggestions while you type exist only for the initiative tracker, the Stamina bar and Skills.

### Behind the scenes

- The Initiative Tracker docs page explains which creatures belong to a hero and how to track a converted summoner minion.
