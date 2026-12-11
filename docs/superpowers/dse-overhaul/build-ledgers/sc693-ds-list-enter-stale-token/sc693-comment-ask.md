**Ask: when Enter comes before the `/ds` list has caught up with your typing, should the pick insert the block the updated list would show (my recommendation), or should that Enter do nothing so you press it again?**

This is the decision the ticket left open. Work has started on my recommendation. Switching to the other choice is a few lines.

**What happens today.** Obsidian updates the `/ds` list about 60 ms after each keystroke. An Enter inside that gap picks from the old list, over the old, shorter token:

- Type `/dssta`, then `m` and Enter quickly: the Stamina bar is inserted and `m` is left on its own line below it.
- Type `/ds`, then `stam` and Enter in one burst: a Horizontal rule is inserted, and `stam` is left behind.

**Choice 1, recommended: pick from the list as it would be now.** At the moment of the pick, the plugin reads the token in the note again.

- If the highlighted row still matches the token, that block is written over the whole token. `/dsstam` gives the Stamina bar, with no stray `m`.
- If it no longer matches (the Horizontal rule case), the plugin takes the top row the list would show for the full token. `/dsstam` gives the Stamina bar.
- If no block matches the full token, nothing is written and the list closes.

This gives the block you would get by pausing before Enter. One difference: a row you moved to with the arrow keys is kept if it still matches.

**Choice 2: do nothing.** If the token changed, the list closes and nothing is written. The list reopens for the full token and you press Enter again. It never inserts a wrong block, but a fast typist sees Enter do nothing now and then. That is close to the SC-682 complaint (Enter doing nothing).

Why I recommend 1: you typed a name and pressed Enter, so you should get the block that name lists.

**Same for both choices: the text-loss case.** When another pane, sync, or a plugin changes the note inside that gap, the plugin writes at the token where it now sits, or writes nothing if the token is gone. No text of yours is deleted, and Obsidian no longer throws an error.

**Also in scope (my call, say if you disagree).** The field-name list inside a block (the one SC-679 fixed) writes the same way. If a test shows it has the same gap, it gets the same fix with the same choice.

To answer, reply "1" or "2" (or describe something else) and set Ready for Agent.
