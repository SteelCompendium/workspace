# gh356 round 2: independent review

## Executive summary
VERDICT: CHANGES REQUESTED (1 MEDIUM, 3 LOW). Reviewed `f06726ab` on develop `b16117e2`.
The issue itself is fixed: at default settings nothing is cut off from 200 to 480 px, dark or light, in the harness, in real Obsidian and on real Chromium 106.
MEDIUM F1: just above the fold point, rows wrap 4 + 1 (one stretched cell alone on line two) instead of 5 or 3 + 2. This hits every companion statblock in a default-size hover preview, "Boxes: on" for every statblock, and ordinary statblocks when Text size is below 100%.
Cause: the fold width is `em` only, but the cells also have `rem` gaps and padding, and the need depends on the preference and the values. A tested replacement is in F1.
LOW: ledger still cut off at a 24 px note font on cards of 261 px or less; the e2e test does not see a row that leaves its own box; CHANGELOG wording.
Scope, print and wide cards are unchanged: 204 of 204 PNGs identical to base. The two `auto-fill` grids give 1 or 2 columns everywhere, never 3.
Final battery on `f06726ab` is green: full e2e 1043/1050, 0 failed (second run; the first had one load flake), lifecycle 66/66, jest 16333, shots, freeze and parity clean.
A fix to F1 changes `styles.css`, so this battery would have to be repeated on the new head.

## Findings

### F1 MEDIUM: 4 + 1 rows in a band just above the fold point
`styles-source.css:3542` (stats, `20em`) and `:3545` (characteristics, `19em`).

Above the fold width the basis is 0, but `flex-wrap: wrap` still breaks on min-content. Where five cells need more than the fold width, the fifth drops to its own line and stretches across the card. For most of these widths base kept one readable row, because the overrun stayed inside the card's 24 px side margin. Base was really cut off only in the lower part of some bands (one line with "Letter and word": up to about 612 px). Nothing is cut off on the branch; the 4 + 1 shape is the defect (D1 and the review brief).

Measured on the branch (harness, 1 or 2 px steps; card width in px):

| State | 4 + 1 at card widths |
|---|---|
| Stats, default creature, 16 px font, default settings | none |
| Stats, companion ("= yours", "1 + M"; 14 in the corpus), default settings | 370-386 (sidebar font 15 px: 350-367) |
| Stats, Stamina "SPECIAL" (4 summoner champions) | 370-426 |
| Stats, default creature, font 14 / 12 / 10 px | 330-338 / 290-314 / 250-276 |
| Stats, default creature in the sidebar, Text size 90% / 80% / 70% | 320-337 / 290-314 / 260-288 |
| Stats, default creature, Small text 120% | 370-405 |
| Characteristics, two lines, Boxes on or "Letter and word" | 369-399 |
| Characteristics, one line, no boxes | 369-395 |
| Characteristics, one line, "Letter and word" | 521-643 |

Confirmed in real Obsidian 1.14.4: a page preview at its default size (popover 452 px, card 374 px) shows a companion's stats as 4 + 1 at default settings, and any statblock's characteristics as 4 + 1 with Boxes on. Also seen on Chromium 106 at 370 and 380 px.
Images: `evidence/gh356-r2-hover-companion-4plus1.png`, `evidence/gh356-r2-textsize80-300-4plus1.png` (a default creature, sidebar font, Text size 80%, 300 px card).

Fix, tested by injecting `evidence/gh356-r2-proposed-fix.css` at fonts 10, 12, 14, 15, 16, 20 and 24 px:
- Stats: replace `20em` with `15.5em + 6rem`. No 4 + 1 left for default creatures; companions keep one 2 px step at 12 px and one at 20 px. Cost: at default settings the stats fold below a 394 px card instead of 370.
- Or, if ordinary cards must keep today's fold point: `14.4em + 5.9rem` (folds below 376). No 4 + 1 for default creatures at any font; companions keep it at 376-386.
- Characteristics: keep `19em` for the default pair and add one rule per other pair:
  - two lines, `on` or `onword`: `11.7em + 9.9rem`
  - one line, `off`: `19em + 2.6rem`
  - one line, `on`: `max(19em, 18.6rem)`
  - one line, `onword`: `15.6em + 20.8rem`
