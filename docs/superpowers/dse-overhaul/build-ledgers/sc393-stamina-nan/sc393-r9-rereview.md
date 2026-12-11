# SC-393 r9 — scoped re-review of the r7 MED-1 fix, head 16720a04 (dse develop a6dc9321)

## Executive summary
- **Verdict: LAND-READY.** The r7 MED-1 bug is fixed. In my Q1/Q5/D6 re-runs through the real pipeline (refused Gorrre first or second, Rival Summoner captain), the squad reads `28/28 (7)` with `data-captain="up"` and `data-captain-bonus="on"`. A bonus already in the note survives load. An unrelated write (a hero's turn mark) leaves the squad lines byte-identical. Nothing is written on load.
- Blast radius, through the real pipeline, writable and read-only, ref-bearing squads with no refused creature vs the same squad written inline:
  - Same pool, pool max and bonus flag, with 0 writes on load, for the builder shape (refs + `max_stamina`), statblock-sourced max, inline minion with a ref captain, a bonus persisted mid-fight, and a hand-edited `amount`.
  - An orphaned persisted bonus unwinds exactly as the inline twin does.
  - Reset encounter followed by the re-parse gives 36/36 with the bonus on, same as inline.
  - Two squads with an implicit captain bind to the first squad.
  - An unresolved ref still gives the existing error card. No NaN anywhere.
- **LOW-1 (new, preview only):** the Edit form's read-only preview runs `parse` without `resolveRefs`. A ref-bearing squad there now has no pool and previews as `0/28 (7) … Dying`. Before r8, a squad with an authored `max_stamina` previewed correctly. Nothing is written. Owner's call: narrow the deferral or file a follow-up.
- INFO: `captain_of` naming a minion whose name comes only from its statblock is refused by `validateSquad` in parse. That predates r8.
- Gates:
  - My jest run: `Tests: 1 skipped, 15384 passed, 15385 total`.
  - The implementer's r8 logs (written 08:19+, after the 08:09 commit) match the baselines. I re-ran none of them: lifecycle 63/64 (G-S112 only, the known SC-719), e2e 1005/1021 ok, 0 failed, 16 known-bug, 558/558, shots 656, freeze 280/280, parity 0/0/24.
- Findings: 0 HIGH, 0 MED, 1 LOW, 1 INFO.

## Findings

### LOW-1: the Edit form's preview shows a ref-bearing squad with no pool ("Dying") where it used to be right
- **Where:**
  - `src/elements/initiative/model.ts:525` (`deferSquadDerivations`), with `:560` and `:598`.
  - `src/authoring/FormModal.ts:475` and `:508`. The initiative tracker has no schema, so its form opens in raw mode (`:175`). The preview mounts the view on `parse` output only and never runs `resolveRefs`, so phase 3 never builds the pool there.
- **Scenario:** press the Edit pencil on a builder-made tracker. Each creature carries `statblock:` and `max_stamina:`. Or press it on a squad whose captain alone is a statblock ref.
  - Probe, parse-only mount with a read-only host: the squad previews as `0/28 (7)`, state "Dying", captain `0/0`, in both cases.
  - Before r8, the authored `max_stamina` built the pool in parse: the builder shape previewed `28/28`, and an inline minion with a ref captain previewed `36/36 (9)`.
  - The same preview already showed `undefined #1` and a `0/0` captain for ref-named creatures before r8, so ref-bearing previews were already degraded. r8 adds the wrong pool.
  - Not reachable on any live render, canvas or hover. All of those go through `ElementPipeline.run`, which runs `resolveRefs`, and all were correct in my probes.
- **Fix, owner's choice:**
  - (a) Narrow the deferral to the case it is for. Binding can only change when the group has two or more minion entries and at least one `statblock:` ref:
    `deferSquadDerivations = !!group.is_squad && group.creatures.filter((c) => c.squad_role === 'minion').length > 1 && group.creatures.some((c) => typeof c.statblock === 'string')`.
    A refused or ref captain is already handled: phase 3's orphan reconcile unwinds a bonus parse applied for a captain that then gets refused. Keep the r8 Q1/Q5 tests and add a case for one minion plus a ref captain.
  - (b) Leave the code and file a follow-up: the form preview should run `def.resolveRefs` for elements that declare it. That also fixes the older `undefined #1` preview, so (b) is arguably the real fix.

### INFO-1 (pre-existing): `captain_of` can't name a minion whose name comes only from its statblock
- Two squads, both minions as statblock refs with no `name:`, and the captain's `captain_of: Dwarf Catchpole`. This gives the error card "Captain 'undefined' in squad 'Dwarves' names a 'captain_of' minion ('Dwarf Catchpole') that is not in this group".
- Cause: `validateSquad` runs in parse, before the statblock names are merged. The same happens at 810d577c, so it is not from r8.
- Workaround: write `name:` on the minion entry. No action for SC-393. It could be a Backlog item.

## Probe results (throwaway test files deleted; tree clean at 16720a04)
- **Q1/Q5/D6** (pipeline, real data-unified Gorrre and Rival Summoner):

  | Case | `data-captain` | `data-captain-bonus` | Readout | Writes on load | Squad lines after unrelated write |
  |---|---|---|---|---|---|
  | Q1 Gorrre first | up | on | `28/28 (7)` | 0 | byte-identical |
  | Q1 Gorrre second | up | on | `28/28 (7)` | 0 | byte-identical |
  | Q5 Gorrre first, persisted bonus | up | on | `28/28 (7)` | 0 | byte-identical |

- **Model differential**, parse + resolveRefs on real Dwarf Catchpole (`7`, `+2 bonus to Stamina`), Dwarf Warden and Goblin Spinecleaver. "Same" means the same pool, pool max and bonus as the inline twin, and the squad lines are byte-identical after an unrelated write:

  | Case | Result |
  |---|---|
  | Builder shape (ref + `max_stamina`) | pool 36/36, bonus true. Same as inline. |
  | Statblock-sourced max | 36/36, bonus true. Same. |
  | Inline minion + ref captain | 36/36, bonus true. Same. |
  | Persisted pool 20/36 with bonus | 20/36, bonus kept. Same. |
  | Hand-edited `amount: 5` | 20/36 kept. Same. |
  | Orphaned persisted bonus | Unwinds to 12/28, flag false, exactly as the inline twin (the intended orphan reconcile). |
  | Two squads, Spinecleaver first, implicit captain | Captain leads Spinecleaver (15, no Stamina bonus on its statblock). Catchpole 28 without a captain. Correct per the "first squad" rule. |
  | Unresolved minion ref | Error card "Failed to resolve creature statblock reference …", 0 writes. Unchanged behaviour. |

- **Reset encounter** followed by the re-parse the view runs after a reset (`rebuildFromWrittenReset`):
  - Ref case: group pool 36, max 36, bonus true.
  - Inline case: identical.
- **Pipeline renders:**
  - Writable and read-only: builder shape, inline, ref captain and persisted are all correct, 0 writes, no NaN. The read-only render matches the writable one.
  - Parse-only (the form preview): see LOW-1.

## Gates
- **Mine:** jest at 16720a04: `Test Suites: 1 skipped, 331 passed, 331 of 332 total`, `Tests: 1 skipped, 15384 passed, 15385 total`, rc 0.
- **The implementer's r8 logs**, `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r8-impl/`, all written 08:19 or later, after the 08:09:23 commit:

  | Gate | Result |
  |---|---|
  | tsc (incl. `-p e2e`) | clean |
  | lint | clean |
  | lifecycle | 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, then 2/3 (G-S112 FAIL = SC-719, rc 1). Union 63/64. |
  | e2e | `1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`, rc 0 |
  | shots | rc 0, 656 PNGs |
  | freeze | `freeze OK (280/280 …)` |
  | parity | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 |

  Nothing looked doubtful, so nothing was re-run.

## Artifacts
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r9-review/r9-probe-dom.json` (model differential, reset, renders)
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r9-review/r9-probe-q.json` (Q1/Q5/D6)
- `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r9-review/r9-jestfull.log`
