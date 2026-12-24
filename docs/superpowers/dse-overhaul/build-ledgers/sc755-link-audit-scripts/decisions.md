# SC-755 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts (branch sc755-link-audit-scripts, all submodules)
Base: steel-etl main 0a3984f, superproject main 9374a0de (2026-12-24)

## Ticket text (2026-12-24, filed from SC-705)
"The three scripts that `steel-etl/docs/linking-guide.md` recommends for finding unlinked game terms give no useful result
today. [...]
* `scripts/link_audit.py` and `scripts/link_audit_category.py` exit 0 and report nothing: they read `data/data-rules`,
  which no longer exists.
* `scripts/link_audit_sectioned.py` runs, but reads the main checkout's book by a hard-coded path and uses fixed line
  ranges for each class.
* All three only recognise `scc:` links. The books now use `scc.v1:`, so terms that are already linked count as unlinked.
Either repair them against `data/data-unified` or delete them and update the guide."

## Session note from Scott (2026-12-24, via dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and project conventions
allow. Never deploy. Flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- All four books use only `scc.v1:` links (heroes 18,027, monsters 7,087, summoner 1,580, beastheart 313); no `scc:`.
- data/data-unified/en/unified/md holds name + scc frontmatter for all four books. In a worktree, data/ is empty.
- The three scripts are copies of one another (same harvest, mask and variant code), which is why all three rotted alike.
- SC-50 and SC-219 (both open) are linking passes that would use the tool; SC-219's rest is links from the other books INTO
  the Monsters book, which a heroes-only script cannot serve.

## Owner rulings (2026-12-24)
- R1 Repair, not delete: two open tickets need it.
- R2 One script, `scripts/link_audit.py`, replaces all three; delete link_audit_category.py and link_audit_sectioned.py.
  Their functions become options, so the shared code exists once.
- R3 It audits any of the four books, and can take its terms from any of them (default: the audited book).
- R4 Paths come from the script's own location, with an override for the generated data. No absolute paths, no line numbers:
  sections are read from the book's own `@type: chapter` / `@type: class` annotations.
- R5 It never reports "nothing to link" when it is broken: no data, no terms, an unknown category, or a book in which it
  recognises no scc link is an error message and a non-zero exit.
- R6 The guide's live instructions (link format, tooling) are corrected to `scc.v1:` and the new script; its dated history
  notes stay as they are.
- R7 No book source changes and no new links here: tooling and docs only. No CHANGELOG entry (not user-facing).
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Rebase (2026-12-24, dispatcher course correction)
- SC-452 landed: steel-etl main 0a3984f..8bfe430 (internal/content), workspace main past 73d07c8c (CHANGELOG.md). The branch
  must be on steel-etl 8bfe430 before land-ready. The base named above and in sc755-brief-r1.md is SUPERSEDED.
- SC-758 landed: steel-etl main 8bfe430..941f3e9 (_index entry order, output writer), workspace main past 72bcf640. The base
  is now 941f3e9; the 8bfe430 line above is SUPERSEDED.

## Round 1 (2026-12-24)
- Implementer done, on base 941f3e9: steel-etl 2977e15 (script, tests, two scripts deleted), 564c39e (guide, README), def08a2
  (old --type short-name rule). Reported: Go gates pass, unittest 7/7, gen --all 0 WARN, no unexplained old/new differences.
- Owner read the docs diff: in scope, live text only, history notes kept with pointers. Accepted as drive-bys: `gen --all`,
  `religion.god/`, `skill.group/`, the Monsters parser sentence.
- scripts/test_link_audit.py (stdlib unittest) is accepted although not in the brief's list of files.
- Reviewer (Opus) dispatched on def08a2.

## Follow-ups from round 1
- link_apply.py treats H7+ headings as prose, so it could link a heading -> FOLD into the next fix round (one regex, same tool).
- "One" / "Kit" noise in the default report -> DROPPED: the output is a candidate list to judge, and --type narrows it.
- Stale progress-matrix line ranges and link total in the guide -> DROPPED: a dated record of finished passes.
- Nothing runs test_link_audit.py automatically -> DROPPED: the script itself now fails loudly, which was the actual gap.

## Rebase 3 (2026-12-24, dispatcher course correction)
- SC-756 landed: steel-etl main 941f3e9..01c7be5 (Heroes link edits, two additions to docs/linking-guide.md), workspace main
  past 33736aef. The base is now 01c7be5; 941f3e9 is SUPERSEDED. The rebase waits for the review of def08a2 to finish, so the
  worktree does not change under the reviewer; it is the first step of the next fix round.

