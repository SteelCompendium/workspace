# gh367 r8: delta check of `00cb6ec0..90fa2702` (base develop `e79bb5b1`)

- **Verdict: FIX, one condition.** F1, F2, F3 and the guard do what they should. F3's new line breaks "when a save fails on disk, your next click saves both changes".
- **D1 (MEDIUM):** a save lands, the card's next save fails on the disk at once: the unsaved clicks are thrown away with no Notice. 15 of 16 real trials; 0 of 16 before this delta; develop 16 of 16.
- **Tried fix:** add `this.reported &&` at `ReadingModeBlockHost.ts:849`. 0 of 16, and F3 stays fixed (48 trials, no dead card). Framework jest and eslint are green.
- **If you prefer to land as it is:** the result equals develop's, nothing lands in a wrong block. Then the veto point about failed saves in the closing comment is not quite true.
- **Freeze:** none in 48 more trials in Obsidian or 1800 fuzz seeds. With both F1 parts taken out, the guard alone still ends every chain (at most 6 redraws).
- **Guard refuses no right move found:** 0 bad in 222 sampled held-save trials.
- **Parser line:** matches what Obsidian draws, in both modes.
- New tests are red without their fix; `G-S367` is red on `c2be4421` in the two `inline` cells only, green here.

`$W` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r8-delta`, `$R` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r3-review`. My build of `90fa2702` has the same `main.js` as r7's (`59db72cc...`).

## 1. Finding

### D1 (MEDIUM): a card is drawn again from an old section after a failed disk write

`src/framework/host/ReadingModeBlockHost.ts:849` (`twinBehindLostEdit`), reached through `leaveTwin` from `replaceSource`.

**Ran** (`$R/plans/r8-disk0.json`), one counter at 5, Reading view:
1. Click +. The save of 6 is held 600 ms. Click + again during it.
2. 6 lands. The card's next save, 7, starts right away and fails at once, as a read-only file or a full disk would.
3. Obsidian has not drawn the 6 yet, so the section still holds 5. The card knows 6.
4. The new condition reads that as "my block holds another body" and draws the card again from 5. The 7 is gone.
5. One more click later.

| Layout, 4 trials each | Right answer | Head | Before (`00cb6ec0`) | Develop | With the tried fix |
|---|---|---|---|---|---|
| One counter | 8 | 7 in 3, 8 in 1 | 8 | 7 | 8 |
| Two counters | 8 | 7 | 8 | 7 | 8 |
| Two in one callout | 8 | 7 | 8 | 7 | 8 |
| Embedded note | 8 | 7 | 8 | 7 | 8 |

- When the failing write takes 100 ms, the redraw comes first and nothing is lost (12 of 12). So it needs a slow save and then an instant failure on the same card.
- In Live Preview with one card I tried only the 100 ms version. There the failed click is lost on all builds.
- r3's 24 failed-save pairs do not reach this: 14 same as develop, 10 more kept, all equal to `c2be4421`.

**Fix (tried, `$W/r8-fix.diff`):** F3 is about a write that was *refused* because the note changed. `reported` says exactly that, and `continueFrom` uses the same flag already.

```ts
return now && (!this.isEditedBlock(now) || (this.reported && !this.showsKnown(now))) ? now.body : null;
```

- **Test:** the two `P1` tests in `$W/r8-probe.test.ts`. Both are red on the head, green before the delta and with the fix.
- **Docs:** the last-but-three sentence in `.repo-docs/architecture.md` ("a card whose write did not land is drawn again when ...") should say "was refused".

No other findings.

## 2. The brief's questions

**1. Freeze.** jsdom fuzz with a cut-off, 40% of the plain notes with two panes:

| Build | Seeds | Most redraws in one trial | Endless |
|---|---|---|---|
| Head | 1800 | 6 | 0 |
| Both F1 parts out, guard in | 1800 | 6 | 0 |
| Place fix out / parser line out, guard in | 600 / 600 | 6 / 5 | 0 |
| Both out and no guard | 600 | cut off | 34, and 9 crashes |

