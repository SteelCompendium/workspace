# SC-771 decisions ledger

Worktree `/home/scott/code/steelCompendium/worktrees/sc771-rivals-summon-label`, branch `sc771-rivals-summon-label` in every submodule. Bases: steel-etl 52926cb, workspace cae85d5b.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is saved as a patch here and held for him.
- No comments on the ticket as of 2026-12-24.

## Findings (owner, from the code and the committed v2 docs)

- `statblockKindNoun` (`steel-etl/internal/site/statblock_page.go:243`) returns "Summon" when the code's type path contains `summoner` or `rival`. The `rival` test has been there since f23abb0. The existing test has no rival case.
- 32 rivals: 7 per echelon in the Monsters book (`mcdm.monsters.v1/monster.rival.<ech>.statblock/…`) and the Rival Summoner, 1 per echelon, in the Summoner book (`mcdm.summoner.v1/monster.rival.<ech>.statblock/…`). Neither type path contains `summoner`.
- The Rival Summoner's 14 minions are `mcdm.summoner.v1/monster.rival.<ech>.summoner.minion.statblock/…`. They match `summoner`, so they stay "Summon" without the `rival` test.
- DESIGN.md: the label is the kind-noun, "the '…is a ___' phrase, specialized per family — Monster/Companion/…".
- The DSE plugin has a port of this function with the same rule (`src/elements/statblock/view.ts`), and a unit test that expects "Summon" for a rival.

## Owner rulings

- R1: rivals are labelled "Monster". The specialised labels (Companion, Retainer, Summon) mark creatures on a hero's or summoner's side; everything else the Director runs with an EV is "Monster", including other groups of people such as Humans. "Rival" was rejected because the name ("Rival Fury") and the keyword line ("Humanoid, Rival") already say it, so the label would repeat it a third time.
- R2: the fix is to remove the `rival` test, not to add a case.
- R3: the Rival Summoner's minions, the player Summoner's minions and champions, and the Devil Detective's summons keep "Summon".
- R4: no v2 source change, no data or SCC change.
- R5: the plugin's copy is out of scope here (different repo and release). It gets a GitHub issue, per the workspace routing table.

## Progress
- 2026-12-24: ticket set to Awaiting. Round 1 implementer dispatched (sc771-brief-r1.md).
- 2026-12-24: plugin copy FILED as https://github.com/SteelCompendium/draw-steel-elements/issues/360 (R5).
- 2026-12-24 (dispatcher): SC-768 landed, steel-etl main is 478caf4 and workspace main is past 869c9f3a. Rebase before land-ready. New bases replace the ones at the top of this file.
- 2026-12-24 (dispatcher): SC-762 landed, steel-etl main is 3c507f1 and workspace main is past 8726c4cc. This replaces 478caf4 as the base to rebase onto before land-ready.
- 2026-12-24: round 1 done. steel-etl f610556 on 3c507f1, superproject a9eda411 on 9b9da243. Docs diff (both builds on 478caf4): 39 files, 128 labels, all Summon to Monster. Owner viewed both screenshots and both commits: fine.
- CORRECTION to R3: the Devil Detective's 3 summons (Gorrre, Razor, Violent) do not read "Summon" today. They read "Retainer", because the `retainer` test runs before `summoner` and their type path is `monster.retainer.summoner.minion.statblock`. Checked by the owner in the code and the sources (the detective's ability is "Summon Gorrres").
- R6: FOLDED into this ticket. Test `summoner` before `retainer`, so those 3 read "Summon". Same function, same kind of wrong label, one moved case. The Devil Detective itself (`monster.retainer.statblock`) stays "Retainer".
- 2026-12-24 (dispatcher): SC-764 landed, steel-etl main is fa4403b and workspace main is past 0c21888e. This replaces 3c507f1 as the base to rebase onto before land-ready. Round 2 (R6) is running.
- 2026-12-24: round 2 done (R6). steel-etl cca7717 on fa4403b, superproject ae31c021 on 41fa2ad6. Docs diff on 3c507f1: 44 files, 128 Summon to Monster, 15 Retainer to Summon, data identical. Owner fast-forwarded the worktree's draw-steel-elements to main's pin ceb80e08 so that the landing does not revert it.
- 2026-12-24: independent review dispatched on fa4403b (sc771-brief-review.md).
- 2026-12-24: independent review of cca7717 / ae31c021, base and branch both built on fa4403b: LAND, no findings. 44 files, 128 + 15 labels, data identical. Returned inline; evidence in `/tmp/claude-1000/s/281410877227/scratchpad/sc771-review-r1/`. Its brief correction: companion cards have no label, by design.
- R7: FOLDED. The Elementalist's summon, Source of Earth (`mcdm.heroes.v1/monster.summon.elementalist.statblock/source-of-earth`), reads "Monster" on its page and 3 cards. It is a summon by its own code and by R1, so it gets "Summon": match `monster.summon.` in the summoner case. Same function and same kind of wrong label.
- 2026-12-24: round 3 done (R7). steel-etl c5b4cd0 on fa4403b, superproject ae02155d on 41fa2ad6. 5 files, 5 labels Monster to Summon (the page and 4 cards, not 3 as R7 says; the fourth is in Read/heroes/classes.md). Scoped re-review sent to the reviewer.
- 2026-12-24: scoped re-review of c5b4cd0 / ae02155d: LAND, no findings. Whole ticket: 49 files; 128 Summon to Monster, 15 Retainer to Summon, 5 Monster to Summon.
- LAND-READY: steel-etl c5b4cd0 on fa4403b, superproject ae02155d on 41fa2ad6. No v2 change. Plugin copy is GitHub #360.
