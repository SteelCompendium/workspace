# gh181 r2: independent review

## Executive summary
- Head `2a699171a62448252945142e6a04eb17a9be5016`, base `ebc24649` (`origin/develop` had not moved when the review started).
- Probes: the ticket's bug is fixed. With `state:` authored and no usable max, no control on the hero sheet changes the current Stamina.
- With a usable max, every probed flow writes the same as on the base.
- No CRITICAL or HIGH finding. One MEDIUM (old bug, shipped element), three LOW, notes.
- Battery: every gate green on `2a699171`, each run once, no reruns.
- **VERDICT: LAND.** Nothing found blocks it. M1 and L1 are one-line fixes worth folding or filing (owner's call); L2, L3 and item 9 can be follow-ups.

## Findings

### MEDIUM
**M1. `ds-stamina` (shipped): with `max_stamina: .inf` and a Recoveries pool, Catch Breath writes `current_stamina: .inf` and spends a Recovery.** `src/elements/stamina-bar/view.ts:224`. Pre-existing (same on the base). It is the bug the owner ruled FOLD for the hero sheet, on the shipped element.
- Measured in jest and real Obsidian: block `.inf` / 31 / recoveries 5 of 8, press Catch Breath, note reads `current_stamina: .inf`, `recoveries: 4`. The bar then says "0/?".
- On this branch the same bar's window says "Max Stamina is not set", while Catch Breath beside it is still enabled. Undo is offered (not pressed in this case).
- Fix: `recoveryValue: Number.isFinite(model.max_stamina) ? model.recoveryValue : null,`. Tried in scratch: the button is disabled with "Catch Breath: Max Stamina unknown", nothing written.

### LOW
**L1. The bar's accessible name goes back to "of 0" after the first refresh.** `src/framework/kit/StaminaBarPanel.ts:264`. New in this diff, against D4.
- `updateStaminaBar` passes the sanitised values (`s`) to `updateBarLabel`, so `maxText` sees 0. The first render passes the raw values, and the new kit test only checks the first render.
- Measured: `Edit Stamina: 31 of ?`, then after a marker click `Edit Stamina: 31 of 0`, while the visible text stays "31/?".
- Reach: `ds-stamina` with `max_stamina: .inf` or `1e999` and a Recoveries strip. The hero bar is not keyboard-operable without a max, so it has no such name.
- Fix: `updateBarLabel(bar, raw);`, plus an assertion after `updateStaminaBar`. Tried in scratch: "of ?" after the update.
- M1 and L1 fixes together: 989/989 in the kit, stamina element and stamina view tests.

**L2. With a Recoveries strip, the reason box splits the Stamina plate.** `src/elements/hero/view.ts:394`, `styles-source.css:12317`.
- `.dse-stamina:has(~ .dse-stamina-rec)` removes the plate's bottom border because the strip is meant to close it. The reason box now sits between: a plate with three sides, a gap of about 6.5 px, the box, then the strip touching the box (0 px).
- Needs no usable max plus a pool (`recoveries_max` authored, or a resolved class with a typed bad max). Experimental element; cosmetic; text is readable. The author's screenshots had no strip.
- Fix: add the reason line after `renderRecoveries`, or change that selector (and its copy at `:13051`) to `:has(+ .dse-stamina-rec)`. Not tried.

**L3. The folded line disagrees with the bar.** `src/elements/stamina-bar/definition.ts:22`. `ds-stamina` with `max_stamina: .inf` folds to "STAMINA (31/Infinity)"; the open bar now says "31/?" (it said "31/0" before, so they disagreed already). Fix: use the same "?" rule in the summary. Not tried.

### Outside the ticket (brief item 9): a hero with no `state:`
`src/elements/hero/model.ts:228` seeds `current` from the AUTHORED `max_stamina ?? 0`, never from the class. Same on the base.
- Class resolves (level 3 fury + mountain, max 48), no `max_stamina`, no `state:`: the sheet opens at **0/48, "Dying"**, Recoveries 0, Catch Breath off ("No Recoveries remaining").
- First write (Surges +) stores `stamina: {current: 0, temp: 0}, resource: 0, surges: 1, recoveries: 0, victories: 0, conditions: []`.
- Respite is the exception: it writes 48 and Recoveries 10.
- With no usable max and no `state:`, any writer (Surges +, a marker, Respite, saving the Edit definition form) stores the seed: 0 for an unknown max, `.inf` for `max_stamina: .inf`, -5 for -5. A user who then follows the reason line and fixes the class has a hero at 0.
- Suggest a separate issue: a real 0 gets written for a hero who never had one.

### Notes (no action needed)
- An inline `class: {...}` object is never read for Stamina, even with `starting_stamina` (`resolve.ts`, by design), so such a hero shows "Fix the hero's class". The other half of the sentence (add `max_stamina`) is the fix that works.
- In print with an unknown max, the "Winded" pill is clipped at the left end of the bar: a zero-width zone in the print bar's geometry, which this diff does not change (read from code; not shot on the base).

## Probes
| # | Ran | Saw |
|---|---|---|
| 1 | Real Obsidian 1.14.4, Reading view and Live Preview: two mouse clicks, focus attempt, then Enter and Space (Reading only) | No write, no window, bar not focusable, reason displayed. Jest: click, Enter, Space, same result |
| 2 | Jest matrix: 4 class kinds (unresolved, missing, inline, fury) x max none / 0 / -5 / .inf / 1e999 / 48 x with and without `state:` x pool x 5 actions | With `state:` and no usable max, every write keeps 31. Without `state:`, see item 9 |
| 2 | Undo of a marker; Recoveries popover's Catch Breath | Undo restores the count, Stamina 31 throughout; popover button disabled, "Max Stamina unknown" |
| 2 | Real Obsidian: Respite, marker, Undo (both views); sidebar click and Respite; Edit definition Save | 31 kept in each |
| 3 | Damage 5 / 999, Healing, Full Heal, Kill, temp 9, Spend Recovery, Catch Breath + Undo, on fury, unresolved + 48, max 1 | Output identical on base and head |
| 4 | All four window callers | `ds-stamina` max 0: refused, temp included (D5); max 1 and 2 open. Tracker hero and creature at 0, -3, .inf, 1e999, .nan: "Stamina not set", no window, same as base; max 1 opens. No other entry that worked is now refused |
| 5 | "?" text | Only `ds-stamina` `.inf` / `1e999` changes ("31/0" to "31/?"); `.nan` is an error card; tracker rows unchanged. See L1, L3 |
| 6 | Images: 300 px sidebar and note, dark and light (real Obsidian); print and narrow (repo harness, max removed from the example) | Readable, wraps, no text overflow. See L2. At 300 px the hero sheet itself is wider than the pane, not caused by this line (the Characteristics region is as wide) |
| 7 | HEAD's three test files on the unfixed source | 12 failed / 263 passed; all 12 are #181 tests. Base files 265, head files 275 |
| 8 | CHANGELOG | True: on the base, Damage 5 on 31 with max 0 is labelled "Lose 31 Stamina" and writes 0. Plain, no ds-hero mention |

Earlier coverage: [Q14] kept (with max 48). [Q16] "Max Stamina unknown" moved to the window level, since the hero can no longer reach it. [Q05] and [E06] `test.failing` rows are now plain tests of the ruled behaviour. Nothing lost that is still reachable.

One probe-only artefact: in Live Preview, Enter and Space typed with the caret in the note go into the note, as with any text. That was my key press, not the bar.

## Battery
All on `2a699171`, base `ebc24649`, in the gh181 worktree; tree clean before and after. `origin/develop` still `ebc24649` at the end.

| Gate | Result |
|---|---|
| tsc | exit 0 |
| `tsc -p e2e` | exit 0 |
| lint | 0 errors, 1 warning (`hardcoded-config-path`, known) |
| `lint:review` | 0 errors, 42 warnings |
| jest (before shots) | 16681 passed / 2 skipped; suites 355 passed / 1 skipped |
| build `main.js` | `a455a73232feeaadd3d70e081e99c8f8590a63942b96f042eb5272bc42036bb9` |
| build `styles.css` | `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` |
| lifecycle, full, host lock | 67/67 ok, 0 failed |
| e2e, full, host lock | 1064/1070 ok, 0 failed, 6 known-bug, coverage 564/564 |
| shots, `DSE_SHOTS_STRICT=1` | exit 0, `shots strict: OK`, 656 PNGs |
| freeze | 320/320, no baseline edit |
| parity | 0 gaps / 0 undeclared warnings / 24 declared |

Both sha256 equal the author's r1b values and were unchanged after lifecycle and e2e. jest was not repeated in full with the shots cache; the `printTwinDelta` file alone then passes 26/26, so 16682 / 1 is inferred.

Load was 22 to 30 during jest and at the start of the lifecycle, 3 at the start of e2e.

## Not verified
- A real PDF export or a popout window. Print images come from the repo harness.
- A resolved compendium class in real Obsidian (the e2e vault has no compendium); jest covers it with the real fury and mountain files.
- The L2 and L3 fixes.

## State left behind
Built `main.js` and `styles.css` removed from the plugin root. Ignored output remains: `visual-harness/dist`, `visual-harness/shots`, `e2e/.out`, the parity report files. With that cache the next full jest there should read 16682 / 1.

## Artifacts
Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh181-r2-review-q9x4/`
- Gate logs `g-*.log`, exit codes `g1.rc`, `g2.rc`, `g3.rc`, `g-build.sha256`
- Probe output `out-head.txt`, `out-base.txt`, `out-fix.txt`, `r2-e2e-run2.out` (real Obsidian), `r2-e2e.out` (form), `r2-red.log`
- `r2-suggested-fix.diff` (M1 + L1, tried in scratch)
- Images `shots/side300-{obsidian,moonstone}.png` (dark, light), `shots/main-{obsidian,moonstone}.png`, `shots/inf-folded.png`; print `clone/visual-harness/shots/hero--steel-realprint.png`
- Probe specs, in `clone/`: `test/dom/elements/r2probe.test.ts`, `r2probe2.test.ts`, `e2e/specs/stamina-bar/r2-probe.e2e.ts`

# r4: delta re-review, `2a699171..647e826d`

Head `647e826d777752ca187561944c0c663a45d34dfe`, base `ebc24649` (`origin/develop` unchanged). **All four findings are fixed; no new finding.**

| Finding | Ran | Saw |
|---|---|---|
| M1 | Real Obsidian, Reading view and Live Preview, one note with `ds-stamina` at `.inf` / 0 / 48, 31 current, 5 of 8 Recoveries | `.inf`: Catch Breath disabled, "Max Stamina unknown"; a real mouse press on it writes nothing. 0: disabled, "Recovery value is 0". 48: heals 31 to 47, Recoveries 5 to 4 |
| L1 | Same note, marker click on the `.inf` bar; kit probe | Name stays "Edit Stamina: 31 of ?" after the refresh |
| L2 | Own images and measurements, with and without a strip, about 283 px in the note and in a 300 px sidebar, dark and light | With a strip: plate to strip 0 px, strip closes the box, reason 6.4 to 6.8 px below. Without: plate has its own bottom border, same gap. No text overflow |
| L3 | Real Obsidian, folded | "31/?", "31/0", "31/48" for `.inf`, 0, 48 |
| CHANGELOG | Against the measured old behaviour (M1 above) | The new sentence is true; no ds-hero mention |
| Tests | HEAD's tests on the source of `2a699171` | 7 failed / 136 passed, covering all four findings |

Side effects: the r2 jest matrix (524 lines) re-run on the new head differs only in the `ds-stamina` `.inf` / `1e999` rows and the kit label row, all as intended.

**r4 VERDICT: LAND.**

## r4 battery
All on `647e826d`, in the gh181 worktree; tree clean before and after. Each gate ran once, except e2e (see below).

| Gate | Result |
|---|---|
| tsc / `tsc -p e2e` | exit 0 / exit 0 |
| lint | 0 errors, 1 warning |
| `lint:review` | 0 errors, 42 warnings |
| jest (shots cache present) | 16685 passed / 1 skipped; suites 355 passed / 1 skipped |
| build `main.js` | `dcd36e6110c861ea62e56945f3b97bcd93602f9818d1a517ea6410836aac38ea` |
| build `styles.css` | `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (unchanged) |
| lifecycle, full, host lock | 67/67 ok, 0 failed |
| e2e, full, host lock (second run) | 1064/1070 ok, 0 failed, 6 known-bug, coverage 564/564 |
| shots, `DSE_SHOTS_STRICT=1` | exit 0, `shots strict: OK`, 656 PNGs |
| freeze | 320/320, no baseline edit |
| parity | 0 gaps / 0 undeclared warnings / 24 declared |

Both sha256 equal the author's r3 values and were unchanged after all gates.

**The first e2e run was aborted by me and is not counted.** Its first four Obsidian sessions hung in the "before all" hook (45 s timeouts, webdriver request timeouts), before any test in them ran. By then 3 spec files had failed and 5, started later on the same bundle, had passed. I stopped my own runner after 6 minutes. Another effort was running jest and several Obsidians outside the lock at that time, so I take it for a start-up flake; that cause is inferred. The second full run on the same commit and the same `main.js` had no failure.

Order differed from the skill: shots, freeze and parity ran before the second e2e.

## r4 not verified
- Print images were not re-shot with an unknown max after the L2 move (freeze covers only fixtures that have a max).
- A real PDF export, a popout window, and a resolved compendium class in real Obsidian, as in r2.
- The cause of the aborted e2e run.

## r4 artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/gh181-r2-review-q9x4/`: `r4/e2e.out` (real-Obsidian probe), `r4/sheet.png` (L2 images; dark strip, dark no strip, light strip, light no strip; sidebar above, note below), `r4/red.log`, `r4/out-head.txt`, `r4/e2e2.log` (counted e2e run), `r4/e2e-run1-aborted.log`, `g-*.log`, `g1.rc`, `g2.rc`, `g3.rc`, `g-build.sha256`. The r2 gate logs moved to `r2-gates/`.
