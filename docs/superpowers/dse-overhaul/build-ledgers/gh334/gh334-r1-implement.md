# gh334 r1 — implement: the menu panel stays under a resting pointer in a Live Preview pane

**Executive summary**
1. DONE_WITH_CONCERNS. Branch `gh334`, not pushed: `e83924b5` (fix + jest + changelog), `f625d935` (G-S83 cell + architecture doc). Base `9117187e`; `origin/develop` had not moved at the end. Tree clean.
2. The trap is real: Chromium sends its own `mouseover` on the text behind, after the new root and its panel exist. The new root is held before mount, and a `mouseover` counts only once the card has its own panel.
3. G-S83: unfixed product red 3/3 (only `form pane lp`), fixed 10/10 green. Part 5: 7/7.
4. tsc 0; lint 0 errors / 1 warning; lint:review 0 / 42; jest 15981 passed / 2 skipped.
5. **Concern (pre-existing, measured):** #332's hold never works in a popout window (quirks mode, bare `:hover` matches links only). Fixed on the Live Preview path only; Reading view popout still loses the panel.
6. Not run: full lifecycle, e2e, shots, freeze, parity.

## 1. Measured timeline, unfixed product (Obsidian 1.15.1, Live Preview, counter `+`, pointer on the pencil; 3 of 3 trials alike)

Times are ms from just before releasing the held write.

| ms | event |
|---|---|
| 9-13 | `beforeRelease`: old root `:hover` true, its `.cm-embed-block` `:hover` true, hit at the point = the pencil |
| 15-21 | old root removed and new root connected (no panel yet) |
| 20-27 | new root's `.dse-chrome` exists, opacity 0 |
| 22-28 | browser-made `pointerover` + `mouseover` (trusted, movementX/Y 0, same coordinates) on `div.cm-line` |
| after | no `mousemove` at all; panel stays opacity 0 / click-through; hit = `div.cm-line` |

With the fix, the same browser `mouseover` lands inside the new root (on the pencil's icon; traced in the popout runs at 19-31 ms) and hands over to the real `:hover`.

## 2. Design

- New `src/framework/host/livePreviewChromeHold.ts`. Capture in `beforeRelease` and on the `setViewData` editor update: root in `.cm-content`, fresh own-write ticket, hovering pointer. Keyed by written block, scoped to pane/embed, one-shot, `CARRY_TTL_MS`.
- Between capture and claim, any `mousemove`, `wheel` or window `mouseleave` drops it.
- Claim in `pipeline.ts` before `view.mount`, using `adoptView`'s `holdChromeReveal` (now exported, with an optional `mouseoverCounts`; default keeps moved cards as they were). `mousemove` ends the hold at once; `mouseover` only once the card's own panel exists.
- `isUnderPointer` takes an optional selector. Live Preview passes `[data-dse-element]:hover`; the moved-card path still passes bare `:hover`.
- Cleared on unload.

## 3. Red / green

| check | without the fix | with the fix |
|---|---|---|
| G-S83 (`src/` checked out at `9117187e`, new harness) | 3/3 FAIL, only `form pane lp`: "the pencil vanished under the resting pointer", root `rebuilt`, hit `div.cm-line`, panel opacity 0 | 10/10 ok (load 1.0-4.4) |
| jest: pipeline claim line removed | P01 red | green |
| jest: no hold on claim | 9 red (C01 C06 H01 K01 K02 K03 K05 P01 U01) | |
| jest: bare `:hover` | same 9 red | |
| jest: `mouseover` always counts | H01 red | |
| jest: no pointer watch before the claim | K05 red | |
| jest: no scope check | K02 red | |
| jest: no ticket check | C04 C05 red | |

- The first red attempt (3 runs, `badharness-red-*.log`) does not count: my harness edit had a syntax error. Fixed, then re-run.
- G-S83 runs were at `d2f08922`; `f625d935` differs from it only in `register-framework-elements.test.ts`.
- That existing wiring test failed once in the full jest run (its fake entry has no root, so the third carry warned too). Extended it for the third carry and added one #334 wiring test.

## 4. Gates (head `f625d935`)

| gate | result |
|---|---|
| `npm run tsc` | exit 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| jest | 15981 passed, 2 skipped; 349 suites passed + 1 skipped (baseline 15963 + 17 new + 1 wiring) |
| lifecycle `--part=5/7` (flock) | 7/7 ok (waited about 40 min for the lock) |

## 5. Cases

Real Obsidian, probe scenario (temporary, not committed), committed build:

| case | result |
|---|---|
| plain counter | panel stays; press opens the form |
| pointer on card body | panel shown as before |
| pointer moved off before the redraw | panel hidden, stays hidden on moving back to the strip above the card |
| identical twins, upper and lower | only the written card's panel shown |
| same note in two Live Preview panes, each pane | only the pointed pane's panel shown |
| callout | panel stays; press opens the form |
| second write with the pointer resting (scripted `.click()` on `+`) | panel stays, note reads 7 |
| wheel scroll after the redraw | panel hidden, no hold left |
| touch (`matchMedia('(hover: hover)')` stubbed false) | no hold, panel hidden |
| embed `![[note]]` in Live Preview | panel stays; press opens the form |
| popout window, Live Preview, twice | panel stays |
| popout window, Reading view (#332, unchanged) | **panel vanishes** |

Jest only: error card (a card that never draws a panel), movement / wheel / window leave between capture and claim, TTL, a second write while a hold is still on the root (in real Obsidian the browser's `mouseover` had already ended it).

Not tried: a real touch device, macOS / Windows, Obsidian other than 1.15.1, a card other than the counter in real Obsidian (so no async-mounting card), a real rebuild into an error card.

## 6. Limits (by reading, not measured)

- A hand jitter in the roughly 10 ms between capture and claim drops the hold: today's behaviour, never a wrong panel.
- A `mouseover` before the panel exists is ignored. If a card ever moved from under a still pointer in that gap with no later event, its panel would stay shown until the next movement or 10 s.

## Drive-by fixes
None.

## Follow-ups
- **#332 hold is dead in popout windows** (Reading view; by the same selector, a popout hover preview, not tried). Measured: popout `document.compatMode` = `BackCompat`; `root.matches(':hover')` false while `[data-dse-element]:hover` is true and the CSS applies. One-line fix: make the qualified selector `isUnderPointer`'s default (`adoptView.ts`), plus the `:hover` stubs in `view-adoption.test.ts`. Left because the brief says not to change moved-card behaviour. No other bare `matches(':hover')` in `src/`.

## Evidence
- Before / after PNG (the arrow is a marker I drew into the page; CDP captures have no cursor):
  - `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh334/gh334-r1-before.png`
  - `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh334/gh334-r1-after.png`
- Everything else is in `/tmp/claude-1000/s/281410877227/scratchpad/gh334-r1-impl-h4q8/`:
  - timeline `probe1.json`; cases `cases-final.json`; popout `popfix.json`, quirks diagnosis `popout5.json`, `popout6.json`
  - `red-{1,2,3}.log`, `red-summary.txt`; `green-{1..10}.log`, `green-summary.txt`
  - `mutants.txt`, `mut-*.log`
  - `final-{tsc,lint,review,jest}.log`, `gate-part5.log`
  - probe sources `h4q8-probe-scenario.js`, `h4q8-cases-scenario.js`, `h4q8-pop-scenario.js`
- Lifecycle temp dirs with FAIL screenshots were left in place (`/tmp/dse-obsidian-lifecycle-{XB0UhQ,8ieTYA,F6xeki}`).
