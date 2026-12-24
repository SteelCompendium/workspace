Domain Feature cards on the Browse listings now show the feature's own first paragraph, not a line from a feature nested inside it. This is ready to land; nothing is needed from you.

The Conduit's 4th-level card said "You have the following ability." It now says "Choose one of your domains. You gain a domain feature for that domain, as shown on the 4th-Level Conduit Domain Features table."

**It was wider than domain features.** 78 trait and feature cards change:

- 61 showed a nested feature's text. Most are cards such as "2nd-Level Order Ability", which said "Choose one of the following abilities."
- 9 showed a later paragraph of their own text. Night Watch showed "Additionally, you have the following ability."
- 8 showed no text at all, such as the Summoner's Portfolio. They now show their opening sentence.

The Search & Filter list on the Features page uses the same text, so it is fixed too.

**One small extra fix.** The Beastheart's Kit feature showed a literal `<u>` tag around the word "Kits", on the site and in the data files. The tag is gone.

**Left as it was.** The four stormwight Kit Bonuses cards have no text, because those features are only a list.

The site changes at your next deploy. No v2 commit is part of this.

---

Mechanics: steel-etl `40094bc`, `d677241` on main `8235c7b`; workspace `ad507507` (CHANGELOG.md). All 8 test packages pass, and the data and site builds print no warnings. An independent review rebuilt the site before and after, and compared all 984 trait and feature cards with their source pages.
