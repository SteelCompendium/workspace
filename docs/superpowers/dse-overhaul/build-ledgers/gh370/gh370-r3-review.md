# gh370 r3 — independent review of `1742fb23` on develop `e79bb5b1`

## Summary
1. **Verdict: FIX** (small, tried). The feature works; one hole in "never comes back" makes the new gate `G-S370` go red about half the time.
2. **F1 (High, gate; Low for a person):** `setTimeout(0)` is not "the end of the task". Right after a real key or click Chromium holds timers until the next frame (measured: up to 51 ms). In Reading view, note away and back inside that gap brings the draft back (26 of 30 tries). `G-S370` cell 6 rv does exactly that: **red in 4 of 8 runs** on the head, idle machine.
3. **F2 (Low):** each plugin off/on leaves one vault listener per party / project card behind for good.
4. Fix for both: 8 lines in `draftBoxes.ts`, 2 jest tests (red on the head, green with it). With it: away and back 0 of 30, `G-S370` 8 of 8 green, my 80 attack cells unchanged but one, a race head has too (F3b).
5. Issue example, both cards, both modes: held. 46 real presses swept across the redraw: head 46 right rows, develop 8 right, 31 lost, 7 `0/0`.
6. Popout (typed in it, moved into it), canvas, hover, embeds, sidebar, mixed RV + LP, rename, rapid saves, undo: held.
7. Two more ways to a number in the wrong identical card (F3), both on develop too; the ledger names only D9. No write without a press was seen.
8. r2's logs exist, belong to `1742fb23` and say what the report says. Its "4 of 4 green" was luck.

## Findings

### F1 — High (gate), Low (person): the hand-over window has a clock after all, and `G-S370` is flaky
`src/framework/host/draftBoxes.ts:60` (`setTimeout(() => holders.delete(this), 0)`), header lines 10-12; `visual-harness/obsidian-lifecycle.mjs:10101-10108` (cell 6).

- What happens: the released card stays in `holders` until a timer runs. After real input Chromium delays timers (and `MessageChannel` tasks too, measured) until the next frame. Trace, Reading view: released 78 / 84 ms, back at 87, new card built 93 / 100, timers run only at 113. The new card finds the old one, same Reading view, same place, and takes the draft.
- Rate, 15 tries per cell, boxes filled with real mouse and keys, then away and back:

| gap before "back" | RV head | RV with fix | LP head | LP with fix |
|---|---|---|---|---|
| none | 13/15 came back | 0/15 | 0/15 | 0/15 |
| until the card is gone (what cell 6 waits for) | 13/15 | 0/15 | 0/15 | 0/15 |
| 20, 40, 80 ms | 0/15 each | 0/15 each | 0/15 each | 0/15 each |

  Filled by script instead of real input: 0 of 12 in all 14 cells. That is why r1's navigation probe and my first pass saw nothing.
- Gate: `G-S370` alone on the head, 8 runs, alternating with the fixed bundle, idle machine: 4 red, every one `6 rv ... away and back [["15","17",true,"2",true]]`. In all: head 4 red of 10, and 2 green at 5x CPU throttle. An idle machine is the bad case, so a loaded battery hides it. It is in part 1 of the `lifecycle` CI check.
- For a person: away and back within one frame (about 50 ms) is not realistic; longer only if frames are slow (inferred). But it breaks D4's "navigated away and back" and the header's "never later" / "No clock is involved".
- develop: no such thing (cells 6 are green there).
- **Fix (tried):** a card that was REDRAWN still has a place when it is released in Live Preview; one whose note left the pane has none. In Reading view the successor has already taken over by then, so nothing is needed after the release.
  ```ts
  view.register(() => {
  	if (!host.drawnPosition()) holders.delete(this);
  	else window.setTimeout(() => holders.delete(this), 0);
  });
  ```
  Also correct the header (lines 8-12), the row in `.repo-docs/architecture.md:74` and the test comment: the end is "at once when the card has no place any more, else the next timer, which can be a frame late". Leave cell 6 as it is: it is now a real guard. Do not "fix" it with a sleep.

### F2 — Low: a vault listener (and the card) is left behind at every plugin off/on
`draftBoxes.ts:59`. When the plugin is turned off, Obsidian redraws open notes while some processors are still registered. Those cards are built on a registry that has already unloaded, so the view is never loaded and never unloaded, and `registerEvent` is never undone.
- Measured, note with one project and one party card, listeners on vault `modify` while the plugin is off, three off/ons: develop 8, 8, 8; head 9, 10, 11 (RV), 12, 13, 14 (LP); with the fix 8, 8, 8.
- Harm: small. The listener does nothing (no position) but holds the dead card and its plugin instance until Obsidian restarts. develop keeps the old plugin instances alive anyway (3 of 3 after GC, base and head alike), so this adds to a leak, it does not start one. Obsidian's own guideline still asks for listeners to be removed.
- **Fix (tried):** in the constructor treat a host whose registry is unloaded like the sidebar: `cx.host instanceof ReadingModeBlockHost && (cx.host.registry as unknown as { _loaded: boolean } | null)?._loaded !== false ? cx.host : null`. (`keepFormOpenOn` in `ReadingModeBlockHost.ts:626` tests the same flag.)

