**The four Summoner champions now show "Your maximum Stamina" as their Stamina, instead of "SPECIAL" with a stray footnote as their flavor text.** Nothing needed from you. The site and data change at your next deploy.

{{IMG:after-1280-card.png}}

**What was wrong:** the book prints SPECIAL in the Stamina cell and explains it in a line under the table. The build took that line for flavor text. This affected Demon Lord's Aspect, Dragon's Portent, Celestial Attendant and Avatar of Death.

**What it does now:** the footnote's text becomes the `stamina` value, and the `flavor` field is gone from these four. On the site card the cell reads "Your maximum" above its "Stamina" label, so the word is not printed twice.

**One thing to know:** a tool that looks for `stamina: "SPECIAL"` in the data will now find "Your maximum Stamina". The plain markdown files still show the table and footnote exactly as the book prints them.

**In the Obsidian plugin:** the statblock card will show "Your maximum Stamina" above its own "Stamina" label, so the word appears twice. That is cosmetic and filed as [draw-steel-elements #355](https://github.com/SteelCompendium/draw-steel-elements/issues/355).

Details: steel-etl `39c2992`, `8bfe430`. All steel-etl tests pass. An independent review compared the full output before and after: only these four champions, and the pages that contain them, changed. No SCC codes changed, and there is no commit to the v2 repo.

