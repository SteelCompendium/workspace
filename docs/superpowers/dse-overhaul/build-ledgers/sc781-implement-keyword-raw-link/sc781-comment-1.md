**The keyword tag on the leveled implement cards now reads "Implement" instead of showing link code.** This is ready to land and goes live with your next deploy. Nothing is needed from you.

Before:

{{IMG:sc781-r1-base-implement-cards.png}}

After:

{{IMG:sc781-r1-tip-implement-cards.png}}

Five cards had the fault: Abjurer's Bastion, Chaldorb, Ether-Fueled Vessel, Foesense Lenses, and Words Become Wonders at Next Breath.

**Other treasure lists:** none of them has the fault. A scan of the whole built site found no other page that shows link code to the reader.

One card has a different fault: Blade of a Thousand Years, on the artifact list, shows the tags "Magic; Light Weapon", "Medium Weapon" and "or Heavy Weapon". SC-295 already covers that, so I left it.

**One choice you may want to change:** the tag is plain text and does not open the Implement rule. The other tags on the cards work the same way. On the treasure's own page, the keyword is still a link.

**Details:** the change is in the function that draws the tags, so class, culture and treasure cards are all covered. In the before and after comparison of the whole site, only those five tags changed, and the data files are identical. An independent reviewer rebuilt both versions and confirmed this. steel-etl `ad20ef7`, workspace `721256b`. There is no v2 change.
