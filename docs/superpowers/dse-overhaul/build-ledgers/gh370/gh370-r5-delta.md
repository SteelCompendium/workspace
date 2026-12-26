# gh370 r5 — check of the fix delta and of the feature on top of #367, commit `d06b979b` (develop `fae3f94f`)

## Summary
1. **Verdict: LAND.** Nothing found that must be fixed first. One wrong number in a README (L1); three notes for the ledger.
2. The delta does what F1 and F2 ask and nothing else; header and `architecture.md` are true. The older commits only moved. Branch `gh370` is now `b6059852` on `ebc24649`: `git range-diff` shows the same 4 patches.
3. New "no place" line: a test build that logs every hand-over the old line would have made and the new one refuses saw 0 in 508 redraw trials (254 cells) and 0 in 532 held-save trials. The same build sees it 12 of 12 when I force the F1 case.
4. Registry check: 84 of 84 trials after plugin off/on, update, window reload, sidebar, hover, embed, popout: the feature is on, 15 kept. Listeners while off: 8, 8, 8 (develop the same, `1742fb23` 9 to 14).
5. Mutations: each changed line reverted turns exactly its own new test red.
6. `G-S370` alone: 5 of 5 green (load 22 to 39), 5 more green at load 9 to 11. **Weak evidence for F1**: at such loads `1742fb23` did not show the race either (0 of 84). The proof is the forced case: timers held back 900 ms, away and back: `1742fb23` 12 of 12 came back, head 0 of 12.
7. r1's 52 cells: 0 of 156 lost. r1's 48 attacks (93 mode cells): every verdict equal to r1's table; develop `fae3f94f` as r1's base.
8. Saves held 100 / 300 / 600 ms, 532 trials each on head and develop: no number in another card or pane, no used box back. Add / Award: head 303 of 308 exactly right, develop 238. The 5: the redraw fell between two typed digits (D11).
9. F3b: gone with #367 (0 wrong of 40, before 7 of 40).

## Findings

### L1 — Low: the README still says part 1 has 21 scenarios
`visual-harness/README.md:141`: "parts 1 to 7 have 21 / 16 / 9 / 4 / 7 / 4 / 6". `G-S370` is in part 1, so it is 22 (22+16+9+4+7+4+6 = 68; the listed numbers add up to 67). Still so on `b6059852`. Fix: `21` to `22`. A one-word doc change; it needs no new battery.

### N1 — Note, no fix asked: boxes emptied when the card's own save fails on the disk (Live Preview)
`src/framework/host/draftBoxes.ts:118`. A neighbour's save is held, Log respite or Add is pressed in the project card, and the disk then refuses that second write: the card comes back with empty boxes (4 of 4 at 150 ms, 0 of 4 at 500 ms; Reading view 0 of 8). Never wrong, develop empties them too (16 of 16).
- Cause (read, not traced): #367's `dropLostEdit` releases the card and draws a new one in the same element. The old card's render child is still there, so the line "this one still stands on the block" takes the new card for a second copy.
- If ever wanted: note the release in `DraftBoxes` and use that instead of `renderChildGone`. Not tried. I would leave it: it takes a disk failure inside another card's slow save.

### N2 — Note: cases the ledger's "still lost" list does not name
- A card inside a list item: boxes are still lost at a redraw (16 of 16, both modes). Such a card has no place, and the docs already say nothing in a list can be saved.
- An outside edit of the block a moment after a neighbour's save, with an unsaved press on the card: boxes empty and the press refused (16 of 16, develop the same). In 8 of the 16 on head no Notice was seen; develop also misses some (6 of 16). Not #370.
- F4 is unchanged: three identical cards all saved within one slow save leave 1 of 3 boxes empty (21 of 28), never a wrong one. Develop: no box survives (28 of 28).

### N3 — Note on D11: in Live Preview it is easiest to meet right after "Add project roll"
The card's own save redraws it about 0.4 s later. Whoever types the next roll at once gets `2` for `22` (3 of 14; a fourth try lost both digits). Develop: the box ends up empty. Accepted as D11; it is the case to name in the closing comment.

## Point by point

**1. Diff and wording.** Source: the registry condition and the release callback, both as in r3's patch. The rest is comments, one `architecture.md` row, two tests, one test title. No sleep or changed wait in `G-S370`. Header sentences checked against code and traces: true. No attribution in the 4 commits. `#200` touches no file `draftBoxes.ts` reads.

