# SC-765 decisions ledger

Worktree `/home/scott/code/steelCompendium/worktrees/sc765-rival-malice-card`, branch `sc765-rival-malice-card` in every submodule. Bases: steel-etl d677241, workspace bcd7645b.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is held for him.
- No comments on the ticket as of 2026-12-24.

## Findings (owner, on the main checkout's v2 docs)

- Four groups have echelon folders: rival, war-dog, undead, demon. Only rival has a file in its own folder (`rival-malice-level-1-malice-features.md`). No group has a non-echelon subfolder beside its echelons.
- `buildMonsterGroupContent` returns early when the group has echelons, so the group's own files (`files`) and other subfolders (`other`) are never listed.
- In the book, Rival Malice comes after the group intro and before `### Rivals-1st Echelon`.
- SC-345 (branch sc345-search-echelon-lore, about to land) edits the same function: the echelon heading line and `mergeGroupLanding`, which inserts each echelon's prose under its `## Nth Echelon` heading. Cards placed before the first echelon heading are compatible with it.

## Owner rulings

- R1: the Malice card goes above `## 1st Echelon`, after the group text, with no heading of its own. That is the book's order and is how groups without echelons show it.
- R2: fix it generally. The group's own featureblocks, statblocks and non-echelon subfolders are listed for every group, then the echelon sections. Do it by dropping the separate echelon return path, not by a rival special case.
- R3: the echelon pages (`monster/<group>/<echelon>/`) do not change.
- R4: no v2 source change is needed.
- 2026-12-24: the Rivals page's echelon sections also omit the Rival Summoner's minions (`<echelon>/summoner/minion/`). FILED as SC-766, out of scope here: how to show them is a design choice.
- 2026-12-24 (dispatcher): SC-345 LANDED. steel-etl main is 0c6b329, workspace main past 9032373a. This branch must be rebased onto both before land-ready. The brief's step 5 (compatibility with the SC-345 branch) becomes that rebase, and the BEFORE build must be of 0c6b329.
- 2026-12-24: round 1 done. steel-etl ec86f60 on 0c6b329, superproject ce8461cc on fd06a2b4. Independent review dispatched (sc765-brief-review.md).
- Ruling on the implementer's follow-up (sidebar says "Rival", page title "Rivals"): DROPPED. Sidebar titles come from the SCC folder names for every group; not part of this ticket and no reader is blocked.
- 2026-12-24: independent review of ec86f60 / ce8461cc: LAND, no findings against the change. Report returned inline; evidence in `/tmp/claude-1000/s/281410877227/scratchpad/sc765-review-r1/`. Its own check: every own-folder leaf page of all 83 bestiary group folders is linked exactly once on the branch.
- Review note 1 (15 broken links on the Beastheart companion preview cards, older than this change; owner confirmed the paths): FILED as SC-768.
- Review note 2 (v2 pin one commit behind v2 main): DROPPED. Not caused by this change; the next deploy or pin bump picks it up.
- LAND-READY: steel-etl ec86f60 on 0c6b329, superproject ce8461cc on fd06a2b4. No v2 change. SC-766 and SC-768 filed.
