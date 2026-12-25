Fixed. When you change a block's `prefs:` or `collapsed:` line in the note, the block's open card in the sidebar now follows at once.

- **`prefs:`** a new or changed setting shows on the open card. Removing one puts the card back on your global setting.
- **`collapsed:`** adding `collapsed: true` folds the card and removing it unfolds it. `collapsible: false` takes the collapse button away.
- If you folded or unfolded the card by hand, your choice still wins over the line. A block in the note does the same.
- An edit to any other line of the block never folds or unfolds the card.

The sidebar is still behind the `experimental` switch, so there is no changelog entry.

Found along the way: a pinned statblock is cut off at the right edge at normal sidebar width, with or without this fix. That is #356.

Landed on `develop`: `<landed sha>`.
