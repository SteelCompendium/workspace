# GH200 r1 implementer report

## Executive summary
- DONE. A roster click writes nothing; the selection lives on the view and in `cx.session`. D3, D4, D6 implemented.
- Commits on `gh200` (base `e79bb5b1`, develop had not moved, not pushed): `3cd02eb2`, `cfdcbf36`, `94292c43`.
- tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42; jest 16578 passed / 2 skipped (+20).
- `main.js` `2708090b2f8babc940f36ef91bc70f10487f2266e6c5fcbdf039b8fb0fea2037`; `styles.css` unchanged (`9c205eba…e25`).
- e2e: 6 elements, 502 ok + 3 known-bug of 505, 0 failed. Lifecycle G-S1, G-S2, G-S342: 3/3 ok.
- Discrimination: G-S2 red with view adoption off; G-S342 two panes reach Ogre #1 -> #2, `removed: true`; INIT-S04 red without the re-store on save.

## What changed
- `view.ts`: `shownInstance(group)` is the one resolver for the detail row and the cells (session pick, else note key, else first with no cell pressed). The click sets the pick and stores it; no `persist()`, `group.selectedInstanceKey` never set.
- The pick is re-stored under the current `blockKey()` by a `persist()` override (every save goes through `persist()`), not by the serializer: at handler time the card is still in the page. `carryState` and the quick-add draft are untouched.
- Choice beyond the brief: a pick names the creature by name + ordinal + instance id (not the index key), so removing a creature above it does not hand the pick to another creature.
- Merge rule: a save merges the view's picks over what the session holds; a view with none writes nothing.
- Reset encounter clears the view's picks and the session slot (current key). Cancel keeps them.
- Also: comments (`EncounterData.ts`, `view.ts`, `obsidian-camera.mjs`), `docs/initiative-tracker.md`, `CHANGELOG.md`. `.repo-docs/` states nothing about it.

## Red on base
New file `test/dom/elements/initiative-selection.test.ts` (20 tests) on unchanged `e79bb5b1` source: 11 failed, 9 passed (`jest-red-on-base.log`). The 9 passing state behaviour base already has (note key shown, fall-through to first, different block key).

## Jest accounting
Base 16558 / 2 skipped. Now 16578 / 2 skipped. Difference +20, all in `initiative-selection.test.ts` (6 in "does not write", 11 in "fresh view", 3 in "key already in the note"). No test removed.

## Changed existing tests (old -> new)
Jest:
- `initiative.test.ts` CB-6: click = 1 write, then a 2nd write with key `1-1` + stamina -> click = 0 writes, 1 write with the stamina only.
- `initiative.test.ts` instance-cell select: one write persisting the key -> no write (title changed); same repaint.
- `initiative.test.ts` "promoting rewires ... persists once": same expectations; the timer advance is now async (the old sync advance had flushed the click's pending write).
- `initiative-default-keys.test.ts` SC-485 captain trio: the reload now opens the captain's cell before comparing readouts (the note no longer says which creature is open).
- `initiative-matrix.test.ts` [S01] 3 rows: "persists the key" -> writes nothing.
- same, "selection in one group does not touch the other": written keys -> no write, screen shows group 2 on `0-2`, group 1 on `0-1` with no cell pressed.
- same, [X05] roster after Reset: click writes `0-2` -> click opens `0-2` with no write; then a turn toggle writes `amount: 3`, 3 cells, 60/60.
- `pressCarry.test.ts`: comment only.

e2e:
- INIT-S01: 1 write, key `0-3` -> no write, no key.
- INIT-K01: key `2-1` -> `1-1` (the note's own, written back) and the Warg Rider still open.
- INIT-NOOP-E01: first click writes -> neither click writes.
- INIT-STAM-E11: 1 write + key -> no write.
- INIT-STAM-E20: selection write lands with the modal open -> turn toggle, then the double-click; `has_taken_turn: true` in place of the key. Probed once: the write was not on disk when the modal was up.
- INIT-AMT-E01/E02: cell click as the save -> turn toggle; same expected creatures.
- INIT-F12, F13, F14, F17, F18, F19, F20, F21, F22, F24, F25: `waitForWrite` -> `expectNoWrite`; same focus and screen assertions. F23 unchanged (the title commit writes).
- New INIT-S02 (Reading view), S03 (Live Preview), S04 (line above, LP), S05 (Reset); ids added to the manifest row of `init.cell.stamina`.
- Driver: `dse.forgetSession()`; `openNote` calls it for `Initiative/` notes (restoring a note no longer resets the selection); the sidebar `pin()` helper calls it. README says so.

Lifecycle:
- G-S2: the write is now the group's turn toggle; asserts the window is Ogre #2's and `has_taken_turn: true` landed.
- G-S342 two panes: pane A picks Ogre #2 then presses Malice + (held). `selected` = pane A shows Ogre #2 and no key in the note; new `saved` = `value: 2` on disk; both required.
- Both scenarios empty the session store (`forgetSession`), else one trial's pick shows in the next (seen: LP two-pane trial started on Ogre #2, `lifecycle-6.log`).

## Gates
- e2e (`--element=`, each under the host lock, `e2e-batch-3.log`): initiative 135/135; minion-pool 44/44; conditions-modal 70/72 (2 known-bug); _census 20/20; authoring 152/152; settings 81/82 (1 known-bug). Coverage gate skipped (partial runs). Full e2e, full lifecycle, shots, freeze, parity not run.
- Lifecycle `--only=G-S1,G-S2,G-S342`: 3/3 ok (`lifecycle-7.log`).

## Discrimination proofs
- G-S2, `viewAdoption: false` in the scratch vault's `data.json` (scratch harness copy): `FAIL: stamina modal closed (gap 150)`.
- G-S342 record, rv and lp alike: `removed: true, clicks: [], before: "Ogre #1", after: "Ogre #2", selected: true, saved: true, grabbed: [true,true]`.
- INIT-S04 with `rememberSelections()` removed from `persist()`: `Expected "Ogre #3", Received "Ogre #1"` (`e2e-probe-4.log`). Source restored byte for byte.
- Scratch probes (not committed): a tracker in a Live Preview callout keeps its pick across a save and a line typed above; Reading view with lines added outside, save, reopen keeps it. Their only failures were the driver's "text outside the block changed" invariant, which the probes cause.

Drive-by fixes: none.

## Follow-ups
- Open PR 329 (#238) adds tests expecting a cell click to write `selectedInstanceKey: "2-1"`; they need changing after this lands.
- The session slot is keyed by the block's line. Entries under an old line stay: a block moved back, or another tracker with the same group and creature names moved onto that line, would pick one up; Reset clears the current line only. An outside edit that moves the block and redraws the card with no save from the tracker loses the pick (note key or first). Collapse state has the same key.
- Two panes (D5): a drawn pane keeps its own pick until redrawn; the pane that saves writes its pick over the session.

## Process notes
- Several scratch edit scripts were written with heredocs, against the brief's footgun note.
- Failing lifecycle runs left `/tmp/dse-obsidian-lifecycle-ncaEdG` (first G-S342 red) and `/tmp/dse-obsidian-lifecycle-JBSPE1` (the adoption-off red); both mine, left in place.

## Evidence (`/tmp/claude-1000/s/281410877227/scratchpad/gh200-r1-impl/`)
`jest-red-on-base.log`, `jest-build-final.log`, `static-final.log`, `e2e-batch-3.log`, `e2e-new-2.log`, `e2e-probe-4.log`, `e2e-e20-8.log`, `lifecycle-6.log`, `lifecycle-7.log`, `lc-scratch/` (scratch harness; symlinks into the worktree).
