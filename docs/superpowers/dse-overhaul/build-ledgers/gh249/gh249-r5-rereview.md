# gh249 r5: re-review of `1c4eb710..5c15674e`

## Executive summary
1. Verdict: **LAND**. No BLOCKER, HIGH, MEDIUM or LOW in the delta; 2 INFO. L1 and L3 are fixed.
2. L1 in real Obsidian, earlier save slowed to 40 and 300 ms: "not saved" twice, no "reset", outside edit kept (4 of 4). It said "reset" at `1c4eb710`.
3. The guard is as prescribed. OM15 is the only red test without it (1 failed, 14 passed).
4. No true reset went silent in Reading view, Live Preview, the sidebar, or an already-initial negotiation.
5. `undoIsStale` can say "not saved" about a reset that WAS saved, but only if an earlier save takes longer than the 400 ms debounce (measured at 700 ms, 2 of 2). At normal speed: 0 of 12.
6. **Follow-up, pre-existing, not from this ticket:** in that same slow-save case the pinned sidebar writes the old model OVER the outside edit. Same on `b16117e2`, and for a plain seal click too.
7. jest negotiation suites 744/744; e2e `--only` 10/10. Tree clean at `5c15674e`; nothing committed.

## Answers to the brief
- **Guard:** matches `gh249-r3-d5-guard.diff`. The rest of the delta is comments, OM15 and one field on that test's fake card.
- **True resets still announced (2 of 2 each):** Reading view and Live Preview, already initial and leaf closed 100 ms after Reset; sidebar, outside edit at 402, 404, 406, 410, 420 ms or fired from inside the reset's own `modify` (reset and outside edit both in the note, one "reset"); sidebar, prose edited at 100 ms. Live Preview redrawn by an own save: NEGO-L10 ok. Only the sidebar's refresh hands a view a different model, so Reading view and Live Preview never meet the guard (read).
- **Lost resets still honest (2 of 2 each):** sidebar, outside edit at 100, 395, 398, 400 ms: one "not saved".
- **L3 comment:** true. The rejected write logs only (2 of 2 per view).
- develop did not move, so no range-diff.

## INFO
**I1. A false "not saved" for a saved reset.** `src/elements/negotiation/view.ts:342`
- When the write lands and an outside refresh follows at once, the refresh waits for writes in flight before it replaces the model, and `persist()` has resolved by then. 12 of 12 runs correct.
- It needs: a pending save, an outside edit, that save taking over 400 ms, and Reset chosen meanwhile. Result at 700 ms: note holds the reset (Patience 3, Interest 3), card shows the outside edit (Patience 1, Interest 2), two "not saved". `1c4eb710` said "not saved" then "reset" there.
- Does not matter for landing: the harm there is the lost outside edit, not the wording. No change here.

**I2.** In L1's sequence "not saved" appears twice, as r4 expected: once for the seal, once for the reset. Both are true.

## Follow-up (pre-existing, measured on `b16117e2`)
**Pinned sidebar loses an outside edit when a save is slow.** `SidebarPanel.handleExternalChange` and the check in `SidebarBlockHost.replaceSource`
- Sequence: seal click pending; outside edit; the panel's settle write takes 700 ms; the user clicks another seal (or Reset) meanwhile. That click's write is serialized from the old model after 400 ms. The panel then takes the outside body as the one the view holds, so when the old write arrives the "block changed" check passes and it overwrites the outside edit.
- `b16117e2`: note ends Patience 3, Interest 3; the outside Interest 2 is gone (2 of 2 with Reset, 2 of 2 with a seal). The card shows the outside values, so card and note disagree.
- Cause read from the code: `settlePendingWrite()` waits only for writes already in flight when it is called. Likely fix (not tried): repeat it until nothing is pending before adopting the new body.
- Sidebar only (behind `experimental`), needs a write slower than 400 ms. Probably affects other persisted elements; only negotiation was measured.

## Not verified
Full gates at `5c15674e` were not repeated (r4's numbers stand; r6 runs the battery). The slowed saves are a patched `vault.process`, not a slow disk.
The probe run shows 44/48: the 4 failures are the driver's console-error check on the deliberate rejected write.

Drive-by fixes: none.

## Artifacts (`/tmp/claude-1000/s/281410877227/scratchpad/gh249-r3-p7x3/`)
`zz-gh249-r5.final.e2e.ts`; `logs/probe-r5a.jsonl` (delta), `logs/probe-r5x-base.jsonl`, `logs/probe-r5x-1c4.jsonl` (700 ms case); `logs/r5-jest.log`, `logs/r5-mut.log`, `logs/r5-mut.diff`, `logs/r5-e2e.log`
