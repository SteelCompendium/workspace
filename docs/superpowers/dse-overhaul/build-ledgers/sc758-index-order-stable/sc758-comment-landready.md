Same-named entries in the data repo's `_index` files now stay in a fixed order, so adding one entry no longer moves unrelated lines. This is ready to land; nothing is needed from you.

Entries are sorted by name and then by SCC code, as the ticket asked. The Censor's Blessing of Life now always comes before the Conduit's.

**The ticket's description was slightly off.** Repeated runs on the same source already gave identical files. The order changed when the number of entries of a type changed. In a test on the real books, adding one new feature changed about 137 lines before the fix. Now it changes the new line and the totals.

**The next data update moves some lines once.** Same-named entries change places in four files: `feature.md`, `statblock.md`, `ability.md` and `trait.md`. No entry is added, removed or reworded, and the site does not change.

**Filed separately, older than this change**

- SC-759: the unified data folder keeps only one book's Perks chapter and one book's Rewards chapter, so both of the Heroes book's are missing from it. The per-book folders and the site have all of them.

---

Mechanics: steel-etl `941f3e9` on main `8bfe430`; workspace `2bff95f2` on main `98762cba` (CHANGELOG.md and the steel-etl pointer). No v2 commit. Build, vet and all Go tests pass. Two new tests cover the order, and both fail without the fix. An independent review rebuilt the data and the site with and without the fix, found no other generated file with this fault, and had nothing to fix.
