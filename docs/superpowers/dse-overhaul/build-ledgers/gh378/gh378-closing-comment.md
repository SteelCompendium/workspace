Fixed. In an embedded note or a hover preview, a click changes the counter it was made on.

When two identical callouts came to read the same, Obsidian gave the lower counter's drawn card to the upper one. The card still remembered where it had last saved, so the next click went to the lower counter.

**It was wider than reported.** It also happened in an embed of one heading, in hover previews, in quotes, and with other cards that save, such as a negotiation. The pencil had the same fault: Save could write the other block.

Measured in Obsidian 1.15.1, one click at a time: 259 clicks went into a wrong counter before, none of 6463 after.

**Most of #376 is fixed too.** With its steps every click is now saved. That part is separate commits and can be taken out alone. A comment there says what is left.

**To veto**

- In an embed or preview of one heading, a card that Obsidian hands to its twin is now drawn again. With 50 identical counters under that heading, a save takes about 60 to 110 ms longer.
- In an embed or preview of one heading, clicks can still be refused, with the usual notice, after a line or block is added or removed under that heading. Closing and reopening the note ends it; the refused click is not saved. When one of two equal counters is deleted, the old code saved some of these clicks.
- Undo on a "Caught breath" message, or an open Stamina window, can still change the wrong one of two identical bars. In embedded callouts that is new: it was right before, by luck. In an embed of one heading, the open window now closes and its change is lost. Both are rare. Filed as #381.

Landed on `develop`: `c3bf15d7`.
