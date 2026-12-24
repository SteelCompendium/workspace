# SC-705 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc705-linker-midword (branch sc705-linker-midword, all submodules)
Base: steel-etl main c29e442, superproject main 9427cf42 (2026-12-24)

## Ticket text (Scott, 2026-11-27)
"The steel-etl auto-linker sometimes starts an `scc.v1:` link in the middle of a word."
"Expected: a link only starts on a word boundary. "land prone" either stays unlinked or links the whole word "prone"."

## Session note from Scott (2026-12-24, via dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and project conventions
allow. Never deploy. Flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- There is no linker in the steel-etl pipeline. The links are typed into the book sources (`input/heroes/Draw Steel
  Heroes.md`); the bad ones come from earlier scripted link passes. The other three books have none.
- 32 links start mid-word: 24 `WEAK/AVERAGE/STRONG[, prone]`, 4 `l[and prone]`, 2 `ar[ranged]`, 1 `im[patience]`,
  1 `in[stability]`. One more `[, prone]` (line 17291) starts on the comma after another link.
- 69 links end mid-word (`[bonus]es`, `[teleport]ed`, `[force move]ment`, `[implement]ing`).
- `scripts/link_apply.py`, the surviving link-insertion script, has no word-boundary check, and does not recognise the
  `scc.v1:` links that are in the source today (it looks for `scc:` only).

## Owner rulings (2026-12-24)
- R1 `X[, prone](c)` -> `X, [prone](c)`, the form the other potency lines already use (`WEAK, [slowed]`). 25 sites.
- R2 `l[and prone](c)` -> `land [prone](c)`. The ticket allows either; linking matches the rest of the book.
- R3 `arranged`, `impatience`, `instability` lose their links: ordinary words, not game terms.
- R4 Links that end mid-word are fixed too. docs/linking-guide.md already says plurals and possessives go inside the
  display text ("criminals" should link with display text "criminals"). So `[bonus](c)es` -> `[bonuses](c)`.
- R5 Of those, the ones that are ordinary English lose the link (guide: "link ONLY the game-mechanic use, never ordinary
  prose"): `implementing`, `objectively`, `interested` ("Not interested"), and `renowned` as an adjective.
- R6 A source lint reports a link that starts or ends mid-word, in gen and validate, warning only, same pattern as SC-748.
- R7 link_apply.py refuses mid-word matches and handles `scc.v1:` links.
- R8 Hard invariant: the book text with links stripped is byte-identical before and after.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Round 1 (2026-12-24)
- Implementer done: steel-etl 910d006 (content) + 07c6f21 (lint, link_apply.py, tests, guide); superproject d95059b4
  (CHANGELOG, scc-log). 101 links changed (68 mid-word endings, not 69). R8 holds. Tests 8/8, gen 0 WARN.
- Owner read the full non-test diff: in scope, no attribution trailers.
- R9 Follow-up "`[prone and]` / `[and prone]` links also cover a connecting word" -> FOLD, together with `[are prone]`,
  `[is prone]`, `[are not prone]`: only "prone" is linked, like the neighbouring conditions. 27 sites. No lint rule.
- R9 done: steel-etl c5ae41f, superproject 9c5b53a4. 128 links changed in all; R8 holds; tests 8/8; gen 0 WARN.
- `[while prone]` x2 (16113, 21673) -> FOLD into the next fix round (same as R9). `[prone target]`, `[creature prone]`,
  `[land prone]` -> DROPPED: whole phrases, no broken word, no stray connective.
- Reviewer (Opus) dispatched on steel-etl c5ae41f / superproject 9c5b53a4.

## Review r1 (2026-12-24, inline return): FIX FIRST, no critical/high; content, Go lint and output have no findings
Reviewer reproduced R8 and the output diff, read all 128 changed links in context and agrees with each.
- M1 (link_apply.py still writes `[, prone]`; the scc-log says it does not) -> FOLD into r3.
- L1 (R9 is not in the linking guide) -> FOLD.
- Info: lint misses six shapes no book contains, and flags links in code spans/comments (none) -> DROPPED, warning only.
- Info: validate checks only the primary book -> DROPPED: known (SC-748), gen --all warns for all four.
- Info: link_apply.py would rewrite text inside non-scc links -> DROPPED: predates this, the book has none.
- Fix round r3 sent to the implementer; scoped re-review to the r1 reviewer.
- r3 done: steel-etl a04f1f1 (while prone) + 069d2e4 (script, guide); superproject f9d02493. 130 links in all.

## Re-review r3 (2026-12-24, inline return): LAND, M1 and L1 closed
- New low: the guide sentence now implies the lint catches connecting words -> FOLD, one sentence (r4), docs only, owner
  checks the diff; no further review round.
- For landing: superproject main moved to 2b4c2b91 (SC-749, data-sdk-npm pin 0efdae5). This branch does not touch that
  pin; the worktree still has the old checkout, so landing must not revert it. Trial merge has no conflicts.

## Follow-ups
- Follow-up "link_audit*.py scripts are broken" -> SC-755 (Backlog), out of scope here.
- Follow-up "link_apply.py has no committed test" -> DROPPED: the repo has no Python tests; the corpus test catches its output.

LAND-READY 2026-12-24 at steel-etl 15e9474 (910d006, 07c6f21, c5ae41f, a04f1f1, 069d2e4, 15e9474; base main c29e442,
fast-forward) and superproject f9d02493 (d95059b4, 9c5b53a4, f9d02493: CHANGELOG.md and docs/scc-log.md only). steel-etl
pointer bump left for landing. No v2 commit.

## Round 5: rebase (2026-12-24, dispatcher course correction)
- The land-ready above is SUPERSEDED: SC-753 landed (steel-etl c29e442..8402de0; workspace main 0c45e316, CHANGELOG.md too).
- Implementer sent to rebase steel-etl onto 8402de0, re-run the gates and a fresh output diff against 8402de0, then rebase
  the superproject (CHANGELOG conflict: keep both bullets) and move the data-sdk-npm checkout to its new pin 0efdae5.
- r5 done, no conflicts in steel-etl, range-diff all "=", tests 8/8, 0 WARN, output diff vs 8402de0 is link spans only.

LAND-READY 2026-12-24 at steel-etl fe61e56 (a83c9f9, 27b46f0, 40d5eb8, c0203f6, d639c1b, fe61e56; base main 8402de0,
fast-forward) and superproject d7c14254 (db8ffd1c, bbfce227, d7c14254; base main 0c45e316). Pointer bump left for landing.
