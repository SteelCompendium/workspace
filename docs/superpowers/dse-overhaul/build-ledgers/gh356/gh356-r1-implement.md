# gh356 round 1: implement

## Executive summary
STATUS: DONE_WITH_CONCERNS. Head `f06726ab` on branch `gh356`, on develop `b16117e2`, not pushed. Commits `6bb52c5c` (fix + e2e), `f06726ab` (changelog + one comment).
A narrow `ds-statblock` now folds both rows into 3 + 2 below about a 370px card: CSS only, screen only, statblock only, no container query.
Across 1152 harness states the worst cut-off went from 412px to 0px. The new e2e tests failed on the base stylesheet and pass now.
Short gate list green on `f06726ab`. Full e2e and lifecycle parts 1-3 are green on the previous base only; lifecycle parts 4-7 were not run.
`statblock-narrow` already existed and is frozen, so no new shot and no freeze line: shots 656, freeze 320/320.
Veto points V1-V3 and follow-ups below.

## The change
- `styles-source.css`, new `@media screen` block after the SC-152 overflow guard, every selector `[data-dse-element='statblock']:not([data-dse-print="on"])`.
- Rows: `flex-wrap: wrap`; cells `flex: 1 1 clamp(0px, (T - 100%) * 999, 28%)`. T = 20em for stats, 19em for characteristics. `row-gap: 0.4rem` on characteristics (stats already had it from the Steel gap).
- Secondary stats: ledger and centred grid get `repeat(auto-fill, minmax(...))`, so they keep two columns while both fit and take one where cut off (minimum column 9.5em ledger, 6em centred). Plain grid untouched.

## T, and where the brief's mechanism was changed
- Measured on base at default preferences: the stat row needs a 313px row (card about 363px); the characteristics row needs 290px (card about 341px).
- T is relative to the row. The characteristics row is 14.8px narrower than the stat row on the same card, so 19em against 20em makes both fold at about the same card width (369 to 370px).
- 28% basis instead of 30%: at a 240px card three 30% stat cells miss by 0.4px and the row drops to 2+2+1.
- Line breaking still uses min-content: at 200px rows go 2+2+1; "One line" + "Letter and word" goes down to one per line at 200 to 276px and 3+2 at 400 to 480px (that preference overflowed up to a 560px card before).

## Measured overflow, before > after
Cell = stats / characteristics / secondary cells: worst px past the card's content box or past its own cell. Columns are card widths in px. Dark; light gave identical numbers on base. `long` = longest corpus values (527 statblocks scanned).

