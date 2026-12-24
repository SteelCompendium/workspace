Everyday words in the Heroes book no longer open a class ability that happens to share their name. "Tooth and claw", "seek and destroy" and "divine power" (where it just means a god's power) are plain text again. Nothing is needed from you.

I read every class feature and ability link in the book, including those inside each class's own chapter, which the ticket had left open.

**29 links removed.** The 10 from the ticket, and 19 more of the same kind. Examples: "you parry with almost supernatural speed", "an advantage on subterfuge", "unfettered anger".

**13 links corrected.** "Growing Ferocity" in the Fury chapter always opened the Boren kit's table. It now opens the Fury's own feature, or the Corven, Raden or Vuken table where that kit is meant.

The book's wording is unchanged, and no SCC code was added, removed or renamed. The linking guide now has a rule for this case.

Two things I found and filed separately, both in Backlog:

- SC-760: the same fault for complications, titles, careers, kits and perks. For example, "animal form" in the Elementalist rules opens a complication.
- SC-761: the four stormwight kit pages show a dash for every kit bonus, although the book gives them.

The site changes at the next deploy.

---

Checks: with links stripped, the book is byte-identical before and after. All 8 test packages pass, `gen --all` gives 0 warnings, and the registry is unchanged at 3,109 codes. An independent review read all the links again and agreed with every change; it found one more to remove, which is included.

Ready to land, not pushed yet: steel-etl `01c7be5`, workspace `696ffc41`. No v2 commit.
