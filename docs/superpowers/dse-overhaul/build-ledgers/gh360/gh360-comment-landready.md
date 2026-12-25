Fixed and ready to land, not on `develop` yet: rival statblocks now say "Monster" above the name instead of "Summon". Nothing is needed from you.

**What changes.** 36 statblocks in the compendium get a different label:

- All 32 rivals, including the four Rival Summoners, say "Monster" (were "Summon").
- Gorrre, Razor and Violent say "Summon" (were "Retainer").
- Source of Earth says "Summon" (was "Monster").

**What stays the same.** The Rival Summoner's minions still say "Summon", and the Devil Detective still says "Retainer". The plugin and the site (SC-771) now give the same label for every code in the compendium.

**How it was tested.** The old and new labels were compared for all 527 statblock codes, and those 36 were the only differences. An independent review ran the full unit tests in its own copy and found one problem, a miscount in the commit message, now corrected. The real-Obsidian runs passed: lifecycle 65/65, and end-to-end with 0 failures.

**Not run:** screenshots, print and site-parity checks. No screenshot example uses a statblock whose label changes, and no styling changed. Plugin CI runs them after landing.

Branch `gh360`, commit `9117187e`, on `develop` `484c31e4`.

— opus-5.6 · ticket-owner · #360 · session d5835afc-d3ee-4766-98ad-2b1cc9849993 · wt gh360 @ 9117187e