### F3 — Low, same as develop: two more ways a number stands in the wrong identical card
Decision for the owner; no fix asked. The ledger's D9 covers only "upper twin deleted".
- (a) Two identical plain cards, 11 in the upper; ONE outside edit changes the upper block and any line outside it (a sync does that): the 11 is then in the LOWER card. RV and LP, head and develop alike. The hand-over is refused (right), so the old card keeps its boxes, and Obsidian has put that card on the lower block. Fresh at the next redraw.
- (b) Three identical plain cards, Reading view, "Log respite" pressed on all three within 150 ms: 12 of the middle card shows in the FIRST card (7 of 30 tries, table), none at 300 ms. Cause, from a trace: Obsidian redraws all three at once and `ViewRegistry.claim` gives the views to the wrong identical slots; the whole view moves, draft included. Same on develop for a number typed after the press (4 of 45). New with #370: also for a number typed before it, because Log respite no longer wipes the boxes (D3).

| 3 presses, RV, typed before | gap 0 | 60 ms | 150 ms | 300 ms |
|---|---|---|---|---|
| head, "12" in the first card | 3/10 | 2/10 | 2/10 | 0/10 |
| develop | boxes empty | empty | empty | empty |

  Person-reachable only by very fast presses on three identical cards. If wanted: a follow-up on `ViewRegistry.claim`, not here.

### F4 — Low: identical cards lose a draft although their place is known
Ledger, "Still lost": "identical cards that cannot be told apart". More is lost than that. With several filled plain twins or twin callouts, a save in one card empties the filled twin BELOW it: `11,12,13`, middle saved, gives `11,12,(empty)`; three "Log respite" 1.5 s apart leave only `13`. Obsidian reuses the saved card's old element for the twin below and drops that twin's own card, so no new card is built that could take the draft.
- develop is worse: the number of the saved card then stands in the twin (`11,(empty),12`).
- Never wrong, only empty. No fix asked; correct the sentence in the ledger and in the closing comment.

### F5 — Info
- A project block replaced in place by a different project ("Bridge" to "Tower", nothing else changed) keeps the 15 (develop: empty). It cannot be told from an edit of the block. r1 says so; the ledger does not list it as a veto point, and it touches D4.
- One edit that changes two blocks at once empties both cards (accepted in the ledger: "the block and something outside it").
- `1e` or `-` in a number box reads as empty, so after a redraw the box is empty (develop: same). `-3`, `2.5`, `1e3`, `007`, 23 digits come back as typed; `5.` comes back as `5`.
- A press on the UPPER of two identical plain cards held over that card's redraw is not delivered (no row, box keeps 11); develop: no row, and the 11 stands in the lower card. The ledger's "held press now delivered" is true for one card, not for this case.

