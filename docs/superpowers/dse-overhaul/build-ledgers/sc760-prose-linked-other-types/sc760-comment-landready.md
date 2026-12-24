Everyday words in the Heroes book no longer open a rule, complication, title or other entry that happens to share their name. "Turn invisible", "a bounty hunter" and "lightning speed" are plain text again. Nothing is needed from you.

**268 links removed.** The ticket's examples, and many more of the same kind. Most opened a rule: "vines burst forth", "victory over evil", "no interest in", "followers of Cavall".

**15 links corrected.** "Animal form" in the Elementalist and Fury rules opened the Animal Form complication; it now opens the class's own feature. "Saint's Vigilance" and "Saint's Tempest" in the Censor and Conduit tables open those features. The glossary entries "Artisan" and "Sage" open the follower types instead of the careers.

**One of the ticket's examples keeps its link:** "your royal ward". It stands on the Ward complication's own page and means that ward.

I also checked the types the ticket had left open: rules, classes, ancestries, skills, conditions and movement. Those are about 16,000 links, so standard game phrases such as "push 3" were filtered out by pattern, not read one by one. A few stray links may remain. A pattern check of the Beastheart, Summoner and Monsters books found nothing wrong.

The book's wording is unchanged, and no SCC code was added, removed or renamed. The linking guide now has a rule for this case. The site changes at the next deploy.

---

Checks: with links stripped, the book is byte-identical before and after. All 8 test packages pass, `gen --all` gives 0 warnings, and the registry is unchanged at 3,109 codes. An independent review did its own sweep and found 30 more links to remove and 2 to correct; all are included.

Ready to land, not pushed yet: steel-etl `1101c28`, workspace `909ae2f2`. No v2 commit.
