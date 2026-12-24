# SC-766 decisions ledger

Worktree `/home/scott/code/steelCompendium/worktrees/sc766-rivals-summoner-minions`, branch `sc766-rivals-summoner-minions` in every submodule. Bases: steel-etl ec86f60, workspace 2bb00c85.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is saved as a patch here and held for him.
- No comments on the ticket as of 2026-12-24.

## Findings (owner, code and the committed v2 docs)

- `buildMonsterGroupContent` lists each echelon folder's own files in the group page's echelon sections and discards the echelon's subfolders (`ef, _ := listDirChildren(...)`).
- The only subfolder inside any echelon folder is `summoner/`, in all four rival echelons. It holds `minion/`, with 3, 3, 4 and 4 statblocks (14 pages). Demon, undead and war-dog echelons have none.
- The echelon's own page goes through the same function as a group's own folder, so it already shows a "Summoner" folder card after its statblock cards.
- The function's comments and `docs/site-builder.md` say the echelon page and the group page's echelon section show the same cards. Today that is false for rivals.

## Owner rulings

- R1: show the same "Summoner" folder card in each echelon section, after that echelon's statblock cards. Reasons: it is what the echelon pages show and what the code says the two should share, and folder cards are how the site lists a subfolder everywhere else. Rejected: the minion cards themselves. They would put 14 more cards on the Rivals page beside the rivals with nothing saying whose minions they are, and the echelon pages would then differ or need changing too.
- R2: fix it generally. One helper writes a folder's cards (featureblocks, statblocks, subfolder folder cards) for both the group's own folder and each echelon, so the two cannot drift again. No rival or summoner special case.
- R3: the echelon pages, the `summoner/` pages and the folder card's look, title and count do not change.
- R4: no v2 source change is needed.

## Progress
- 2026-12-24: round 1 done. steel-etl 52926cb on ec86f60, superproject d751b8ef on 2bb00c85. Independent review dispatched (sc766-brief-review.md).
- 2026-12-24: owner viewed the screenshot and both diffs: fine. Seen there: all 32 rivals are labelled "Summon" (`statblockKindNoun`, since f23abb0). FILED as SC-771, out of scope here.
- 2026-12-24: independent review of 52926cb / d751b8ef: LAND, no findings, 2 optional nits. Report returned inline; evidence in `/tmp/claude-1000/s/281410877227/scratchpad/sc766-review-r1/`. Its own check: all 16 echelon sections match their echelon page, same cards, same order, same targets.
- Nit N1 (`isBestiaryEchelonDir` comment does not mention subfolder cards): DROPPED. Incomplete, not false; the function that writes the cards documents all three kinds.
- Nit N2 (older site-builder.md wording on the Devil Detective): DROPPED. Predates this change, no reader effect.
- LAND-READY: steel-etl 52926cb on ec86f60, superproject d751b8ef on 2bb00c85. No v2 change. SC-771 filed.