## Review r1 of def08a2 (2026-12-24, inline return): FIX FIRST, 0 critical, 0 high, 3 medium, 7 low
Core fix works, nothing lost from the old scripts, gates pass, guide commands run as written. Rulings:
- M1 (partial data or partly unreadable links still exit 0) -> FOLD. It breaks R5.
- M2 (names under 4 characters left out silently) -> FOLD: keep the rule, say so in the report.
- M3 (irregular plurals and "Elves, High" names never match) -> FOLD: SC-219 needs exactly these.
- L1 tests, L2 `| head` traceback, L3 `--type ''`, L4 frontmatter scanned -> FOLD.
- L5 (shapes no book contains) -> DROPPED: 0 cases in the four books. L6 (cannot skip "no section") -> DROPPED: only the
  licence is left there after L4.
- L7 (same-named chapters overwrite each other in the unified data) -> already SC-759, being worked on; no new ticket.
- From round 1: link_apply.py heading pattern -> in this round.
- Fix round r2 sent to the implementer; scoped re-review goes to the r1 reviewer.
- r2 done on base 01c7be5: steel-etl c42862b, be570f7, 55fdff9 (round 1, rebased), 1c667d3 (audit fixes), 921cb97
  (link_apply.py heading fix + test). Reported: gates pass, unittest 14/14, counts 3406 / 2586 / 741 / 806.
- Scoped re-review of def08a2..921cb97 sent to the r1 reviewer.

## Rebase 4 (2026-12-24, dispatcher course correction)
- SC-759 landed: steel-etl main 01c7be5..9d8e18d (each book's chapter gets its own file in the unified output), workspace main
  past 94c63616 (ARCHITECTURE.md, CHANGELOG.md). The base is now 9d8e18d; 01c7be5 is SUPERSEDED. Rebase after the re-review.
- The `chapter/` exemption in the M1 data check existed only because of SC-759's bug, so it is removed in the same step (r3).

## Re-review r2 of 921cb97 (2026-12-24, inline return): LAND, all seven findings closed, 2 new low
- N1 (the data check does not cover a terms book other than the audited one) -> FOLD into r3: heroes audited with Monsters
  terms is SC-219's exact run, and it is the same silent gap as M1.
- N2 (traceback when stdout is closed) -> DROPPED: it exits 1 and nobody runs it that way.
- r3 = rebase onto 9d8e18d + drop the `chapter/` exemption + N1. Scoped check by the r1 reviewer.
- r3 done on base 9d8e18d: steel-etl 702c1df, cddc128, 9d72505, bc16ec9, 8864e4e (earlier, rebased), 30d0a33 (exemption out,
  N1), 16732ff (test only). Reported: gates pass with 0 skipped, unittest 15/15, counts unchanged, 20/20 combinations exit 0.
- Concern "data missing only entries that no checked book links to (e.g. all statblocks) still passes" -> ACCEPTED as a limit:
  gen writes all entries in one run, so it takes a hand-cut folder; the only complete code list, classification.json, is
  generated and untracked, so it is absent in the same cases. The report's first line states how many codes it used.
- Scoped check of r3 sent to the r1 reviewer.

## Rebase 5 (2026-12-24, dispatcher course correction)
- SC-760 landed: steel-etl main 9d8e18d..1101c28 (Heroes link removals, two additions to docs/linking-guide.md), workspace
  main past ca8f3554. The base is now 1101c28; 9d8e18d is SUPERSEDED. Rebase after the r3 check; gates and counts re-run after.

## Check r3 of 16732ff (2026-12-24, inline return): LAND, 0 findings
- Reviewer agrees with the accepted limit, but its reason above is too narrow: STALE data also passes when none of the codes it
  lacks is linked yet (45 of 662 Monsters codes are linked by any book). No code change: the guide says to run gen --all first.
- Review closed. What is left is the mechanical rebase onto 1101c28 with gates and counts; no further review if range-diff is all "=".
- Rebase 5 done: HEAD f1db0fd on 1101c28. Range-diff: 6 of 7 '=', 92fbf01 differs only in a hunk header's context text (owner checked: changed lines identical). Accepted, no re-review; gates and counts running.
- Final gates at f1db0fd: go 8 ok, 0 fail, 0 skip; unittest 15/15; gen --all 0 WARN; counts 3471 / 2586 / 741 / 806 (Heroes up
  from SC-760's removed links); heroes with Monsters terms 430.

LAND-READY 2026-12-24 at steel-etl f1db0fd (ac29100, 92fbf01, fdf842b, 52d5af4, 75cf17d, 2a618e5, f1db0fd; base main 1101c28,
fast-forward). Superproject worktree at main fc66c4d2, no commits of its own; pointer bump left for landing. No v2 commit.
