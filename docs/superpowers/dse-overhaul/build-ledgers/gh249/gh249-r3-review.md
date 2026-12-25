# gh249 r3: independent review of `1c4eb710` (base `b16117e2`)

## Executive summary
1. Verdict: **LAND**. No BLOCKER, HIGH or MEDIUM. 3 LOW, 6 INFO. D1, D2, D3, D4 are met as measured.
2. The issue's bug is gone in real Obsidian 1.14.4: Reading view, Live Preview (LP), callout, embed, popout. It reproduces on base in the same probe.
3. **D5 as r2 described it does not happen.** Pinned sidebar, Reset, outside edit 0 to 400 ms later: 16 of 16 runs said only "not saved". The sidebar settles the pending save before it replaces the model.
4. A narrower false "reset" does exist in the sidebar (L1): Reset chosen while an EARLIER save is in flight and being refused. 2 of 2, only with that save slowed to 40 and 300 ms.
5. The proposed guard ("still the model that was reset") fixes L1, 2 of 2, with no true Notice lost. Whether to take it is your call; the sidebar is behind `experimental`.
6. Mutants: all five in the brief turn a jsdom test red. Of six extra ones, one survives (check moved after `super.unload()`), and it changes no behaviour I can find.
7. Gates: tsc 0, lint 0/1, lint:review 0/42, jest 16346 / 2 skipped, negotiation e2e 103/103.
8. Tree restored: clean at `1c4eb710`, nothing committed or pushed.

## Findings

### LOW
**L1. Pinned sidebar: "reset" can still be said for a lost reset, in a very short window.** `src/elements/negotiation/view.ts:340`
- Scenario: a seal click is waiting to be saved; the block changes outside; the panel writes the waiting save (refused, "not saved"); Reset is chosen while that write is in flight. The panel then replaces the model, Reset's own write saves the NEW model and returns true.
- Measured with the write delayed 300 ms and 40 ms (one run each): Notices "not saved", then "Negotiation reset to initial state"; note still Patience 1. With an undelayed write the window is only the write's own duration; I did not hit it.
- Fix: `const model = this.model;` before `resetData()`, then `if ((await this.persist()) && !this.undoIsStale(model)) new Notice(...)`. `undoIsStale` (`framework/view.ts`) already exists and shows the "not saved" Notice. Diff: `gh249-r3-d5-guard.diff`. Needs one test. I ran only the sidebar probe with it, not jest.
- Base says "reset" at the click in every case (read, not measured in the sidebar).

**L2. A menu kept over an LP own save has no owner afterwards, so nothing closes it.** `src/elements/negotiation/view.ts:119`
- This is D4's remainder, but wider than D4 says: not only a later outside edit, also closing the note, switching file, or disabling the plugin. Measured 2 of 2 each: the menu stays on screen, and Reset then writes the closed note, or writes with the plugin disabled, and says "reset" (true, the note was reset).
- Pre-existing: base does the same, and does it in every close / switch / disable case. The branch fixes all of them except this one.
- Needs a seal click, the menu opened before that save lands, then the close with the menu still up. Accept, and widen D4's wording. If you want it closed: let the redrawn card or the plugin's unload take over the menu; I would not add that here.

**L3. The comment "A write that is dropped has the host's own 'not saved' Notice" is not always true.** `src/elements/negotiation/view.ts:334` (D2 says the same)
- A REJECTED write (disk error) shows no Notice, only a console error: the card shows Patience 3, the note keeps 1 (2 of 2 in each view). Base says "reset" there, so this is better than before; silence on a rejected write is pre-existing for every element.
- "Not saved" is limited to one per note per 5 s (`droppedWriteNotice.ts:14`), so a second loss inside 5 s says nothing (read; the base run at t=100 shows the limit working).
- Fix: comment only, for example "A dropped write is reported by the host (at most once per 5 s per note); a disk error only reaches the console."

### INFO
- **I1.** Identical twins: a change to the UPPER block (its own save or an outside edit) closes the menu opened on the LOWER one, both views. On base the menu stayed. The lower card really is replaced, and the changelog says so. Changing the lower block leaves the upper one's menu open.
- **I2.** The `unload()` comment says the override is needed so the flush "must not read as the save being redrawn". The flushed write is asynchronous, so the order does not matter (mutant M7 survives; r2 said the same). The code is fine; the reason given is stronger than the facts.
- **I3.** Pane switched to source mode: the card is not unloaded, so the menu stays, and Reset works and is announced truthfully. Same on base.
- **I4.** `ownWriteAwaitingRedraw` can be true when the redraw is not the own save: a ticket whose redraw never comes lives up to 3 s (hidden Reading view, inferred). I found no visible case; worst result is L2's.
- **I5.** A popout shows the reset Notice in the popout window. `eventsSince().notices` watches the main window only, so an e2e popout test would see none.
- **I6.** Two scripted menus on one card: only the newest closes. I could not reach two menus with real keys (Enter/Space, Space/Space, Enter/Enter) or with a scripted press on another card's button: one menu each time.

