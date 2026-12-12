# SC-733 r2 — independent review (dse b1e2edb6 on develop 326bc19c; superproject 42f05581)

## Executive summary
- **Verdict: LAND-READY.** 0 CRITICAL / 0 HIGH / 0 MEDIUM / 2 LOW (docs wording) / 3 INFO. The LOWs can be folded in without a re-review; nothing in code needs to change.
- The change is small as promised: one pure function `heroSideRefusalKind(scc, authoredMax)` in `src/model/HeroSide.ts`, called by the tracker (`resolveRefs.ts:183`) and the builder (`encounter/view.ts:188`), plus a tracker-only hint sentence. Diff: 11 files, +202/−22, mostly tests and docs.
- Real-pipeline probe (real `ElementPipeline` + `SccRefProvider`, real data-unified Gorrre, Hulking Chimor, Violent, Rival Summoner, Wolf, Demon Lord's Aspect, Gnoll Gnasher and Source of Earth notes): every behaviour in the brief holds (details below). 25 probe cases. The one red case was a quote-style difference in my own assertion, from the known SC-599 save behaviour, not SC-733.
- Gates (mine, fresh at b1e2edb6): tsc + `tsc -p e2e` clean, lint clean, **jest 15471 passed / 1 skipped** (333 suites + 1 skipped), **e2e `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`** (full run under the flock, load 9→4). Read from the implementer's r1 logs: lifecycle 63/64 (G-S112 = SC-719), shots 656, freeze 280/280 (re-run at r1b), parity 0/0/24. None of these looked doubtful, so I re-ran none.
- LOW-1: the new docs line "A summoner minion can't go under heroes" is false. Under heroes, a real Gorrre is drawn as one hero with 17/17 and no warning. LOW-2: the docs say a retainer with `max_stamina:` is still refused, but the retainer's summoner minions (`monster.retainer.summoner.minion.*`) are lifted.
- Working tree left as found (superproject ` M draw-steel-elements` was there before I started; dse clean). My throwaway probe file was deleted by its literal path. One side effect: the gitignored `main.js` / `styles.css` build files in the dse root were deleted, as the skill's jest protocol says.

## Probe results (real data-unified notes; probe source kept at scratchpad `sc733-r2-review/zz-sc733r2-probe.test.ts.txt`, raw output `probe-out.json`)
| Case | Result |
|---|---|
| Gorrre `max_stamina: 10` / `"10"` / `'10'`, amount 4, real Rival Summoner captain | not refused; 4 minion cells, squad on, detail `40/40 (10)`, captain bound; 0 writes on load; no NaN |
| same + `with_captain_stamina: 2` | `48/48 (12)`, "Captain +2 Sta"; Advance round writes only `round: 2` |
| rejected `0`, `-3`, `60.5`, `"= yours"`, `.nan`, `"0"`, `.inf`, `"60.5"` | refused with the new hint; 0 writes on load; hero turn + Advance round + Reset turns + Reset encounter → 4 writes, the refused entry unchanged in every write (`.nan`/`.inf` kept as authored, as SC-393 intends); no NaN anywhere else. `"= yours"` comes back unquoted (`= yours`): the same string value, the known SC-599 quote-dropping, unchanged from develop |
| no `max_stamina` | refused with the new hint |
| Wolf / Demon Lord's Aspect / Gnoll Gnasher / Source of Earth with `max_stamina: 40` | still refused, each with its own message and no hint |
| Violent (`monster.retainer.summoner.minion`) `max_stamina: 8` ×3 | lifted, `24/24 (8)`; without max → refused "Violent is a summoner minion … give it its own max_stamina." |
| builder: Violent, Gorrre, Rival Summoner rows | Violent and Gorrre refused with the builder text (no hint), Rival resolves; consistent with the tracker |
| mixed: refused Gorrre (no max) first + converted Hulking Chimor (12 ×2, `with_captain_stamina: 3`) + Rival captain | captain binds to the converted minion: `30/30 (15)`, "Captain +3 Sta"; Advance round and Reset encounter leave the refused entry unchanged |
| mixed: converted Gorrre first + Chimor `max_stamina: 0` second + Rival | Chimor refused; Gorrre `48/48 (12)` with captain |
| summoner minion under **heroes** (no max) | drawn as hero "Gorrre" `17/17`, no refusal, no badge (see LOW-1) |

## Findings

### LOW-1 — docs: "A summoner minion can't go under heroes" is not what the tracker does
- `docs/initiative-tracker.md:225-227` (new in 5e6d6994): "**A summoner minion can't go under heroes:** a squad can only live in an enemy group…".
- What happens: the hero loop in `resolveRefs.ts` (phase 1, heroes) has no hero-side check, and `mergeStamina` reads `17 | 17` as 17. A summoner minion listed under `heroes:` is drawn as one ordinary hero with one minion's Stamina (real Gorrre: `17/17`), with no message. A Director who reads "can't" and tries it anyway gets silent, plausible-looking but wrong numbers (one minion, not a squad). The old SC-393 wording ("Summoner minions can't be tracked yet … the tracker has no place for a summoner's minions") did not make that claim.
- Fix (docs only): e.g. "**A summoner minion doesn't belong under heroes:** heroes are single characters, so it would be drawn as one creature with one minion's Stamina; the tracker has no place for a hero's squad yet." Optionally mirror this in `docs/known-limitations.md`. No code change is asked for (a hero-side refusal is SC-715 territory).

### LOW-2 — docs: the retainer's summoner minions are lifted, but the docs say retainers stay refused
- `docs/initiative-tracker.md:221-223` lists `monster.retainer.` as hero side. `:233-235` says "a companion, champion, retainer or summon with a `max_stamina:` is still refused".
- What happens: `monster.retainer.summoner.minion.*` (real data: Violent, Razor, Gorrre, filed under `monster/retainer/…` in the compendium) is the summoner-minion kind (`HeroSide.ts` PREFIXES, longest first), so `max_stamina: 8` lifts it (probe E). The row message does call Violent "a summoner minion", so the UI agrees with itself. Only the docs' list reads as if every `monster.retainer.` code stays refused. The ledger records the lift as accepted, and the architecture doc says so; the user docs do not.
- Fix (docs only): add "(this includes a retainer's summoner minions, `monster.retainer.summoner.minion.`)" to the "applies to summoner minions only" sentence, or list that prefix beside `monster.minion.summoner.`.

### INFO-1 — "a captain's bonus applies / works as usual" needs a hand-typed bonus in practice
No summoner-minion statblock in data-unified has a `with_captain` line (searched `monster/minion/summoner`). So with a converted squad, the bonus appears only when the Director also writes `with_captain_stamina:` (probe A/F) or `with_captain:`. The dse CHANGELOG and the docs are technically right. If wanted, one clause would say it: "if you give it a With Captain Stamina bonus". No action required.

### INFO-2 — dse CHANGELOG: a [FIX] for behaviour that only existed inside 7.0.0
The SC-733 bullet's "Before:" describes SC-393's refusal, which no released version had: 6.0.x showed NaN. The SC-393 bullet just above still ends "Summoner minions can't be tracked yet, and their message says so." There is precedent for a fix inside the same release (the SC-710 bullet in the same section), and the two bullets read fine together, so this is acceptable. Folding a half-sentence into the SC-393 bullet ("…unless the entry has its own `max_stamina:`, SC-733") would read slightly better for 6.x upgraders. The owner decides; no action required.

### INFO-3 — a rejected `max_stamina` shows the same hint as a missing one
`max_stamina: 0` gets "give it its own max_stamina" while it visibly has one. The owner already dropped this follow-up (ledger r1). I agree it is acceptable.

## Code review notes (no findings)
- `heroSideRefusalKind` lifts only `kind === 'summoner-minion'` with `readAuthoredMax(...).kind === 'number'`. That is the same reader SC-393's parse uses, so the tracker and the reader cannot disagree. `resolveRefs.ts:183` passes `creature.max_stamina` before `mergeStamina` runs, so a statblock-derived value can never lift the refusal. A refused creature never gets a merged max, and parse sets a rejected value to `undefined`. The builder passes nothing (its rows have no `max_stamina`) and keeps refusing. Every other caller of `heroSideKindOf` was switched; `markRefused` has only this one call site.
- The hint is tracker-only (`where === 'builder'` keeps the old sentence), and the builder test pins that.
- Tests: the implementer's 39 new or changed jest tests match the brief. The two existing tests that used a Gorrre WITH `max_stamina: 10` as the refused example were rightly changed to drop that line.

## Gates (reviewer, b1e2edb6)
- `npm run tsc` rc 0; `npx tsc -p e2e --noEmit` rc 0; `npm run lint` rc 0 — `sc733-r2-review/tsc.log`, `lint.log`
- `npx jest` (main.js/styles.css removed first): `Tests: 1 skipped, 15471 passed, 15472 total`, `Test Suites: 1 skipped, 333 passed`, rc 0 — `jest.log`
- `flock /tmp/dse-full-gate.lock npm run e2e`: `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`, pointer parked, rc 0 — `e2e.log`
- Implementer logs checked (`sc733-r1-impl/`): life1-7 = 21+16+9+4+7+4+2 = 63/64, the only FAIL G-S112 with the SC-719 CRLF-slice signature; shots2 656 PNGs with every in-run OK line; freeze1/freeze2 `freeze OK (280/280 …)` (freeze2 at r1b); parity1 `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` rc 0. No e2e, lifecycle or harness test checks the refusal text (grep), so r1b's wording change cannot affect lifecycle or parity.
