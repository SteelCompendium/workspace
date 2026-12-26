# gh181 r1 — implementer report

## Executive summary
- STATUS: DONE. D1 to D8 implemented, then r1b and the r3 review fixes (M1, L1, L2, L3). Branch `gh181`, base `ebc24649`, head `647e826d`, not pushed.
- Gates on `647e826d`: tsc clean; lint 0 errors / 1 warning; `lint:review` 0 / 42; jest 16685 passed / 1 skipped; stamina-bar e2e 91/91.
- Red first in every round (r1, r1b, r3).
- Not run (reviewer's): lifecycle, full e2e, shots, freeze, parity.
- The sections before "r1b" describe r1 at `efc7e2ed`; their follow-ups 1 and 2 are fixed, 3 and 4 dropped by the owner.

## Commits (`git log ebc24649..HEAD`)
| sha | subject |
|---|---|
| `d771d572` | fix(stamina): a max that is not a number is written "?" on the Stamina bar (#181) |
| `24e4ca7a` | fix(stamina): the Stamina window refuses a max of 0 or below (#181) |
| `bbaf128e` | fix(hero): with no usable max Stamina the sheet's bar is read-only and says why (#181) |
| `b99e399b` | test(e2e): a max Stamina of 0 or an unknown one writes nothing (#181) |
| `a87b0452` | docs(hero): say when the sheet tracks no Recoveries pool (#181) |
| `f983c416` | docs(changelog): a Stamina bar with max_stamina 0 keeps your Stamina (#181) |
| `efc7e2ed` | fix(hero): leave a gap above the Stamina reason line (#181) |

No attribution trailers. One rebase conflict, in `CHANGELOG.md` (#181 and #200 bullets): both kept, #181 on top. #379's `recoveries_max` / class `recoveries` changes need nothing in `renderStaminaRegion` / `openStaminaModal`: a null `recoveriesMax` already means no strip and no Spend Recovery (read from code).

## What changed
- `src/elements/hero/view.ts`: private `usableMax()` (finite and above 0, else null), used by the region, `respite()` and `openStaminaModal()` (early return; replaces `?? 0`). With no usable max: `canPersist: false`, no `onClick`, tooltip = reason (read-only tooltip on a read-only host), visible `.dse-hero__stamina-reason` line. Null max goes to the bar as NaN.
- `src/framework/kit/StaminaBarPanel.ts`: non-finite max is written "?" in the legacy pill, cluster max and aria-label.
- `src/views/StaminaEditModal.ts`: `NO_MAX_MESSAGE` also for max <= 0; comments corrected.
- `styles-source.css`: the new class joins the `.dse-hero-ref-issue` selector, plus `margin-top: 0.5em` (the two boxes touched in the first screenshot).
- `CHANGELOG.md`: one `ds-stamina` bullet. `docs/stamina-bar.md`: field table row for `max_stamina` now says "with 0 the Stamina window changes nothing".
- Tests: `[E06]`, `[Q05]`, `[Q14]`, `[Q16]` rows, kit "?" rows; no `test.failing` or SC-425 marker remains for this bug. `[Q16]` "Max Stamina unknown" moved to modal level. New `e2e/specs/stamina-bar/stamina-no-max.e2e.ts` (`STAM-N01`, `STAM-N02`), two vault notes, two README rows.
- `STAM-N02` clicks the hero bar with raw wdio clicks: the bar has no control id, so the driver's `dse.click` is not usable there. It also clicks a second sheet with `max_stamina: 48` as a positive control.

## `StaminaEditModal` callers
| caller | can it arrive with max <= 0 or non-finite? |
|---|---|
| `elements/stamina-bar/view.ts:170` | Yes: typed `max_stamina: 0` (tested, e2e `STAM-N01`). Negative is a schema error (`minimum: 0`). |
| `elements/hero/view.ts:438` | No: gated by `usableMax()`. |
| `elements/initiative/view.ts:1950`, `:2496` | 0 / negative / `.nan` no: SC-393 marks the entry "not set" and builds no window (read from code). `.inf` not checked. |

## Red first
- Jest, unfixed source (tree at `beae1017` plus the new tests): 3 files, 9 failed / 263 passed.
  - kit "?" NaN and Infinity: received `(31/0)`.
  - `[Q05]` max 0 and -5: the full window opened instead of the message.
  - `[E06]` unresolved, typed 0, typed -5: bar was clickable.
  - `[E06]` typed 0 Respite: current Stamina was overwritten.
  - `[E06]` read-only host: no reason line.
- e2e, head `bd266ab9` (pre-rebase) with the four source files checked out from `fae3f94f`: 0/2. `STAM-N01` got the normal Stamina window; `STAM-N02` found no reason line. Files restored; tree clean.

## Gates (all: base `ebc24649`, head `efc7e2ed`)
| gate | result |
|---|---|
| `npm run tsc` (src and e2e) | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npm test` | 16678 passed / 2 skipped; suites 355 passed / 1 skipped (expected 16671 + 7) |
| `npm run build` | `main.js` `9c2769ac54f94f077494b204aaca2a4eccc2c285cf4c7f693ddc416b6f19dd1f`; `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` |
| `npm run e2e -- --element=stamina-bar` | 91/91 ok, 0 failed, 0 known-bug (partial run, coverage gate skipped), includes `STAM-N01`, `STAM-N02` |

Load average was 27 to 41 during this run; nothing failed. `main.js` and `styles.css` were removed from the plugin root afterwards. The same set was also green earlier on base `fae3f94f`, head `52ef3984` (jest 16641 / 2, e2e 91/91).

## Screenshots (real Obsidian 1.14.4, private Xvfb, unresolved class, no compendium)
Taken before the rebase (head `52ef3984`, same `view.ts` and CSS).
- Region: `hero-no-max-dark.png`, `hero-no-max-light.png`; whole window: `hero-no-max-dark-window.png`, `hero-no-max-light-window.png`. All four were retaken after the margin change.
- Both themes: heading "STAMINA"; an outline shield crest at left; "31 / ?" at right; an empty gauge with a thin vertical mark at its left end; no state word. Below, after a small gap, a bordered box with smaller muted text in three lines: "Max Stamina is not set, so Stamina cannot be changed here. Fix the hero's class, or add max_stamina to the block." Readable in both; nothing clipped.

## Not verified
- Full lifecycle, full e2e (expected 1064/1070 by arithmetic), shots, freeze, parity.
- Read-only host, print, sidebar, popout or narrow pane in real Obsidian.
- The `ds-stamina` Recoveries strip with `max_stamina: 0` (from code: recovery value 0, Catch Breath disabled).

## Drive-by fixes
- Kit test title "max=0 (full-degrade, no authored max)" is now "max=0": the hero no longer sends 0 for an unknown max.

## Follow-ups
1. Hero, `max_stamina: .inf` with a Recoveries pool: Catch Breath is enabled and writes `current: .inf`, spending a Recovery (measured with a throwaway jest probe at `bd266ab9`; `.nan` is a schema error). The brief's "Catch Breath is already disabled" does not hold here. Pre-existing; left because the brief says the strip stays. Likely fix: `catchBreathBlock` treats no usable max as unknown, or the schema bounds `max_stamina` as #379 did for `recoveries_max`.
2. The Respite button label still says it restores Stamina when there is no usable max.
3. `StaminaEditModalOptions.recoveryValueUnknown` has no shipped caller that can now pass true (the hero view still passes it).
4. The hero schema accepts a negative `max_stamina` (read-only bar, "31/-5").

## Artifacts
- Logs, scripts, screenshots: `/tmp/claude-1000/s/281410877227/scratchpad/gh181-r1-impl-a7k2/` (`jest-red.log`, `e2e-red.log`, `probe.log`, `f2-tsc.log`, `f2-lint.log`, `f2-lintreview.log`, `f2-jest.log`, `f2-build.sha256`, `f2-e2e.log`, `hero-no-max-{dark,light}{,-window}.png`)
- Worktree: `/home/scott/code/steelCompendium/worktrees/gh181/draw-steel-elements`

## r1b (base `ebc24649`, head `2a699171`)
Commit: `2a699171` fix(hero): with no usable max Stamina, Catch Breath is off and Respite does not promise Stamina (#181). Not pushed. No attribution trailer.

Changes, both in `src/elements/hero/view.ts` (closes follow-ups 1 and 2; 3 and 4 dropped by the owner):
- `catchBreathBlock` passes `recoveryValue: null` when `usableMax()` is null: disabled, "Catch Breath: Max Stamina unknown". With a typed `max_stamina` of 0 or less the reason was "Recovery value is 0" before. No Recoveries left and dying still take precedence (read from code).
- `catchBreath` uses `usableMax()`; both unreachable fallbacks are gone. `catchBreathBlock` keeps `max ?? current` because the shared predicate takes a number.
- Respite label with no usable max is the owner's text; unchanged otherwise. Both labels are now constants.
- `usableMax` doc comment names the non-finite case and Catch Breath.

Red first (`stamina-entry-points-matrix`, unfixed source): 3 failed / 28 passed. `.inf`: button enabled. `0`: "Recovery value is 0". Respite: old label. Green: 31/31.

| gate | result |
|---|---|
| `npm run tsc` (src and e2e) | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npm test` | 16681 passed / 2 skipped; suites 355 passed / 1 skipped |
| `npm run build` | `main.js` `a455a73232feeaadd3d70e081e99c8f8590a63942b96f042eb5272bc42036bb9`; `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (same as `efc7e2ed`) |
| e2e `--only=STAM-N01,STAM-N02` | 2/2 ok |

`origin/develop` was still `ebc24649` after the gates. Load average 39 at start, 17 at end. `main.js` / `styles.css` removed from the plugin root; tree clean.

Not re-run on `2a699171`: the rest of the `stamina-bar` e2e group (last 91/91 at `efc7e2ed`), screenshots.

Artifacts, same scratch folder: `r1b-red.log`, `r1b-green.log`, `g3-tsc.log`, `g3-lint.log`, `g3-lintreview.log`, `g3-jest.log`, `g3-build.sha256`, `g3-e2e.log`.

## r3 (base `ebc24649`, head `647e826d`)
Review findings from `gh181-r2-review.md`, all four fixed. `origin/develop` still `ebc24649`. Not pushed, no attribution trailers.

Commits:
- `2b55487e` fix(stamina): a max of .inf turns Catch Breath off, and stays "?" after a refresh and on the folded line (#181)
- `647e826d` fix(hero): the Stamina reason line goes after the Recoveries strip (#181)

| finding | change |
|---|---|
| M1 | `stamina-bar/view.ts` `catchBreathBlock`: `recoveryValue` is null when the max is not finite. CHANGELOG #181 bullet gained one sentence. |
| L1 | `updateStaminaBar` passes `raw` to `updateBarLabel`; the kit test now checks all three texts after an update too. |
| L2 | `hero/view.ts`: the reason line is appended after the Recoveries strip (not the `:has` route). CSS comment only. |
| L3 | `maxText` exported from the kit and used by the `ds-stamina` folded-line summary. The hero folded line prints only the name, no max (read `hero/definition.ts`). |

Red first (4 test files, unfixed source): 7 failed / 136 passed. L1: "Edit Stamina: 30 of 0". M1: button enabled. L3: "(31/Infinity)". L2: the new DOM-order test, plus the two typed-0 / -5 rows now asserting the reason is the region's last child. Green: 143/143.

| gate | result |
|---|---|
| `npm run tsc` (src and e2e) | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npm test` | 16685 passed / 1 skipped; suites 355 passed / 1 skipped (+3 tests; one fewer skip because the reviewer's shots cache is now in the worktree) |
| `npm run build` | `main.js` `dcd36e6110c861ea62e56945f3b97bcd93602f9818d1a517ea6410836aac38ea`; `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (unchanged) |
| `npm run e2e -- --element=stamina-bar` | 91/91 ok, 0 failed, 0 known-bug (partial run, coverage gate skipped) |

Screenshots (real Obsidian, dark, head `647e826d`; both viewed): `r3-hero-strip-dark.png` (the bar plate and the Recoveries strip form one box with a closed bottom border; the reason box follows after a small gap), `r3-hero-nostrip-dark.png` (plate closed, gap, reason box). Nothing clipped. The temporary probe spec and vault note were deleted.

Not run: lifecycle, full e2e, shots, freeze, parity (reviewer re-runs). M1 was not re-checked in real Obsidian (jest only). Light theme not re-shot.

Artifacts, same scratch folder: `r3-red.log`, `r3-green.log`, `r3-shot.log`, `g4-tsc.log`, `g4-lint.log`, `g4-lintreview.log`, `g4-jest.log`, `g4-build.sha256`, `g4-e2e.log`.
