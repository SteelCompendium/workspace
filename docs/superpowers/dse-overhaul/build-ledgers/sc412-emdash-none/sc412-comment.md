**Statblocks with no Movement now leave the field out of the data instead of writing a dash.** Reviewed and ready to land. Nothing needed from you.

This affects 31 statblocks, all in the Summoner book. The site pages look exactly the same and still show "—" for Movement.

The other half of this ticket, the `null` lists, was already fixed on 2026-12-12 in steel-etl#21. All 1,054 statblock json files now pass their schema.

Two things I left alone on purpose:

- **`"ev": "-"`** on 29 statblocks (28 Monsters, 1 Heroes). Those books print "EV -" and the site shows it, so removing it would change the pages.
- **Dashes inside ability entries.** The Obsidian plugin uses `usage: "-"` to recognise villain actions.

One small side effect: after the plugin's next data update, these 31 will show "-" for Movement there instead of "—". Immunity and Weakness already look that way in the plugin.

The new data goes live with your next deploy.

---

For the record: steel-etl `cf6b486`, workspace `b587d557`. The implementer and an independent reviewer each ran the full pipeline before and after, and got the same result: 372 files changed (31 statblocks, 6 formats, 2 folders), only `movement` lines removed, same 3,097 SCC codes. Go tests: 1,197 pass, 0 fail.
