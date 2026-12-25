Plain features and traits now have a real `effects` list in the data files: one entry for each paragraph, list or table, in book order. This is ready to land and goes live with your next deploy. Site pages look the same as before.

Until now, all 984 of them had a single entry holding the whole text. 273 of them change; the other 711 keep their single entry.

You will see it in the Obsidian plugin once its compendium uses the new data. Here is Studied Commander before and after. Its two lists of test outcomes are now tier rows, and its paragraphs no longer run together:

{{IMG:sc313-r1-studied-commander-before.png}}

{{IMG:sc313-r1-studied-commander-after.png}}

**Choices I made that you may want to change.** No answer is needed if they look right.

1. **The full text stays in the data too.** The ticket left this open. JSON and YAML now have it in `metadata.content`, where abilities already have it. Anyone who read `effects[0].effect` as the full text needs to read `metadata.content` instead; the changelog says so.
2. **Each entry is its own box in the plugin, so long features get taller.** This is how abilities already look. It helps long features most. A short feature that is one sentence and a table, such as the Summoner's 5th-Level Circle Feature, reads slightly worse, because the sentence and the table are now two boxes. The Summoner's Minions is the extreme case, about 75% taller:

{{IMG:sc313-r1-minions-after.png}}

3. **A sub-heading stays as markdown at the top of the entry that follows it.** The schema has no place for headings. On Minions, "Minions in Combat" has no plain paragraph under it, so it gets a box of its own (visible above).
4. **A label that was a link becomes plain text.** This affects 8 labels, all on Minions, such as "Stamina". The plugin shows labels as plain text, so the link would have appeared as raw markdown.
5. **The Markdown files now carry the `effects` list in their frontmatter,** as they do for abilities.

**Details:** an independent reviewer rebuilt all four books from both versions and found no lost or reordered text, no schema errors, and no change to abilities, stat blocks or site page text. The plugin pictures come from its test harness, not from Obsidian itself. steel-etl `e4c2b0f`, workspace `3f7765ae`.
