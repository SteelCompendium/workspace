Bulleted lists inside a feature's text now stay lists, in the data files and on the site. This is ready to land and goes live with your next deploy.

On the site, three cards showed such a list as one line of text ("- … - … - …"): the Throne of A'An's Light of the Northern Sun and Sitting on the Throne, and the War Dog Iron Priest's Iron Banner. Here is Iron Banner before and after:

{{IMG:sc314-r1-priest-before.png}}

{{IMG:sc314-r1-priest-after.png}}

**For people who use the data:** each list item is now on its own line inside the same `effect` text. This affects 14 abilities, such as Judgment, Mark and Null Field, plus the two monsters-book entries above. The entries keep their number and order, and the schema is unchanged. The ticket also allowed a separate form for lists; I kept them inside the text because the published data already has multi-line `effect` texts.

**Two things beyond the ticket:**

- The Throne of A'An goes through a third parser that the ticket does not name. It had the same fault, so I fixed it too.
- The Arrow Launcher and the Catapult had a keyword reading "- Area". It now reads "Area".

**Optional, your call:** a card that ends in a list has about 19px more empty space at the bottom than other cards, as you can see in the second image. A small v2 style change removes it. I left it out because pushing v2 deploys the site. If you want it, say so here; the patch is saved.

**Details:** an independent reviewer checked the list change by rebuilding all four books from both versions. (The "Area" fix came after that review; a comparison of the generated files shows it changed only that keyword.) Every changed list matches the book, and no list in the data or on the site still runs together. The SDK reads the new text correctly. I did not test it in the Obsidian plugin; from its code, it passes the text to Obsidian's markdown renderer unchanged. steel-etl `02fc1e6`, workspace `409f570f`.