| charline/charbox/stats/density (data) | 200 | 240 | 276 | 300 | 340 | 400 | 480 | 900 |
|---|---|---|---|---|---|---|---|---|
| two/off/grid/comfortable (default) | 139/117/0 > 0/0/0 | 99/77/0 > 0/0/0 | 63/41/0 > 0/0/0 | 39/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/grid/comfortable (long) | 128/117/0 > 0/0/0 | 88/77/0 > 0/0/0 | 52/41/0 > 0/0/0 | 28/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/off/grid/comfortable (default) | 139/164/0 > 0/0/0 | 99/124/0 > 0/0/0 | 63/88/0 > 0/0/0 | 39/64/0 > 0/0/0 | 0/24/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/off/grid/comfortable (long) | 128/164/0 > 0/0/0 | 88/124/0 > 0/0/0 | 52/88/0 > 0/0/0 | 28/64/0 > 0/0/0 | 0/24/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/on/grid/comfortable (default) | 139/128/0 > 0/0/0 | 99/88/0 > 0/0/0 | 63/52/0 > 0/0/0 | 39/28/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/on/grid/comfortable (long) | 128/128/0 > 0/0/0 | 88/88/0 > 0/0/0 | 52/52/0 > 0/0/0 | 28/28/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/onword/grid/comfortable (default) | 139/412/0 > 0/0/0 | 99/372/0 > 0/0/0 | 63/336/0 > 0/0/0 | 39/312/0 > 0/0/0 | 0/272/0 > 0/0/0 | 0/212/0 > 0/0/0 | 0/132/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| one/onword/grid/comfortable (long) | 128/412/0 > 0/0/0 | 88/372/0 > 0/0/0 | 52/336/0 > 0/0/0 | 28/312/0 > 0/0/0 | 0/272/0 > 0/0/0 | 0/212/0 > 0/0/0 | 0/132/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/on/grid/comfortable (default) | 139/168/0 > 0/0/0 | 99/128/0 > 0/0/0 | 63/92/0 > 0/0/0 | 39/68/0 > 0/0/0 | 0/28/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/on/grid/comfortable (long) | 128/168/0 > 0/0/0 | 88/128/0 > 0/0/0 | 52/92/0 > 0/0/0 | 28/68/0 > 0/0/0 | 0/28/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/gridc/comfortable (default) | 139/117/10 > 0/0/0 | 99/77/0 > 0/0/0 | 63/41/0 > 0/0/0 | 39/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/gridc/comfortable (long) | 128/117/11 > 0/0/0 | 88/77/1 > 0/0/0 | 52/41/0 > 0/0/0 | 28/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/ledger/comfortable (default) | 139/117/80 > 0/0/0 | 99/77/60 > 0/0/0 | 63/41/42 > 0/0/0 | 39/17/30 > 0/0/0 | 0/0/10 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/ledger/comfortable (long) | 128/117/88 > 0/0/0 | 88/77/68 > 0/0/0 | 52/41/50 > 0/0/0 | 28/17/38 > 0/0/0 | 0/0/18 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/grid/compact (default) | 128/117/0 > 0/0/0 | 88/77/0 > 0/0/0 | 52/41/0 > 0/0/0 | 28/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/grid/compact (long) | 124/117/0 > 0/0/0 | 84/77/0 > 0/0/0 | 48/41/0 > 0/0/0 | 24/17/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/ledger/compact (default) | 128/117/80 > 0/0/0 | 88/77/60 > 0/0/0 | 52/41/42 > 0/0/0 | 28/17/30 > 0/0/0 | 0/0/10 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |
| two/off/ledger/compact (long) | 124/117/88 > 0/0/0 | 84/77/68 > 0/0/0 | 48/41/50 > 0/0/0 | 24/17/38 > 0/0/0 | 0/0/18 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 | 0/0/0 > 0/0/0 |

