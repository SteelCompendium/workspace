**The four treasure cards now end with their closing quote mark.** This is ready to land and goes live with your next deploy. Nothing is needed from you.

{{IMG:tip-color-cloak-cards.png}}

**Other text that changes, because it had the same fault:**

- 13 abilities get back the quote marks around their spoken line, as the book prints them. Terror Manifest now reads "I know what you fear." with the marks. This shows on their pages, on their cards and in search.
- Choreography gets its missing closing mark.
- Three cards on the Complications page showed two apostrophes, as in `can''t`, and now show one. So do some of the spoken lines. The Host Body card is in quote marks again.
- Radical Fantasia's line starts with a musical note instead of the code `\U0001D160`.

{{IMG:tip-terror-manifest.png}}

**Left as it was:** the book prints five ability names in quote marks: "Strike Now!", "Thunder Mother", "Ballad of the Beast", "Never-Ending Hero" and "Fire Up the Night". The site still shows them without. Adding the marks would change where they sort in lists and their titles in search. If you want them, say so and I will file it.

**Details:** the site builder now reads quoted values as YAML instead of trimming their ends. In the before and after comparison of the whole site, 39 lines in 32 files changed, all of them listed above, and the data files are identical. An independent reviewer rebuilt both versions, compared the text with the books and found no broken link. steel-etl `46e96c2`, workspace `26f17edd`. There is no v2 change.
