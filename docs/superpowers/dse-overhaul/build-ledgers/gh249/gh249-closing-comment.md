Fixed. If the note changes from outside while a negotiation's ⋮ menu is open, the menu now closes with the old card. Open it again on the new card and Reset works.

- "Negotiation reset to initial state" now appears only once the reset is in the note, about 0.4 s after you choose it.
- It works in Reading view, Live Preview, callouts, embeds and popout windows.

**Decided without you, easy to change**

- The menu closes. The other option in the issue was to let Reset act on the new card, but you opened the menu while looking at the old numbers.
- In Live Preview, the card also redraws after your own click. The menu stays open then, and both its items work, as before.
- With two identical negotiation blocks in a note, a change to the upper one also closes a menu open on the lower one, because Obsidian redraws both.

**A rare leftover, not new:** in Live Preview, if your own click has just redrawn the card under an open menu, closing the note leaves that menu on screen. Reset from it still resets the note.

Also filed: #374, a block pinned in the sidebar can overwrite an outside change after a slow save.

Landed on `develop`: `5c15674e`.
