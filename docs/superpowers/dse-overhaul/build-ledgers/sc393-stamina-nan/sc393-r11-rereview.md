# SC-393 r11 — scoped re-review of the r9 LOW-1 fix (option a), head 5561e4c3 (dse develop a6dc9321)

## Executive summary
- **Verdict: LAND-READY.** `deferSquadDerivations` now needs two or more minion entries plus at least one `statblock:` ref. The captain-binding bug stays fixed:
  - r7 Q1 (Gorrre first or second) and Q5 (persisted bonus), through the real pipeline: `28/28 (7)`, captain up, bonus on, 0 writes on load, squad lines byte-identical after an unrelated write.
  - The new binding cases (one minion entry with a ref captain, two minion entries where only the captain is a ref, explicit vs implicit `captain_of`, a refused ref captain) all match their inline twins.
- The builder shape previews with its pool through `parse` alone (`28/28 (7)`), so the r9 LOW-1 case is fixed.
- **LOW-1:** a builder-shape squad (minion `statblock:` + `max_stamina:`, statblock `with_captain: +2 bonus to Stamina`) builds its pool in parse before the statblock's "With Captain" bonus is merged, so the bonus never applies (28 instead of 36).
  - This is develop's existing behaviour, not new: r8 had fixed it by accident, and r10 brings it back.
  - Prescribe a Backlog ticket, not a fix round.
- INFO: the form preview of a squad group with two or more minion entries and a ref still has no pool. That is by design of option (a), and SC-729 covers it.
- **My full e2e under the flock:** `OBSIDIAN-E2E done: 1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`, rc 0. CTR-W12 passed, so the implementer's single failure did not recur.
- **jest (mine):** 15385 passed / 1 skipped.
- **r10 logs:** lifecycle 63/64 (G-S112 = SC-719), shots rc 0, freeze 280/280, parity 0/0/24.
- **Findings:** 0 HIGH, 0 MED, 1 LOW (existing on develop), 1 INFO.

## Findings

### LOW-1 (existing on develop; r8 hid it, r10 brings it back): a builder-shape squad never gets the statblock's "With Captain" Stamina bonus
- **Where:** `src/elements/initiative/model.ts:527-530` (`deferSquadDerivations`; one minion entry, so no deferral) and `:565` (`initMinionPool` in parse). The minion's `with_captain` is merged from the statblock only later, in `resolveRefs` (`resolveRefs.ts:186`). Phase 3 (`resolveRefs.ts:248-253`) builds a pool only when it is still null, so it never adds the bonus afterwards.
- **Scenario:** the builder's own hand-off shape, a single squad:
  - minion `statblock: scc.v1:…dwarf-catchpole`, `max_stamina: 7`, `amount: 4`
  - captain `statblock: scc.v1:…dwarf-warden`
- **Result:**

  | Case | Pool | Bonus flag | Group attributes |
  |---|---|---|---|
  | Builder shape, writable / read-only / preview | 28/28 (7) | absent | `data-captain="up"`, `data-captain-bonus="off"` |
  | Same squad written inline | 36/36 (9) | true | |
  | Builder shape at r9 (deferral on) | 36/36 (9) | true | |
  | Builder shape after Reset encounter + re-parse | 28 | absent | |

- **Why not new:** at 810d577c and on develop, the parse init ran for any authored `max_stamina` with no ref check, so it gave 28 too. r10 restores develop's behaviour for one-minion squads.
- **Prescribe:** a Backlog ticket, out of SC-393 scope ("statblock-sourced 'With Captain' Stamina is never applied to a squad whose minion has an authored `max_stamina`"). The fix would be for phase 3 to settle the captain bonus after the merge, for example by running `applyCaptainBonusTransition(group, minion)` for each live squad minion whose `with_captain` came from the statblock. Check that a persisted pool is not moved on load for blocks that already carry the flag.

### INFO-1: the form preview of a two-or-more-minion ref squad still has no pool (accepted design)
- With the refused Gorrre first and the Rival Summoner as captain, the parse-only mount shows `0/0 (0)` for the squad, with no writes and no NaN. Option (a) deliberately keeps the deferral here.
- In another parse-only case, one minion with a REFUSED ref captain previews `36/36 (9)` (parse binds the not-yet-refused captain), while the live render shows `28/28 (7)` with no captain. That is a preview-only mismatch.
- Both go away with SC-729: the preview should run `resolveRefs`.

## Probe results (parse + resolveRefs on real data-unified notes; throwaway test deleted; tree clean at 5561e4c3)
- **r7 Q1/Q5/D6** (real pipeline):

  | Case | Readout | Captain | Bonus | Writes on load | Squad after an unrelated write |
  |---|---|---|---|---|---|
  | Q1 Gorrre first | `28/28 (7)` | up | on | 0 | byte-identical |
  | Q1 Gorrre second | `28/28 (7)` | up | on | 0 | byte-identical |
  | Q5 Gorrre first, persisted bonus | `28/28 (7)` | up | on | 0 | byte-identical |

  The Gorrre-first refused entry stays as authored.
- **New binding cases** (minion = Dwarf Catchpole with `+2 bonus to Stamina`, second minion = Goblin Spinecleaver; each compared with its inline twin):

  | Case | Result |
  |---|---|
  | One inline minion + ref captain | 36/36, bonus on, captain Dwarf Warden. Matches inline. Preview also 36/36. |
  | One minion + refused ref captain (retainer Angulotl Hopper) | 28/28, no captain, 0 writes. A persisted bonus unwinds to 12/28, the orphan rule, same as an inline squad with no captain. |
  | Two inline minions + ref captain (implicit) | Catchpole 36 with bonus (first squad), Spinecleaver 15. Identical to the all-inline twin. |
  | Two inline minions + refused ref captain | Catchpole 28, Spinecleaver 15, no captain. |
  | Explicit `captain_of: Dwarf Catchpole` on the second squad, ref captain | Catchpole 36 with bonus, Spinecleaver 15 without. Identical to inline. |

- **r9 blast-radius cases** (ref squad compared with its inline twin):

  | Case | Result |
  |---|---|
  | Persisted 20/36 with bonus | Kept, byte-identical. |
  | Hand-edited `amount: 5` | 20/36 kept. |
  | Orphaned persisted bonus | Unwinds 12/28, identical to inline. |
  | Builder shape | See LOW-1. |

  Writable, read-only and preview renders show no NaN and 0 writes on load.

## Gates
- **Full e2e (mine, under `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock`, `npm run e2e`, default shards):**
  - `OBSIDIAN-E2E done: 1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`, rc 0.
  - CTR-W12 ok (798 ms) in this run.
- **jest (mine, 5561e4c3):** `Test Suites: 1 skipped, 331 passed, 331 of 332 total`, `Tests: 1 skipped, 15385 passed, 15386 total`, rc 0.
- **The implementer's r10 logs (read only)**, `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r10-impl/`, written 09:14-09:23, after the 09:09 commit:

  | Gate | Result |
  |---|---|
  | tsc | 0 errors |
  | lint | clean |
  | lifecycle | 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, then 2/3 (G-S112 FAIL = SC-719). Union 63/64. |
  | shots | rc 0 |
  | freeze | `freeze OK (280/280 …)` |
  | parity | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 |

  - Their e2e: 1004/1021, 1 failed (CTR-W12). CTR-W12 passed alone, and in my full run.

## Artifacts
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r11-review/r11-e2e-full.log` (+ `.rc`)
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r11-review/r11-jestfull.log`
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r11-review/r11-probe.json`