- After this, none of the six preference pairs shows 4 + 1 at any of those fonts.
- Small text slider: multiply the `em` part of the stats, `19em` and `11.7em` terms by `max(1, var(--dse-fs-small-scale))` (as in the CSS file). Tested at 80% and 120% for the two-line pairs: no 4 + 1.
- Large text at 120% still leaves 10 to 17 px bands (companion stats, Boxes on). I would accept that.
- "SPECIAL" stays 4 + 1 above the new fold point up to 426 px. I would accept that.
- Add an e2e or harness check for one companion at a 374 px card.

The choice between the two stats values is a D2 question for the owner.

### F2 LOW: ledger secondary stats still cut off with a large note font
`styles-source.css:3550-3552`. "Secondary stats: Ledger" with a 24 px note font: at card widths 200 to 261 (270 with the longest values) the value still runs past its cell (up to 62 px with default values, 72 px with the longest ones). Base was far worse (up to 160 px, and up to a 496 px card). The sidebar does not follow the note font, so this needs a narrow note pane.
Fix, tested: inside the same `@media screen` block, give the ledger's `.dse-sb__kv-v` `min-width: 0; overflow-wrap: anywhere`. Cut-off states 62 to 0; cells unchanged at 16 px from 200 to 700.

### F3 LOW: the e2e check allows a row to leave its own box
`e2e/specs/sidebar/narrow-statblock.e2e.ts:44-45`. It measures against the card's padding, but in Steel `.dse-sb` has no side padding: the children carry a 24 px margin. A row could run 24 px past its own box and pass. The test is still red on base for the right reason.
Fix: compare each cell with its row's rectangle (`.dse-sb__items`, `.dse-sb__chars`, `.dse-sb__grid`). Round 1's own harness script used the same card edge; I re-measured against the row box and found no overflow at 16 px.

### F4 LOW: CHANGELOG wording
`CHANGELOG.md:7`. "Both rows fold into three above two" is not true in the F1 bands, nor below about 220 px (2 + 2 + 1). With F1 fixed the sentence is good enough. The other sentences check out: ledger one to a line (up to a 379 px card), wide card as before, printing unchanged. The centred stats going to one column at 249 px or less is not mentioned.

### INFO
- Secondary stats take one column in small bands where base was not cut off, because the minimum column is a fixed `em`: ledger at 360-379 px (companion values: from about 300), centred at 240-249 px (companion values: 200-249). Round 1 reported only the centred 240 px case. Readable, and close to V3.
- In a shrink-to-fit parent, a statblock without features in ledger or centred mode is now 397 px wide (base 543 and 474). It does not collapse.
- Legacy theme: `flex-wrap` works there. A 15.6 px overrun at 380 px (ledger mode) is the same on base.

## Probes
1. **Cut-off sweep.** 6264 states per run: widths 200-480 step 10, all line x box x stats x density values, dark and light, default / longest / companion values. At 16 px: 0 cells or text outside the row, 0 overlaps. The only mid-word breaks are in the plain Grid secondary stats, the same on base (480 states each).
2. **Threshold.** Stats fold at 369 px and unfold at 370; characteristics at 368 and 369. It follows the card's font: 24 px folds at 529. In the sidebar the font is 15 px whatever the note font is, so the fold is at 349/350 there. Interface font raised so the card font is 22 px, at a 300 px sidebar: 2 + 2 + 1 and 3 + 2, nothing cut off. At 300 px with a 24 px font: no cut-off. One-line "Letter and word" at 200-210 px with 24 px runs 16.5 px past its row.
3. **Above the threshold.** Statblock PNGs at 500, 700 and 900 px identical to base (4 fixtures, 6 preference sets, dark and light). Row rectangles last differ at 369 px.
4. **Scope.** `ds-char`, `ds-hero`, `ds-feature` and `ds-featureblock` at 300, 660 and 900 px identical. No other element draws the statblock card, except `ds-scc`, whose root is re-stamped `statblock`, so the rule applies there (read, not run).
5. **Shrink-to-fit.** fit-content, max-content, min-content, inline-block, table, float, flex item and auto grid: no collapse. Dragging 360-400 px in 0.25 px steps both ways with a scrollbar appearing: no oscillation, no hysteresis. Real sidebar dragged 380-410 px in 1 px steps: same layout both ways, except the first step at 380, which was still settling from 300 px.
6. **Chromium 106.** The harness run inside the installed Obsidian 1.1.16 binary (Chrome 106.0.5249.199): same folds, 0 cut-off at 12 widths and 5 settings. Print: 0 lines of the freeze baseline changed; print twin and print media at 250, 300 and 700 px identical.
7. **New e2e test.** Branch 3/3. With `styles-source.css` at base: N01 fails (Free Strike 42 px, Presence 18 px), N03 fails (Immunity 32 px), N02 passes. The real sidebar at 300 px looks right.
8. **Sticky mini-header.** Real sidebar at 260, 300 and 400 px: it appears after the head scrolls out, spans the card, and the name shortens with an ellipsis at 300.
9. **Popout window.** Real popout at 340, 400, 520 and 900 px: 3 + 2, 3 + 2, 5, 5; nothing outside its row.
10. **auto-fill rules.** 200-1200 px in 1 px steps, single and wide columns, With Captain, 16 and 24 px (Skills in 4 px steps): 1 or 2 columns, never 3. Plain Grid cells identical at every width.
11. **Read-only cards.** Harness `readonly`, 240-900 px: same folds, 0 cut-off. The hover preview is not read-only.

