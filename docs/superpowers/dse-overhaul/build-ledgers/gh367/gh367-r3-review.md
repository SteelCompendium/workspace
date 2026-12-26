# gh367 r3: independent review of `e55d1239` (base develop `53d5ae53`)

- **Verdict: FIX.** The design holds. Two small gaps break it when saves are slow, and both have a tried fix.
- **H1 (HIGH, develop does not have it):** clicks on one identical counter are saved into the other, with no Notice. Real Obsidian: 8 of 10 forced Reading view trials on the head, 0 of 10 on develop.
- **M1 (MEDIUM):** when every save takes 500 ms or more, clicks are still lost, also with one card alone in Live Preview. Head 16 of 60 trials bad (46 of 1020 clicks), develop 50 of 60.
- **M2 (MEDIUM, develop does not have it in Reading view):** after an outside edit adds an identical counter above, a card can show another block's unsaved clicks, and clicks on it are refused (4 of 4).
- **Tried fix for H1 and M1:** 6 small changes in one file. The same 60 slow-save trials: 0 bad. The H1 trials: 0 of 10 bad. `test/dom/framework` jest green.
- **Normal speed:** 176 unforced trials per build: 2 bad on both, the same two, the known #376.
- jest on the head: 16481 passed, 4 skipped (section 4 explains the difference). tsc and eslint on `src/framework` clean. The head's `main.js` is byte-identical to r2's.
- **New ticket needed, not from this change:** in an embedded note with two identical callouts, normal slow clicks go into the wrong counter without a Notice. 8 of 8 on develop and head.

