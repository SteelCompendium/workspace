# SC-761 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc761-stormwight-kit-bonus-dash (branch sc761-stormwight-kit-bonus-dash)
Base: steel-etl main 01c7be5, superproject main 76e1d315 (2026-12-24)

## Ticket text (2026-12-24, filed from SC-756; no comments)
"On the site, the kit pages of the four stormwight kits (Boren, Corven, Raden, Vuken) show a dash in all eight bonus boxes:
Stamina, Speed, Stability, Disengage, damage and distance. The Vuken page's Equipment box is also empty. The book does give the
bonuses. Vuken, for example, has +9 Stamina per echelon, +2 Speed, +2/+2/+2 melee damage and +1 Disengage. Likely cause, not
confirmed: [...] these four kits have their `##### Kit Bonuses` section annotated as a feature of its own [...] Equipment is a
feature shared by all four (`feature.fury.stormwight-kits/equipment`)."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: a fix that needs hand-authored v2 source stops at land-ready, flagged.

## Findings (owner, 2026-12-24)
- Cause confirmed: KitParser (internal/content/kit.go) reads only section.FullBodySource(), which skips annotated children. The
  four kits have `<!-- @type: feature -->` above `##### Kit Bonuses`; the other 21 kits do not.
- Equipment box is empty on all four, not only Vuken. The text exists once, under the feature-group "Stormwight Kits" >
  "Kit Features" > "Equipment" (book line ~10845).
- Second fault on the same four pages, same cause: kitSignatureMarker (internal/site/kit_page.go) takes the FIRST {data-scc}
  heading, assumed to be the only one. On these four that is "Aspect Benefits", so the page shows Aspect Benefits under the
  "Signature Ability" band, and the real signature ability (Vuken: Unbalancing Attack) plus Animal Form, Hybrid Form,
  Primordial Storm and Growing Ferocity are missing. The Browse kit tile uses the same function (cards.go:348).

## Owner rulings (2026-12-24)
- R1 Fix the parser, not the book. Removing the annotations would delete four published SCC codes
  (feature.fury.<kit>/kit-bonuses). No SCC code is added, removed or renamed.
- R2 A kit's bonuses are read from its body AND from its own direct annotated "Kit Bonuses" child. No other child is read: the
  animal and hybrid form bonuses are not kit bonuses.
- R3 Equipment: the kit's own first (body, then its own annotated "Equipment" child); if it has none and the kit sits in a
  feature-group, the group's shared "Equipment" feature. No copy of the text in the book source.
- R4 The kit `body`/`content` in the data formats stays as it is: the annotated sections are published as their own entries.
  Only frontmatter / JSON / YAML fields are filled.
- R5 Fold in the signature-ability fault. Page order: plate, the real signature ability card, then the kit's other feature
  cards in book order (Aspect Benefits, Animal Form, Hybrid Form, Primordial Storm, Growing Ferocity). Kit Bonuses is not
  repeated below: the plate's grid shows it. The tile shows the real signature ability.
- R6 ~~The other 21 kits: byte-identical output everywhere.~~ superseded by R8.
- R7 No hand-authored v2 change expected (existing CSS targets `.sc-kit + h3[data-scc]`, and the signature heading is an h3). If
  the render shows one is needed: stop and report.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Follow-ups
- Literal ">" sidebars in 4 feature cards -> SC-762 (Backlog, 2026-12-24).
- Kit tile breaks ability names mid-word -> SC-763 (Backlog, 2026-12-24), v2 CSS.
- No export template on kit pages -> already SC-298, nothing new.
- gofmt drift in 9 files: dropped, formatting only.

## Round 1 (2026-12-24)
- Ticket set to Awaiting. Implementer dispatched on sc761-brief-r1.md.
- Implementer done: steel-etl a36e9f2, 51d4ce6; superproject 63879482. 48 data files + 5 site files change, 8/8 tests, 0 WARN.
- Owner looked at the Vuken page and tile (dark) and read the code and docs diff: values right, layout right.
- R8 (amends R6) FOLD: Martial Artist and Pugilist have a dead "strikes" link in the Equipment box and raw link code on the tile.
  The fix is dropping the two stormwight-only guards. The other 19 kits stay byte-identical.
- R9 The heading above each feature card repeats the card title. Accepted: the Fury class page does the same everywhere.
- Fix round 1 dispatched to the implementer.
- Dispatcher (2026-12-24): steel-etl main moved 01c7be5..9d8e18d (SC-759), workspace main past 94c63616. Rebase before
  land-ready. Passed to the implementer as part of fix round 1; the output baseline is now 9d8e18d.
- Dispatcher (2026-12-24): steel-etl main moved again, 9d8e18d..1101c28 (SC-760), workspace main past ca8f3554. Rebase target
  and output baseline are now 1101c28. Passed to the implementer.
- Dispatcher (2026-12-24): steel-etl main moved again, 1101c28..f1db0fd (SC-755: scripts/, docs/linking-guide.md, README.md
  only), workspace main past d9291b4b. Rebase target f1db0fd. No generated output depends on it, so an output diff made
  against 1101c28 stays valid. Passed to the implementer.

## Fix round 1 done (2026-12-24)
- steel-etl 469ae931, 7ad6b1ad, 69375d92 on f1db0fd; superproject d5a28b40, 19932a39 on 8445a3d7. 8/8 tests, 0 WARN, 48 data
  files + 7 site files change, registry identical. Reviewer (Opus) dispatched on sc761-brief-review.md.

## Review r1 (2026-12-24, inline return): FIX FIRST, tests only. Output, pages, docs and values all correct.
- MEDIUM, three parser rules no test holds (R4 body unchanged; R3 no leak between kits; R3 only inside a feature-group) -> FOLD.
- LOW: Equipment directly under the group, two abilities in one kit, multi-paragraph equipment -> DROP, none occurs in the book.
- NOTE "fused flush" wording in DESIGN.md / buildKitPage predates this and is untouched -> DROP.
- Superproject needs one more rebase (workspace main moved to 64eb73ce).
- Fix round 2 (tests + rebase) sent to the implementer.

## Fix round 2 done (2026-12-24)
- steel-etl 8235c7b4 (test only), superproject b1ab2277. All three mutations now fail a test. Delta read by the owner.
- Owner fast-forwarded the worktree's clean draw-steel-elements branch to main's pin 480d0381, so no old pin can be staged.

LAND-READY 2026-12-24 at steel-etl 8235c7b4 (4 commits on main f1db0fd, fast-forward) and superproject b1ab2277 (2 commits on
main 64eb73ce, fast-forward). steel-etl pointer bump left for landing. No v2 commit; v2 pin 86f1b88990 is main's.
