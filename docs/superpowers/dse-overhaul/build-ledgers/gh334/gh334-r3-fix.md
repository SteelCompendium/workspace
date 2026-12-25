# gh334 r3 — fix round on r2's findings, rebase, short gates

**Executive summary**
1. DONE. Base `e612bbf1`, head `af109ecb` (two commits: `9431694e` product + jest + changelog, `af109ecb` harness + docs). Not pushed, tree clean. Old tip kept as `gh334-r1-tip` (`f625d935`).
2. M1, M2, L1-L4 and the `[data-dse-element]:hover` default are fixed. Out of scope as ruled: I1-I4.
3. M1: initiative pencil lost 9/12 (1x) and 8/8 (4x) before; 0/12 and 0/8 after.
4. M2: stuck panel at 30/60/100 ms lookup before; none after. Two panels at once: 2 of 5 positions before, 0 after.
5. Popout Reading view and popout hover preview: panel lost before; kept after, press opens the form (2/2 each).
6. tsc 0; lint 0/1; lint:review 0/42; jest 15996 passed / 2 skipped; G-S83 5/5; part 5 7/7.
7. Not run: full lifecycle, e2e, shots, freeze, parity.

## What changed

- `adoptView.ts`: the hover test is `[data-dse-element]:hover` only (parameter and `CARD_HOVER` gone). A hold now keeps `drawn()` and the last pointer position. While there is no panel, `mousemove` / `mouseover` only record the position; with a panel the first one ends the hold (moved cards: unchanged).
- New `settleChromeHold(root)`: ends the hold if the card has no panel, or if a position was recorded and `elementFromPoint` there is not inside the root. No position recorded: held.
- `pipeline.ts`: `settleChromeHold(root)` in a `finally`, so it covers success, a card with no panel and an error card. On success it runs in the same task as `mountPipelineChrome`.
- `livePreviewChromeHold.ts`: movement no longer drops the carry (wheel and window leave still do); a second write inherits the recorded position; a `CARRY_TTL_MS` timer drops an unclaimed carry (it replaces the `expires` stamp and sweep).
- L3: `chromeHolds` is a `Map`; `endAllChromeHolds()` is registered on unload, so `adoptView`'s holds end too.
- L1: U01 now also asserts `claim(other.content) === false`.
- L4: module header, `styles-source.css` comment (comment only), changelog bullet (now also names popout windows), architecture rows.
- Rebase: one conflict, in `CHANGELOG.md`; both bullets kept.

## Real Obsidian, before and after

"Before" is the rebased r1 build (`2f60fd6e`); "after" is the r3 source (tree `d9e2a256`, identical to head). M1, M2 and two-panel probes are r2's, copied; popout probe is mine. All run from a private harness copy.

| probe | before | after |
|---|---|---|
| M1 initiative, 4 references, 1x, pointer on the pencil moving | lost 9/12 | lost 0/12 |
| M1 same, 4x CPU slowdown | lost 8/8 | lost 0/8 |
| M1 control, plain counter, 4x | lost 0/10 | lost 0/10 |
| M2 project rolls 6 to 1, lookup 0 ms | no panel | no panel |
| M2 same, lookup 30 / 60 / 100 ms | panel still shown at 5 s, gone by 10.7 s | no panel, no hold |
| M2 pointer on the pencil, rolls 6 to 6, all delays | kept | kept |
| montage below, 5 pointer positions | 2 panels in 2 | 1 panel in all 5 |
| popout Reading view, 2 trials | panel lost, press opens nothing | kept, press opens the form |
| popout hover preview (real hover), 2 trials | panel lost, press opens nothing | kept, press opens the form |

- r1's 12-case sweep on the after build gives r1's results (twins, two panes, callout, embed, second write, wheel, moved off, touch stub, body).
- Obsidian's tooltip is `pointer-events: none` (measured), so it does not affect the hit test.

## jest red without each fix (mutants, 150 tests in the related files)

| mutant | red |
|---|---|
| M1: a move drops the carry | H02 H04 K05 |
| M1: a move ends the hold before the panel | H01 H02 H04 H07 |
| M2: no `settle` call in the pipeline | P02 |
| M2: no hit test | H03 H04 H07 |
| M2: a card with no panel keeps the hold | H06 P02 |
| M2: `mouseover` before the claim not recorded | H03 |
| M2: second write loses the position | H07 |
| L1: no `u.view.dom.contains` filter | U01 |
| L2: no timer | K04 |
| L3: `endAllChromeHolds` does nothing / not registered | K06 / "plugin unload forgets every armed carry" |
| popout: bare `:hover` | 23 tests, including the new view-adoption case |

## Gates on `af109ecb`

| gate | result |
|---|---|
| `npm run tsc` | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| full jest | 15996 passed, 2 skipped; 349 suites passed + 1 skipped (15971 + 25 from this branch) |
| G-S83 x5 | 5/5 ok |
| lifecycle `--part=5/7` (flock) | 7/7 ok; load was 24.65 at the end of the run |

Jest printed "A worker process has failed to exit gracefully". `--detectOpenHandles` on the three files I touched or wrote reports nothing. r1's runs did not print it; r2's run of the r1 code did. Source not traced.

## Not verified
- Real Obsidian: a rebuild into an error card, a card with no panel, a modal or popover over the panel at mount time, a zoomed editor, disabling the plugin during a hold (jest or reading only).
- A real touch device, any OS but Linux, any Obsidian but 1.15.1.
- Full lifecycle, e2e, shots, freeze, parity.

## Limits (by reading, not measured)
- Anything drawn over the recorded point at mount time ends the hold (today's behaviour, never a wrong panel).
- If a popout closed during a hold and its window timer never fired, the `Map` would keep that root until plugin unload.

## Drive-by fixes
None.

## Follow-ups
- The jest worker-exit warning above, if it recurs.

## Evidence
All in `/tmp/claude-1000/s/281410877227/scratchpad/gh334-r3-fix-m7t2/`:
- `before-{pop,m1,m2,two}.log`, `after-{pop,m1,m2,two,cases}.log`, `cases-after.json`
- `probes/`, `bundle-before/`, `bundle-after/`, `tree/` (harness copy)
- `mutants.txt`, `mut-*.log`
- `gate-{tsc,lint,review,jest}.log`, `gate-g83-{1..5}.log`, `gate-g83-summary.txt`, `gate-part5.log`, `gate-head.txt`, `jest-handles.log`
