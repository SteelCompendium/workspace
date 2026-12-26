# gh262 r2 — independent review of `ca23ca76` against `426b9cee`

## Executive summary
- **Verdict: LAND.** No blocking finding. Two LOW, two NIT, all optional.
- Real wheel in real Obsidian, same probe on the base and the head stylesheet: 55 plugin number-box checks, all 12 places the source creates one. Base: 54 change value, only the Canvas one does not. Head: 0 change.
- r1's undriven places are now driven: popout note, window inside a popout, sidebar, hover preview, print preview on, Live Preview, Canvas, embeds. All but Canvas stepped on the base; none step on the head.
- Confirmed: a note that can still scroll scrolls and does not step. The notch that reaches the end does not step; the next one does. The CHANGELOG bullet is true.
- Scroll distance, focus and typed draft unchanged; ArrowUp / ArrowDown step. No pixel or geometry change attributable to the rule.
- Every CSS mutation is caught by jest, the ones run in e2e also there. CTR-F02 and STAM-SF03 are not vacuous.
- Hashes, tsc, lint, `lint:review`, jest reproduced. r1's logs match its claims.
- Only one new-enough Chromium exists locally (150.0.7871.250), in both Obsidian 1.14.4 and 1.15.1.

Evidence folder `S/` = `/tmp/claude-1000/s/281410877227/scratchpad/gh262-r2-opus9k/`. Probe spec: `S/probe.e2e.ts` (final form), run in `S/clone`; only `styles-source.css` was swapped between base and head runs.

## Findings

No CRITICAL, HIGH or MEDIUM.

### LOW-1: a jest title promises more than it checks
`test/unit/build/inputHostCoverage.test.ts:203-213`, "every number input the plugin creates is in a card or a DseModal window".
- It only fails for a file containing `extends Modal` or `extends PluginSettingTab`. A number input appended to `document.body` (a popover) or in a plain `ItemView` passes. `setAttr('type', 'number')` is not matched either.
- Measured: a scratch file with `activeDocument.body.createEl('input', { type: 'number' })` and a `setAttr` one left this test green (`S/hole-jest.log`). Two failures came from the older class-coverage test, because those inputs had no class; one with a known class would pass both.
- Scenario: a later floating popover with a number box steps on the wheel again and no test says so. No such place exists today.
- Fix (optional): title it "no number input is created in a file with a bare Modal or settings tab", and add `setAttr` to the pattern.

### LOW-2: the rule also reaches another plugin's number input inside one of our cards
`styles-source.css:18614-18617`. The old class list did not reach it.
- Measured with an injected input: on the base it steps, on the head it does not. Arrow keys still work, typing is unaffected.
- Scenario: a form plugin's number field drawn inside a card's text loses wheel stepping, and its spinner arrows if that plugin shows them.
- Fix: none needed. It is the price of selecting by type, which is what covers future boxes. Worth knowing as part of the D4 veto point.

### NIT-1: comment leaves out the condition
`styles-source.css:18610-18611` says a wheel over the box changed the value. True only when nothing could scroll further that way; `counter-bugs.e2e.ts` says so correctly. Optional: add "when nothing could scroll further".

### NIT-2 (pre-existing, outside the diff): wrong comment
`visual-harness/shoot.mjs:5176-5177` says the spin button exists only while `-webkit-appearance` is not `none`. Measured on the base with `appearance: none`: `display: block`, box 0 wide and 15 to 56 px high, and it takes the wheel. That belief is how this bug went unseen.

## What was driven
Spin button read over CDP from the input's own shadow tree (`getComputedStyle` cannot see it). Base: `block`, 0 px wide. Head: `none`, no box.

| Place | Base | Head |
|---|---|---|
| Reading view, short note | steps | no step |
| Live Preview, short note | steps | no step |
| Embed, in Reading view and in Live Preview | steps | no step |
| Hover preview | steps | no step |
| Popout: note, and the 3 boxes of the Stamina window opened in it | steps | no step |
| Sidebar card | steps | no step |
| Canvas, note card | **never stepped** | no step |
| Canvas, text card | read-only, no number box | same |
| Print preview on: counter, project (3), party (10) | steps | no step |
| Stamina window (3), Set max Stamina, minion pool (3), Set limits (2) | steps | no step |
| Malice quick-add, roll bar characteristic, project (3), party (10), hero (2) | steps once at the end of the scroll | no step |
| Edit form (Stamina bar) | text inputs only | same |
| Edit form (counter, project, montage) | one text area | same |

The theme seam has one theme (steel), so there is no other-theme card to check.

