# gh367 r2: production version of the hand-over

- Status: DONE_WITH_CONCERNS (one ruling needed, section 1).
- Head `e55d1239`, base develop `53d5ae53` (#372). Branch `gh367`, clean, not pushed.
- Full battery green on `b0d887cc` (base `9e399530`): lifecycle 67/67, e2e 1049/1056 0 failed, freeze 320/320, parity 0/0/24.
- On `e55d1239` only tsc, lint, `lint:review`, jest and build ran, all green: jest 16484 passed / 1 skipped.
- `G-S367`: red on the base `main.js` (7 of 7 cells), green on the branch.
- Every r1 rule has a jest test that goes red when the rule is broken in the source.
- **Ruling needed:** the one changed old assertion states rule 4, not rule 17 as D10 says.
- Three small behaviour differences from the prototype (section 5).

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r2-impl`

## 1. For the owner

D10 accepts the changed assertion in `test/dom/framework/reading-mode-host-form-pin.test.ts` "if it only states" rule 17 (a failed disk write leaves the known body alone). It does not state rule 17. It states rule 4: a second `+` in a stale callout window is pinned where the first write landed, where develop made no pin. The assertion is as in the prototype. The same test still ends with the same note value and no Notice.

## 2. Files changed (`git diff 53d5ae53..e55d1239`, 16 files, +1345 / -24)

| File | What |
|---|---|
| `src/framework/host/ReadingModeBlockHost.ts` | the hand-over (prototype), tidied |
| `src/framework/host/viewRegistry.ts` | `unsavedEdit`, `adoptEdit`, `takeOverEdit`, `leaving`; new `editing()` |
| `src/framework/host/remountReused.ts` | `redraw`, the stray-card pass |
| `src/framework/pipeline.ts`, `view.ts`, `registerFrameworkElements.ts` | prototype wiring; indentation fixed |
| `test/dom/framework/edit-follows-block.test.ts` | new, 33 tests |
| `test/dom/framework/reading-mode-host-form-pin.test.ts` | prototype's assertion (section 1) |
| `visual-harness/obsidian-lifecycle.mjs`, `lifecycle-parts.mjs` | `G-S367` (part 7); `G-S64` (n)/(o) per D9 |
| `CHANGELOG.md`, `.repo-docs/architecture.md` | one bullet, one paragraph |
| `visual-harness/README.md`, `.repo-docs/development.md`, `AGENTS.md`, `CONTRIBUTING.md` | scenario count 67 |

`pressCarry.ts`, CSS, manifest and versions are untouched. No AI attribution in any commit. `gh367-r1-proto` is untouched.

## 3. Rules and their tests

Each break was applied to the source alone, the tests run, the file restored. Run before the last six commits; the only later source change is how `own()` calls `dropLostEdit`. Script `$S/mutate.py`, results `$S/mut-final.json`.

| r1 rule | Break | Red | A test that goes red |
|---|---|---|---|
| 9 (written first) | the pin may come from the twin's section | 1 | B deleted outside, card on C, one more click: nothing reaches C |
| 1 | no hand-over / no adopt / no take-over | 12 / 7 / 5 | two twins, embed, callout, Live Preview |
| 2 (running) | no in-flight body | 5 | a write that is running when the redraw comes |
| 2 (landed, not drawn) | own block not found by place | 1 | the card names its own block; the next click lands there |
| 3 | the new card draws the note body | 4 | the "running" test |
| 4 | left element not redrawn / stray pass removed / later pin from the section | 3 / 1 / 2 | three twins: B's card returns, C shows its own |
| 5 | `claim` takes a twin | 1 | both written to the same number, click on B |
| 6 | the new card writes too | 1 | written once |
| 7 | lost edit kept on the card | 2 | refused by an outside edit |
| 8 | a failed taken-over write keeps the known body | 1 | disk refuses; the new card's click carries both |
| 10 | any body / twins not told apart / live card moved / any pane | 1 / 3 / 1 / 1 | one test each |
| 11 | no reconcile / no `leaveTwin` | 1 / 1 | refused card moved onto a twin |
| 12 | a unique body needs a place | 1 | twin inserted above |
| 13 | bare fence read as an opening | 1 | stale line numbers |
| 14 | embed pin not kept | 10 | existing SC-584/594/607 and SC-544 tests |
| 15 | taken-over body unknown to the host | 1 | form opens with the new body and Save lands |
| 16 | adoption off ignored | 1 | `viewAdoption` off |
| 17 | known body not restored | 1 | disk refuses on a card that stays |

Extra checks from the brief:

| Check | Result |
|---|---|
| `leaving` emptied once writes settle | tested; 2 red when never dropped |
| 50 cards, no pending edit | 0 `drawnPosition` reads while drawing (jest spy); 1 red without the early return |
| File deleted with a write held, then plugin unload | tested: nothing left in `leaving` or the registry |
| `setTimeout(leaveTwin)` after unload | by reading: the entry is `released`, so it returns. Popout not run |
| `redraw` on an element off the page | two tests, each red without its guard |
| Block that no longer parses | tested: error card, pending edit refused |
| Nested / canvas card (no section) | tested: given no edit |
| Other elements | stamina bar (Undo pressed after the card moved), initiative tracker |

No rule needs real Obsidian only. Live Preview is simulated in jsdom. In Obsidian, `G-S367` covers rules 1, 3, 4 and 6 with a write that is pending when the redraw comes.

## 4. Lifecycle proof

`G-S367`: seven cells, gates and no timers. It reports through `t.problems()` / `t.cellProblems()` and judges before cleanup (`judgeNow`).

| Bundle | Result | Log |
|---|---|---|
| `main.js` built from `9e399530` (sha `39c8ccaa...`) | `FAIL`, 7 of 7 cells, `0/1 ok`, FAIL screenshots written | `$S/gs367-base-9e.log` |
| branch at `b0d887cc` (sha `96b46322...`) | `ok`: `[6,10]`, `[6,10,5]`, `[6,8]`, `[11]`; `1/1 ok` | `$S/gs367-head-9e.log` |

On the base, the clicked card shows 5 (callout 3, alone 6) right after the redraw, the note ends low and the "changed on disk first" Notice shows. Screenshots: `/tmp/dse-obsidian-lifecycle-tNMKGT/shots/`.

`G-S64` (n)/(o): the only change is that the held timer is fired only if one is still queued. Every value check is as before.

## 5. Differences from the prototype `e634c550`

1. **`viewAdoption: false` now records nothing.** The prototype still pinned later writes and could redraw a refused card with adoption off, against r1 rule 16.
2. **A card whose element is off the page is not released when its taken-over write fails.** The prototype released it and `redraw` then drew nothing: a dead card.
3. **`redraw` draws into an off-page element that is not a Live Preview widget.** The prototype skipped it, so a Reading-view section scrolled away at that moment would come back empty. Found in jsdom; not reproduced in Obsidian.
4. No block position is read when the note has no unsaved edit (the prototype read one per block drawn).
5. Names only: `BeforeWrite` to `UndrawnWrite`, `before` to `undrawn`, `replaced` to `replacedBodies`, one `hasPendingEdit` helper.

## 6. Gates

| Gate | `b0d887cc` (base `9e399530`) | `e55d1239` (base `53d5ae53`) |
|---|---|---|
| tsc, `tsc -p e2e` | clean | clean |
| lint | 0 errors, 1 warning | 0 errors, 1 warning |
| `lint:review` | 0 errors, 42 warnings | 0 errors, 42 warnings |
| jest (shots cache) | 16475 passed, 1 skipped | 16484 passed, 1 skipped |
| build | ok | ok |
| `--check-parts` | 7 parts, 67 scenarios | 7 parts, 67 scenarios |
| lifecycle | 67/67 (21, 16, 9, 4, 7, 4, 6) | not run |
| e2e | 1049/1056 ok, 0 failed, 7 known-bug, 564/564 | not run |
| shots | 656, `shots strict: OK` | not run |
| freeze | 320/320 | not run |
| parity | 0 gaps, 0 undeclared, 24 declared | not run |
| `main.js` sha256 | `96b46322007eedc3801c0b2deeb7ca7e1866b2b73ec93a34ace790f0e3b445f6` | `1977814f40a3d80b107fe25b2059c1f9554521ec69aa41154fb39b38626c3c65` |
| `styles.css` sha256 | `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` | same |

Shots ran strict with a private `HOME` holding the 1.15.1 asar (#349). Lifecycle parts and e2e ran under the host lock. Logs: `$S/gates-9e399530/`, `$S/gates/`.

**One red gate on the way, mine.** The battery on the pre-`9e399530` head failed jest, 2 tests:

```
SC-544: flushPendingWrites re-entrancy guard › a second round on the same registry flushes again (the guard was reset)
SC-544: flushPendingWrites re-entrancy guard › a throw from a sibling does not leave the guard on
  TypeError: host.dropLostEdit is not a function
```

My tidy-up made `own()` call it unconditionally. Fixed by restoring the prototype's guard (`25d2e017`). Log: `$S/gates-d44d9073/jest.log`. No gate was rerun to clear a flake.

An earlier full battery on base `2ed07425` was also all green (`$S/gates-2ed07425/`).

## 7. Not verified

- Lifecycle, e2e, shots, freeze and parity on `e55d1239`.
- Differences 2 and 3 in real Obsidian.
- Popout windows, hover previews, touch, mobile, other Obsidian versions.
- r1's reach trials and unforced-click trials were not rerun.
- A later Undo on a card Live Preview already threw away is not tracked: develop's behaviour.
- A card with two writes in flight, the first failing and the second landing, is treated as failed. Needs a disk fault; not tested.

Drive-by fixes: none.

Follow-ups: none new.
