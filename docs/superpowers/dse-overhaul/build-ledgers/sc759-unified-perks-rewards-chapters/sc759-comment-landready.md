The unified data folder now has every book's Perks and Rewards chapters, and links to them open the right book. This is ready to land; nothing is needed from you.

**It was worse than the ticket said.** Links to the Heroes book's Perks and Rewards chapters opened the Beastheart's Perks and the Summoner's Rewards. That happened in the linked data files, and in the Obsidian plugin after a compendium sync.

**What changes in the unified data**

* Chapters that share a name now sit in a folder for their book: `chapter/heroes/perks.md`, `chapter/beastheart/perks.md`, and `chapter/<book>/rewards.md` for Heroes, Beastheart and Summoner.
* `chapter/perks.md` and `chapter/rewards.md` no longer exist. A tool that reads those two paths has to switch to the new ones.
* No other file moves. The per-book folders, the SCC codes, the SCC API and the site stay the same.
* If two files would ever share a path again, the build stops with an error instead of losing one.

**Why Heroes does not keep the short path:** released versions of the plugin open whatever file is at `chapter/perks.md` for every book's Perks code. With nothing there, they find the right chapter without a plugin update.

**In the plugin, after the next data release and a sync**

* The two old notes go to the trash and the five new ones appear. A link someone typed by hand to `chapter/perks` or `chapter/rewards` stops working.
* If someone edited one of the two old notes, the plugin keeps it, and links to that chapter still open it.

**Filed separately**

* [draw-steel-elements #357](https://github.com/SteelCompendium/draw-steel-elements/issues/357): the plugin's migration can now give the old Perks and Rewards notes a new location, once a data release has these files.

---

Mechanics: steel-etl `9d8e18d` on main `01c7be5`; workspace `4c9cbd58` on main `76e1d315` (ARCHITECTURE.md, CHANGELOG.md and the steel-etl pointer). No v2 commit. Build, vet and all Go tests pass. An independent review rebuilt the data and the site with and without the fix, found no dead links, and ran the plugin's own link code on the result: before, 2 of the 5 chapters opened the right file; now all 3,109 codes do. It found one small gap, a book with no folder name in the config, which is fixed.