## Code reading
- Errors in the constructor: nothing new can throw that did not already throw before it. `drawnPosition` is the same read `canPersist` makes earlier in the pipeline. No page error in any cell of any run.
- Hosts that are not `ReadingModeBlockHost` (sidebar, form preview): no listener, no holder, `keep` / `reset` only. An offscreen render of the note while 15 was typed (as an export does): read-only card without boxes, the draft stayed in the page's card.
- `follow` runs before the redraw: vault `modify` first, new card 5-10 ms later (trace). Two extra calls of `drawnPosition` refresh the host's remembered line; I found no path where a write uses it (card writes go through the pin taken at the press).
- I expected a hole in Reading view: the old boxes are blanked when the new card is built, so a press on the old card would log `0/0`. Not real: the old card is already out of the page at that moment (18 of 18: callout, callout with 15 more blocks, embed).
- `Object.assign` puts `value="on"` on a checkbox it fills: harmless.
- Leaks in normal use: 40 redraws with a draft: listener count the same before and after, 0 of 40 old cards alive after GC.
- Holding `holders` open because a popout is used while the main window is hidden (r1's open point): measured with the main window really hidden for 12 s: timers still run in 0-3 ms, away and back is fresh.

## What I ran
Own clones at the two shas; `main.js` built there: head `91fc4fa1...`, base `42d25e6f...`, `styles.css` `9c205eba...` in both, equal to r2's.

| gate, mine, on `1742fb23` | result |
|---|---|
| tsc (incl. `-p e2e`) | clean |
| lint / lint:review | 0 errors 1 warning / 0 errors 42 warnings |
| jest, full | 16581 passed, 4 skipped, 0 failed (16585 in all; r2: 16584 / 1. The 3 extra skips come from a bare clone, not looked up one by one) |
| `G-S342`, `G-S340` | green 2 of 2 |
| `G-S370` | **6 green, 4 red of 10**; 2 more green at 5x CPU throttle |
| `G-S370` on the `e79bb5b1` bundle (r2 had only `beae1017`) | red for the right reason: cells 1-4 both modes and 5; 6 and 7 pass |

r2's logs (`.../gh370-r2-impl-5q/bat2/`): 20 of 20 exit files 0, the logs I opened are headed `1742fb23`. jest 16584 / 1, lifecycle 22+16+9+4+7+4+5 = 67, e2e 1055/1061 with 6 known-bug and 564/564, shots strict OK, freeze 320/320, parity: agree with its report.

### Attacks (real Obsidian 1.15.1, 80 + 30 cells on head and base)
- Real mouse press on Add at 396-440 ms after a neighbour's +, step 2 ms: head `15/17` 23 of 23 in RV and in LP. develop RV: 4 right, 15 lost, 4 `0/0`; LP: 4, 16, 3.
- Two panes both saving, then a press at 385-440 ms: 12 of 12 one row `15/0` per mode; develop `0/0` in 7 (RV) and 10 (LP) of 12.
- Held and right, both modes unless said: RV and LP of the note side by side; the same note embedded twice; the note with its own section embedded; two canvas file nodes (RV); hover preview; sidebar and note with different numbers; popout and main window with different numbers, saves from each, then Add; a pane moved to a popout; 10 saves from two panes 50 ms apart, then one Add (one row); Award held over two saves (5, once); Add followed by a neighbour's + 5 ms later; undo of a line, of a neighbour's +, of a Log respite, of an Add, of a cut (LP); A and B swapped, moved, deleted; twins in one callout; the note renamed (develop the same, including the "not saved" Notice on the next save) and another note given the old name; plugin off and on (fresh, then works); pane closed and reopened (fresh).

### Mutations (12, four jest files)
- Red: `renderChildGone` check dropped (7), ticks not filled (11), surface = pane (10), let go 200 ms later (2), emptied box ignored (1), no host check (3).
- Green: `?? this.position` in `locate` dropped; raw instead of normalised body in "moved"; `follow` for every note (no behaviour, only cost); let go at a microtask; Add / Award resetting after the redraw instead of before (the boxes are built later, so the same with at least one hero).
- The microtask one matters a little: no jest test says the window must reach past the microtasks. `G-S370` does (inferred, not run).

## The fix, as tried
- `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r3-rev-k8w/r3-prescribed-fix.patch` (source, both findings; not the header / docs wording)
- `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r3-rev-k8w/r3-prescribed-tests.patch` (two jest tests; both red on the head, green with the fix)
- Checked: tsc, eslint on the file, 79 jest suites 6556 passed; `G-S370` 8 of 8 green, alternating with the head's 4 of 8; away and back 0 of 150; listeners 8, 8, 8; the 80 cells: one differed (F3b, a race: 2 of 15 with the fix, 1 of 15 without).
- Not run with the fix: full jest, full lifecycle, e2e, shots, freeze. No CSS is touched.

## Not verified
Mobile; a real PDF export and the print dialog (only an offscreen render); GitHub CI; the full battery (r2's was read, not repeated); a heavy page with slow frames, where F1's gap could reach human speed (inferred); the same note away and back with no wait at all (my probe left the pane on the other note, no result).

Drive-by fixes: none. Follow-ups (owner's call): `ViewRegistry.claim` with identical cards saved together (F3b).
Worktree `gh370` untouched: `git status --porcelain` in the plugin repo empty before and after, head `1742fb23`.

## Evidence
`/tmp/claude-1000/s/281410877227/scratchpad/gh370-r3-rev-k8w/`
- probes: `r3-race.mjs`, `r3-att.mjs`, `r3-att2.mjs`, `r3-nav.mjs`, `r3-nav2.mjs`, `r3-gc.mjs`, `r3-val.mjs`, `r3-slow.mjs`, `r3-all*.mjs`, `r3-trace.mjs`; run with `r3-run.sh <tag> <bundle> <probe>`
- logs in `logs/`: F1 `rep-head-1..8.log`, `rep-fix2-1..8.log`, `navf-head.json`, `navf-fix2.json`, `s370fix.log`; F2 `gc-*.log`; F3 `att2-head.log`, `att2-base.log`, `all2-*.log`, `all3-base.log`, `trace.json`; attacks `att-head.json`, `att-base.json`, `att-fix2.json`; sweep `race-*.log`; `mut.log`; `s370base.log`
