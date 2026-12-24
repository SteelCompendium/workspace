The word "enhancement" in the Heroes book now opens Imbue Treasure, the page with the general rules on enhancements, instead of Imbue Armor. This is ready to land and goes live with your next deploy. Nothing is needed from you.

**Imbue Weapon has its own page.** It sits beside Imbue Armor and Imbue Implement in the treasure rules list:

{{IMG:sc772-imbue-weapon-top.png}}

**Choices made on the ticket's questions:**

- **Which page:** the glossary's one-sentence definition has no page of its own, and Imbue Treasure explains how enhancements work. Inside Imbue Treasure's own text the word is now plain, because the link would only reopen the same page.
- **Codes:** no existing code moved, so every saved link opens what it did before. Imbue Weapon got a new code, `rule.treasure/imbue-weapon`. The cost is that Imbue Armor's code is still named `rule.treasure/enhancement`, which readers do not see.
- **"Implement":** unchanged. Imbue Implement does say what an implement is.

**In the data files**, the weapon rules moved from the Imbue Treasure entry to the new Imbue Weapon entry, as armor and implement already did. The linked markdown keeps them in both.

**How it was checked:** an independent review rebuilt the site before and after. It found no broken links and no unexplained changes, and the book's wording is identical.

**Filed from this work, both in Backlog and older than this change:**

- SC-773: the cards for Imbue Armor, Imbue Implement and Crafting Projects show no description on the rules lists. Imbue Weapon's card has none either.
- SC-774: the Monsters book's sample-treasure boxes name treasures without linking them.

**Details:** steel-etl `87e1b87`, workspace `d70b7bab`, no v2 change. All tests and the search check pass.
