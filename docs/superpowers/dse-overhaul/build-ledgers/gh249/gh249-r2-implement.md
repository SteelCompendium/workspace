# gh249 r2: implement

## Executive summary
1. DONE. D1, D2, D3 implemented on branch `gh249`, head `1c4eb710`, base `b16117e2` (origin/develop had not moved). Tree clean, nothing pushed.
2. Menu closes in a `NegotiationView.unload()` override unless `host.ownWriteAwaitingRedraw?.()`; the reset Notice follows a true `persist()`.
3. jest 16346 passed / 2 skipped (+14), tsc clean, lint 0 errors 1 warning, lint:review 0 errors 42 warnings, build exit 0.
4. Negotiation e2e folder 103/103 (+5: O20, O21, O22, O23, L10); the 5 new ones 5/5 in 3 separate runs.
5. Red on base: 11 of 14 jsdom tests, and e2e O20, O21, O23. The rest are guards.
6. Not run: full e2e, lifecycle, shots, freeze, parity.
7. One follow-up (inferred): pinned sidebar, outside edit inside 400 ms after choosing Reset still says "reset".

## Commits (base b16117e2c10d50a4079be01f7780d7c247e39caa)
- `028d40da` fix(negotiation): close the options menu with its card, and say "reset" only once saved (#249)
- `b85134be` test(negotiation): a save not yet landed does not keep the options menu (#249)
- `fd6a7da3` test(e2e): the negotiation options menu across a redraw (#249)
- `1c4eb710` test(e2e): drop an unused import in the negotiation menu spec (#249)

## What changed
- `src/elements/negotiation/view.ts`: `optionsMenu` field, set on open, cleared by `onHide` only if it still holds that menu; `unload()` override hides it; `resetNegotiation` shows the Notice only when `await this.persist()` is true.
- `src/framework/host/BlockHost.ts`: optional `ownWriteAwaitingRedraw?(): boolean`.
- `src/framework/host/ReadingModeBlockHost.ts`: implements it: a ticket on its entry for the current `knownBody`.
- `src/framework/host/viewRegistry.ts`: `hasTicket(entry, body)`, reuses the claim-window match, consumes nothing.
- `test/mocks/obsidian-core.ts`: `Menu.hide()` / `onHide()` / `hidden`.
- `test/dom/elements/negotiation-options-menu.test.ts` (14), `e2e/specs/negotiation/menu-redraw.e2e.ts` (5), manifest scenario ids, `CHANGELOG.md` bullet.
- `docs/negotiation-tracker.md` near line 181 ("a short notice confirms it") is still true; not changed.

## Callback order (the trap)
- Read in Obsidian 1.14.4 `app.js`: `Component.unload` pops children first, then registered callbacks LIFO, then `onunload`. The jest mock does the same. So a callback registered in the negotiation constructor would run before `flushPersist()`.
- Two independent protections, so the order does not matter: (a) the override asks the host before `super.unload()`; (b) the ticket must match `knownBody`, which moves only when a write has been spliced into the note.
- Measured in jsdom: moving the check after `super.unload()` alone leaves all 13 tests of that moment green (the outside edit makes the flushed write drop, so `knownBody` never matches). Replacing (b) with "any ticket" turns OM04 and OM05 red.
- Real Obsidian's `Menu.onHide` holds one callback (`this.hideCallback = e`), called by `hide()`.
- The required case (seal click, menu open, outside edit inside 400 ms) is OM03 (jsdom). It has no e2e twin.

## Tests red / guard on b16117e2 (base `src/`, new tests and mock)
jsdom, 11 failed / 3 passed:
- Red: OM01 outside edit closes; OM03 pending edit + outside edit; OM04 own save older than the claim window; OM05 save still in flight; OM06 note closed; OM08 late `onHide` of an older menu; OM09 Notice waits for the write; OM10 false write; OM11 rejected write; OM12 host can no longer persist; OM13 Reset on a replaced card says only "not saved".
- Guards (green on base): OM02 own-save redraw keeps the menu and Reset works; OM07 a menu the user closed is not touched again; OM14 Reset on an already-initial negotiation still shows the Notice.

e2e, base 2/5:
- Red (timeout "the menu to close with its card"): NEGO-O20 (Reading), NEGO-O21 (Live Preview), NEGO-O23 (sidebar, anchor lost).
- Guards: NEGO-L10 (LP own save, menu survives), NEGO-O22 (sidebar in-place refresh).
- O20 / O21 stop at the menu step on base, so their later assertions (Notice, focus, Patience) were not exercised red.

## Gates (measured)
| Gate | Result |
|---|---|
| `npm run tsc` (both projects) | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npx jest` (no built bundle present) | 16346 passed, 2 skipped, 16348 total; 351 suites passed, 1 skipped |
| `npm run build` | exit 0 |
| `npm run e2e -- --element=negotiation` | 103/103 ok, 0 failed, 0 known-bug, 12 spec files, 4 shards |

- Deltas: jest +14 passed (16332 to 16346), skipped unchanged; e2e +5 scenarios. Full e2e would be 1045/1052 (inferred, not run).
- jest and build ran at `fd6a7da3`; `1c4eb710` only removes an unused e2e import. tsc, lint, lint:review and the e2e folder ran at `1c4eb710`.
- Load average 10 to 27 during runs; no failure was attributed to load.
- e2e logs carry `WARN webdriver: Request encountered a stale element` (2 per run of the new spec; also from `live-preview.e2e.ts`, a spec this branch does not change). All tests passed.

## Not verified
- Full e2e, lifecycle, shots, freeze, parity.
- Popout windows, native OS menus, mobile (there `onHide` fires after the close animation), callouts, embeds, hover previews, canvas.
- NEGO-L10 drives the seal and the options button by scripted `click()` in one page task, to stay inside the 400 ms debounce; it first clicks the already-open tab (no write) so the driver's note-integrity check knows the block is edited.

## Drive-by fixes
None.

## Follow-ups
- Pinned sidebar: Reset chosen, then an outside edit within the 400 ms debounce. `update()` replaces `this.model`, the pending write serializes the NEW model and succeeds, so "reset" is shown although the reset was lost. Inferred from code, not measured. A possible guard: show the Notice only if `this.model` is still the one that was reset. Left out because D2 keys the Notice on the write result.
- D4's remainder is unchanged.

## Artifacts
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r2-v9q4/logs/` (`jest-red3.log` base jsdom, `e2e-base.log` base e2e, `e2e-rep1.log` to `e2e-rep3.log`, `gate-jest.log`, `gate-build.log`, `gate2-tsc.log`, `gate2-lint.log`, `gate2-review.log`, `gate2-e2e.log`)
- Scripts: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r2-v9q4/scripts/`
- Base-run failure bundles: `/home/scott/code/steelCompendium/worktrees/gh249/draw-steel-elements/e2e/.out/20261225-164930-0a2b/`
