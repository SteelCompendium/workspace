# SC-393 r3 implementation report

## Executive summary
- STATUS: DONE. dse branch `sc393-stamina-nan` head `dd9ca970` (11 commits on origin/develop `1c7e9c73`), tree clean, nothing pushed. Superproject worktree at `3f2a00df` (ff of origin/main), v2 and steelCompendium.github.io at the superproject pins.
- All 7 of Scott's items and the "fixed regardless" list are built. Stamina is read in one place (`src/model/StatblockStamina.ts`) by the tracker, the legacy oracle and the builder; hero side is decided by SCC code in `src/model/HeroSide.ts`.
- Gates at final HEAD: tsc 0 errors, lint clean, jest 15195 passed / 1 skipped (baseline 15116 / 2; the second skip clears once shots has cached the app css), lifecycle 63/64 (only G-S112, known SC-719), e2e 957/976 ok, 0 failed, 19 known-bug, coverage 545/545, shots 656 (636 + 20), freeze 280/280, parity 0/0/24.
- Evidence screenshots (a)-(e): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r3-shots/`.
- No freeze move, no rebaseline file.

## What was built
Model and loading (`src/elements/initiative/model.ts`, `resolveRefs.ts`, `src/drawSteelAdmonition/EncounterData.ts`):
- `max_stamina` on `Hero`/`Creature` is now optional. "Not set" is a module-private WeakMap record (`staminaNotSetOf`), never an own property, so it is never written.
- Statblock text (`= yours`, `SPECIAL`, `5 | 6`) or `max_stamina: 0` or `.nan` gives "not set". `N | N | N` (all cells equal) is N per minion (pool = N x amount). A quoted `"60"` is accepted. The statblock merge is `== null`, not falsy, so an explicit value always wins; `max_stamina: 0` plus a numeric statblock takes the statblock's number.
- `.nan` repair on load for max, current, temp, group pool, creature pool and pool max. It repairs after the "was this key authored" snapshot, so the corrupted key is rewritten with its real number and no other line changes. An author's `max_stamina: 0` is written back as written.
- NaN guards in `initMinionPool`, `applyCaptainBonusTransition`, `reconcileOrphanedCaptainBonus`. The legacy oracle changed in lockstep.
- `setMaxStamina(actor, n, group?)` is the only writer. It writes `max_stamina` and adopts the derived fills (current Stamina, instances, squad pool) as parser defaults (`adoptAsDefault` in `shared/undeclaredDefaults.ts`), so the note gains one key. The key lands at the end of the entry, where the tracker appends every key it adds.
- Hero-side creatures in Enemy groups: `markRefused`/`refusalOf`/`liveCreatures`. A refused creature is never filled or moved and round-trips byte-identical.

View (`view.ts`, `stateRows.ts`, `src/views/SetMaxStaminaModal.ts`, CSS):
- "Stamina not set" row for heroes and for creature detail rows: grey empty channel, badge quoting the statblock, Set max Stamina button (writable hosts only). No readout, bar or Stamina window. Grid cells of an unset creature show a dash. Turns, conditions and actions still work.
- Set max Stamina window: required whole number above 0, Set disabled until valid, Enter confirms, opened by a click only.
- Refused row: name plus the plain message, no controls. Non-squad group: only the refused creature is set aside. Squad group with any refused creature, or all creatures refused: the whole group shows only messages (a squad is one pool, captain and bonus). Messages per kind: companion, champion, retainer, summon, summoner minion. Summoner minion says "Summoner minions can't be tracked yet." Retainer-summoner minions (`monster.retainer.summoner.minion.*`) use the summoner-minion message (judgment call; they have no hero-side home either).
- NaN-safe: kit stamina bar draws no state word ("Steady") and no NaN for non-finite values; `StaminaEditModal` refuses to open on a non-finite max (message, no heal buttons) and treats a non-finite current/temp as full/0; its preview bar uses the sanitised local.
- Builder (`encounter/view.ts`): hero-side rows are refused in the roster (excluded from EV and hand-off, same message); `max_stamina` comes from the shared parser and is omitted when unknown (was `parseInt||0`).

Docs: `docs/initiative-tracker.md` (Stamina not set, per-minion `N | N`, creatures that belong to a hero, summoner minions can't be tracked yet), `CHANGELOG.md` (7.0.0 FIX bullet), `.repo-docs/architecture.md`.

## Tests added (jest +79 passed)
- `test/unit/model/statblock-stamina.test.ts` (parsers, hero-side, messages), `initiative-stamina-state.test.ts` (items 1, 3, 4, 5, 6; integrity probes: Set-max writes only `max_stamina`; two text entries do not cross-talk; hand-edited fields, conditions and current Stamina survive; `.nan` repair rewrites only the corrupted keys; refused rows round-trip byte-identical), plus a text-stamina ref fixture in `initiative-resolve-refs.test.ts` (live deep-equals the legacy oracle).
- `test/dom/elements/initiative-stamina-state.test.ts` (rows, window, read-only host, refused rows, squad, NaN-safety), builder tests in `encounter.test.ts`, census additions in `e2eCensus.test.ts`, harness fixtures test update.
- e2e: `e2e/specs/initiative/stamina-not-set.e2e.ts` (INIT-U01..U05, including above/below-the-block bytes preserved), `CENSUS-41`, manifest `e2e/manifest/set-max-stamina-modal.ts` (+5 pairs: 540 -> 545), fixture `e2e/vaults/shipped/Initiative/unset-stamina.md`, driver modal kind `set-max-stamina`.
- Harness: 5 fixtures (`initiative/not-set`, `not-set-live`, `refused-companion`, `refused-minion`, `rival-squad`) via a new `statblocks` compendium mode; modal host-leak scenario `SetMaxStaminaModal` (12 scenarios over 11 classes).
- "A page above/below the block survives a Set-max write" is pinned in real Obsidian (INIT-U02), not jsdom.

## Gate numbers (final HEAD `dd9ca970` unless noted)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest: 15195 passed / 1 skipped, 327 suites (run after shots had cached the app css, hence 1 skip, not 2).
- Lifecycle: no new scenario (the set-max prompt rides `openModal` like the Stamina and pool windows, covered by G-S1/G-S2; the skill has no rule requiring one). Run at `7c963416`-era source (later commits touch e2e tests only). Parts 1-6: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4 ok; part 7: 2/3, G-S112 FAIL (known SC-719). Union 63/64.
- e2e (`npm run e2e -- --shards=3`, log `e2e6.log`): `OBSIDIAN-E2E done: 957/976 ok, 0 failed, 19 known-bug, coverage: 545/545 pairs`. Two earlier default-shard runs failed from machine load (other agents' runs at load 20-34: Obsidian start-up timeouts, "did not run" cascades) and one run had SET-X03/X04 fail (settings picker timeout, unrelated, under load).
- shots: 656 PNGs (636 + 20). Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, exit 0.

## Artifacts
- Screenshots (harness, light; dark for a and c): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r3-shots/` (a-refused-companion..., b-refused-summoner-minion..., c-stamina-not-set..., d-after-set-max..., e-rival-summoner-6-6-6...).
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r3-impl/` (`life1..7.log`, `e2e6.log`, `shots5.log`, `freeze2.log`, `parity1.log`, `jest-full-r.log`).

## Drive-by fixes
- none.

## Follow-ups
- The lifecycle G-S112 failure (SC-719) is unchanged.
- A refused summoner-minion squad group also hides any enemy captain in it (squad is one unit). Revisit when SC-715 (hero-side squads) lands.
- Set max Stamina writes `max_stamina` at the end of the entry, not next to `statblock:`; consistent with other tracker-added keys.
- Quoted `max_stamina: "60"` is normalised to `60` on the first write.
- `StaminaEditModal` preview bar still reads `staminaBar.max_stamina` raw elsewhere; the modal now refuses non-finite max up front, so unreachable.
