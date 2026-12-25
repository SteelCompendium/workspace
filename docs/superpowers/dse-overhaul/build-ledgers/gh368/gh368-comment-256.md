This also happens without Sync or another pane: saving one card can drop the focus of the card next to it.

**Steps:** put two counters in one callout. Press Space on `+` of the first, Tab to the second within 0.4 s, then wait. When the first card saves, the second one is redrawn and nothing has focus.

Measured in Obsidian 1.15.1 on develop `b16117e2`, 2 of 2 in each case, in Reading view and Live Preview:

- **Focus lost:** any two counters in one callout, whichever one changes.
- **Focus lost:** two identical counters outside a callout, when the upper one changes and the focus is on the lower.
- **Focus kept:** two different counters outside a callout, or when the lower of two identical ones changes.

Found while working on #368.
