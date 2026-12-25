# GH358 r4 review (reviewer B): delta + full battery on `9030f837`, base `2a920d51`

## Executive summary
- Delta verdict: PASS. CRITICAL 0, HIGH 0, MEDIUM 0, LOW 0, NIT 1 (optional README wording).
- Every r2 finding and follow-up is fixed as prescribed. The one deviation (LOW-3 title) is correct.
- M22, M25, M26 are red now; 10 other r2 mutants are red; 7 of 8 new key order mutants are red.
- The 9 rebased commits are identical to the reviewed ones (`range-diff` all `=`).
- Gates on `9030f837`: tsc, lint, lint:review, jest, build, shots, freeze, parity all as expected; lifecycle parts 1-5 57/57. NOT run: lifecycle 6 (stopped, no scenario finished), 7, and e2e.
- NOT a landing verdict: stopped by the owner because develop moved to `29829577`. The battery is owed on the next head.

## Delta
- **Rebase:** `range-diff bc8497dd..d4499ed6 2a920d51..gh358`: commits 1-9 `=`, 2 new. `test/fakes/fakeObsidian.ts` against `2a920d51` differs by our one comment line only, so #366's change is kept.
- **#366's 13 files:** no deleted name, no use of a deleted symbol.
- **New commits** `5d10ceae`, `9030f837`: inside the r3 brief, no AI attribution, no baseline or snapshot edited. `src/elements/initiative/view.ts` and `EncounterData.ts` changes are comment-only.
- **Behaviour against `2a920d51`:** without comments, 17 changed source files are comment-only; the rest only remove code or change the import to `@utils/firstDsBlock`. Bundles: no added code except the moved `SccResolver` text. My rebuild of the base gives `8c9f2dbe...`, 1448149 bytes, as r3 reported.

| r2 finding | state |
|---|---|
| LOW-1 comment and title (and the copy in `resolve-refs.json`) | fixed; every test name stored in the fixtures exists |
| LOW-2 key order check | fixed, see point 2 |
| LOW-3 | fixed, see point 1 |
| NIT-1, NIT-2 | fixed |
| NIT-3 | out of scope, #371 |
| FU1 (4 pointers in `view.ts`, `dom-setup.test.ts` title) | fixed |
| FU2 (`expectedBytes`, header, doc comment, titles, reset comment) | fixed; `negotiation.test.ts` correctly untouched |
| M25 / M26 | one new test with hand-written expectations; also checks that the merge ran |

## Point 1: the LOW-3 title "round-trips with nothing added"
Correct, keep it. I measured it: `serialize(parse(squad))` is NOT equal to the source text (`squad.yaml` writes `name: "Aragorn"`, the output is `name: Aragorn`, 4 lines). So the old title "round-trips byte-identically" was false, and the old assertion could not show it. The new assertion checks exactly what the new title says. My prescription missed the title.

## Point 2: key order check covers 6 of 10 serialize cases
| case | why it is outside | justified |
|---|---|---|
| SC-186 (duration) | the live order differs from the recorded one on purpose (SC-592) | yes, required |
| bare `amount:` | the test calls `toEqual` directly: `expectRecorded`'s "nothing added" check does not apply (source null, write 1) | acceptable |
| SC-277, two cases | the test calls `toEqual` directly | acceptable |

The last three are not excluded because they differ: they are equal, and one line each would pass. But they add nothing measurable. I ran the byte comparison on all 10 cases under 21 mutants (8 of them new key order mutants): no mutant is caught by one of these three alone; each is also caught by one of the 6. The SC-277 cases are also found by the exact text the live serializer writes, so many order changes there fail the lookup. No change needed.
One order mutant survives (O8: a declared empty `amount:` moved to the end of its creature). It survives with the three cases added too, because `amount` is already the last key in that source. No action asked.

**README sentence:** accurate on the main point (where the check is, and why SC-186 is out).
NIT-1 (optional), `test/fixtures/initiative/recorded/README.md:15-16`: "Elsewhere `bytes` is only used as a block source, or not at all" is not complete: `initiative-serialize.test.ts` also checks a few recorded lines (`toContain` at 165, and in the tests at 150 and 486). It also does not name the three equal cases that are not compared. If the file is touched again: "Other uses of `bytes` do not check key order." Not worth a new round.

## Mutants on `9030f837`
2205 tests (model, refs, validation, SCC provider, initiative, counter, stamina-bar, skills), no mutation: 0 failed.
| mutant | failed |
|---|---|
| M22 / M25 / M26 (survived in r2) | 2 / 1 / 1 |
| M03, M07, M10, M14, M23 | 66, 2, 24, 1, 9 |
| M28, M36, M40, M42, M46 | 1, 17, 2, 1, 36 |
| O1 to O7 (new, fill order of hero, group, kept and fresh instance, minion, condition, creature) | 2, 3, 1, 6, 4, 4, 3 |
| O8 | 0 (see point 2) |

## Jest accounting
My own runs: base `2a920d51` 16204 tests, branch 16188, difference -16 (-17 from r1, +1 for the M25/M26 test), all in the 8 expected files. My base copy skips 4, not 2: the token-map tests need a workspace file that is not next to the copy.

## Gates (`9030f837`)
| gate | result | expected |
|---|---|---|
| tsc (with `-p e2e`) | clean | clean |
| lint | 0 errors / 1 warning | 0 / 1 |
| lint:review | 0 errors / 42 warnings | 0 / at most 42 |
| jest, no shots cache | 16186 passed / 2 skipped, 349 suites + 1 skipped | same |
| build | `main.js` `b89b7ceea8fad988902e58085a21ab515b99b942f2ced7e10c898b1fba171127`, 1445611 bytes; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` | same |
| shots strict (private HOME, 1.15.1 asar) | 656, `shots strict: OK`, one run | 656 OK |
| freeze | 320/320, no baseline change | 320/320 |
| parity | 0 / 0 / 24 | 0 / 0 / 24 |
| lifecycle | parts 1-5: 21/21, 16/16, 9/9, 4/4, 7/7 (57/57). Part 6 stopped, 0 of 4 scenarios finished. Part 7 not run | 65/65 |
| e2e | NOT RUN | 1039/1046 |

State at stop: my processes ended by PID after a cwd check, shared lock free, tree clean on `9030f837`; built `main.js`, `styles.css` and `visual-harness/dist` removed.

## Logs
`/tmp/claude-1000/s/281410877227/scratchpad/gh358-r2-review/r4/`: `gate_{tsc,lint,lintreview,jest,build,shots,freeze,parity,lc1,lc2,lc3,lc4,lc5,lc6}.log`, `gate_jest.json`, `base_jest.{log,json}`, `sums.txt`, `strip.log`, `norm.diff`, `build_{base,branch}.log`, `order.log`, `mut4.txt` (mutants), `mut5.txt` (the 10 recorded cases under each mutant).
