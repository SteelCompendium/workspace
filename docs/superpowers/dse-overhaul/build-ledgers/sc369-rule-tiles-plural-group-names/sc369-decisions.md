# SC-369 decisions ledger

Ticket: on the site, a rule's tile names its group in the plural for three groups: Monsters (9 rules), Treasures (5), Negotiations (7). One rule about treasure reads "Treasures".

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc369-rule-tiles-plural-group-names`, branch `sc369-rule-tiles-plural-group-names` in every submodule. Bases: steel-etl 02fc1e6, workspace c92cc433.

## Scott

- 2026-09-25 (on SC-272, quoted in the ticket): "I think it should be singular. Go ahead and make that change and file the ticket for steel-etl"
- Ticket's fix direction (not a quote): "have the rule tile's group label use a plain humanized directory name (Monster, Treasure, Negotiation) instead of `typeTitles`. Leave the landing-page titles plural."
- 2026-12-25 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes sensible calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-25.
- SC-803 is in flight in steel-etl at the same time. Whichever lands later rebases.

## Facts (owner read the code at the base)

- `ruleCard` (steel-etl `internal/site/cards.go`, line 687) labels the tile with `dirToTitle(groupDir)`. `dirToTitle` (`build.go`, line 1747) looks in `typeTitles` first, and only then title-cases the directory name. `ruleCard` has one caller, `cardFor`.
- The site has 16 rule groups. Only `monster`, `negotiation` and `treasure` are keys of `typeTitles`, so only those three labels change. The other 13 labels are the title-cased directory name already.
- `fileToTitle` (`build.go`) already title-cases a name without looking in `typeTitles`.
- The default case of `cardFor` (condition, skill, movement) uses `titleCase(t)`, already singular.
- The DSE plugin title-cases the same segment (`humanizeRuleGroup` in `displayFamily.ts`), so the two will agree.

## Owner rulings

- R1: change the label in `ruleCard` only. `typeTitles`, `dirToTitle` and every page title, folder card and nav title stay plural.

## Progress

- 2026-12-25: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc369-r1-implementer-brief.md.
- 2026-12-25: round 1 done, steel-etl 0fbb043 on 02fc1e6, superproject b051074c on c92cc433. The author reports: 22 tile labels change and nothing else on the site; 8/8 test packages. 22, not the ticket's 21: Treasure has 6 rules since SC-772 gave Imbue Weapon its own page. `ruleCard` now uses `fileToTitle`. An existing test (`TestBuildCardsContent_RuleGroupNameCollision`) had expected "Treasures" and was changed.
- Follow-ups ruled: the wrong live address was an error in the brief (the site is under `/v2/`), DROP; `devbox run -c W/v2` rewriting `v2/devbox.lock`, DROP (restored, harmless).

## New base (2026-12-25, dispatcher)

- SC-803 landed: steel-etl origin/main 7142049, workspace origin/main 23ce40b1 (CHANGELOG touched). These replace 02fc1e6 / c92cc433. "Rebase both onto current origin/main and re-run gates before reporting land-ready."
- R2: rebase first, then review the rebased tip once.
- 2026-12-25: round 2 done, steel-etl df253f3 on 7142049, superproject aab08498 on 23ce40b1. Same 22 label lines, 8/8 test packages. Owner looked at both screenshots: only the labels differ, page title and nav stay plural.
- Independent review dispatched on this tip, brief sc369-r1-reviewer-brief.md.
- 2026-12-25: independent review of df253f3 / aab08498: LAND, no findings on this change. The reviewer rebuilt base and tip; same 22 lines; the tests fail without the fix.
- R3 (reviewer F1, older: `klassFromDir`, feature_index.go:296, labels the one ability under `feature/ability/treasure/`, Dragon's Fire, "Treasures"): DROP, no ticket. One label on one ability, outside a ruling about rules. Mentioned on the ticket so Scott can ask for it.
- LAND-READY: steel-etl df253f3 (1 commit on 7142049), superproject aab08498 (1 commit on 23ce40b1). No v2 change, no patch. Ticket comment: sc369-comment-1.md. Ticket left on Awaiting for the landing.
