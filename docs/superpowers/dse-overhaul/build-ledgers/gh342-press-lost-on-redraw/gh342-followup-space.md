Pressing Space on a focused card button does nothing if the card is redrawn between key down and key up. The usual cause is the card's own save, 0.4 s after the last change.

It is the keyboard version of #342. The browser clicks the button when Space is released, but only if that same button was in the page the whole time. The redraw takes it out.

**Measured** (Obsidian 1.15.1, develop `484c31e4`): with the redraw forced while Space was down, the press was lost in Reading view and in Live Preview, one press each. Enter was not tested. The browser acts on Enter at key down, so it should not be affected.

**Expected:** the press counts, once, on the same button of the same block.

The #342 fix covers the mouse only.

Found while working on #342.
