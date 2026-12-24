Links on the downtime project cards now open the right page. This is ready to land and goes live with your next deploy. Nothing is needed from you.

The live site has about 1,700 of these broken links today, on 20 pages: 15 downtime project pages, the Downtime Projects chapter in the Heroes book, and the Crafting Projects, Research Projects, Imbue Armor and Imbue Implement rule pages. For example, "project roll" on Build Airship opens a missing page.

**What changed:** the links in the project text were one folder level short. They now use the same rule as the other links on those cards. Every affected page either used that code or held a copy of a card it made, so one fix covers all 20.

**How it was checked:** in a full build of the site, links to missing pages went from 1,688 to 0, and those links are the only thing that changed. An independent review rebuilt both versions and matched each of the 1,688 to the page the book's source names.

**New test:** the site builder's tests now fail if a link it writes in a card, or in the feature and bestiary browsers, leads to a missing page. mkdocs does not check those links, which is why this went unnoticed.

**Filed from this work:** SC-772. The word "enhancement" opens the Imbue Armor page even in the weapon and implement text, because of where the book's code for it sits. That is older than this fix.

**Details:** steel-etl `f5297a4`, workspace `539e4911`, no v2 change. All tests pass, and the search check passes, with the right page first for 98.2% of queries.
