# SC-733 r1 report

## Executive summary
- STATUS: DONE. dse head `5e6d6994` (branch `sc733-converted-minion`, 1 commit on origin/develop `326bc19c`, unmoved; fetched). Superproject `42f05581` (CHANGELOG.md only; `draw-steel-elements` pointer left unstaged). Nothing pushed.
- Change: new `heroSideRefusalKind(scc, authoredMax)` in `src/model/HeroSide.ts`. It returns null for a `summoner-minion` kind whose entry has an authored `max_stamina` that `readAuthoredMax` accepts (finite whole number above 0, number or string). The tracker's `resolveRefs` and the builder both call it; the builder passes no max, so it keeps refusing.
- Retainer-summoner minions (`monster.retainer.summoner.minion.*`) ARE classified `summoner-minion` by HeroSide, so they are lifted the same way (tested).
- Tracker refusal message for a summoner minion gains: "To use it as an enemy, give it its own max_stamina." The builder's message is unchanged (no hint: it writes no max_stamina).
- Gates at 326bc19c base: tsc/lint clean; jest 15471 passed / 1 skipped; lifecycle 63/64 (only G-S112); e2e 1008/1024 ok, 0 failed, 16 known-bug, 560/560; shots 656; freeze 280/280; parity 0/0/24.
- 14 of the new/updated tests fail with the src change reverted.

## Files changed (dse)
- `src/model/HeroSide.ts`: `heroSideRefusalKind`; tracker-only hint in `heroSideRefusal` (imports pure `readAuthoredMax`).
- `src/elements/initiative/resolveRefs.ts`: calls `heroSideRefusalKind(scc, creature.max_stamina)` (parse already left `max_stamina` only when accepted; rejected values are undefined + "not set").
- `src/elements/encounter/view.ts`: builder calls `heroSideRefusalKind(bareCode)` (same function, no authored max).
- Tests: `test/unit/model/statblock-stamina.test.ts` (reader: accepted/rejected/other kinds/builder), `test/unit/model/initiative-stamina-state.test.ts` (accepted number + string -> not refused, pool 40; captain bonus + deferred pool (48); retainer-summoner minion; 8 rejected values still refused, note byte-identical; companion/champion/retainer/summon with max still refused; hint text), `test/dom/elements/initiative-stamina-state.test.ts` (converted squad draws, refused case now has no max), `test/dom/elements/encounter.test.ts` (builder keeps refusing a summoner minion, no hint). Two existing tests that used a Gorrre WITH `max_stamina: 10` as the refused example were changed to drop that line (the old refused example is now the converted case).
- Docs: `docs/initiative-tracker.md` (hero-side section + known-limitations bullet), `docs/known-limitations.md`, `.repo-docs/architecture.md`, dse `CHANGELOG.md` ([FIX] bullet under 7.0.0, after SC-393). Workspace `CHANGELOG.md` bullet under `## Unreleased` (superproject commit 42f05581).

## Gates (base 326bc19c, final HEAD 5e6d6994; logs in scratchpad `sc733-r1-impl/`)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest (after shots cache): `Tests: 1 skipped, 15471 passed, 15472 total`, 333 suites passed + 1 skipped (baseline 15432, +39).
- lifecycle (one flock hold, 7 parts): 21/21, 16/16, 9/9, 4/4, 7/7, 4/4; part 7 2/3 (G-S112 FAIL, SC-719). Union 63/64. G-S59 passed. SC-725: `demo-vault/DS Compendium` and `demo-vault/Harness` absent, nothing moved.
- e2e (flock): `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs` (no new e2e; no existing e2e covers the refusal text, grep of e2e/ finds no Gorrre/refused).
- shots: rc 0, 656 PNGs. Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0.

## Artifacts
- Logs/scripts: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc733-r1-impl/` (`jest-full.log`, `tsclint.log`, `shots1.log`, `freeze1.log`, `life1..7.log`, `e2e1.log`, `parity1.log`, `jest-base.log` = revert check).
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc733-converted-minion` (dse clone `.../draw-steel-elements`).

## Drive-by fixes
- none.

## Follow-ups
- The shot fixture `initiative/refused-minion` (`visual-harness/entry.ts`) has no `max_stamina`, so it still renders refused (now with the hint sentence); that shot is not frozen (freeze 280/280). There is no shot of the converted-minion squad; add one only if the owner wants a visual.
- The tracker message now reads "Summoner minions can't be tracked yet. To use it as an enemy, give it its own max_stamina." (existing wording kept per brief); the "yet" is slightly at odds with the new hint. Owner may want to reword.
- A summoner-minion entry whose `max_stamina` is authored but rejected still counts as "not set" for the refused row only; the author sees the same refusal message (does not say the value was rejected).

## r1b addendum (wording fix)
- dse head `b1e2edb6` (on top of `5e6d6994`). Tracker text is now "... Summoner minions can't be tracked on the hero side yet. To use it as an enemy, give it its own max_stamina."; builder text unchanged. Files: `src/model/HeroSide.ts`, 3 test files (statblock-stamina, initiative-stamina-state unit + dom). No doc/CHANGELOG quoted the message, so docs, dse CHANGELOG and superproject (`42f05581`) are unchanged.
- Gates: tsc/lint clean; jest 15471 passed / 1 skipped; shots 656; freeze 280/280. e2e/lifecycle/parity not rerun (per owner).
