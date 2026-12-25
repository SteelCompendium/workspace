Fixed. In a narrow pane, a statblock now shows all five stats and all five characteristics. Both rows wrap, usually three above two, so Free Strike and Presence are no longer cut off.

![A statblock pinned to a 300 px sidebar. Before: Free Strike and Presence are cut off at the right edge. After: both rows wrap and everything is on the card.](https://raw.githubusercontent.com/SteelCompendium/draw-steel-elements/f955fbb9eaccbaf57f5ae340736e28a47a18ad3f/github/356/sidebar-before-after.png)

The picture is a real Obsidian sidebar, 300 px wide.

- It works anywhere a statblock is drawn narrow: the sidebar, a split pane, a popout window and a hover preview.
- With secondary stats set to "Ledger", Immunity, Weakness and Movement were cut off too. They now go one to a line when two do not fit. "Grid (centered)" does the same on very narrow cards.
- A wide statblock looks the same as before, and so does print.

**Choices to veto**

- The characteristics wrap like the stats do. The website wraps only its stats.
- The stats wrap on cards narrower than about 394 px. An ordinary statblock would still fit on one line down to about 370 px. Companions would not: their "= yours" and "1 + M" need the room, and Free Strike would end up alone on the second line.
- Some characteristics settings need more room, so they wrap sooner than the default (about 369 px). The earliest is Characteristics "One line" with Boxed first letter "Letter and word", at about 648 px.

**What is left**

- A statblock printed in a very narrow layout is still cut off. Fixing that changes the frozen print shots, so it needs your approval.
- With Large text at 120%, or for the four champions whose Stamina is "SPECIAL", one stat can still sit alone on the second line at some widths. Nothing is cut off.
- #375: with the sidebar at its narrowest, an ability's Target and villain actions are still cut off. This was so before.
- The hero sheet has the same problem, and how it should wrap is your decision in #98.

Landed on `develop`: `2ed07425`.
