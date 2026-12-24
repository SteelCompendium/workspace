The book's sidebars on the four feature cards now show as their own titled box, with no `>` characters in the text. This is ready to land; nothing is needed from you.

Before, on the Fury's Ferocity page:

{{IMG:sc762-before-live-ferocity-dark.png}}

After (a local build without the licensed Berlingske Slab files, so the text is in Zilla Slab; the font does not change on the site):

{{IMG:sc762-ferocity-dark.png}}

The same fix applies to Focus (Tactician), Drama (Troubadour) and Minions (Summoner), to the four class pages, and to the Heroes and Summoner class chapters under Books, which had the same fault.

The box is the one the Summoner's Essence and Formation pages already use for their sidebars. Focus and Drama have a link in the box title:

{{IMG:sc762-focus-dark.png}}

The data files do not change. The site changes at your next deploy. No v2 commit is part of this.

---

Mechanics: steel-etl `f721a1e`, `d698455`, `3c507f1` on main `478caf4`; workspace `3b18ddaa` (CHANGELOG.md) on main `f9e706a7`. All 8 test packages pass, and the data and site builds print no warnings. An independent review rebuilt the site before and after. It found the sidebar text identical to the book word for word, every link in it working, and no other quote in the four books affected. After the review, only one test case and the changelog wording changed, and the branch was rebased and its output compared again.
