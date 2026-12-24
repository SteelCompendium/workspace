# SC-418 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc418-conduit-domain-links (branch sc418-conduit-domain-links, all submodules)
Base: steel-etl main fe61e56, superproject main 7bb67d31 (2026-12-24)

## Ticket text (2026-10-17, Backlog, priority High; no comments)
1. "Re-point where a Conduit code already exists (trivial)": Conduit 1st-level table Creation, Death, Nature; 7th-level table
   Trickery; body text of "Improved Hands of the Maker".
2. "Needs new SCC codes: the 4th-level table rows for Fate, Life, Nature, Protection, Sun and War link
   feature.censor.level-4/* because Conduit's own ###### Blessing of Life etc. headings are unannotated. Decide whether
   Conduit gets its own feature.ability.conduit.level-4/<id> codes (registry addition -> docs/scc-log.md entry) or whether
   sharing the Censor code is intended linking policy (steel-etl/docs/linking-guide.md). Death, Knowledge, Love and Storm
   rows have no link at all."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- 32 links in the Conduit chapter point at Censor codes, not only the ones the ticket lists: 12 rows + the Quick Build line
  at 1st level, 1 body link (6442), 6 rows + 2 body links at 4th level, 10 rows at 7th level.
- The registry already has feature.conduit.level-1/* and level-7/* for every domain feature. Only level 4 has none
  (just feature.ability.conduit.level-4/blessing-of-secrets). Conduit's 1st and 7th level headings are annotated H5
  (`<!-- @type: feature | @subclass: X -->` + `#####`); the twelve 4th-level ones are bare H6.
- The guide has no policy of sharing codes between classes. The texts differ: Conduit uses Intuition and Healing Grace,
  Censor uses Presence and My Life for Yours. So a Censor link shows a Conduit reader the wrong rules.

## Owner rulings (2026-12-24)
- R1 Conduit gets its own 4th-level codes: twelve `feature.conduit.level-4/<id>`, annotated exactly like its 1st and 7th
  level sections (H5, @subclass). Plain `feature`, not `feature.ability`: they are features (as in Censor). Additive only.
- R2 All 32 links go to the Conduit code. Where the row links the ability today (hands-of-the-maker, grave-speech,
  faithful-friend, blessing-of-secrets, trinity-of-trickery) it stays an ability link, as the ticket asks and SC-416 did.
- R3 Rows with no link get one: Conduit 4th level Death, Knowledge, Love, Storm; Conduit 7th level Knowledge, Nature; and
  the same gap in Censor: 4th level Knowledge, 7th level Knowledge, Nature. "Improved [Hands of the Maker]" becomes one
  link to improved-hands-of-the-maker; "[Saint]'s Epiphany" one link to saints-epiphany. "Invocation of the Heart" in
  Conduit 7th level (2 places) is linked as in Censor.
- R4 Folded, wrong links in the same sections: "free [triggered action]" x6 in the Conduit chapter points at the Conduit
  class feature "Triggered Action" -> rule.combat/triggered-action (what every other class uses); "a ray of [morning
  light]" x2 (Inner Light, Censor and Conduit) is prose, not the Morning Light ability -> unlinked.
- R5 Regression test over the book: inside class X, a feature link to class Y fails when X has a feature with the same id.
- R6 Hard invariant: the book text with links and annotations stripped is byte-identical, apart from twelve H6 -> H5.
- R7 The Talent chapter has the same fault: 4 links to Null codes although the Talent has its own (14895 and 15009 Psionic
  Augmentation, 14900 Psi Boost, 14977 Force Augmentation) -> folded, re-pointed to feature.talent.level-1/
  psionic-augmentation, level-6/psi-boost, level-1/force-augmentation. The R5 test matches ids at any level.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Follow-ups
- Ordinary prose linked to other classes' features ("divine power", "feedback loop", ...) -> SC-756 (Backlog), out of scope.
- Domain Feature listing cards show a nested feature's text (predates this, all three levels, both classes) -> SC-757 (Backlog).
- `_index` files order same-named entries differently per run (aggregate.go sort) -> SC-758 (Backlog). Expect that noise in
  output diffs here.

## Round 1 (2026-12-24)
- Implementer dispatched on sc418-brief-r1.md; R7 sent to it as an addition right after.
- Implementer done: steel-etl 5dc830b (content), 4ddfa19 (test, guide); superproject 2b595a9a (AGENTS, CHANGELOG, scc-log,
  scc-reference). Registry 3,097 -> 3,109, heroes 1,975; 36 links re-pointed; R6 holds; 8/8 tests; 0 WARN.
- Counts corrected: 7 "free [triggered action]" links (7016 has two), 9 rows at 7th level, 2 links on 6442. Still 32.
- Line 6306 "uses a [triggered action] to reduce incoming damage" also means the general rule -> FOLD, sent back.
- Owner read the test, the docs diff and the generated 4th-level pages: built like the 1st and 7th level ones.
- Fold done: steel-etl d46833e, superproject 8e26fbc5; tests 8/8, 0 WARN, R6 holds.
- Reviewer (Opus) dispatched on steel-etl d46833e / superproject 8e26fbc5.

## Rebase (2026-12-24, dispatcher course correction)
- SC-751 landed: steel-etl main 6ffde40, workspace main past 7303b51e (CHANGELOG.md too). Rebase onto it before land-ready,
  after the review returns (the reviewer is using the worktree). Re-run gates, output diff and range-diff afterwards.

## Review r1 (2026-12-24, inline return): LAND, no critical/high/medium
Reviewer reproduced R6, the codes, all 72 table rows, the output diff and the site pages, and agrees with every changed link.
- L1 (corpus test has no exemption for a deliberate cross-class link) -> DROPPED: no such link exists; add one when it does.
- L2 (corpus test passes if a book or a class annotation is missing) -> DROPPED: same as the three sibling lint tests, and a
  lost class annotation breaks the registry visibly.
- Follow-up: DSE migrationMap.json sends old Conduit 4th-level notes to Censor files -> GitHub issue (DSE convention).
- Rebase round sent to the implementer on sc418-brief-rebase.md (steel-etl 6ffde40).
- DSE migration map follow-up filed: GitHub draw-steel-elements #354 (verified: 11 entries).
- Owner viewed the 4th-level Domain Feature page screenshot: all 12 rows linked, 12 features nested, nothing doubled.
- Rebase done: no steel-etl conflicts, range-diff all "="; CHANGELOG.md keeps both bullets; tests 8/8; 0 WARN; output diff vs
  6ffde40 is round 1's changes plus the line 6306 link (16 pages).
- Ticket comment posted; state stays Awaiting until landing.

LAND-READY 2026-12-24 at steel-etl 0a3984f (66b41e1, 709daea, 0a3984f; base main 6ffde40, fast-forward) and superproject
c3584818 (2fbc802f, c3584818; base main effaf52a, fast-forward). steel-etl pointer bump left for landing. No v2 commit.
