A number typed into a party or project card is thrown away when another block's save redraws the card. The next click then saves the reset value to the note, with no message.

**Example** (Live Preview, a counter and a `ds-project` in one callout)

1. In the project card type Roll 15 and Points 17.
2. Press `+` on the counter. It saves 0.4 s later, and the project card is redrawn with its boxes back at 0.
3. Press "Add project roll". The note gets `roll: 0, points: 0`.

The party card does the same with "Victories to award": type 5, let another pane or a counter in the same callout save, press the award button, and every hero gets 1 instead of 5.

**Measured** (Obsidian 1.15.1, develop `bc8497dd`): project 6 of 6 wrong rows when the button was pressed 5 to 40 ms after the redraw. The party award was still wrong 1.5 s after it.

**Expected:** what you typed is still in the box after the redraw.

Both cards are only available with the `experimental` switch on. Similar for the initiative tracker's quick-add boxes: #232.

Found while working on #342.
