**Call Forth is now named "Call Forth", with "1+ Essence" as its cost, and 19 other Summoner abilities get their missing cost back.** Nothing needed from you. The site and data change at your next deploy.

**Call Forth:** the build only recognised a cost in a heading if it was a plain number, so "1+" stayed in the name.

**The other 19** (Not Yet!, Blitz Tactics, 10,000 Minions and so on) had a second problem: the build never read an ability's cost from its heading. The class page showed their cost, but the data, the abilities' own pages, the ability lists and the feature browser did not. Call Forth could not be fixed without fixing this too.

**Minion Bridge:** its "1 Essence" option was published as a section named "1 Essence". It is now a cost, like "Spend 1 Essence" on other abilities.

**One leftover:** after the deploy, Call Forth's card in the feature browser will read "1 + Essence", with an extra space. That comes from a script in the v2 repo, and a push there deploys the site, so it is filed separately as SC-754.

Details: steel-etl `ab886fb`, `fb6b8dd`, `8402de0`. All steel-etl tests pass. An independent review compared the full output before and after: only these 21 abilities, and the pages and lists that contain them, changed. No SCC codes changed, and there is no commit to the v2 repo.
