# GH358 r3 report (implementer A): fix round + rebase

## Executive summary
- Status DONE. `gh358` rebased onto origin/develop `2a920d51` (no conflicts), HEAD `9030f837`, 11 commits, tree clean, not pushed.
- LOW-1, LOW-2 (option b), LOW-3, NIT-1, NIT-2, FU1, FU2, M25, M26 applied. NIT-3 untouched.
- One wording change beyond the prescription (LOW-3 test title).
- Mutants M22, M25, M26 are red, each reverted.
- tsc clean; lint 0 / 1; lint:review 0 / 42; jest 16186 passed / 2 skipped, 349 suites + 1 skipped (= 16202 - 17 + 1); build ok.
- `main.js` 1448149 (`8c9f2dbe...`, `2a920d51` built in scratch) -> 1445611 bytes, `b89b7cee...`; `styles.css` `9209e985...`.
- Not run: lifecycle, e2e, shots, freeze, parity.

## Sha map
| before rebase | after |
|---|---|
| `b53cda53` | `4516ef60` |
| `a4953b4f` | `be4e13f2` |
| `b1319bca` | `86e85472` |
| `91a60303` | `6d696c4b` |
| `22d82c43` | `ea1d7458` |
| `af9c98e0` | `da76c6f8` |
| `5a074727` | `68281332` |
| `aee872a2` | `4d1c475d` |
| `d4499ed6` | `0678fcb4` |
| new (comments, pointers) | `5d10ceae` |
| new (tests) | `9030f837` |

`test/fakes/fakeObsidian.ts`: #366's code kept, our one comment line on top. The Step G name grep over the files #366 changed found nothing.

## Findings
| finding | result |
|---|---|
| LOW-1 comment | applied as prescribed |
| LOW-1 title | applied; the copy in `resolve-refs.json` changed too (that one line only) |
| LOW-2 | `expectRecorded` compares `stringifyYaml(model).trim()` with the recorded bytes; SC-186 passes `{ keyOrder: 'authored' }` with the SC-592 reason. README sentence rewritten to match. The check covers 6 of the 10 serialize cases (7 go through `expectRecorded`, SC-186 is excepted; bare `amount:` and the two SC-277 cases compare the model only). |
| LOW-3 | assertion replaced as prescribed. Its title said "round-trips byte-identically", which the new assertion does not claim (`squad.yaml` has quoted strings, so the written bytes differ from the source): now "round-trips with nothing added". |
| FU2 | `legacyBytes` -> `expectedBytes`; header, doc comment, two titles and the reset comment corrected. `negotiation.test.ts` untouched. |
| NIT-1, NIT-2 | applied as prescribed |
| FU1 | four pointers in `view.ts` and the `dom-setup.test.ts` title |
| M25, M26 | one new test, "a creature's own name and image win over the statblock's" (hand-written expectations) |
| NIT-3 | out of scope, untouched |

## Mutants (the four recorded-data suites, 141 tests; each reverted)
| mutant | failed | red tests |
|---|---|---|
| M22: hero `temp_stamina` filled before `current_stamina` in `parse` | 2 | quick-start, squad (the new key order check) |
| M25: statblock image replaces a creature's own | 1 | the new test |
| M26: statblock name replaces a creature's own | 1 | the new test |

## Gates at `9030f837` (no shots cache)
| gate | result |
|---|---|
| tsc | clean |
| lint | 0 errors / 1 warning |
| lint:review | 0 errors / 42 warnings |
| jest | 16186 passed / 2 skipped, 349 suites + 1 skipped, 3 snapshots |
| build | `main.js` 1445611 bytes, `b89b7ceea8fad988902e58085a21ab515b99b942f2ced7e10c898b1fba171127`; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |

Jest accounting: 16202 - 17 (r1) + 1 (the M25/M26 test) = 16186. No other difference. The base figure is the one reported by the #366 owner; I did not rerun jest on `2a920d51`.

Diff `2a920d51..9030f837`: 72 files, +1948 / -1661.

## Drive-by fixes:
None.

## Follow-ups:
None new. The dse-verify CURRENT numbers remain the dispatcher's landing entry.

## Evidence (`/tmp/claude-1000/s/281410877227/scratchpad/gh358-r3-impl/`)
`gates_r3a.log`, `gate_{tsc,lint,lintreview,jest,build}_r3a.log`, `gate_jest_r3a.json`, `gate_main_r3a.js`, `basebuild_r3a.log`, `base_2a920d51_r3a/`, `mutation_summary_r3a.txt`, `fixed_jest_r3a.log`, `fix_r3a.py`, `mutate_r3a.py`.
