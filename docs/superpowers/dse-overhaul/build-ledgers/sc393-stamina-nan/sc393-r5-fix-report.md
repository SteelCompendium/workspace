# SC-393 r5 fix report

## Executive summary
- STATUS: DONE. dse branch `sc393-stamina-nan` head `6b0ca455`, 14 commits on **origin/develop bcaf10bc (SC-653)**. Superproject worktree `ef423a9c` (contains origin/main 4f85564f); v2 and steelCompendium.github.io at its pins. Nothing pushed.
- All gate numbers below were measured on the bcaf10bc base. The base moved again (a6dc9321) during the battery; not rebased, per the owner's instruction.
- Fixed: refused creature is refused alone (squad keeps running), refused entries never changed by round/reset, one authored `max_stamina` rule, statblock numeric 0, builder wording, docs/CHANGELOG on SC-419's structure. MED-1 option (a) not built.
- Rebases: onto 48b4c2c5 (conflicts in `docs/initiative-tracker.md` and `CHANGELOG.md`), then c4e67a05 and bcaf10bc (clean).
- Gates: tsc 0, lint clean, jest 15344 passed / 1 skipped, lifecycle 63/64 (G-S112 only, SC-719), e2e 984/1000 ok 0 failed 16 known-bug 558/558, shots 656 (636 + 20), freeze 280/280, parity 0/0/24.

## Rebase conflicts
- `CHANGELOG.md`: kept SC-419's FEATURE bullet and my SC-393 FIX bullet side by side.
- `docs/initiative-tracker.md` (SC-419 rewrote the page): took SC-419's version whole, then re-added SC-393 content in its style after the code fixes: sections "When a creature has no Stamina number" and "Creatures that belong to a hero", `max_stamina` / `statblock` / creature field-table rows, a "Summoner minions can't be tracked yet" bullet under "What works and what doesn't yet", plus a `docs/known-limitations.md` entry. The deferred encounter builder is not mentioned in user docs (SC-407 rule). `test/unit/docs/docsExamples.test.ts` passes (jest full).
- c4e67a05, bcaf10bc: no conflicts. After bcaf10bc two e2e ids collided (`CENSUS-41`, taken by another ticket): mine is now `CENSUS-42`.

## Per finding (all code in `a0697540` unless noted)
1. **Squad with a refused creature**: `liveCreatures` now filters only the refused creature. `EncounterData.setCreatureExclusion` (set by `model.ts`) makes `minionCreatures` and `captainOfSquad` skip refused creatures, so promote/relieve/bonus transitions never touch a refused entry. `InitiativeView.isSquad(group)` (group is_squad AND a live minion exists) replaces `group.is_squad` for squad furniture, so a squad whose minions are all refused runs its captain as an ordinary group, like the builder's orphan captain. The "rest of this squad isn't tracked" note is gone. Proof: `test/dom/elements/initiative-stamina-state.test.ts` "r5: a refused creature in a squad is refused alone" (repro D4: 4 Gorrre + Rival Summoner captain: Gorrre row is a message with no controls, captain has detail row, group turn, `60/60`, no squad furniture; the group turn writes only `has_taken_turn`); unit `initiative-stamina-state.test.ts` "only the refused creature is set aside, in a plain group and in a squad".
2. **MED-1 option (a)**: not built.
3. **LOW-1**: `clearTurnState` (`model.ts`) and `resetEncounter` (`EncounterData.ts`) skip refused creatures and all-refused groups. Proof: unit "r5 LOW-1": Advance round, Reset turns and Reset encounter each leave the refused entry deep-equal to the note's own parse (group `has_taken_turn`, instance `current_stamina: 12`, `actions.main`, conditions), while the live hero and group still reset; Reset encounter still resets a live creature next to a refused one.
4. **LOW-2**: `docs/initiative-tracker.md` ("Creatures that belong to a hero") and `CHANGELOG.md`: only that row is refused; the rest of the group, a squad's other minions and its captain, keeps running; nothing in the refused entry is changed, including by Advance round, Reset turns and Reset encounter.
5. **LOW-3**: `readAuthoredMax` (`src/model/StatblockStamina.ts`): usable iff finite positive integer as number or string (`1e3`, `"1e3"` -> 1000); every other value is "not set" with the value quoted (badge `Stamina not set: max_stamina says "0"`, the author's own line is written back); `.nan`/`.inf` quote nothing and are dropped; `''`/null are absent (statblock fallback); `normalizeAuthoredMax` clears them. A statblock numeric 0 is "not set" quoting `"0"` (`mergeStatblockStamina` no longer short-circuits on falsy). Set max window still rejects decimals. Builder uses the same reader. Proof: `test/unit/model/statblock-stamina.test.ts` (22-row table incl. the whole review matrix) and `initiative-stamina-state.test.ts` "r5 LOW-3" (through parse + resolveRefs: matrix, `.inf/.nan`, `''`/null, statblock 0). Note for the owner: a hand-typed `max_stamina: 0` badge now quotes the 0 (was the bare badge), per the rule; e2e/DOM expectations updated (`6b0ca455`).
6. **INFO-2**: `heroSideRefusal(name, kind, 'builder')` says "Add it to the Heroes list of the generated tracker."; tracker wording unchanged. Proof: `statblock-stamina.test.ts` and `encounter.test.ts` builder test.
- INFO-1, INFO-3, INFO-4: no action.

## Gates (base bcaf10bc, final HEAD `6b0ca455`; the last two commits change e2e specs only)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest: `Tests: 1 skipped, 15344 passed, 15345 total`, 330 suites passed.
- Lifecycle, one flock hold: parts 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, then part 7 2/3 (G-S112 FAIL, SC-719). Union 63/64. G-S59 passed (no load flake). SC-725: `demo-vault/DS Compendium` and `demo-vault/Harness` did not exist, nothing moved.
- e2e under the flock: `OBSIDIAN-E2E done: 984/1000 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs` (INIT-U01..U05, CENSUS-42 ok).
- shots: rc 0, 656 PNGs. Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0.
- Earlier, on 48b4c2c5 and c4e67a05 (superseded): jest 15267 / 15294 passed; lifecycle parts 1-4 ok at c4e67a05 (aborted for the next rebase).

## Artifacts
- Report: this file. Screenshots unchanged (a-e in `sc393-r3-shots/`; the fixtures' rendering did not change).
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r5-impl/` (`life1..7.log`, `e2e-final.log`, `jest-full-c.log`, `shots3.log`, `freeze3.log`, `parity3.log`).

## Drive-by fixes
- none.

## Follow-ups
- P5 (review LOW-1 family, not in the r5 list): parse runs SC-600 `adjustInstances` before refusal is known, so a refused entry whose `instances` length differs from `amount` is still grown on the next write. Not changed here.
- SC-715 (hero-side squads) will want `isSquad`/exclusion revisited; MED-1 option (a) is Scott's call.
- Base has moved to a6dc9321; the gates above are not re-run there.
