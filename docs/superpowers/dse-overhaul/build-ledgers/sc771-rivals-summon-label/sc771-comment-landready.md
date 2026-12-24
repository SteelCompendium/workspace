Rivals are now labelled "Monster" instead of "Summon". Nothing is needed from you. The change is ready to land and goes live with your next deploy.

This covers all 32 rivals, on their own pages, on the cards that list them and on the Books pages. The Rival Summoner's minions still read "Summon".

{{IMG:sc771-rivals-after.png}}

*The first cards of the "1st Echelon" section on the Rivals page, from a local build. The label is the small line above each name.*

**Why "Monster" and not "Rival"**

The name ("Rival Fury") and the line under it ("Humanoid, Rival") already say it. "Retainer" and "Summon" mark creatures that serve someone, and every other creature reads "Monster". If you prefer "Rival", say so here. It is a small change.

**Two more wrong labels, fixed here too**

- The Devil Detective's three summons (Gorrre, Razor and Violent) read "Retainer". They now read "Summon".
- The Elementalist's Source of Earth read "Monster". It now reads "Summon".

**Filed separately**

- The Obsidian plugin has the same wrong labels: [draw-steel-elements #360](https://github.com/SteelCompendium/draw-steel-elements/issues/360).

**Details**

- Commits: steel-etl `c5b4cd0`, workspace `ae02155d` (changelog).
- Comparing the generated site before and after, 49 pages differ, only by these labels. The data files are identical.
- An independent review rebuilt both versions and confirmed this. All tests pass.
