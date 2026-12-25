When the sidebar is dragged to its narrowest (cards about 200 to 260 px wide), parts of a `ds-statblock` below the stat rows are still cut off or hard to read:

- An ability's Target cell runs past the right edge of the card at 200 px, and so does the right-hand chip in an ability's header.
- With villain actions shown as a band, the right side of the band is hidden, and you cannot scroll to it.
- In the plain "Grid" secondary stats, long words in Immunity and Weakness break in the middle of a word.

To see it: pin a statblock with abilities to the sidebar and make the sidebar as narrow as it goes.

Expected: every part of the card is readable at the narrowest sidebar width.

<details>
<summary>Agent notes</summary>

Found while fixing #356, which covers only the five stats, the five characteristics and the cut-off secondary stats. Same before and after that fix. Measured in the browser harness (`?element=statblock&width=<n>`, 16 px font):

- 200 px card: Target cell 30.8 px past the card, its value 14.8 px, header right chip 8.75 px. All inside the card from 240 px (Target 0.8 px past at 230).
- Villain band (`sbVillain: banded`): hidden width 70 px at 200, 30 px at 240, 10 px at 260, 0 from 272. The band is `overflow: hidden`.
- Plain Grid secondary stats: mid-word breaks at 200 to 240 px with default values, up to 280 px with the longest ones.

</details>