Scrolling, identical on base and head except for the value:
- Long note, Reading view and Live Preview, 40 px notches: `scrollTop` 40, 80, 40, 0, 0. Base value 7, 7, 7, 7, 8. Head stays 7.
- Exactly 60 px of room, 120 px notch: goes to 60, base value unchanged; the next notch steps it.
- Stamina window forced to 170 px high: the window scrolls 40, 80, 40, 0 under the focused box; base steps at the top, head does not.
- Focus was never lost in any row.

Print preview on, party: scroll room differed between base and head (47 against 117 px at the last boxes). Repeated with the same numbers in every box: layout and card screenshots identical (8 of 8). The difference came from the values the base's wheel had changed.

Outside the plugin, unchanged on the head: Obsidian's number property and another input in the same note (both still step).

Community snippets on the spin button:

| Snippet | Head |
|---|---|
| `display: block; appearance: auto` | our rule wins, no step |
| `appearance` with `!important` only | no step |
| `display: block !important` | steps again, as on the base |

Not worth handling: the last one is a deliberate override.

## Pixels
Idle and focused with `123456` typed, dark and light, full width and 330 px, on 17 boxes: counter, project (3), party (10), hero (2), Set max Stamina.
- Geometry (width, height, scrollWidth, clientWidth, focus outline): 68 of 68 identical.
- Obsidian 1.15.1: 136 of 136 screenshots byte-identical in pixels.
- Obsidian 1.14.4: 135 of 136; the other differs by 1 level out of 255 in a 3 px strip and was identical in an earlier run (render noise).
- An earlier run showed 7 differing idle shots. The ones viewed were changed values, not layout: WebdriverIO's `scrollIntoView` uses the wheel and stepped the base's box. Gone with a script scroll.

## Tests against broken code
| Mutation | jest | e2e |
|---|---|---|
| Rule deleted | 2 fail | CTR-N01, CTR-N02, STAM-SF04 fail |
| Counter only | 1 fails | STAM-SF04 fails |
| Party award input excluded | 1 fails | not run |
| Window arm dropped | 1 fails | STAM-SF04 fails |
| Print-preview guard added | 1 fails | not run |
| `appearance: none` instead of `display: none` | 2 fail | not run |
| Later rule gives the button a box back (2 variants) | 1 fails each | not run |
| `preventDefault` on the wheel (D2) | n/a | CTR-N02 fails (note does not scroll) |
| Blur on the wheel (D2) | n/a | CTR-N01, CTR-N02, STAM-SF04 fail |
| Pointer press moves focus into the box | n/a | CTR-F02 and STAM-SF03 fail |

- CTR-N01 keeps every assertion of the old marker and adds a value check per notch, the up direction and a focus check: stricter.
- CTR-F02 and STAM-SF03: their wheel part can no longer fail while the rule stands; their focus assertion carries them, and they go red for the bug they guard.

## Gates
| Gate | r2 | r1's log |
|---|---|---|
| `main.js` | `a609a363...` (also the base's, per r1) | same |
| `styles.css` | `9c205eba...` | same |
| tsc, `tsc -p e2e` | exit 0, 0 | exit 0, 0 |
| lint / lint:review | 0 errors 1 warning / 0 errors 42 warnings | same |
| jest | 16532 passed, 4 skipped, 0 failed (16536) | 16535 / 1 (16536) |
| e2e | `--element=counter` 51/51 | full 1054/1060, 0 failed, 6 known-bug, 564/564 |
| lifecycle | not run | 66/66 |
| shots / freeze / parity | not run | strict OK, 656 PNGs / 320 of 320 / 0 gaps, 0 undeclared, 24 declared |

The 3 extra skips are tests that need the workspace around the plugin or a shots cache; my clone has neither (`S/skips.log`). r1's gates started after the head commit and all have exit code 0.

`origin/develop` is still `426b9cee`.

## Not verified
- Obsidian 1.13.x (`minAppVersion` 1.13.0) and any other Chromium: not in the local cache. r1 covers 106, which never stepped. I did not use `--obsidian=installed`, since it starts `/usr/bin/obsidian`. App 1.16.2: only its `app.css` read; its spin-button rule equals 1.15.1's.
- Whether the wheel still pans the Canvas exactly as before (only value and focus were read there).
- Windows, macOS, mobile, touchpad momentum, a page zoom other than 100 %.
- Full lifecycle, e2e, shots, freeze and parity were not rerun, as briefed.

## Tree
Plugin worktree clean before and after (its superproject shows only the unbumped submodule pointer), branch `gh262` at `ca23ca76`. All mutations were in my own clones. Nothing committed or pushed. No installed Obsidian was started.