Lines used above the blocks: inline code, a lone fence in a `%%` comment, in an HTML comment and in a list, an unclosed ```` ```js ````, `~~~`, a longer fence.

In Obsidian, 60 trials with such notes, every save held, also with a second pane and embedded: no freeze in the 48 that ran. The other 12 are Live Preview notes that never drew three cards.

| 48 trials, clicks lost | Head | Develop |
|---|---|---|
| Inline code above each block (12) | 0 | 25 |
| A fence in a list (8) | 0 | 18 |
| A lone fence in a comment (28) | 37 | 34 |

The last row is the accepted "as without #367" for blocks the fence list does not see. Clicks that ended in another block there: 5 on the head, 8 on develop.

**2. Guard.** Sample on this build, every trial right: 160 of r1's reach plan (60, 150 and 500 ms), 48 with every save slow (400 to 900 ms), 14 of H1. The M2 and swap trials (20) give the same notes as r4's.

**3. F2 and F3.**
- r5's plan, 48 trials: no card differs from the note, no copied clicks.
- A card thrown away by the new line after a refused write had nothing that could still be saved: it knows a body the note does not hold, so every later write would be refused. An open window over such a card closes with it. I judged that by reading, not in Obsidian.
- D1 is the one case where clicks that could be saved are lost.

**4. Failed saves.** D1. When the failure hits the save a card has taken over, the next click still saves everything, also after two failures in a row (jsdom, `P2` and `P3`).

**5. Parser line.** An opening line with a backtick in its info string is drawn as a card in neither mode, so the plugin no longer sees a block Obsidian does not draw. With inline code above a counter in a quote, Reading view, develop loses all three clicks and the head keeps them. The other callers (sidebar pins, `findGeneratedBlock`) only lose false blocks. By reading.

**6. Fuzz,** new seeds, about 1100 counted per kind. Trials with:

| | Develop | `00cb6ec0` | Head |
|---|---|---|---|
| No outside edit: clicks lost | 226 | 7 | 7 |
| Outside edits: wrong value or block written | 68 | 58 | 54 |
| Outside edits: card differs at the end | 143 | 44 | 22 |
| Outside edits: later click into a wrong block | 9 | 4 | 3 |
| Edits that keep the outline: wrong value or block | 198 | 196 | 194 |
| The same: write into a never-clicked block | 82 | 87 | 87 |
| The same: card differs at the end | 149 | 28 | 11 |
| Failed saves: wrong value or block | 21 | 0 | 0 |
| Failed saves: clicks not in the note | 2709 | 274 | 277 |
| Both, outline kept: card differs at the end | 260 | 70 | 59 |

- The delta improves or holds every row but the failed-saves one (274 to 277). That is D1; the tried fix gives 274.
- The 87 against develop's 82 is not from this delta.

**7. Tests.**

| Taken out | Red |
|---|---|
| The whole delta | 7 tests |
| Both F1 parts and the guard | 4 |
| Place fix only | 1 |
| Parser line only | 2 |

`G-S367` on `c2be4421`'s build: `(inline rv)` and `(inline lp)` report the frozen page, the other cells pass, the run ends normally. On this build: ok.

## 3. Not verified

- Full jest on this head (r7 has it); with the tried fix I ran `test/dom/framework`: 6547 passed, 2 skipped, tsc and eslint clean.
- Full lifecycle, e2e, shots, freeze, parity, as the brief says.
- The sidebar with the parser line, and open windows over a refused card, in Obsidian.
- Popouts, touch, mobile, other Obsidian versions.

Drive-by fixes: none. Follow-ups: none new.

## Artifacts

- `$W/r8-fix.diff`, `$W/r8-probe.test.ts`, `$W/r8-fuzz.test.ts`, `$W/fuzz/` (tables: `r8-main.py`, `r8-storm.py`), `$W/logs/`.
- Obsidian trials: `$R/plans/` and `$R/logs/`, names `r8-disk`, `r8-disk0`, `r8-sample`, `r8-hide`, `r8-hidedev`, `r8-perm`, `r8-info`.
- My checkout is removed and was clean. I did not write to the branch worktree. No commits, nothing pushed.
