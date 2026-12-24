# SC-751 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc751-roll-line-effect-text (branch sc751-roll-line-effect-text, all submodules)
Base: steel-etl main 8402de0, superproject main 0c45e316 (2026-12-24)

## Ticket text (filed 2026-12-24 from SC-749)
"Two retainer abilities have their roll in the wrong field in the published JSON: Laser Lancet (time-raider-mind-healer) and
Flashing Fangs (vampire-rebel). The first effect reads `effect: "**2d10 + highest characteristic:**"` with the three tiers and no `roll`."
"Fix: also accept a bold `2d10 + …:` header there. These are the only two such lines in the Monsters book. Check how both ability
cards look on the site after the change."

## Session note from Scott (2026-12-24, via dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. A push to v2 main auto-deploys the site, so flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- The source lines are `**2d10 + highest characteristic:**` (Monsters.md 28854, 29144). No other book has such a line.
- Two separate parsers read it. Data: `sbPowerRollRe`, steel-etl/internal/content/statblock_parse.go:117, used at 455. Site card:
  `prHeadRe` (internal/site/ability_cards.go:120), used by the statblock feature parser at internal/site/statblock_page.go:488.
  The site parser has the same gap, so a data-only fix leaves the cards wrong.
- Three Summoner retainer abilities already publish `"roll": "2d10 + highest characteristic"` (e.g. Diabolic Probe,
  devil-detective), from dice in the title. The site shows those as "Power Roll" + "2d10 + highest characteristic".
- The SDK's sc-md reader already accepts a roll line containing "2d10". No SDK change needed.

## Owner rulings (2026-12-24)
- R1 `roll` is the header text without bold and final colon: "2d10 + highest characteristic". Not rewritten to "Power Roll + …":
  the book's text is kept, and it equals the value the three Summoner abilities already publish.
- R2 Fix the site's statblock parser too. The card head should be the same as Diabolic Probe's.
- R3 Only the statblock parsers change. The hero-ability and featureblock parsers have no such line in any book.
- R4 The header must be the whole line: bold, `NdN + …`, colon inside the bold. Dice inside prose must not match.

## Base moved (dispatcher, 2026-12-24)
SC-705 landed: steel-etl main 8402de0 -> fe61e56 (Heroes source link edits, link lint in gen/validate, scripts/link_apply.py, linking
guide), and workspace CHANGELOG.md + docs/scc-log.md. "Rebase onto steel-etl fe61e56 before reporting land-ready."
- R5 The implementer finishes its BEFORE/AFTER comparison on 8402de0 (both sides on one base), then rebases steel-etl and the
  superproject and reruns the gates. The reviewer compares against fe61e56.

## Round 1 result (2026-12-24)
Implementer: steel-etl e9b8770 on fe61e56; superproject 3dee12ae (CHANGELOG.md only). Owner looked at the after screenshots of both cards: OK.
Follow-up rulings:
- A header line with no tier list after it is dropped: DROP. Already so for "Power Roll + N", and no book has such a line.
- Committed v2 docs/ differ from a fresh generation: DROP. The landed changes since the last deploy explain it, and a deploy regenerates.

## Review r1 (2026-12-24): APPROVE, no HIGH or MEDIUM, 2 LOW, 4 INFO (reviewer returned it inline; no report file)
Regenerated on fe61e56 vs e9b8770: 16 data files and 3 site pages differ, all from the two abilities; 3097 SCC codes identical;
retainer pages byte-identical to the ones in the screenshots. 8/8 test packages. Both halves of the fix are covered by failing tests when removed.
Rulings:
- LOW-1 (header with no tiers is dropped; the corpus test would not notice): FOLD the test, in the fix round. Behaviour unchanged.
- LOW-2 (no test for text before the bold): FOLD.
- INFO-1 (parsers differ without blank lines around the header, as they already do for Power Roll): FOLD the comment wording only.
- INFO-2 (docs say "two forms", "a few"): FOLD.
- INFO-3, INFO-4: DROP, nothing to fix.

## Round 2 and re-review (2026-12-24): APPROVE at steel-etl 6ffde40
Tests, one comment, docs only. 8/8 test packages. Two INFO findings about the corpus count test (a possible false failure for a dice-title
ability with a dice header; a possible false pass with contrived text): DROP. No book has either, and the first fails loudly.
LAND-READY: steel-etl 6ffde40 (2 commits on fe61e56), superproject 3dee12ae (CHANGELOG.md; steel-etl pointer left unstaged).
No v2, data-sdk-npm or DSE commit.
