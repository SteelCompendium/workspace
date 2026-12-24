# SC-757 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc757-domain-feature-card-text (branch sc757-domain-feature-card-text, all submodules)
Base: steel-etl main 1101c28, superproject main fc66c4d2 (2026-12-24)

## Ticket text (2026-12-24, no comments)
"On the site's Browse listings, the card for a "Domain Feature" shows a line of text that belongs to one of the features
nested inside it, not the Domain Feature's own first sentence. [Conduit levels 1, 4, 7.] The Censor's cards do the same.
Expected: the feature's own text, "Choose one of your domains. You gain a domain feature for that domain…"."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: a v2 change must be flagged in the land-ready report.

## Findings (owner, 2026-12-24; measured on the main checkout's v2 pages, built by steel-etl cb2f05c, so slightly old)
- Cause: `traitFlavorFromHTML` (steel-etl internal/site/feature_index.go:602) searches the whole page, nested features
  included, first for an italic flavor paragraph, then for a "You have the following ability" lead-in, then for the first
  paragraph. A nested lead-in or flavor line therefore wins over the feature's own opening paragraph.
- Not only domain features: 61 of 966 trait/feature cards show nested text (also "2nd-Level Order Ability", "Censor
  Abilities", "Piety", "Dragon Knight Traits", ...). All nine classes, Summoner and Beastheart.
- Ten more cards show the wrong paragraph of their OWN text, because a later lead-in beats the opening paragraph: Night
  Watch shows "Additionally, you have the following ability."; Field Arsenal shows "For example, if you take ...".
- One feature has no text of its own, only nested parts: Beasthearts and Magic Treasure.
- Eight cards have no text at all although the feature has an opening sentence, because the page is composed of embedded
  cards and its own text is still markdown when the listing is built: summoner level-5/5th-level-circle-feature, level-5 and
  level-2/new-portfolio-minion, level-8/portfolio-champion, level-2/summoners-dominion, level-1/portfolio; elementalist
  level-8/8th-level-specialization-feature, level-8/summon-source-of-earth.
- The same function feeds the Search & Filter data on the feature/ landing, so both are fixed together.
- No v2 hand-authored source is involved.

## Owner rulings (2026-12-24)
- R1 A trait/feature card shows the first paragraph of the feature's OWN text (what stands above its nested features), in
  document order. A lead-in or italic line wins only when it is that first paragraph.
- R2 A feature with no text of its own keeps today's text (the first nested text), rather than an empty card.
- R3 FOLD: the eight cards with no text show the opening sentence of their page, as plain text.
- R4 Ability cards, the "N options" / "Grants the X" line, the leaf pages, and the data repos do not change.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Follow-ups
(none yet)

## Rebase (2026-12-24, dispatcher course correction)
- SC-755 landed: steel-etl main f1db0fd (scripts/, docs/linking-guide.md, README.md only), workspace main past d9291b4b.
  Rebase both repos onto these before land-ready. Sent to the running implementer: rebase after the commits, before the
  final gates, so the reviewer sees the rebased branch. Review diff bases become f1db0fd and the new workspace main.

## Round 1 result (2026-12-24)
- Implementer done and rebased: steel-etl c941640 on f1db0fd, superproject 1d6a0172 on 8445a3d7 (CHANGELOG only). 78 cards
  changed (61 nested, 9 later own paragraph, 8 empty); data/ identical; tests 8/8; 0 WARN. The finding's "ten more" is nine;
  the implementer infers the tenth is companion-rules.
- Owner read the diff and the first columns (path, category, old text) of the before/after table.
- R5 FOLD (amends R4 for one line): the `<u>` tag the implementer strips in code comes from one source line, Beastheart
  1247 "See the <u>Kits</u> chapter of Draw Steel: Heroes", and shows as a literal tag on four site pages and in the data.
  Fix the source instead: `[Kits](scc.v1:mcdm.heroes.v1/chapter/kits)` (the Heroes book links its chapter names this way),
  and remove `reUnderlineTag` and its test case from the code.
- Dropped: companion-rules card shows a later list item, and four Fury kit-bonuses cards are empty: their own text is only a
  list, unchanged from before. Screenshot skipped: a card's text line, no styling change.
- Fold result: the link to the Heroes Kits chapter gives a 404 on the site, because chapter links stay inside the source
  page's book; the implementer added cd1fd4d (build.go link routing) to make it work.
- ~~R5 link `[Kits](scc.v1:mcdm.heroes.v1/chapter/kits)`~~ superseded by R6: plain "Kits", and cd1fd4d is dropped. It
  would change link routing for the whole site, with build-wide state, for one word; no other link needs it. No ticket: no
  page has the fault without this link.
- R6 done: steel-etl f08cdc4 + b7d1c85 on f1db0fd, superproject 35a11627 on 64eb73ce. 22 files differ from round 1's output,
  only by the removed tag. Reviewer (Opus) dispatched on these shas.

## Review r1 (2026-12-24, inline return): LAND, 5 Low
Reviewer rebuilt base and head and checked all 984 cards with its own script: 978 match the feature's own opening paragraph,
4 list-only cards stay empty, 2 have no own paragraph (unchanged). 78 changed cards, none worse.
- L1 (CHANGELOG does not say the `<u>` fix also changes data files) -> FOLD.
- L2, L3, L4 (code has more rules than needed, one untested; docs misstate the fallback) -> FOLD: two passes only, first
  paragraph with callouts and lists removed, then first paragraph of the whole card. Own text always stands before nested
  features, so R1 and R2 still hold. The reviewer measured the reduced versions: all 984 card texts identical.
- L5 (openingProse reads one line, not a paragraph; no page affected) -> FOLD the comment wording only.
- Reviewer re-checks the delta only.

## Resume after usage limit (2026-12-24 13:42)
- Checked: worktree clean, branches still at f08cdc4 + b7d1c85 / 35a11627. None of the fix round had been done.
- SC-761 landed: steel-etl main 8235c7b (kit parsing, internal/site kit pages and cards.go), workspace main 31fe3717. The
  base output changed, so the fix round needs a new base build. Fix round re-sent to the implementer with the rebase first.
- Fix round done: steel-etl 04a46a5 + 979d3d0 on 8235c7b, superproject ad507507 on 2f5e46de. 78 cards, table unchanged;
  data 18 files, v2/docs 60 files against a fresh base build. Scoped re-review of the delta sent to the reviewer.

## Re-review r2 (2026-12-24, inline return): LAND, 1 Low
Own base and head builds: 984 cards, 978 match, 78 changed, nothing else moved.
- N1 (no test covers the whole-card fallback) -> FOLD: the reviewer's one test case, added as given. Test only; the owner
  reads the diff, no further review round.
- N1 folded; owner read the diff (3 test lines). Ticket comment posted; state stays Awaiting until landing.

LAND-READY 2026-12-24 at steel-etl d677241 (40094bc, d677241; base main 8235c7b, fast-forward) and superproject ad507507
(CHANGELOG.md; base main 2f5e46de, fast-forward). No v2 change. Pointer bump for steel-etl left to landing.
