# GH360 r1 - implement report

**Summary**
- Status: DONE. Commit `dbe058d8a883edb503000b729f608c23386b8cfa` on branch `gh360` (not pushed), base origin/develop 484c31e4 (unchanged after fetch).
- `statblockKindNoun` order is now companion -> (`summoner` | `monster.summon.`) -> retainer -> Monster; `rival` test removed.
- Red first: 4 failed / 14 passed of 18 on the old function. Full suite after fix: 15963 passed / 2 skipped / 0 failed.
- tsc clean, lint 0 errors 1 warning, lint:review 0 errors 42 warnings, build ok, styles.css unchanged (9209e985...).
- Lifecycle, e2e, shots, freeze, parity not run (per brief).

## Changed files
- `src/elements/statblock/view.ts`: function, doc comment (line-number citation removed), one comment on summoner-before-retainer.
- `test/unit/model/statblockHeader.test.ts`: invented codes replaced by a `test.each` of 9 real codes; human-bandit-chief and no-scc cases kept.
- `CHANGELOG.md`: first bullet under `## Unreleased`.

Not changed: `src/authoring/compendiumInsert.ts` comments (still correct); `docs/statblock.md` "Companion, Retainer or Summon where that fits" (still correct).

## Red run (old function)
| code | expected | received |
|---|---|---|
| `monster.rival.1st-echelon.statblock/rival-fury` (monsters) | Monster | Summon |
| `monster.rival.1st-echelon.statblock/rival-summoner` (summoner) | Monster | Summon |
| `monster.retainer.summoner.minion.statblock/gorrre` | Summon | Retainer |
| `monster.summon.elementalist.statblock/source-of-earth` | Summon | Monster |

The other five table rows passed on the old function.

## Code verification
`/home/scott/code/steelCompendium/worktrees/gh360/steel-etl/classification.json` does not exist (gitignored, so a fresh worktree has none). All 10 codes in the test file were checked, read-only, against `/home/scott/code/steelCompendium/workspace/steel-etl/classification.json` (dated Dec 14); each matched exactly once. Codes picked for the "a real code under" rows: `.../rival.1st-echelon.summoner.minion.statblock/skeleton`, `.../minion.summoner.undead.statblock/husk`, `.../retainer.statblock/goblin-guide` (monsters), `.../companion.beastheart.statblock/bear`.

## Gates
| gate | rc | result |
|---|---|---|
| `npm ci` | 0 | |
| `npm run tsc` | 0 | clean |
| `npm run lint` | 0 | 0 errors, 1 warning |
| `npm run lint:review` | 0 | 0 errors, 42 warnings |
| `npx jest` | 0 | 348 suites passed, 1 skipped; 15963 passed, 2 skipped, 15965 total; 3 snapshots; 147 s |
| `npm run build` | 0 | ok |

- Tests added net: +5 (6 kind-noun cases before, 11 after). Base count at 484c31e4 was not measured; 15958 passed is derived from it.
- jest printed "A worker process has failed to exit gracefully and has been force exited" (rc 0); not checked against base.
- main.js sha256 `c449991ed6462d6265963648027240cd4a14d133e9d2d3ee52c8de9d6bbd1946`
- styles.css sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`

Logs and rc files: `/tmp/claude-1000/s/281410877227/scratchpad/gh360-r1-impl/` (`npm-ci.log`, `red.log`, `tsc.log`, `lint.log`, `lintreview.log`, `jest.log`, `build.log`).

## Drive-by fixes:
- None.

## Follow-ups:
- None.
