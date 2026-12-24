# SC-762 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc762-feature-card-sidebars (branch sc762-feature-card-sidebars, all submodules)
Base: steel-etl main d677241, superproject main bcd7645b (2026-12-24)

## Ticket text (2026-12-24, no comments)
"On the site, four class feature cards show a sidebar from the book as one paragraph with literal `>` characters in it. On the
Fury's Ferocity page: "> **Where's My Maneuver?** > > Since most other classes get a bespoke maneuver…". It should be a separate
sidebar box or quote. Pages: `feature/fury/level-1/ferocity`, `feature/tactician/level-1/focus`,
`feature/troubadour/level-1/drama`, `feature/summoner/level-1/minions`, and the four class pages that embed these cards."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: a v2 source change is saved as a patch here and held for Scott.

## Findings (owner, 2026-12-24)
- Cause confirmed: steel-etl internal/site/trait_cards.go. `isCalloutBlock` recognises a blockquote only when it stands under a
  `<!-- @type: callout | @owner: … -->` comment. These four sidebars have no comment, so `classifyTraitBlock` calls them "text"
  and the lines are joined with their `>` marks.
- The box already exists: `renderTraitCallout` writes `<aside class="sc-callout">`, styled in v2's steel-traits.css and live
  today on summoner Essence, Formation and the class page. No v2 source change is needed.
- In the built v2 pages of the main checkout, `<p>&gt; ` occurs in Browse on exactly the 8 pages the ticket names.

## Owner rulings (2026-12-24)
- R1 In a trait/feature card, a block whose every non-empty line starts with `>` is a sidebar and renders through
  `renderTraitCallout`, the same box as the tagged ones. ~~A first line that is only bold text is its title.~~
  superseded by review L2: an opening PARAGRAPH that is only bold text is its title (every quote in the four books has the
  blank `>` line after the title).
- R2 No book source change. An untagged blockquote behaves like `@owner: self`: it always shows. The four are about their own
  feature, so nothing is stripped, and tagging them would only add comments.
- R3 The data repos do not change; card preview texts (SC-757) do not change.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Rebase (2026-12-24, dispatcher course correction)
- SC-345 landed: steel-etl main 0c6b329, workspace main past 9032373a. Rebase both before land-ready; output diff base becomes
  0c6b329. Sent to the running implementer, so the reviewer sees the rebased branch.

- SC-765 landed: steel-etl main ec86f60, workspace main past fa395749. Replaces 0c6b329 / fd06a2b4 as rebase target and
  output diff base. Sent to the implementer during the fix round; the review runs on the rebased branch.

- SC-766 landed: steel-etl main 52926cb, workspace main past a2d476d6. The review was already running on ec86f60 / 2bb00c85, so
  the branch is NOT rebased under it. The rebase onto 52926cb, with gates and an output diff, follows the review (together with
  any fix round) and comes before land-ready.

- SC-768 landed: steel-etl main 478caf4, workspace main past 869c9f3a. Replaces 52926cb as the target of the rebase that
  follows the review.

## Round 1 result (2026-12-24)
- steel-etl c6d24e7 on 0c6b329, superproject cec04c77 on fd06a2b4. 10 v2 pages changed: the 8 of the ticket plus
  Read/heroes/classes.md and Read/summoner/the-summoner-class.md. Data and registry identical. No quote mark is left at a
  paragraph start (12 before). Owner read the diff and looked at the Ferocity and Focus shots.
- R4 FOLD: a box title with a link in it shows a double gap beside the link (Focus, Drama), because `.sc-callout__title` is a
  flex row with a gap. The title text goes into one `<span>` in `renderTraitCallout`. The three tagged boxes (Essence,
  Formation, Summoner class) get the same span and look the same.
- Dropped: gofmt lists three files this ticket does not touch; formatting only.

## Fix round result (2026-12-24)
- R4 done and rebased: steel-etl 19cd5aa + 67fbac6 on ec86f60, superproject 4c505c0d on 2bb00c85. 12 v2 pages differ from a
  fresh ec86f60 build (the 10, plus title span only on summoner Essence and Formation). Data and registry identical. Owner
  read the diff and looked at the new Focus shot. Reviewer (Opus) dispatched on these shas.

## Review r1 (2026-12-24, sc762-review-r1-report.md): LAND, 3 Low
Own base and head builds: 12 new boxes, the 4 sidebars on 3 pages each, nothing else in the four books is caught; text equals the
book word for word; all links resolve; data and registry identical.
- L1 (no test for "every line starts with `>`") -> FOLD: the reviewer's one test case. Test only.
- L2 (R1's wording) -> corrected above, no code change.
- L3 (CHANGELOG leaves out the Books chapters) -> FOLD: a few words.
- A test case and a few changelog words: the owner reads the diff, no further review round.
- The rebase onto 478caf4 goes with this round.

## Follow-ups
(none)

LAND-READY 2026-12-24 at steel-etl 3c507f1 (f721a1e, d698455, 3c507f1; base main 478caf4, fast-forward) and superproject
3b18ddaa (CHANGELOG.md; base main f9e706a7, fast-forward). Owner read the final diff. No v2 change, no patch to hold. Pointer
bump for steel-etl left to landing. Ticket comment posted; state stays Awaiting until landing.