**2. The new line.** Real Obsidian, 2 tries per cell, both modes unless said:
- card alone, in a callout, in one of two identical callouts, party, last / first in the note, 150 paragraphs above and below, in an embed: own block or neighbour edited 1, 4 or 6 times, 0 / 7 / 25 ms apart;
- 1 to 12 lines added or 2 to 14 removed above in the same edit as the neighbour's change, or right behind the card's own save;
- popout; tab in the background during the edit; five own saves in a row; the block edited in the editor, whole text set again, `setViewData` with clear.
- Kept in every one, except the known F4 pattern (lower identical card empty) and list items (N2). Refused by the new line: 0.
- 16 more Live Preview cells drew no card and are not counted (my fixtures: nested quote, plain quote, cursor in the first block); "first block" was repeated with the cursor elsewhere, 9 of 9 kept.

**3. The registry check.** Project and party, alone and in a callout, both modes: off / 400 ms / on; off and on at once; twice; unload and load as an update does. Also embeds, popout, the window loaded again with the note open, pinned sidebar, hover preview. Every card looked up in the registry with its drafts on; typed 15 kept over one or two redraws. A host with no registry counts as normal (`null` is not `false`).

**4. Mutations** (4 jest files, 244 tests green unmutated)
| Mutation | Red |
|---|---|
| release line back to the timer only | 1: "a card whose note left the pane hands nothing over, even while timers are held back" |
| condition inverted / always at once | 9 / 8 |
| registry check removed | 1: "a card drawn after the plugin was turned off leaves no vault listener" |
| registry check inverted | 13 |
| `!== false` changed to `=== true` | 0: no test has a host without a registry. No harm seen: every real card has one |

**5. `G-S370` alone:** 5 of 5, then 5 of 5 (see summary 6). `G-S367` and `G-S342` once, green.

**6. With #367.** 19 scripts x 2 modes x 14 timings (hold 100 / 300 / 600 ms; press 60 ms before the save starts, just after, just before it ends, just after; at 600 ms also with every save held). Real mouse and keys.

| 532 trials each | head | develop `fae3f94f` |
|---|---|---|
| all as wanted | 502 | 134 |
| Add / Award: right row or victories | 303 of 308 | 238 of 308 |
| number in another card or pane | 0 | 0 |
| used box came back | 0 | 0 |
| Notice / page error | 0 / 0 | 0 / 0 |

- #367 moved the card or handed its edit on in 200 of the 532 head trials, so the combination was really exercised.
- The 30 head misses: 9 typed over the redraw (event log: a key landed on the page or card, not in the box), 21 the three-identical-cards script (N2, F4).
- Single cards: one more outside edit afterwards changed no box.
- r3's press sweep, 396 to 440 ms: 23 of 23 right rows in each mode.
- r3's 110 attack cells: same result as in r3 except better ones: "3 at once" all kept, "timers held back" now fresh, dead listeners 0.
- **F3b:** typed first, then Log respite on all three. Gap 0, 60, 150 ms: `11,12,13` 30 of 30. 300 ms: `11,(empty),13` 10 of 10 (F4). Typed after the presses: 25 of 25 right on head and on develop (r3: 4 of 45 wrong on the older develop). The wrong-card half of the ledger's F3b no longer happens in these tries; F3a and D9 stand.

## Not verified
- F1's race at natural timing: it did not appear on the old head at the loads I had (0 of 84), so its absence on the new head proves nothing. Forced timing only.
- The full battery and r4's logs (the owner's), anything on `ebc24649`, mobile, GitHub CI.
- The probe results other than `G-S370`, `G-S367`, `G-S342` come from the logging build: head source plus 6 net lines in `draftBoxes.ts` that only write to a page variable. The BASE and attack probes did not read that variable; there only the boxes were judged.
- Holds of 60 ms: the shortest I ran was 100 ms.

Drive-by fixes: none. Follow-ups: none.
Worktree `gh370`: `git status --porcelain` empty before and after; its head moved from `d06b979b` to `b6059852` meanwhile (the implementer's rebase, not mine).

## Evidence
`/tmp/claude-1000/s/281410877227/scratchpad/gh370-r5-d7v/`
- `main.js`: head `968ae9ba...`, develop `3d8d9b94...` (as in the #367 ledger), old `91fc4fa1...` (r3's copy of `1742fb23`), logging build `487cd7df...` (`r5-shadow.py`)
- probes in `probes/`: `r5-held.mjs`, `r5-line.mjs` (LINE, PLUG), `r5-fail.mjs`, `r5-ctl.mjs`, `r5-ctl2.mjs`, `r5-nav3.mjs`; copies of r1's and r3's. Run with `r5-run.sh <tag> <bundle> <probe> <id>`; mutations `r5-mut.py`
- logs in `logs/`: `held-head.*`, `held-base.*` (`.summary` from `r5-held-an.py`), `line-head.*`, `plug-head.*`, `fail-*.log`, `ctl2-*.log`, `s370-1..10.log`, `s370.status`, `s367.log`, `mut.log`, `base-*.log`, `att-*.log`, `nav-*.log`, `nav2-*.log`, `nav3-*.log`, `gc-*.log`, `all2-*.log`, `race-head.log`, `r3att*-head.log`
