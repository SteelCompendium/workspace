# SC-755 implementer report, round 2

- Status: DONE. M1, M2, M3, L1-L4 and the link_apply.py heading fix are in; L5-L7 and SC-759 untouched.
- Rebased onto steel-etl origin/main 01c7be5 (no conflicts). Not pushed; superproject untouched.
- Commits: c42862b, be570f7, 55fdff9 (round 1, rebased), 1c667d3 (audit fixes), 921cb97 (link_apply.py).
- Gates at 921cb97: go build 0, vet 0, test 0 (8 ok, 0 FAIL, 1 package without tests); unittest 14/14.
- Candidates heroes/monsters/beastheart/summoner: rebase alone 3405/2516/742/808; after fixes 3406/2586/741/806.
- All 24 mutants (L1's list plus the new checks) are caught by the tests.

## Rebase
SC-756's added guide text uses no `scc:` link and names no deleted script, so it is unchanged.

## Findings, before and after (same book and data; before = 55fdff9)
| Case | Before | After |
|---|---|---|
| M1 `--data` with only `kit/` | exit 0, "25 codes, 23 occurrences" | exit 1: 1102 linked codes have no name |
| M1 main workspace (stale) data | exit 0 | exit 1: 11 linked codes have no name |
| M1 links `scc.v1.1:` from line 100 | exit 0, "34 scc links", 11058 occurrences | exit 1: 17964 links not recognised (first on line 100) |
| M1 same book, `--term wrath` | exit 0 | exit 1, same message |
| M1 links `scc.v2:` | exit 0 | exit 0 |
| M2 `--type religion.god` | no mention of Val, Ord, Kul | `Not searched (under 4 characters): Kul, Ord, Val; use --term` |
| M2 Monsters default | "Hags" 13, no word on "Hag"/"Ram" | same, plus `Not searched ...: Hag, Ram; use --term` |
| L2 `\| head -1` | 13 stderr lines, BrokenPipeError | 0 stderr lines |
| L3 `--type ''` | exit 0, 12020 occurrences | exit 2, "--type needs a category" |
| L4 frontmatter | `L5: title: Draw Steel Heroes` reported | not reported |

The data message is one line: the count, the first three codes, "the data is incomplete or out of date (run gen or pass
--data), or the link's code is wrong". `chapter/` is exempt with a comment naming SC-759. Only harvested books are checked.
Full fresh data misses only `chapter/rewards` and `chapter/perks`, and every `](scc` target in the four books is recognised.

M3, occurrences now reported (all were 0), matching the review's numbers:
- Monsters: high elves 17, wode elves 18, shadow elves 14, liches 10, werewolves 6; wolves 6 with `--terms-from all`
  (the only "Wolf" is a Beastheart companion).
- Heroes with `--terms-from all`: shadow elves 3, liches 2, wolves 2.

link_apply.py on a scratch copy of Heroes, rule `Source of Earth`: before, 2 replacements including the `#######` heading at
L9295; after, 1 (the prose at L9288) and the heading is untouched.

## Count changes, every one
| Book | After rebase | Now | Change |
|---|---|---|---|
| heroes | 3405 | 3406 | -1 "Steel" in the frontmatter; +2 "focuses" (new -es form of the feature "Focus") |
| monsters | 2516 | 2586 | +49 inverted "Elves, X" names; +15 -es (10 liches, 5 other names); +6 werewolves |
| beastheart | 742 | 741 | -2 frontmatter; +1 "wolves" |
| summoner | 808 | 806 | -2 frontmatter |
| heroes, `--terms-from all` | 3941 | 3946 | +3 shadow elves, +4 -es, +2 wolves, -1 frontmatter, -3 "shadow" now inside "shadow elves" |

Against round 1: only Heroes moved with the rebase (3378 to 3405, SC-756's unlinking). Truncated-link results are unchanged.
The two "focuses" (L18421, L28088) are the plain verb, so they are noise from the new rule.

## L1 tests
Added a text-and-expected-matches table, a `--book monsters --terms-from all` test (monster and religion default types,
common-word flag, short-name line), one test each for M1 data, M1 links, M2, L2, and scripts/test_link_apply.py. The fixture
book gained frontmatter (L4) and `--type ''` is asserted (L3). Mutants caught: longest-first, both boundaries, both
possessives, -ies, -ves, -es, inverted name, both hyphen/space swaps, `--book` ignored, `--terms-from all` ignored, monster
and religion dropped, common-word flag, frontmatter scanned, both M1 checks, chapter exemption, M2 line, L2 handler, L3,
link_apply's pattern back at six `#`.

## Limits
- The data check sees only codes the book links: data missing an entry the book never links still passes.
- The new plurals do not include singular "high elf" from "Elves, High" (the Heroes ancestry "High Elf" covers it with
  `--terms-from heroes` or `all`).

Drive-by fixes: none.

Follow-ups: none new.

## Artifacts
- W/steel-etl/scripts/link_audit.py, link_apply.py, test_link_audit.py, test_link_apply.py
- S = /tmp/claude-1000/s/281410877227/scratchpad/sc755-impl-r2
  - S/repro.sh (before/after), S/delta.py (count changes), S/mutate.py, S/missing.py
  - S/final-{heroes,monsters,beastheart,summoner,all}.txt, S/r1-{heroes,monsters,beastheart,summoner}.txt, S/test.log

W = /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts
