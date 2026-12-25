In Live Preview, making a second change to a card with the keyboard while the first one is still being saved can drop keyboard focus. Focus goes to the page, so the next key does nothing and you have to Tab back to the button.

**Steps**

1. Open a note with a counter in Live Preview.
2. Tab to `+` and press Enter.
3. Press Enter again about 0.4 s later, while the card is saving.

**Expected:** both presses count and focus stays on `+`.

**Actual:** both presses count, but nothing has focus.

**Measured** (Obsidian 1.15.1, develop `b16117e2`):

- With the save held back so the second press always falls inside it: focus lost 3 of 3 with Enter and 3 of 3 with Space.
- Reading view, same test: 0 of 6.
- At natural speed, two presses about 0.4 s apart: lost in 2 of 15 tries.

The cause has not been looked into. The code that keeps focus across a card's own save in Live Preview is `src/framework/host/livePreviewFocusCarry.ts`.

#256 is related but different: there the change comes from outside the card.

Found while working on #368.