## Brief items, measured (2 runs per cell unless stated, all runs agreed)
| # | Case | Result on the branch |
|---|---|---|
| 1 | Outside edit, Reading + LP, real mouse click + Enter | menu gone, no Notice, outside edit kept; keyboard: focus on the new card's options button; mouse: focus not pulled in |
| 2 | Seal, menu, outside edit at 0, 100, 300, 385 ms | both views: menu closed, one "not saved", the outside edit kept |
| 2 | Same at 400 to 1000 ms (save already landed) | Reading: menu closed, nothing lost. LP: menu stays (D4), Reset says only "not saved" |
| 2 | Outside edit fired from inside the own write's `modify` | same as the row above |
| 3 | LP own save, menu open; also two quick seal clicks | menu stays, Reset works, one Notice |
| 3 | Twins, menu on the block that saved (upper or lower) | menu stays; Reset resets that block only |
| 3 | Twins, menu on one, own save of the other | menu on the upper stays; menu on the lower closes (I1) |
| 4 | Callout, embed, popout, both views: outside edit; own save; outside edit or leaf closed 1.1 s after an own save | closes / stays and Reset works / closes |
| 5 | Close, switch file, disable; nothing pending or save pending | menu gone, no console error, no write beyond the pending save |
| 5 | The same after a save landed under the open menu | Reading: menu gone. LP: L2 |
| 6 | Already initial; reset then leaf closed at 100 ms | one Notice each; the landed reset is announced after the close |
| 6 | Write dropped (outside edit 50 or 300 ms after Reset); rejected | "not saved" only; no Notice at all (L3) |
| 7 | Menu on A, then B, then outside edit of B | A's menu replaced by B's; B's menu closes |
| 9 | Sidebar: Reset, outside edit at 0, 5, 100, 200, 300, 380, 395, 400 ms | "not saved" only, 16 of 16; outside edit kept |
| 9 | Sidebar: at 405, 420, 500 ms | reset landed AND outside edit kept, "reset" said, 6 of 6 |
| 9 | Sidebar: edit elsewhere in the note at 100 ms | reset landed and announced |

- "Read-only write": the menu button is not drawn when the card cannot be saved (`view.ts:264`); a host that turns read-only later is OM12.
- Why D5's sequence is safe: `SidebarPanel.handleExternalChange` awaits `view.settlePendingWrite()` before it replaces the model, and the host refuses that write because the block changed.
- Base comparison (1 run per cell): items 1 to 5, popout only for item 4. Items 6, 7 and 9 were not run on base.

## Host method
- Optional, read-only, consumes nothing; one implementer. The two hosts constructed in `src/` are `ReadingModeBlockHost` (Reading view, LP, callouts, embeds, popouts) and `SidebarBlockHost`. The sidebar omits it, so every unload there closes the menu, which is right: its own save does not unload the view.
- Embeds, both views: the card's own save did not unload it, and no ticket was left behind.
- Comments: true except L3 and I2. Changelog bullet: true and plain.

## Mutants (jest: negotiation + viewRegistry + adoption suites, 771 tests)
| Mutant | Red |
|---|---|
| Always hide at unload | OM02 |
| Never hide | OM01, 03, 04, 05, 06, 08 |
| Signal inverted | OM01 to 06, 08 |
| Notice before the write | OM09 to 13 |
| Hide moved behind the early return | OM01, 03, 04, 05, 06, 08 |
| Notice after any write result | OM10 to 13 |
| **Host asked after `super.unload()`** | **none: survives (I2)** |
| `onHide` without the identity check | OM08 |
| `onHide` clearing removed | OM07 |
| Any ticket counts | OM04, OM05 |
| Ticket without the 3 s window | OM04 |

## Gates at `1c4eb710`
tsc (both projects) exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; jest 16346 passed, 2 skipped, 351 suites; `npm run e2e -- --element=negotiation` 103/103, 0 failed. Load average 10 to 38 during runs.

## Not verified
Canvas, hover previews, native OS menus, mobile; two panes on one note as the source of the outside edit; an outside edit typed in the editor; the real width of L1's window. Not run: full e2e, lifecycle, shots, freeze, parity.

## Process notes
- My first mutant run hit my own timeout and left one mutant in `view.ts` for under a minute; restored with `git checkout`, and the remaining mutants were run again from a clean file.
- One probe run was stopped by me (own PID) because its plugin-disable case could not recover; fixed and rerun complete.
- The 4 failures in probe `a` are the driver's console-error check firing on the deliberate rejected write.
- Seal and menu clicks in items 2 to 7 and 9 are scripted; item 1 uses real mouse and keys, item 7's key pairs are real keys.

Drive-by fixes: none.
Follow-ups: none beyond L1 and L2.

## Artifacts (`/tmp/claude-1000/s/281410877227/scratchpad/gh249-r3-p7x3/`)
- `zz-gh249-r3.final.e2e.ts` (probe spec), `gh249-r3-d5-guard.diff`, `scripts/show.py` (prints a probe file)
- `logs/probe-a.jsonl` (items 1, 6, 9), `probe-b` (2, 3), `probe-c` (4), `probe-d` (4 popout, 5, 7), `probe-e` (two menus), `probe-f` (L1), `probe-g` (L1 with the guard), `probe-base` (base)
- `logs/mut-summary-a.txt`, `logs/mut-summary.txt`, `logs/gate-*.log`
