Each echelon section on the Rivals page now ends with a "Summoner" folder card that leads to the Rival Summoner's minions. Nothing is needed from you. The change is ready to land and goes live with your next deploy.

It is the same card the single-echelon pages already show. I chose it over showing the minion cards themselves: that would add 14 cards to the page with nothing saying whose minions they are.

{{IMG:sc766-rivals-after.png}}

*The end of the "1st Echelon" section, from a local build. The Summoner card shows a count of 3, its three minions. The local build uses a fallback font.*

**Filed separately**

- The rivals' own cards are labelled "Summon" above the name, as you can see in the screenshot. They are opponents, not summons. This is older than this change (SC-771).

**Details**

- Cause: the page builder listed the files in each echelon folder but skipped its subfolders. An echelon's section and its own page now use the same code, so they list the same things.
- Commits: steel-etl `52926cb`, workspace `d751b8ef` (changelog).
- Comparing the generated site before and after, only the Rivals page differs, by these four cards. The data files are identical.
- An independent review rebuilt both versions and confirmed this. All tests pass.
