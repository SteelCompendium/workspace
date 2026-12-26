# gh262 r1 — the mouse wheel must not change a number box

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh262/gh262-brief-common.md` and the ledger (`gh262-decisions.md`, D1 to D5) first.

## Step 1: probe (real Obsidian, before any fix)
In a scratch script or a throwaway e2e spec, on the pinned Obsidian, with REAL wheel input (WebDriver `browser.action('wheel')` or CDP `Input.dispatchMouseEvent` type `mouseWheel`, never a synthetic `WheelEvent`):
- Today: focused counter box, one notch: value steps, and does the note scroll at all?
- With `display: none` on `::-webkit-inner-spin-button` (and outer): value unchanged, note scrolls (`scrollTop` moved, in a note long enough to scroll), box still focused, a typed draft still there, ArrowUp / ArrowDown still step, box width and text position unchanged to the pixel.
- Repeat with the oldest Obsidian/Electron you can get from the local cache (`~/.cache/obsidian-installer`, `obsidian-app`, `dse-e2e-obsidian`; `minAppVersion` is 1.13.0). State which Chromium versions you measured (`process.versions.chrome`).

If `display: none` does all of this, go on. If it does not, stop with `STATUS: NEEDS_CONTEXT`, the measurements and your proposed alternative. Do not fall back to `preventDefault` or blur on your own.

## Step 2: fix
- `styles-source.css`, around line 18608 ("hide the native number spinner"). The rule must cover EVERY `<input type="number">` the plugin creates: list them with grep over `src/` (incl. `inputEl.type = 'number'` forms; `.dse-mt__sheet-input` and `.dse-prj__char-input` count). Note that the comment there says `.dse-mt__sheet-input` is not a number input; check, and correct the comment if it is wrong. A general selector on `input[type='number']` inside `[data-dse-element]` / `.dse-modal` is fine if it is simpler than the list and survives the existing CSS gates; popouts, sidebar and hover previews included.
- A card with print preview on (`data-dse-print="on"`) can still be live on screen: cover it too IF freeze and shots do not move. If they do, leave it out and say so.
- No number input outside the plugin's own cards and windows may be affected (Obsidian's settings, other plugins).
- Comment: short, says why (the invisible spin button takes the wheel). `src/framework/kit/stepper.ts` ~186-190 says a focused number field takes the wheel: make it true again, keep it short, keep the behaviour (a pointer press still moves no focus: the soft keyboard reason stands).
- `CHANGELOG.md` of the plugin, Unreleased: one [FIX] bullet at the top in the file's own Before / Now style, plain words, `(#262)`. It must describe only the shipped set (see the plugin's AGENTS.md, 7.0.0 release gate).

## Step 3: tests
- `CTR-N01`: from `knownBug('SC-680', ...)` to a plain `it`, header comments of that file and of `e2e/manifest/counter.ts` brought up to date (no `wheel` pair is added). Leave the assertions as strict or stricter.
- New e2e, real wheel: (a) type 7 without Enter over a stored 5, wheel over the box: the box still reads 7, still has focus, the NOTE SCROLLED, then clicking away writes exactly 7, once. (b) the same for one stepper in a window (Stamina window, temporary Stamina) and one plain number box (for example its Apply amount): value unchanged. (c) wheel both directions. Use a scrollable fixture; if you add a fixture, follow the e2e README's rules.
- Do existing wheel tests (CTR-F02, STAM-SF03) still mean what they say? They test that focus does not move; if the wheel half is now vacuous, make sure an explicit focus assertion carries the test.
- A jest/unit check that no plugin number input can escape the rule (extend `test/unit/build/inputHostCoverage.test.ts` or `test/dom/theme/inputHostRegrounding.test.ts` if one fits).
- Prove each new test red without the CSS and green with it; show both.

## Step 4: gates on the final head, committed
tsc, `tsc -p e2e`, lint, `lint:review`, jest, build, full lifecycle and full e2e (each under the host lock), shots (`DSE_SHOTS_STRICT=1`), `npm run freeze`, parity (last). Expected: the common brief's numbers, with e2e 6 known-bug instead of 7 and your additions; freeze 320/320 with `baseline.sha256` untouched. Give the sha256 of `main.js` and `styles.css`.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh262/gh262-r1-report.md`: head sha and base, probe table (Obsidian and Chromium version per row), files changed, the full list of number inputs and whether each is covered, red/green proof, gate table with log paths, what you did not verify.
