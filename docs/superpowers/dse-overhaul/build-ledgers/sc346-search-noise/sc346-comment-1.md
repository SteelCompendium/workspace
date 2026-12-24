**Searching "downtime projects" no longer lists 32 blank rows, and a chapter's opening words no longer also return that book's list of chapters.** This is ready to land and reaches the site with the next deploy. Nothing needs your decision.

Before: opening "34 more on this page" under the Downtime Projects chapter.

{{IMG:sc346-r1-search-base.png}}

After: the same search. Only the two rows that have text remain.

{{IMG:sc346-r1-search-new.png}}

**What changed**

- 60 blank rows are gone: 32 under the Downtime Projects chapter, 15 under Crafting Projects and 13 under Research Projects.
- Searching for a chapter's opening words, such as "flow of play", still finds the chapter, but no longer the contents page of its book.

**Where I departed from the ticket**

- **The contents pages are still in search.** The ticket said to exclude them completely. They are the first result for a book's title, such as "the beastheart", so I excluded only the chapter cards on the four book pages. The Books page itself is unchanged, because its descriptions of the books appear nowhere else.
- **About 4,400 other rows without text stay.** The ticket counted them with the blank ones. They have real titles, such as the name of a monster's ability, and open that spot on the page.

**Held for you:** `sc346-v2.patch` adds search test cases and one sentence of documentation to the v2 repo. The fix works without it. It can go in with `sc345-v2.patch`, in either order, the next time you change v2.

**Found along the way:** the Other Summoners chapter shows `## Summons` and `## Advancement Features` as plain text. That was there before; it is SC-777.

Details: steel-etl `7ae2c9d` and `13c65d5` on `f029984`; superproject `0f636630`. The data files are unchanged. All gates pass, and the search benchmark stays at 98.4%.
