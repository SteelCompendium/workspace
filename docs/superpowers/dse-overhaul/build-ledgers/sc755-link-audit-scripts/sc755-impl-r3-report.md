# SC-755 implementer report, round 3

- Status: DONE_WITH_CONCERNS. Rebased onto steel-etl 9d8e18d; chapter exemption removed; N1 fixed. HEAD 16732ff, not pushed.
- Commits this round: 30d0a33 (fix + test), 16732ff (test pins the chapter case). Superproject untouched.
- Fresh data (scratch gen, 0 WARN): all 20 --book x --terms-from runs exit 0; defaults 3406 / 2586 / 741 / 806, unchanged.
- Gates at 16732ff in W/steel-etl: build 0, vet 0, test 0 (8 ok, 0 FAIL, 0 SKIP); unittest 15/15.
- Concern: the data check sees only linked codes, so a `monster/` folder cut down to `group/` still exits 0 (below).

## Rebased commits
702c1df, cddc128, 9d72505, bc16ec9, 8864e4e (were c42862b, be570f7, 55fdff9, 1c667d3, 921cb97), then 30d0a33, 16732ff.

## Changes
- `UNNAMED_TYPES` and its comment are gone. Fresh data harvests heroes `chapter/perks` "Perks", heroes `chapter/rewards`
  "Rewards" and beastheart `chapter/rewards` "Rewards".
- N1: the data check now reads the audited book's links and each other terms book's source links. The message names the book
  whose codes are missing: "N linked monsters codes have no name under DIR, e.g. ...: the monsters data is incomplete ...".
  A terms book with no source file now errors (`no book:`). The docstring says both books are checked.
- Tests: a new terms-book test; the missing-code test now uses a chapter code; the `--book monsters` test now gives the other
  three books a source without the terms.
- Mutants caught: terms-book links not checked, audited links not checked, `--book` ignored, chapter exemption restored.

## N1 reproductions (`--book heroes --terms-from monsters`; before = 8864e4e)
I did not have the reviewer's exact cut-down folder, so these are mine. Full data: 662 codes, 425 occurrences.

| `--data` holds | Before | After |
|---|---|---|
| no `monster/` | exit 0, 80 codes, 35 occurrences | exit 1: 11 linked monsters codes have no name |
| only `monster/{group,rival,demon}`, nothing else | exit 0, 117 codes, 269 occurrences | exit 1: 34 linked monsters codes have no name |
| all but `monster/`, plus `monster/group/` | exit 0, 131 codes, 300 occurrences | exit 0, the same |

The third row is the limit: the Monsters source links group and rule codes, never statblocks, so missing statblock entries
cannot be seen from links. The same holds for any entry that no checked source links.

The main workspace's stale data now exits 1 with 13 linked heroes codes missing (11 before the exemption went).

## Counts
| Terms from \ book | heroes | monsters | beastheart | summoner |
|---|---|---|---|---|
| heroes | 3406 | 2563 | 286 | 506 |
| monsters | 425 | 2586 | 60 | 163 |
| beastheart | 957 | 224 | 741 | 27 |
| summoner | 890 | 346 | 55 | 806 |
| all | 3946 | 5270 | 945 | 1291 |

The default counts equal round 2's (3406 / 2586 / 741 / 806), so there is no change to explain.

## Notes on the gates
`go test -count=1 -v ./...` ran in W/steel-etl with W/v2/site.yaml present: no test skipped; 1 package has no test files.
The data runs were at 30d0a33; 16732ff changes only a test.

Drive-by fixes: none.

Follow-ups: the third N1 row, if the owner wants partial data caught beyond linked codes.

## Artifacts
- W/steel-etl/scripts/link_audit.py, W/steel-etl/scripts/test_link_audit.py
- S = /tmp/claude-1000/s/281410877227/scratchpad/sc755-impl-r3
  - S/run.sh (gen, 20 combinations, gates), S/combo-<book>-<terms>.txt, S/final-<book>.txt, S/mut.py, S/testv.log, S/gen.log

W = /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts
