The kit pages of Boren, Corven, Raden and Vuken now show the bonuses and equipment the book gives. Nothing is needed from you.

The Vuken page after the fix:

{{IMG:sc761-vuken-dark.png}}

**Bonuses.** Vuken shows +9 Stamina per echelon, +2 Speed, +1 Disengage and +2/+2/+2 melee damage. A dash is left only where the book gives no bonus. The same values are now in the JSON, YAML and markdown data.

**Equipment.** The box was empty on all four pages, not only on Vuken's. The book gives the sentence once for all stormwight kits, and each page now shows it.

**Signature ability.** This was also wrong on these four pages. They showed "Aspect Benefits" in that place, and the real ability was missing. Vuken now shows Unbalancing Attack.

**The kit's other features.** Animal Form, Hybrid Form, Primordial Storm and Growing Ferocity were missing from the page. They now follow as cards below the signature ability.

**Two other kits.** On Martial Artist and Pugilist, the "strikes" link in the Equipment box led to a missing page, and their tiles on the kit index printed raw link code. Both are fixed.

I filed two things I found on the way, both in Backlog:

- SC-762: four feature cards, such as the Fury's Ferocity, print a sidebar from the book as running text with ">" characters.
- SC-763: tiles on the kit index split long ability names in the middle of a word.

The site changes at the next deploy.

---

Cause: these four kits have their "Kit Bonuses" section marked as a feature of its own, and the kit parser skipped such sections. The book and the SCC codes are unchanged. The fix is in the parser and the site builder.

Checks: all 8 test packages pass and the data and site builds give 0 warnings. The other 19 kits come out byte for byte the same. An independent review compared every value of the four kits with the book and found no error; it asked for three stricter tests, which are in.

Ready to land, not pushed yet: steel-etl `8235c7b4`, workspace `b1ab2277`. No v2 source change.
