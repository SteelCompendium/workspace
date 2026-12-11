# SC-393 r4 — independent adversarial review of dd9ca970 (dse develop 1c7e9c73)

## Executive summary
- **Verdict: LAND-READY for the code as built against the ruling, with ONE escalation for Scott (MED-1). Pick FIX-ROUND only if Scott changes the side rule.**
  No HIGH. No NaN is rendered or persisted on any path I could reach. The `.nan` repair writes nothing on load (writable or read-only), and rewrites only the corrupted keys on the next write.
- **MED-1 (escalate the owner's DROP ruling):** the Summoner book makes `monster.minion.summoner.*` statblocks legitimate **enemies**: Rival Summoner, :3740 ("can be replaced with the equivalent minions … within a heroic summoner's portfolio"), and "Converting Minions into Monsters" + "Captain Benefits", :4370-4380. In that encounter (Rival Summoner as captain of four Gorrre) the tracker refuses the minions, says "belongs to a hero … can't be tracked yet", and **hides the Rival Summoner captain**. Probe D4 reproduced it. This is a spec question, not an implementation bug.
- LOW-1: Advance round, Reset turns and Reset encounter still change refused entries in the note. The docs and CHANGELOG say "the note is not changed".
- LOW-2: The docs don't say that a squad holding a refused creature hides its other creatures, including an enemy captain.
- LOW-3: Edge parse inconsistencies, all in defined states (`-3` vs `"-3"`, statblock `0` vs `"0"`, `60.5` accepted vs `"60.5"` error).
- INFO ×4.
- **Gates (mine):** tsc 0, lint clean, jest 15195/1 skipped, lifecycle parts 1-6 all ok (G-S59 failed once under load and passed alone under the lock), part 7 2/3 with G-S112 the known SC-719 failure, so the union is 63/64 = baseline. e2e `957/976 ok, 0 failed, 19 known-bug, coverage: 545/545 pairs` under the shared lock, default shards. Shots 656, freeze 280/280, parity 0/0/24.
- Side classification: 527/527 corpus statblocks match the ruling's prefix rule (93 hero side, 434 Director side, all 46 `monster.rival.*` enemy). Zero mismatches.

## Findings

### MED-1 — the side rule refuses a book-sanctioned Director use of summoner minions and hides that squad's enemy captain (escalate)
- Where:
  - `src/model/HeroSide.ts:13-14`: `monster.minion.summoner.` is hero side, per Scott's rule.
  - `src/elements/initiative/model.ts:324-326`: `liveCreatures` returns `[]` for a squad with any refused creature.
  - `src/elements/initiative/view.ts:1881`: the whole group draws only messages.
- Rules text (`steel-etl/input/summoner/Draw Steel Summoner.md`):
  - :3740, the Rival Summoner: "Any minions that the rival can summon can be replaced with the equivalent minions available within a heroic summoner's portfolio."
  - :4370ff, "Converting Minions into Monsters": "Most minions the summoner can call forth can be turned into Director-controlled enemies …". The **Captain Benefits** bullet at :4380 says "Enemy minions can receive a small bonus while a captain is attached to their squad." The **Number of Minions** bullet says minion statblocks "now account for four minions".
- Scenario, probe D4 (real data-unified notes, real `SccRefProvider`): a Director runs the 1st-echelon Rival Summoner, swaps its summons for Gorrre per :3740, and attaches the rival as captain:
  - Squad: `statblock: scc.v1:…monster.minion.summoner.demon.statblock/gorrre`, `max_stamina: 10`, `amount: 4`, `squad_role: minion`, plus the rival as `squad_role: captain`.
  - Rendered: the group header, then "Gorrre is a summoner minion. It belongs to a hero, so it can't be an enemy. Summoner minions can't be tracked yet.", then "The rest of this squad isn't tracked while it holds a creature that can't be an enemy."
  - The Rival Summoner, the encounter's boss, has **no row, no turn, no Stamina**.
  - An explicit `max_stamina` (the book's Number Adjustments) does not lift the refusal.
  - Workaround: write the minion inline (no `statblock:`), which loses the live statblock.
- Builder inconsistency: the builder hands the same roster off differently (`src/elements/encounter/view.ts:189`). The refused minion row becomes `unresolved`, so `groupRows` turns the captain into an `orphan-captain` and hands it off as a solo enemy group. The builder keeps the captain; the tracker hides it.
- The owner's DROP ruling assumed "a squad mixing a hero-side minion with an enemy captain is invalid input". The Summoner book describes exactly that squad, so I escalate.
- Prescribed (for Scott to pick; no code until he does):
  - (a) An Enemy-group entry for a `monster.minion.summoner.*` statblock with an author-written `max_stamina` counts as a Director conversion and is not refused. This is the smallest change, matches the book's "Number Adjustments", and keeps the refusal for accidental placement.
  - (b) Drop `monster.minion.summoner.` from the hero-side prefixes in enemy groups and keep only companion, champion, retainer and summon. Summoner minions then run as ordinary enemy minions (`N | N` → N already works).
  - (c) Keep the rule, but in a squad with a refused minion run the non-refused captain as a solo group, as the builder already does. Add the inline workaround to the message and the docs.
  - Whatever Scott picks, add a jsdom test for the rival-captain squad.

### LOW-1 — "refused rows are never written" does not hold for Advance round, Reset turns and Reset encounter
- Where:
  - `src/elements/initiative/model.ts:670-692` (`clearTurnState`, used by `advanceRound` and `resetRound`).
  - `src/drawSteelAdmonition/EncounterData.ts:637-683` (`resetEncounter`).
  - Neither skips refused creatures.
- Scenario (probe P4): a note written before this change has a retainer (`monster.retainer`, real numbers, it worked before) in an enemy group mid-fight: group `has_taken_turn: true`, and an instance with `current_stamina: 12` and `actions.main: true`. After the upgrade the row is refused, as ruled. Then:
  - Advance round or Reset turns writes `has_taken_turn: false` on the refused group and `main: false` on the refused instance.
  - Reset encounter deletes the refused creature's whole `instances:` list, including `current_stamina: 12`.
- Meanwhile `docs/initiative-tracker.md:225` and `CHANGELOG.md:28` say "the note is not changed". The implementer's report says refused rows "round-trip byte-identical". That is true only for edits that don't touch them.
- Same family (probe P5): parse runs SC-600 `adjustInstances` and `repairNonFinite` before refusal is known. A refused entry whose `instances` length differs from `amount` is grown on the next write, and its `.nan` keys are dropped. The `.nan` drop is welcome; the growth is not.
- Fix, either way:
  - (a) Skip refused creatures in `clearTurnState`, and wrap `resetEncounter` in `model.ts` so it skips them too, since `EncounterData.ts` cannot see the WeakMap. Skip `group.has_taken_turn` when the group's live creatures are empty, and skip `adjustInstances` for refused entries, which needs the refusal decided before the fill or a post-resolve undo. Add unit tests built on P4's source.
  - (b) Or change the docs and CHANGELOG to "the row's own controls never change it; Advance round and Reset encounter still reset it like every other entry".
  - (b) is cheaper and arguably the right behaviour for a reset.

### LOW-2 — the docs don't say that a refused creature hides the rest of its squad
- Where: `docs/initiative-tracker.md:225` says "The rest of the encounter works as usual". In a squad, the other creatures, including an enemy captain, are not tracked (`view.ts:1881`, `model.ts:326`). The UI note says so; the docs do not.
- Fix: one sentence under "Creatures that belong to a hero": "In a minion squad, one such creature stops the whole squad (its captain too) from being tracked; move it out and the squad comes back." Revisit after MED-1.

### LOW-3 — edge parse inconsistencies (all reach a defined state: no NaN, no throw beyond the existing error card)
Measured by probe P1/P1b through `parse` + `resolveInitiativeRefs`:

| authored `max_stamina` | result |
|---|---|
| `0`, `"0"`, `-3` | "not set", author's value written back |
| `"-3"` | error card "missing or has an invalid 'max_stamina'" |
| `60.5` | accepted as 60.5 (Set max window rejects decimals) |
| `"60.5"`, `"1e3"` | error card |
| `1e3` | 1000 |
| `.inf`, `.nan` | "not set", line dropped on the next write |
| `5 \| 6`, `6 \| 6`, `''`, `null` | error card |

| statblock `stamina` | result |
|---|---|
| `"0"`, `"60.5"`, `"5 \| 6"`, `"5 \|"`, `"0 \| 0"`, `"-3"`, `"1e3"`, `= yours`, `SPECIAL` | "not set" badge quoting the text |
| numeric `0` | error card: `mergeStatblockStamina`'s `!statblockStamina` short-circuits, `src/model/StatblockStamina.ts:106` |
| `06 \| 6`, ` 6\|6 ` | 6 |

- The builder uses the same reader (`statblockStaminaNumber`) and omits `max_stamina` whenever the tracker would say "not set". The two agree.
- Fix (optional):
  - `StatblockStamina.ts:106`: replace `!statblockStamina` with `statblockStamina == null || statblockStamina === ''`, so a numeric 0 statblock is "not set" like `"0"`.
  - `readAuthoredMax` (`:70-80`): treat a quoted negative the same as an unquoted one, or document the asymmetry.
  - The decimal max is pre-existing; leave it.

### INFO
1. Corpus check (P3, real `heroSideKindOf` on all 527 `ds-sb` statblocks in data-unified md-dse, frontmatter `scc`, both bare and `scc.v1:` forms):
   - summoner-minion 52 (49 portfolio + 3 retainer-summoner), retainer 22, companion 14, champion 4, summon 1, none 434.
   - 0 mismatches against the ruling's prefixes. No `monster.rival.*` refused.
   - Matches the r2 JSON (93 hero side).
2. Builder message "Move it under heroes" is shown in the builder, which has no heroes section (it always writes `heroes: []`). The user must move it in the generated tracker. Wording only.
3. A squad minion instance's `current_stamina: .nan` is not repaired (`model.ts` minion `adjustInstances` branch). The old bug never wrote that key (minion instances carry only `id`/`conditions`), and it is never read. Harmless.
4. Quoted `"60"` normalises to `60` on the first write, and Set max appends at the entry end. Both were already accepted by the owner and confirmed.

## Probes run (all against dd9ca970, throwaway test files deleted afterwards)
- Model probe P1-P9 (results `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r4-review/r4-probe-model.json`):
  - parse matrix; corpus classification; refused + round/reset; refused + `.nan`; Set max after a condition edit; two Wolf entries with no cross-talk (set B, reload: A still `= yours`, B 33/33); mixed squad; no-op round trips.
  - The no-op round trips are byte-identical for a not-set hero, a `N | N` squad, and `max_stamina: 0` with a current value.
- DOM probe D1-D5 through the real `ElementPipeline` + `SccRefProvider` with real data-unified notes (results `…/r4-probe-dom.json`):
  - D1: a not-set hero row has no Stamina control. Click, dblclick, contextmenu, Enter and Space on every non-turn/condition/action node opened no window. Its only controls are turn, conditions, actions and Set max.
  - D2: a refused-only tracker (no heroes) renders without error and Advance round writes only `round: 2`. Refused groups first and last render with zero controls. The live middle group's turn works, and nothing in the refused entries is written.
  - D3: a `.nan`-corrupted note writes nothing on load, writable or read-only, and shows no NaN. The first click writes `current_stamina: 20`, `temp_stamina: 0`, the creature's `max_stamina: 10` (statblock, replacing `.nan`) and instance `current_stamina: 10`. No `nan`.
  - D4: the MED-1 repro.
  - D5: dblclick on a not-set squad's cells opens nothing and writes nothing.
- Builder: read `encounter/view.ts:173-195`, `:350-420`. The same reader and the same message function as the tracker.
- Screenshots `sc393-r3-shots/` a-e (+2 dark) eyeballed. They match the ruling:
  - refused card with a dashed border and words;
  - not-set row with an empty grey track, the quoting badge and the Set max button;
  - (d) Wolf live 40/40;
  - (e) Rival's Echoes 18/18 (6) ×3.
  - The state is carried by text, not colour alone.

## Gates (my runs, dse clone at dd9ca970, unchanged tree)
- tsc (`npm run tsc`, incl. `-p e2e`): exit 0, no output. Lint: exit 0, clean.
- jest: `Tests: 1 skipped, 15195 passed, 15196 total`, 327 of 328 suites (matches the implementer).
- Lifecycle, parts 5-7 under the shared flock:

  | part | result |
  |---|---|
  | 1 | 21/21 |
  | 2 | 16/16 |
  | 3 | 9/9 |
  | 4 | 4/4 |
  | 5 | 6/7: G-S59 "(c) … not the geometry under test", write→redraw 4-6 s at loadavg 24-50. G-S59 alone under the lock: 1/1 ok. Load, not a finding. |
  | 6 | 4/4 |
  | 7 | 2/3: G-S112 FAIL "(a) … CRLF slice was not reached", the known SC-719 base failure. G-S108 and G-S115 ok. |

**Union 63/64, which equals the baseline.**

- e2e (`npm run e2e`, default shards, under the lock): `OBSIDIAN-E2E done: 957/976 ok, 0 failed, 19 known-bug, coverage: 545/545 pairs`. This matches the implementer. INIT-U01..U05 and CENSUS-41 ok.
- shots: rc 0, 656 PNGs. freeze: `freeze OK (280/280 …)`. parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0.
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r4-review/` (`r4-*.log`, `r4-*.rc`).
