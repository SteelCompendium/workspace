# SC-393 r7: scoped re-review of the r4 fixes, head 810d577c on dse develop a6dc9321

## Executive summary
- **Verdict: FIX-ROUND, for one small regression the r5 squad fix introduced (MED-1 below).** Everything else is as the owner ruled.
- Checked and fixed:
  - Repro D4: the Rival Summoner captain now has a row, a turn and 60/60. The Gorrre row is message-only, and nothing is written on load.
  - LOW-1: Advance round, Reset turns and Reset encounter leave refused entries byte-identical (probes Q2-Q4).
  - P5: a refused entry with `instances` != `amount` is never grown, and its `.nan` is kept as authored (the owner accepted that).
  - LOW-3: the parse matrix now follows the owner's rule.
  - LOW-2: docs updated.
  - INFO-2: the builder wording is fixed.
  - MED-1 option (a) is not built.
- **MED-1 (new):** a live minion squad gets the wrong captain bonus when a refused minion is listed **before** it in the same squad group and the captain has no `captain_of`. Parse binds the captain before refusals are known.
  - Effect 1: a fresh squad's pool is built without the bonus (20/20 (5) instead of 28/28 (7)), while the group shows a bound captain.
  - Effect 2: a bonus already in the note is unwound on load, and the next unrelated write saves `minion_stamina_pool: 20`, `captain_bonus_active: false`.
- Rebase check: the docs and CHANGELOG diffs against a6dc9321 only add lines (59+, 3 table rows reworded). No SC-419 or later content is lost, and the new content matches the final behaviour.
- Gates:
  - jest, my run: 15381 passed / 1 skipped.
  - The implementer's r6 logs (all written after the 07:11 commit of 810d577c) show tsc and lint clean, lifecycle 63/64 (only G-S112, the known SC-719 failure), e2e 1005/1021 ok, 0 failed, 16 known-bug, coverage 558/558, shots 656, freeze 280/280, parity 0/0/24, every rc 0.
  - Nothing looked doubtful, so I re-ran nothing else.
- Findings: 0 HIGH, 1 MED, 0 LOW, 2 INFO.

## Findings

### MED-1: a refused minion listed first in a squad group strips or withholds the live squad's captain Stamina bonus
- **Where:** `src/elements/initiative/model.ts:559` (parse `initMinionPool`) and `:593` (parse `reconcileOrphanedCaptainBonus`).
  - Both run in `parse`, before `resolveRefs` marks refusals.
  - At that point `minionCreatures(group)` still includes the soon-to-be-refused minion. `captainOfSquad` (`src/drawSteelAdmonition/EncounterData.ts:239-244`) binds a captain with no `captain_of` to `minionCreatures(group)[0]`, which is the refused one.
  - After refusal, the same captain binds to the live squad. Phase 3 of `resolveRefs` (`resolveRefs.ts:242-259`) only builds a pool that is still null and only unwinds orphaned bonuses. Nothing applies a bonus for a captain that became bound.
- **Repro, probe Q1** (unit, parse + resolveRefs). The group is `is_squad: true`, creatures in this order:
  1. `statblock: Gorrre` (`monster.minion.summoner.*`, refused), `amount: 4`, `squad_role: minion`
  2. `name: Goblin`, `max_stamina: 5`, `amount: 4`, `squad_role: minion`, `with_captain_stamina: 2`
  3. `statblock: RivalSum`, `squad_role: captain`

  | Ordering | Pool | `captain_bonus_active` | Captain bound to Goblin? |
  |---|---|---|---|
  | Control (no Gorrre) | 28 | true | yes |
  | Gorrre listed second | 28 | true | yes |
  | **Gorrre listed first** | **20** | absent | yes (`captainOfSquad(Goblin)` = Rival Summoner) |

  - The DOM probe D6 renders the Gorrre-first case as `data-captain="up"`, `data-captain-bonus="off"` and Goblin `20/20 (5)`.
  - Rules: the pool should be (5+2)×4 = 28.