## Out-of-scope numbers (base and branch identical)
- 200 px: Target cell 30.8 px past the card, its value 14.8, right chip 8.75. Confirmed.
- Inside the villain band the Target cell is 44.2 px past the card at 200 px and 4.2 px at 240, but the band clips it.
- Villain band hidden width: 70 px at 200, 30 at 240, 10 at 260, 0 from 272. With the sidebar's 15 px font: 23 at 240, 3 at 260, 0 from 264. The band is `overflow: hidden`, so this part cannot be scrolled to.
- Target cell and chip are inside the card from 240 px at 16 px (Target 0.8 px past at 230).
- Plain Grid secondary words break mid-word at 200-240 px with default values, and up to 280 px with the longest ones.
- `.dse-feature__meta-key`: nothing visible is lost. It is a 1 px visually hidden label ("Keywords") for screen readers. DROP.

## Gates, all on `f06726ab`
| gate | result | rc |
|---|---|---|
| `npm run tsc` | clean | 0 |
| lint | 0 errors, 1 warning | 0 |
| lint:review | 0 errors, 42 warnings | 0 |
| jest | 16333 passed, 1 skipped (350 of 351 suites, 1 skipped) | 0 |
| shots, `DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar | 656 PNGs, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` | 0 |
| freeze | `freeze OK (320/320 frozen print PNGs byte-identical ...)` | 0 |
| parity | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` | 0 |
| full e2e, run 1 (lock) | `1042/1050 ok, 1 failed, 7 known-bug, coverage: 564/564 pairs` | 1 |
| full e2e, run 2 (lock) | `1043/1050 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` | 0 |
| lifecycle parts 1 to 7 (lock) | 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 5/5 = 66/66, 0 failed; `G-S61 ok` | 0 each |

The first full e2e run had one failure, `INIT-W10` (initiative, five outside edits 30 ms apart; expected 1, received 0). The load was 20 to 39 at the time, partly from my own probe browsers. It passed 3 of 3 alone, and the whole suite was then run again with no probes running: 0 failed. I read it as a load flake.

Built `main.js` sha256 `3b1523722d448cd684579fe047b9ea0de92b17bad39d9130b3155a6b2c806020`
Built `styles.css` sha256 `a2bfbabb9e19f513d3291e30bd469a9c00a066cec1b0806aa068e527ac0e9be4`
At the end (14:47): `origin/develop` still `b16117e2` and an ancestor of `gh356`; the plugin worktree is clean and at `f06726ab`.

## Not verified
- A real phone, and a canvas node in real Obsidian (read-only and fixed widths were checked in the harness).
- The F1 fix in real Obsidian or through the gates.
- Third-party Obsidian themes.

## Evidence
In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/evidence/`: `gh356-r2-hover-companion-4plus1.png`, `gh356-r2-hover-boxes-on.png` (scrolled to the stats; the characteristics are below the visible part), `gh356-r2-textsize80-300-4plus1.png`, `gh356-r2-sticky-300.png`, `gh356-r2-sticky-400.png`, `gh356-r2-chromium106-276.png`, `gh356-r2-proposed-fix.css`.
Logs, exit codes, probe scripts and the two scratch clones: `/tmp/claude-1000/s/281410877227/scratchpad/gh356-r2-rev-k3m/`.
