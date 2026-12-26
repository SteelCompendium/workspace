Fixed. Quick clicks on one card are kept while another card is still saving, however long that save takes.

The card now holds on to clicks that are not in the note yet. When Obsidian redraws it, it shows your number, not the older one from the note.

**It was wider than reported.** Clicks could also be lost with:

- two different cards in one callout, such as a counter next to an initiative tracker;
- a single card in Live Preview, during its own slow save.

Measured in Obsidian 1.15.1 with the first save held back for 60 to 500 ms: 172 of 432 trials lost clicks before, none after. With every save slow (up to 900 ms), none of 216 trials lost clicks.

**To veto**

- The fix is large for a rare bug: about 450 lines in the code that places cards in the note.
- If a line or block is added, removed or moved from outside during a slow save, clicks can still be lost, in a few cases one that was kept before. You get the usual notice. I chose that over the risk of saving a click into the wrong counter.
- When a save fails on disk, your next click now saves both changes. Before, later clicks on that card were refused. One exception, as before: in Live Preview, if the card was already redrawn when the save failed, that click is lost.

**Not covered**

- An embed of one heading with two identical counters: #376.
- An embedded note with two identical callouts, where a click can change the wrong counter: #378.
- Another card's save can still take keyboard focus off the card you are on: #256.
- In Live Preview, the pencil can do nothing if you press it while the card's own slow save is running. Press it again.
- Cards pinned in the sidebar.

Landed on `develop`: `fae3f94f`.
