**The book title "Draw Steel: Monsters" on the four abilities is now in italics, without asterisks.** This is ready to land and goes live with your next deploy. Nothing is needed from you.

After, on Muse of Fire (first row of the power roll):

{{IMG:sc783-r1-muse-tip-light-desktop.png}}

Before:

{{IMG:sc783-r1-muse-base-light-desktop.png}}

Edict of Perfect Order, Counterstrategy and Doubt are fixed the same way, on their own pages and everywhere else their cards appear: the four class pages, one class feature page each, and the Classes chapter under Books.

The fix is in the code that draws ability cards, so any italic text added to an ability later will also show correctly.

**One small difference I left alone:** on the Elementalist class page, the 11-Essence Ability page and the Classes chapter, the title on Muse of Fire is a slightly fainter gray than the rest of its sentence. The site already shows all italics inside feature cards that way. If you want it to match, that is a one-line style change in v2.

**Details:** in the before and after comparison of the whole site, only these 16 places on 13 pages changed, and the data files are identical. In search, the same text loses its asterisks. An independent reviewer rebuilt both versions and confirmed it. steel-etl `cb77815`, workspace `07c1c07d`. There is no v2 change.
