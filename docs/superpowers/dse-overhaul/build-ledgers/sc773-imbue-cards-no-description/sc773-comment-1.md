The cards for Imbue Armor, Imbue Implement, Imbue Weapon and Crafting Projects now show the first lines of their page. This is ready to land and goes live with your next deploy. Nothing is needed from you.

**All 16 cards on the Downtime Projects list had the same fault.** They showed only a title. They now show the opening text and, where the project has them, its goal, roll, prerequisite and source:

{{IMG:sc773-new-projects.png}}

**The Crafting Projects page now shows its projects as cards**, as Research Projects does, and its contents list names them:

{{IMG:sc773-new-crafting-top.png}}

**Left as it was:** "Crafting and Research Events Table" still shows only a title, because its page is only a table.

**One side effect:** searching "crafting projects" now shows "15 more on this page" under the page, and those 15 are empty. Research Projects and the Books chapter already do this, and SC-346 (Backlog) covers it for the whole site. The rules themselves are still found, on the pages that own them.

**Cause:** as the ticket guessed. The site builder turned these pages into HTML before it wrote their cards, and the card code reads only markdown. It now reads the markdown the page was made from.

**How it was checked:** an independent review rebuilt the site before and after. It matched all 20 cards to the book and found no broken links. No page changed except the three lists and Crafting Projects.

**Details:** steel-etl `4335c22`, workspace `76c43375`, no v2 change, no change to the data files. All tests and the search check pass.
