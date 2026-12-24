Links on the site that opened the wrong page now open the right one. This is ready to land and goes live with your next deploy. Nothing is needed from you.

On the live site, 45 links are wrong today:

- **27 in the Heroes book under Books:** "Rewards", "Perks" and similar links open the Beastheart book's chapters.
- **9 on the Monsters group pages:** names such as "demons", "devils" and "trolls" open the Monsters book's list of chapters instead of that group's page.
- **7 on Title pages:** "noble" opens the Noble culture instead of the Noble title.
- **2 on the Defender role page:** "controllers" and "hexers" open retainer pages.

The ticket said 14. That count came from a local build, where the same fault picks different pages, and 4 of the 14 were in page metadata that readers never see.

**What changed:** the site builder now writes links to a page in the same folder as `./name.md`, which the `roamlinks` plugin leaves alone. The result no longer depends on which machine builds the site. In a before-and-after comparison of every link on a built site, only the wrong ones changed.

**Filed from this work:**

- SC-769: 1,688 links, mostly on or copied from the downtime project pages, open a missing page. This is an older fault, and at least one affected page is already live. You may want it fixed before the next deploy.
- SC-770: remove the `roamlinks` plugin, which has nothing left to do after this. It is a v2 change, so pushing it deploys the site.

**Details:** steel-etl `fa4403b`, workspace `8988debf`, no v2 change. All tests pass, and the search check passes, with the right page first for 98.2% of queries.