`$R` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r3-review`. Obsidian 1.15.1, real mouse input. "Held" = the save's promise is kept back after the real write, as in r1.

## 1. Findings

### H1 (HIGH): `claim` gives a card the identical twin's place while its own save is still running

`src/framework/host/ReadingModeBlockHost.ts:760` (`isTwin`), asked at `src/framework/host/viewRegistry.ts:216`; the wrong write is placed at `ReadingModeBlockHost.ts:1147` (`takePin`).

**Ran** (`$R/plans/claim.json`): two identical counters A and B at 5, Reading view.
1. A clicked 3 times and B twice within one debounce. B is saved first (7), then A (8, held 700 ms).
2. B clicked once more during the hold. Its save (8) starts just after Obsidian has read the note.
3. The redraw draws A, which now reads 8. B's card knows 8 and holds a ticket for 8, so `claim` puts **B's card on A's block**. `isTwin` says "no twin", because the text it was given holds 8 only once.
4. The user clicks A three times. `takePin` places those clicks where B's own save lands.

| | Note after | Right answer |
|---|---|---|
| Develop, 10 of 10 | A 11, B 8 | A 11, B 8 |
| Head, 8 of 10 | **A 8, B 11**, no Notice | A 11, B 8 |

The 10 trials are two each of: two and three counters, one callout, two callouts, embed. All 14 trials with the last save not held are right on both builds, and so are the 4 held Live Preview trials.

Develop makes the same wrong claim. It then places the clicks by the section the card sits on, which is A's. The new pin (rule 4) is what turns the wrong claim into a wrong write. This is the case D11 asked about.

It needs a save of about 400 ms or more. It also turned up without aiming for it, in the random slow-save trials (`rv-three`, 700 ms: 4 clicks in a wrong block, no Notice).

**Fix (tried):** a save still on its way cannot be what the section shows, unless the section is of the card's own block. In `isTwin`:

```ts
const onItsWay = this.undrawn !== null && this.undrawn.result === undefined;
return this.edited !== null && (onItsWay || countByBody(...) > 1) && !this.isEditedBlock(position);
```

### M1 (MEDIUM): with every save slow, the second hand-over misses the latest clicks

`ReadingModeBlockHost.ts:789` (`continueFrom`) and `:708` (`isOwnBody`).

A card that takes over an edit copies the bodies the old card had before its writes. A write the old card has queued but not started is not among them. When that write lands, the taking card does not recognise its own block, so the next card starts from an older number.

**Ran** (`$R/plans/slowall.json`): 17 random clicks per trial, every save held the same time, 15 trials per mode and hold.

| Every save held | Develop: bad trials (clicks lost) | Head | H1 and M1 fixes |
|---|---|---|---|
| 60 ms | 9/30 (11) | 0/30 | 0/30 |
| 150 ms | 16/30 (36) | 0/30 | 0/30 |
| 500 ms | 25/30 (128) | **6/30 (20)** | 0/30 |
| 700 ms | 25/30 (123) | **10/30 (26)** | 0/30 |

- Live Preview has 12 of the head's 16 bad trials, 3 of them with one card alone.
- In the trace I read, the card goes back from 12 to 10 for 2.8 s, the next click counts from 10, and the "changed on disk first" Notice shows.
- I did not sort the 16 by cause. The two fixes together remove all of them.

D1 says "for any length of the other save", and the CHANGELOG bullet promises it. r1 and `G-S367` hold at most two saves, so they do not reach this.

**Fix (tried):** keep a reference to the card taken over from (`takenFrom`). `isOwnBody` also asks it. Clear it where `replacedBodies` is cleared.

### M2 (MEDIUM): an unsaved edit shown on the neighbour after an identical block is added above

`ReadingModeBlockHost.ts:760` (`isTwin`) and `:749` (`isEditedBlock`).

**Ran** (`$R/plans/foreign.json`): three identical counters with no text between them. The middle one (B) is saved as 6 and clicked again. The third one's save is held. Another program adds a counter at 5 on top of the note.

| | A shows | Two clicks on A | B's extra click |
|---|---|---|---|
| Develop, Reading view 4/4 | 5 | saved (7) | stays on B's card (7), note 6 |
| Head, Reading view 4/4 | **7 (B's edit)** | **refused**, card stays at 9, note 5 | lost |
| Live Preview, both builds | 7 | refused | lost |

Cause: `mapLine` reads the added block's lines as A's. `isTwin` then refuses B's rightful claim, so B's card stays on the element Obsidian gave to A. Develop allows that claim.

I saw no wrong write in Obsidian here. The jsdom fuzz has some of this kind in Live Preview (seeds 994 and 1335): one edit is handed to two or three blocks, and later clicks go into the wrong one.

**Fix (partly tried, `$R/r3-fix-B.diff`):** `isTwin` refuses only when the edited block has a unique place on another line. When no place is unique, let the claim through as develop does. With it A's two clicks are saved, in both modes (4 of 4), and all `dom` jest is green. **Not safe to copy as it is:** the red test for M2 still fails at its last step, because B's old pin then lands on A after A reads the same as B. That pin must be refused.

### Low

- **L1. A take-over is confirmed by "a write landed", not by "it landed on this block"** (`:789`). In fuzz seed 1683 (Live Preview; an outside undo while a neighbour reaches the same number) the old card's write fell back to a search by body and landed in the neighbour. Develop has that fallback too. On the head the new card then follows the neighbour for good. Fix: when `from.lastLanded` is not on this card's own line, treat the edit as lost. jsdom only.
- **L2. The landed pin and a swap.** Fuzz seed 2083: two callouts swapped from outside while both read the same. The head writes B's clicks into A, develop into B. jsdom only.
- **L3. Cost in one large callout.** Time from the save to the last card drawn, median, with an unsaved edit pending:

| Layout, Reading view | Develop | Head |
|---|---|---|
| 10 identical counters in one callout | 81 ms | 102 ms |
| 20 identical in one callout | 121 ms | 227 ms |
| **50 identical in one callout** | 82 ms | **2165 ms** |
| 50 identical, no callout | 14 ms | 41 ms |
| 50 different, no callout | 12 ms | 11 ms |
| Long note (12000 lines), two counters | 57 ms | 65 ms |

  Live Preview, 50 in one callout: 63 against 187 ms. With no unsaved edit the two builds are close everywhere. Acceptable; reading each position once per redraw would remove it.
- **L4.** `dropLostEdit` (`:832`) leaves a card alone while it is off the page and nothing asks again. After a failed disk write the card shows the unsaved number when it scrolls back. The next click saves everything (12 of 12).

## 2. Size and tests

**Rules:** I repeated all of r2's rule breaks in my own checkout. Every one goes red.

**Lines no `test/dom/framework` test notices when broken.** These also changed nothing in 1000 fuzz seeds each, so test them or drop them:

| Place | Line |
|---|---|
| `viewRegistry.ts`, `own` | `if (host.lostEdit) host.dropLostEdit()` |
| `viewRegistry.ts`, `unsavedEdit` | the skip when the body equals the section's |
| same | the `entry.claiming` check |
| `viewRegistry.ts`, `editing` | the order "gone ones first" that its comment relies on |
| `viewRegistry.ts:216` | the `hasPendingWrite` half, when the section cannot tell |
| `ReadingModeBlockHost.ts:733`, `noteEdited` | `showsKnown(now)` and the landed fallback |
| `pipeline.ts`, `run` | the `adoptEdit` call (the processor has asked already) |
| `remountReused.ts`, `mount` | the `adoptEdit` call |
| `ReadingModeBlockHost.ts`, `takePin` | `strictIfPart` on the landed pin of a card in an embed |

- **Needed but untested** (breaking them made some fuzz seeds worse): the ticket in `own`; the lost-write guards in `settleSection` and `noteEdited`; the pane check for Live Preview.
- **Also untested,** effect not known: moving `edited` in `rebind`; the guard in `ownWriteAwaitingRedraw`; `lastWriteLine` in `continueFrom`; the other strict-pin lines for embeds; the embed half of the new callout rule.

**`G-S367`:** red on develop, green on the head, and red when the write is not held ("timed out waiting for the first write is held"). It should gain a cell for H1.

**`G-S64`:** the change is no weaker than D9 allows. Only the firing of an already empty timer queue is skipped.

**r2's logs:** the numbers in its report match its log files.

## 3. What held up

| Check | Result |
|---|---|
| Unforced quick clicks, 22 layouts x 8, 2640 clicks per build | 2 bad trials on each build, both #376 |
| Failed saves, 24 pairs against develop | head keeps more in 10, same in 14, never fewer |
| Two panes, 12 pairs | head keeps more in 12 |
| Note closed, Source mode, mode switched, plugin off, 63 pairs | same in 61, more in 2 |
| Keyboard, 3 pairs | same in 2, more in 1 |
| Edit form opened in the window, head only, 18 | 16 open with the current number and save; 2 open nothing (r1's follow-up 3) |
| r2's differences 2 and 3, card scrolled away in a long note, both modes | every click saved on the head, 24 of 24 trials |
| `G-S61`, `G-S64` on the head | green |
| Old card still clickable after the new one is built (Reading view) | no: already off the page |
| Page errors, crashes, unhandled rejections in the fuzz | none |

**jsdom fuzz** (`$R/r3-fuzz.test.ts`): random clicks, slow or failed saves, outside edits, 1 to 4 blocks. 3000 seeds per kind and build; the 2778 with one pane are counted.

| Trials with | Develop | Head |
|---|---|---|
| No outside edit: clicks lost | 565 | 28 |
| Outside edits: a write with a wrong value or in a wrong block | 220 | 137 |
| Outside edits: a card that disagrees with the note at the end | 370 | 119 |
| Outside edits: a later click that goes into a wrong block | 11 | **15** |
| Failed saves: a wrong write | 67 | 2 |

The rows overlap, and some counts come from the model: it lets a card be clicked for some ms after Obsidian would have removed it, and it counts an undo followed by a redo as an outside edit. Use them to compare the builds, not as rates.

## 4. What I ran

- **jest in full, once:** 16481 passed, 4 skipped. The total is r2's 16485. My checkout has no shots cache and sits outside the workspace, so the suites that need those skip; I did not list the three extra skips one by one.
- **Red tests for the implementer:** `$R/headtree/test/dom/framework/r3-findings.test.ts` (copy it next to `edit-follows-block.test.ts` to run it; the `node_modules` link in my trees is gone). All three fail on the head. H1 and M2 pass on develop. The names inside are F1 = H1, F2 = M2, F3 = M1.
- **Tried fix for H1 and M1:** `$R/r3-fix-A.diff`. Red tests for both pass, `test/dom/framework` 6507 passed, tsc clean.
- **With M2 as well:** `$R/r3-fix-B.diff` (it also carries L1). H1 trials 0 of 10 bad, slow saves 0 of 60 bad.

**Before landing, after the fix:** r1's forced reach plan, `slowall` and `claim` from `$R/plans`, and the final battery on the final head.

## 5. Not verified

- r1's reach plan itself was not rerun; `slowall`, `claim` and `lims` cover held saves in its place.
- r1's outside-edit pairs (455) were not rerun on this head. Outside edits were checked by the fuzz and by M2's trials.
- The form trials on develop failed in my script (it did not find the pencil), so there is no comparison there.
- L1 and L2 in real Obsidian. Undo toasts, the negotiation menu, open modals, hover previews and press carry beyond jest and r2's lifecycle run.
- Popouts, touch, mobile, other Obsidian versions.
- The cost runs used 4 to 6 trials per cell. One of them stalled for several minutes on a develop bundle; I did not look into why.

## 6. Follow-ups

1. **New bug, develop and head alike, at normal speed:** a note that embeds a whole note (`![[note]]`) holding two identical callouts, one counter each. Click the lower counter, wait, click the upper one twice: the last click goes into the lower one, with no Notice. 8 of 8 (`$R/logs/embedsame.jsonl`; Reading view and Live Preview, 0.9 s or more between clicks). #376 covers the embed of one heading, where clicks are refused. This one writes the wrong block, so it is worse.

Drive-by fixes: none.

## Artifacts

- `$R/plans/`, `$R/scripts/`, `$R/logs/*.jsonl` (one line per trial): `claim`, `claimfix`, `claimfx5`, `slowall`, `slowfx5`, `foreign`, `foreignfx5`, `embedsame`, `unf`, `neg`, `form`, `scroll`, `cost2`, `cost3`, `lims`, `lims2`; `gs367-*.log`.
- `$R/fuzz/` (tables: `python3 $R/r3-tab4.py D dev,head clean,out,fail,all`), `$R/r3-mutate.log`, `$R/r3-mutfuzz.log`, `$R/r3-jest-full.log`.
- The branch worktree was only read: still at `e55d1239`, `git status` empty. No commits, nothing pushed. My checkout is removed.