Full width sweep after the fix (200 to 600px, step 2, 144 preference/theme/data passes; ledger's 48 rerun after its column went 9.2em -> 9.5em): 0 cut-off cells.
Row states that fit on base and lay out differently now (x, width, height compared): only the centred secondary grid at a 240px card (one column; default values fit two there, the longest corpus value was 1px over).

## Tests
- `e2e/specs/sidebar/narrow-statblock.e2e.ts` (+ fixture `e2e/vaults/shipped/Sidebar/narrow-statblock.md`, one README table row). No control driven, so no manifest row.
  - SBR-N01 300px sidebar: 10 cells inside the card, two lines per row. SBR-N02 520px: one line per row. SBR-N03 ledger at 300px: secondary cells inside.
  - On the base stylesheet: N01 FAIL (`5Free Strike: 42px`, `P+2Presence: 18px`), N02 ok, N03 FAIL (`Immunity...: 32px`). With the fix: 3/3 ok.
- No jest test added. Scope was checked in the harness instead: `ds-char` and `ds-hero` at 200/276/300/400 and the statblock print preview at 276/300 are pixel-identical with and without the rule; under print media both rows compute `flex-wrap: nowrap`.

## Differences from the brief
- `statblock-narrow` (width 300) was already in `NARROW_SHOTS` (SC-284) with both print PNGs frozen (`baseline.sha256` lines 319-320). Nothing added; only its comment. Its dark/light PNGs change.
- Its print twins at 300px keep the overflow, because D5 freezes them.

## Veto points
- V1. Between a card width of about 341 and 369px the characteristics row now folds although five cells would fit alone, so both rows fold together (D1 over a strict reading of D2).
- V2. Screen only: print and print preview of a narrow statblock are unchanged, cut-off included.
- V3. Centred secondary stats go to one column below about a 250px card.

## Follow-ups (not fixed)
- Print twin / paper at narrow widths still cuts off both rows (see `statblock-narrow--steel-print.png`); fixing it needs a sanctioned rebaseline.
- Other parts of the card at narrow widths, measured (base and after alike): at 200px the feature Target cell runs 30.8px past the card, its value 14.8px, the head's right chip 8.75px; at 240px the villain-action band has 30px of hidden horizontal scroll; `.dse-feature__meta-key` has 109px of hidden scroll at every width.
- Plain "Grid" secondary stats break words mid-word at 200 to 240px ("Corru/ption"): inside the card, not changed.
- Characteristics "One line" without boxes at 276px: the first line wraps "Might / +2" inside cells while the second reads "Intuition +3". Readable.
- `ds-char` and the hero sheet still scroll sideways (#98).

## Drive-by fixes
None.

## Not verified
- The sticky mini-header while scrolled at narrow widths.
- A real phone or popout window (covered by width only).
- Chromium 106 rendering (features used: `clamp()`, `min()`/`max()` in `repeat(auto-fill, ...)`; `cssSupportFloor` passes in jest).
- Light theme after the fix was checked in screenshots and at the 8 table widths by the full sweep, not by the e2e test (dark only).

## Gates
Base moved twice while working: `29829577` -> `fa4dc3e2` (#358) -> `b16117e2` (#246). One CHANGELOG conflict in the second rebase, both entries kept. Neither move touched `styles-source.css` or `package*.json`.

### On the final commit `f06726ab` (base `b16117e2`)
| gate | result | rc |
|---|---|---|
| `npm run tsc` (includes `tsc -p e2e`) | clean | 0 |
| lint | 0 errors, 1 warning | 0 |
| lint:review | 0 errors, 42 warnings | 0 |
| jest | 16333 passed, 1 skipped, 0 failed (1 suite skipped) | 0 |
| shots (`DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar) | 656 PNGs, `shots strict: OK (0 skipped gates ...)` | 0 |
| freeze | `freeze OK (320/320 ...)` | 0 |
| parity | 0 gaps, 0 undeclared, 24 declared | 0 |
| e2e `--only=SBR-N01,SBR-N02,SBR-N03` | 3/3 ok, 0 failed | 0 |

- `main.js` sha256 `3b1523722d448cd684579fe047b9ea0de92b17bad39d9130b3155a6b2c806020`
- `styles.css` sha256 `a2bfbabb9e19f513d3291e30bd469a9c00a066cec1b0806aa068e527ac0e9be4`

### On `9509ef04` (same two commits on base `fa4dc3e2`), NOT rerun on the final commit
- Full e2e: `1042/1049 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, rc 0.
- Lifecycle part 1: 21/21 ok. Part 2: 16/16 ok. Part 3: 9/9 ok. 0 failed, rc 0 each.
- Lifecycle parts 4, 5, 6 and 7 were NOT run on any commit (stopped on the ticket-owner's instruction; the reviewer runs the full battery).

### Environment
- The first shots run (on the original base) exited 1 on `HOST COPY DRIFTED`: the installed Obsidian updated itself to 1.16.2. The private-HOME run (dse-verify, #332) is the one counted.
- The shared gate lock was the long pole: other owners' full lifecycle runs held it for 30+ minutes each.
- Logs and exit-code files: `/tmp/claude-1000/s/281410877227/scratchpad/gh356-r1-impl-a7/` (`gate-<name>-r3.log` / `.rc` final commit; `gate-e2e-r2`, `gate-lc1-r2` to `gate-lc3-r2` for `9509ef04`).

## Evidence
All in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/evidence/`:
- `gh356-before-276-dark.png`, `gh356-before-276-light.png`, `gh356-before-300-dark.png`, `gh356-before-300-light.png`
- `gh356-after-276-dark.png`, `gh356-after-276-light.png`, `gh356-after-300-dark.png`, `gh356-after-300-light.png`
- `gh356-after-prefs-276-dark.png`, `gh356-after-prefs-276-light.png`, `gh356-after-widths-dark.png`
- `gh356-obsidian-sidebar-before-300.png`, `gh356-obsidian-sidebar-after-300-dark.png`, `gh356-obsidian-sidebar-after-300-light.png` (real Obsidian 1.14.4)
The harness "before" images are the built stylesheet with only the new rule deleted. The harness and sidebar images were taken before the rebases; the built `styles.css` has the same sha256 before and after them.