- **Repro, probe Q5:** the same group, Gorrre first, with Goblin carrying a bonus that was already persisted (`minion_stamina_pool: 28`, `minion_stamina_pool_max: 28`, `captain_bonus_active: true`, `captain_bonus_n: 2`).
  - On load, parse's orphan reconcile sees no captain for Goblin and unwinds the bonus.
  - An unrelated write (a hero's turn mark) then saves `minion_stamina_pool: 20`, `minion_stamina_pool_max: 20`, `captain_bonus_active: false` and drops `captain_bonus_n`. That is a silent change of live numbers in the user's note.
  - With Gorrre listed second, the same source writes back unchanged.
- **How the bonus can end up persisted in that ordering:** a UI promote in that group writes no `captain_of`, because `promoteCaptain` sets it only when `minionCreatures(group).length > 1` (`EncounterData.ts:468`), and the refused minion is now excluded. Every later reload then strips the bonus again.
- **Not reachable at dd9ca970:** there the whole squad was refused, so this is a regression from the r5 squad fix.
- **Realism:** this needs a hand-written mixed squad group with the refused minion listed first and a captain that has no `captain_of`. That is the MED-1 ask scenario (portfolio minions next to rival minions under the Rival Summoner) when Scott answers "No".
- **Fix:** in `parse`, do not run the squad derivations (`initMinionPool` at :559 and `reconcileOrphanedCaptainBonus` at :593) for a squad group in which any creature has a string `statblock:` ref. Leave them to `resolveRefs` phase 3, which already runs both after refusals are known and already covers the statblock-sourced-max case the same way.
  - Check that phase 3 then gives the same bytes as today for blocks with no refused creature. The existing jest/e2e byte-identity tests should pin this.
  - Add unit tests for Q1 (Gorrre first: pool 28, bonus on) and Q5 (persisted bonus kept byte-identical on an unrelated write). A DOM test asserting `data-captain-bonus="on"` is optional.

### INFO-1: Reset encounter on a squad group with a live captain clears the group-level pool even if that pool belonged to the refused squad
- Probe Q3: the squad is `minion_stamina_pool: 34` on the group, a refused Gorrre minion and a live Rival Summoner captain (run solo, as intended).
  - Reset encounter clears the group's `minion_stamina_pool` and `has_taken_turn`.
  - The refused creature entry itself is byte-identical.
- The pool sits on the group, not on the refused entry, and the group is still tracked, so this matches the ruling's wording. Only notes from before the upgrade can hold such a pool. No action.

### INFO-2: an authored `''` or null `max_stamina` next to a statblock gets the statblock's number written into the note
- `max_stamina: ''` or a bare `max_stamina:` with `statblock: Ogre` reads as 60, and the next write saves `max_stamina: 60`. The key was present, so it is not treated as an untouched default.
- This is not a regression: the pre-SC-393 merge behaved the same way.
- Worth knowing because the SC-707 autocomplete offers a `max_stamina` key. A user who leaves it blank freezes the statblock's number on the first write.
- No action unless the owner wants `''`/null treated as absent for serialize too.

## Per-check results (brief §1-4)
1. **r4 findings fixed as ruled.**
   - **Squad with a refused creature:** fixed.
     - D4: the captain has a detail row, the group turn, `Edit Stamina` and 60/60. The Gorrre message row has no controls. The "rest of this squad isn't tracked" note is gone. No write on load, and the group turn writes only `has_taken_turn: true`.
     - All minions refused: the captain runs solo (`data-squad` absent), as the builder's orphan captain does.
     - A mixed squad's other minions keep working, with the MED-1 ordering exception.
   - **LOW-1:** fixed. In Q2 and Q4, Advance round, Reset turns and Reset encounter leave the refused entry byte-identical, including materialized `actions`, `.nan`, and the instance count != amount.
     - The group `has_taken_turn` of an all-refused group is untouched.
     - In a mixed group the group fields still reset (correct).
   - **LOW-2:** docs `docs/initiative-tracker.md` "Creatures that belong to a hero" (:208) say that only that row is refused, and that the squad's other minions and its captain keep running.
   - **LOW-3:** re-ran P1/P1b through parse + resolveRefs.
     - Authored values that are "not set" with the badge quoting them (`source: 'note'`), written back as authored: `0`, `"0"`, `-3`, `"-3"`, `60.5`, `"60.5"`, `5 | 6`, `'5 |'`, `6 | 6`, `lots`, `"0x10"`, `[1]`.
     - Accepted as numbers: `"60"` → 60, `1e3` and `"1e3"` → 1000.
     - `.inf` and `.nan`: "not set" with no quote, line dropped.
     - `''` and null: treated as absent. Next to a statblock they fall back to it (60). With no statblock they give the existing "missing" error card.
     - Statblock numeric `0`: "not set" quoting `"0"`.
     - The builder reader is unchanged and still agrees with the tracker.
   - **INFO-2:** fixed. The builder says "… Add it to the Heroes list of the generated tracker." The summoner-minion builder message is unchanged ("can't be tracked yet").
   - **P5:** fixed. Q4: amount 3 with one instance stays one instance through every write path.
2. **Regressions.**
   - Pool math when a squad loses a refused member: correct when the refused minion is listed after the live one. Wrong when it is listed first (MED-1).
   - Turn order: OK.
   - Orphan-captain path: OK.
   - Reset encounter on a mixed squad: OK (INFO-1).
   - `.nan` repair: still writes nothing on load, on a writable or read-only host, and shows no NaN (D3).
3. **Rebase.** `git diff a6dc9321 HEAD -- docs CHANGELOG.md` has 3 removed lines, all in the field tables, each replaced by an extended row.
   - The CHANGELOG SC-393 bullet sits after SC-419's docs bullet and before SC-707.
   - `docs/known-limitations.md` gained one bullet.
   - The anchors `#when-a-creature-has-no-stamina-number` (:127), `#creatures-that-belong-to-a-hero` (:208) and `#what-works-and-what-doesnt-yet` (:707) exist.
   - The content matches the final behaviour, apart from the MED-1 edge.
4. **MED-1 option (a):** not built. A refused summoner-minion entry with an authored `max_stamina: 10` is still refused (D4).

## Gates
- jest (mine, at 810d577c, tree clean): `Tests: 1 skipped, 15381 passed, 15382 total`, 331 of 332 suites, rc 0.
- Implementer's r6 logs, all written 07:11-08:01, after the 07:11 commit of 810d577c, in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r6-impl/`:

  | Gate | Result |
  |---|---|
  | tsc (incl. `-p e2e`) | clean |
  | lint | clean |
  | lifecycle | 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, then 2/3 (G-S112 FAIL = SC-719) |
  | e2e | `1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs` |
  | shots | rc 0 |
  | freeze | `freeze OK (280/280 …)` |
  | parity | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` |

  These match the expected 558/558 and 656 shots. Nothing was re-run.

## Artifacts
- Probe outputs in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r7-review/`:
  - `r7-probe-model.json` (P1, P1b, Q1-Q5)
  - `r7-probe-dom.json` (D3, D4, D6)
  - `r7-jestfull.log`
- The probe test files were deleted, and the dse tree is clean at 810d577c.
