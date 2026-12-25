Fixed. A click on a card's button now counts even if the card is redrawn before you let go of the mouse button. It counts once, on the button you pressed.

- It works in Reading view, Live Preview, callouts, embeds and hover previews.
- If you release somewhere else, or the plugin cannot be sure it is still the same button on the same row, nothing happens, as before.

Measured in Obsidian 1.15.1 with the redraw forced during the press: 216 of 216 presses were lost before, none after.

**This is not the fix suggested above.** Saves are not held back while the button is down. That alone still lost 5 of 120 presses, because a save can already be on its way when you press.

**Still lost**

- A press with the Space key: #368.
- A press on a block pinned in the sidebar, if its note changes during the press. The sidebar is still behind the `experimental` switch, so there is no issue for it.
- In Live Preview, a press inside an embed that shares a callout with a counter, when that counter saves.

**A rare mix-up that remains:** two heroes named only by a number ("1" and "2") can be confused if they swap places in the note during the press.

**Two older bugs found on the way**

- #367: quick clicks on one of several identical counters can be overwritten while another is slow to save.
- #370: party and project cards lose a typed number when another block's save redraws them.

Landed on `develop`: `29829577`.
