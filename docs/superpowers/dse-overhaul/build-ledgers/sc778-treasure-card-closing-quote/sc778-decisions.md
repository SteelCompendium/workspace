# SC-778 decisions ledger

Ticket: four treasure cards lose the closing quote mark at the end of their description. Follow-up from the SC-775 review. Worktree `/home/scott/code/steelCompendium/worktrees/sc778-treasure-card-closing-quote`, branch `sc778-treasure-card-closing-quote` in every submodule. Bases: steel-etl 13c65d5, workspace 687bae91.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site: a v2 change is saved as a patch in this folder and flagged.
- No comments on the ticket as of 2026-12-24.

## Facts (owner, read at 13c65d5, scan of a full site build)

- `parseFrontmatterField` (`internal/site/build.go`) runs `strings.Trim(val, "\"'")` on the raw line. It removes quote marks that belong to the text, leaves `''` doubled and leaves `\U0001D160` undecoded.
- No page has a block scalar (`|` or `>`) in its frontmatter.
- Top-level fields the trim reads wrongly on the site's own pages: `flavor` 25 pages, `name` 5, `benefit` 5, `effect` 3, `tier1` to `tier3` 4, `drawback` 1. List items in `features` and `effects` have the same shape.
- The ticket's count of four covers treasure cards only. About 20 class abilities have a spoken flavor line that the book prints in quote marks, for example "I know what you fear." (Terror Manifest). Their data keeps the marks; the ability page and the cards drop them. No CSS adds quote marks.
- Five ability names are printed in quote marks in the book and kept so in the data: "Strike Now!", "Thunder Mother", "Ballad of the Beast", "Never-Ending Hero", "Fire Up the Night". The site shows them without.
- The same trim is in `parseFrontmatterList` (`cards.go`) and twice in `bestiary_cards.go`. Many callers also wrap the result in `unquote()`, which would strip a real pair again.
- `yamlScalar` (`build.go`) escapes `"` but not a backslash.

## Owner rulings

- R1: a quoted value is decoded as YAML, in one shared helper used by the field reader, the list reader and the two trims in `bestiary_cards.go`. An unquoted value is returned as it is.
- R2: `unquote()` around a value that is now decoded is removed, since it would strip quote marks that belong to the text.
- R3: text fields then show what the book prints, so the spoken flavor lines of the abilities get their quote marks back on pages and cards. Same fault, same fix.
- R4: the five quoted ability NAMES keep showing without quote marks, everywhere they do today (headings, page titles, menus, cards, tables, search). The ticket does not ask for that change, and it would move them to the front of name-sorted lists and alter search titles. One small helper for reading a display name, not a special case per caller.
- R5: no v2 change is expected.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc778-r1-implementer-brief.md.
- 2026-12-24: round 1 done, steel-etl 6dce8a8 on 13c65d5, superproject a134b696 on 687bae91. The author reports: data identical, 39 docs lines in 32 files changed and all explained, search index 9,895 entries on both sides, all gates pass, bench 98.4%.
- Correction to the facts: 13 abilities regain surrounding quote marks and Choreography its closing one (not "about 20"). Four Complications cards change too.
- Follow-up `combineFrontmatterName` writes a name unquoted: DROPPED unless the review shows a live case; no name holds `": "`.
- Independent review dispatched on this tip, brief sc778-r1-reviewer-brief.md.
- Owner read the diff and looked at the Color Cloak cards: all three end with the closing mark. One text fault to fix with the review findings: the CHANGELOG bullet says all four cards ended in `meaning "ice.`; only the blue cloak did (red "fire.", yellow "lightning.", the bracer its own text).
- workspace main has moved to a42ade24 (draw-steel-elements only). steel-etl main is still 13c65d5. Rebase the superproject in the fix round, after the review, not under the reviewer.

## Rulings on the review findings (2026-12-24)

Independent review of 6dce8a8 / a134b696: verdict fix first (returned inline). The reviewer built base and tip itself: data identical, 32 docs files changed and all of them right, 0 broken links, 0 YAML mismatches over all pages, all gates pass, bench 98.4%.

- F1 (Medium, no live case): `scalarValue` drops text after a closing quote mark, because `yaml.Unmarshal` reads only the first value. Reached by book headings through `synthAbilityFM`. FIX NOW, decoding as a mapping value, with tests.
- F2 (Low): the CHANGELOG sentence on the four cards. FIX NOW.
- Note on `splitInlineList` having no live input: KEEP, the brief asked for it and it is tested.
- `combineFrontmatterName` follow-up: DROPPED, no live case (reviewer agrees).
- Round 2 sent to the implementer, with a rebase of the superproject onto its current main. The scoped re-review goes to the round 1 reviewer, who wrote none of it.
- 2026-12-24 (dispatcher): SC-777 landed. New bases: steel-etl 4795fde, workspace main past 9656ed9b. These supersede 13c65d5 / 687bae91. The implementer was told to rebase on both in round 2.

## Round 2

- 2026-12-24: done. steel-etl 46e96c2 on 4795fde (16c386f round 1 rebased, 46e96c2 F1 fix), superproject 26f17edd on 18e3b6a4. The author reports the same 39 lines in 32 files, data identical, all gates pass, bench 98.4%. Scoped re-review sent to the round 1 reviewer.
- 2026-12-24: re-review of round 2 passed, verdict land, no findings (returned inline). The reviewer rebuilt base and tip itself.
- LAND-READY: steel-etl 46e96c2 on 4795fde, superproject 26f17edd on 18e3b6a4. No v2 change, no patch. Ticket comment: sc778-comment-1.md. State stays Awaiting until landing.
