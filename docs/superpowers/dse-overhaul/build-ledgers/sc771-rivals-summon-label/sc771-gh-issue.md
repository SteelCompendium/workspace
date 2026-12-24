In a `ds-statblock` block for a rival from the synced compendium (for example Rival Fury), the small label above the name says "Summon". Rivals are opponents, not summoned creatures. The label should say "Monster".

**Cause:** `statblockKindNoun` in `src/elements/statblock/view.ts` returns "Summon" for any SCC code whose type path contains `rival`. It was ported from the site's function of the same name, which had the same fault. The site's fix is Linear SC-771, and it also settled on "Monster".

**Fix:** remove the `rival` test. The Rival Summoner's minions have `summoner` in their code, so they still get "Summon". The unit test in `test/unit/model/statblockHeader.test.ts` that expects "Summon" for a rival needs to change too, ideally to real codes:

- `mcdm.monsters.v1/monster.rival.1st-echelon.statblock/rival-fury` gives "Monster"
- a code under `mcdm.summoner.v1/monster.rival.1st-echelon.summoner.minion.statblock/` gives "Summon"

**Also in this function:** the Devil Detective's summons (Gorrre, Razor, Violent) are labelled "Retainer", because the `retainer` test runs before the `summoner` test and their code is `mcdm.summoner.v1/monster.retainer.summoner.minion.statblock/…`. Test `summoner` first, so they get "Summon". The Devil Detective itself stays "Retainer".

The Elementalist's Source of Earth (`mcdm.heroes.v1/monster.summon.elementalist.statblock/source-of-earth`) is labelled "Monster" and should be "Summon". Its code has `monster.summon.` but not `summoner`.
