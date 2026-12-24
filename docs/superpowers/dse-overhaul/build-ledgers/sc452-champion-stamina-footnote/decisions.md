# SC-452 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc452-champion-stamina-footnote (branch sc452-champion-stamina-footnote in every submodule)
Repos touched: steel-etl (code, tests), superproject (CHANGELOG.md). NO v2 change.
Base: steel-etl fe61e56 (= origin/main 2026-12-24).

## Ticket ask (verbatim, SC-452 description, no comments on the ticket)
"All 4 summoner champion statblocks in data-unified have `flavor: 'Stamina: Your maximum Stamina'`. That is the book's stamina footnote
(`steel-etl/input/summoner/Draw Steel Summoner.md:2766`), captured by the parser as flavor text. The statblock's own `stamina` field is `SPECIAL`."
"Fix in the steel-etl summoner parser: do not take the footnote as flavor. Consider whether the footnote text belongs on the stamina field instead."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy. Any push to v2 main auto-deploys: flag it.
Another steel-etl effort runs concurrently (sc751-roll-line-effect-text).

## Facts measured by owner (2026-12-24)
- Source shape: grid cell `**SPECIAL**<br>Stamina`, then after the grid a plain line `Stamina: Your maximum Stamina`. Source lines 2766, 2837,
  2904, 2975. No other book has a plain `<stat label>:` line, and SPECIAL occurs in no other statblock grid cell.
- The 4: demon-lords-aspect, dragons-portent, celestial-attendant, avatar-of-death (monster/champion/summoner/*/statblock/).
- Cause: ParseStatblockFields (internal/content/statblock_parse.go, "Flavor:" block) calls firstFlavorParagraph(body), which takes the
  first prose line anywhere in the body, including after the grid.
- The site card prints the flavor line above the stats and `SPECIAL` in the Stamina cell. Removing only the flavor would leave the card
  with an unexplained SPECIAL.
- DSE plugin (src/model/StatblockStamina.ts readStatblockStamina): any non-numeric stamina is text, quoted as written. It has no
  special case for the word SPECIAL, so a new text value is safe. Precedent: beastheart companions publish `= yours`.
- SDK schema: `stamina` is a free string; `flavor` is optional.

## Owner rulings (2026-12-24)
- YES, the footnote belongs on the stamina field: publish `stamina: "Your maximum Stamina"` (the footnote's words) in place of `SPECIAL`,
  and no `flavor` key on these 4.
- Rule is narrow: a plain line `<Label>: <text>` AFTER the stat grid, whose Label is a stat cell of that same grid holding `SPECIAL`, is that
  cell's footnote. Its text becomes the cell's value and the line is never flavor. No hard-coded names, not Stamina-only.
  A SPECIAL cell with no footnote stays SPECIAL. Prose that only looks like `Label:` while the cell is not SPECIAL is left alone.
- The markdown BODY of the md/md-linked formats stays book-faithful (SPECIAL in the grid plus the footnote line). Only fields change.
  The book source is not edited.
- Site card: the value already ends in its own label, so the cell prints `Your maximum` over the label `Stamina`, not
  `Your maximum Stamina` over `Stamina`. Done in steel-etl where the defenses are built, not in v2 CSS. Judged on screenshots.
- No attribution trailers in commits (Scott's global CLAUDE.md overrides any harness default).
- Changelog bullet under `## Unreleased` in the WORKTREE superproject.

## Round 1 (2026-12-24)
- Implementer (Sonnet) done: steel-etl f87a0ea, superproject 1da224dc (CHANGELOG). Reported: 8 packages ok, 7 tests added, 61 output files
  changed (59 + 2 timestamps), only the 4 champions and pages containing them. Not yet independently verified.
- Follow-up "footnoted SPECIAL on an integer stat drops the key" -> DROPPED: the schema wants an integer there and no source does it.
- Follow-up "a long value widens its column in the stat row" -> DROPPED: no overflow, and SPECIAL already did it.
- Follow-up "committed v2 docs differ from a fresh build" -> DROPPED: expected, unreleased landings since the last deploy.
- Reviewer (Opus, different identity) dispatched.
- Dispatcher relay (2026-12-24): steel-etl main moved fe61e56 -> 6ffde40 (SC-751, internal/content + site-card parser; also CHANGELOG.md).
  Rebase required before land-ready. Ruling: the reviewer finishes on f87a0ea vs fe61e56 first (told to pin the base); then rebase together
  with any fixes, re-run gates and the output diff against 6ffde40, then a scoped re-check by the reviewer.
- Dispatcher relay (2026-12-24): steel-etl main moved again 6ffde40 -> 0a3984f (SC-418: Heroes links, 12 new Conduit codes, registry 3,109).
  ~~Rebase target 6ffde40~~ superseded by 0a3984f; workspace main past 77cd6d8f. Round 2 brief updated.

## Review r1 (2026-12-24, returned inline): LAND at f87a0ea vs fe61e56, no critical/high/medium
Reviewer rebuilt base and head: 8 packages ok, 1275 -> 1282 tests; 59 output files + 2 timestamps, all from the 4 champions; no SCC change;
1,894 site cards compared, 20 differ, all champions; 8 records schema-valid; all requested mutations fail a test; no overflow at 1280/768/390/320.
Owner rulings:
- LOW-1 (footnoted SPECIAL on an integer stat drops the key) -> DROPPED: no book does it, schema wants an integer.
- LOW-2 (DSE plugin prints "Your maximum Stamina" over "Stamina") -> GitHub issue on draw-steel-elements (other repo). Out of scope here.
- INFO-3 (isFlavorProse guard untested) -> FOLD into r2.
- INFO-1, 2, 4 (wrapped, repeated, dash-only footnotes) -> DROPPED: no source does it.
- Round 2 (rebase onto 0a3984f + INFO-3 test) sent to the r1 implementer.
- Filed DSE GitHub #355 (DS Statblock, priority: low) for LOW-2; links #284, which quotes SPECIAL as the champions' value.

## Round 2 (2026-12-24)
- Rebased onto steel-etl 0a3984f: 39c2992 (was f87a0ea), new test 8bfe430. Superproject b22919ba (was 1da224dc) on 9374a0de.
  Reported: gates clean, same 61-file output diff as round 1. Scoped re-check goes to the r1 reviewer.
- Stale data-sdk-npm checkout in the worktree (0efdae5, main pins 8b14cf1 from SC-752): owner fast-forwarded it, no commit of ours there.
- Re-check r2 (2026-12-24): LAND, no new findings. 1285 -> 1293 tests, 0 failed; same 61 files; only the 4 champions' stamina and flavor moved;
  their rolls (SC-751) identical; registry 3,109 unchanged.
LAND-READY at steel-etl 8bfe430 (39c2992, 8bfe430; base main 0a3984f, fast-forward) and superproject b22919ba (CHANGELOG only; base 9374a0de).
steel-etl pointer bump left for landing. No v2 commit. data-sdk-npm in the worktree sits at main's pin 8b14cf1.
