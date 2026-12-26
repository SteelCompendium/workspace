# gh262 r1 report

## Executive summary
- DONE_WITH_CONCERNS (the one concern: an Obsidian launch I caused by accident, "Incident" below). All gates green.
- Head `ca23ca76` (3 commits, not pushed) on base `426b9cee`; develop had not moved at the end.
- Fix: one CSS rule, `display: none` on the spin buttons of every number input in a card or a DSE window. `main.js` is byte-identical to the base.
- Gates: jest 16535 / 1 skipped, lifecycle 66/66, e2e 1054/1060, 0 failed, 6 known-bug, 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24.
- Measured on Chromium 150: the box stepped only when the page could not scroll that way (short note, top/bottom, windows). A scrollable note scrolled and did not step.
- On Chromium 106 the box never stepped, before or after, so only harmlessness is shown there.

Scratch dir for all evidence: `/tmp/claude-1000/s/281410877227/scratchpad/gh262-r1-wheel7q/` (below: `S/`).

## Commits
- `9ec490d6` fix(css): the mouse wheel no longer changes a number box (#262)
- `704bdff0` test: the mouse wheel changes no number box (#262)
- `ca23ca76` test(e2e): one real-wheel helper in the driver (#262)

No attribution trailers. Rebased from `ee569d82` onto `426b9cee`; one conflict in `CHANGELOG.md`, both bullets kept (#262 on top).

## Probe (real Obsidian, real wheel: WebDriver wheel action and CDP `Input.dispatchMouseEvent`)
Run on base `ee569d82`, with the hiding rule injected as a `<style>` element (scratch spec, deleted, never committed).

| | Obsidian 1.14.4 / Electron 43.7.7 / Chromium 150.0.7871.250 | app 1.16.2 on installer 1.1.16 / Electron 21.4.1 / Chromium 106.0.5249.199 |
|---|---|---|
| Today, note cannot scroll that way | steps (7,6,5 down; 7,8,9 up) | no step |
| Today, note can scroll | scrolls, no step; steps once the top is reached | scrolls, no step |
| `display: none`, value | never changed (36 value rows: 2 notes, 3 wheel drives, both directions) | never changed |
| Note `scrollTop` sequence | same as without the rule | same |
| Box focused, typed draft kept | yes | yes |
| ArrowUp / ArrowDown | 7 to 8, then to 6 | same |
| Element screenshots idle / hover / focused+hover, with vs without | byte-identical, same rect and scrollWidth, 10 inputs | same |

Screenshot/geometry rows: counter stepper, Stamina window (3), montage Set limits (2), minion pool window (3), malice quick-add (1).
The `spinDisplay` field in `S/gh262-probe-*.json` reads `block` in every row: `getComputedStyle` does not report that pseudo-element, so ignore it.
Data: `S/gh262-matrix-{106.0.5249.199,150.0.7871.250}.json`, `S/gh262-geo-*.json`, `S/gh262-probe-*.json`, `S/gh262-geo-*-{before,after}.png`.

## Files changed
`styles-source.css`, `src/framework/kit/stepper.ts` (comment only), `CHANGELOG.md`, `e2e/driver/wheel.ts` (new), `e2e/specs/counter/counter-bugs.e2e.ts`, `e2e/specs/stamina-bar/stamina-modal-stepper-focus.e2e.ts`, `e2e/manifest/counter.ts`, `e2e/vaults/shipped/Counter/scroll.md` (new), `e2e/README.md` (fixture row), `test/unit/build/inputHostCoverage.test.ts`.

The old rule (a class list, `appearance: none`, screen only) is replaced, not added to. The new one has no class list and no print-preview guard; freeze stayed 320/320 and `visual-harness/freeze/` is untouched. The old comment's claim that `.dse-mt__sheet-input` is not a number input was wrong for the Set limits window (two number inputs); the comment is gone with the rewrite.

## Number inputs (all covered by the type selector)
| Site (`src/`) | Class | Lives in | Geometry checked in real Obsidian |
|---|---|---|---|
| `framework/kit/stepper.ts:147` | `.dse-stepper__input` | cards and windows | yes |
| `views/StaminaEditModal.ts:471` | `.dse-sedit__apply-input` | window | yes |
| `views/MinionStaminaPoolModal.ts:185` | same | window | yes |
| `views/MinionStaminaPoolModal.ts:198` | same | window | yes |
| `views/SetMaxStaminaModal.ts:37` | same | window | no |
| `elements/initiative/view.ts:891` | `.dse-init__malice-quickadd-amount` | card | yes |
| `elements/montage/ConfigModals.ts:241` | `.dse-mt__sheet-input` | window | yes |
| `elements/montage/ConfigModals.ts:250` | same | window | yes |
| `elements/party/view.ts:225` | `.dse-party__award-input` | card (deferred element) | no |
| `elements/project/view.ts:205` | `.dse-prj__roll-input` | card (deferred) | no |
| `elements/project/view.ts:209` | `.dse-prj__points-input` | card (deferred) | no |
| `elements/project/view.ts:242` | `.dse-prj__char-input` | card (deferred) | no |

The form editor (`authoring/FormModal.ts`, `case 'number'`) uses `Setting.addText`, a text input: no spin button, nothing to fix (read in code, not driven). D4 lists it.

## Tests
- `CTR-N01`: `knownBug('SC-680')` to plain `it`; same assertions, plus a value check after each notch, the up direction and a focus check.
- `CTR-N02` (new, `Counter/scroll.md`): half-typed 7; down scrolls, up scrolls back, up again at the top does nothing; click away writes 7 exactly once.
- `STAM-SF04` (new): Temporary Stamina stepper and Apply amount in the Stamina window, both directions; value, focus and Apply label unchanged; no write.
- jest (3 new): rule shape by type with no print guard; no rule restores a spin-button `display`; no number input is created in a bare `Modal` or settings tab.
- `CTR-F02` / `STAM-SF03`: both already assert focus explicitly; that carries them. SF03's comment says so now.
- The note-scrolls assertions pass with or without the rule on Chromium 150. They guard against a later `preventDefault` or blur fix (D2).

### Red / green (red = base `styles-source.css`, tests as committed; run on `ee569d82`)
| Test | Without the rule | With it |
|---|---|---|
| CTR-N01 | FAIL, expected 5, got 4 | ok |
| CTR-N02 | FAIL, expected 7, got 8 | ok |
| STAM-SF04 | FAIL, expected 5, got 4 | ok |
| jest "both spin buttons are removed" | FAIL | ok |
| jest "no rule gives a spin button a box back" | FAIL | ok |
| jest "every number input is in a card or DseModal" | passes (does not depend on the CSS); FAILs when `SetMaxStaminaModal` is mutated to `extends Modal` | ok |

Logs: `S/gh262-red-e2e.log`, `S/gh262-red-jest.log`, `S/gh262-mutation-jest.log`, `S/gh262-green-e2e.log`, `S/gh262-green-jest.log`.

## Gates on `ca23ca76` (03:46 to 04:52)
| Gate | Result | Log |
|---|---|---|
| tsc / tsc -p e2e | clean / clean | `S/gh262-final-tsc.log`, `-tsce2e.log` |
| lint | 0 errors, 1 warning | `S/gh262-final-lint.log` |
| lint:review | 0 errors, 42 warnings | `S/gh262-final-lintreview.log` |
| jest | 16535 passed, 1 skipped (with shots cache; base 16530 + 3 new + 2 census rows from the new Counter fixture) | `S/gh262-final-jest.log` |
| build | ok | `S/gh262-final-build.log` |
| lifecycle (host lock) | 66/66 ok, 0 failed | `S/gh262-final-lifecycle.log` |
| e2e (host lock) | 1054/1060 ok, 0 failed, 6 known-bug, 564/564 | `S/gh262-final-e2e.log` |
| shots, `DSE_SHOTS_STRICT=1` | 656 PNGs, `shots strict: OK` | `S/gh262-final-shots.log` |
| freeze | 320/320 byte-identical | `S/gh262-final-freeze.log` |
| parity | 0 gaps, 0 undeclared, 24 declared | `S/gh262-final-parity.log` |

Load average reached 32 during e2e; nothing failed.

sha256 (`S/gh262-final-sha256.txt`):
- `main.js` `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` (equals a scratch build of `426b9cee`, `S/gh262-basebuild-sha256.txt`)
- `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (base `663a73e9...`)

The built `main.js` and `styles.css` are still at the plugin root; remove them before running jest.

A first gate run on the old base was stopped (my own PIDs, cwd checked) during shots when the rebase instruction arrived. Its logs are `S/gh262-gate-*`.

## Incident
While looking for old Obsidian builds, one of my commands ran `/opt/Obsidian/obsidian --version`. Obsidian has no such flag: it started the app (loading `~/.config/obsidian/obsidian-1.16.2.asar`) with the inherited `DISPLAY`, which agent shells set to Scott's screen, and with the default profile. It hung; I stopped that background task about two minutes later and confirmed the process was gone. I did not check whether a window appeared or which vault it opened, if any. Scott's own running Obsidian (1.8.10) was not touched.

## Not verified
- The oldest installer the app supports for 1.13.0 and later (1.5.8): no local copy. 106 is older but never stepped.
- Popout windows, sidebar, hover previews and print preview on: covered by the selector, not driven.
- Windows, macOS, mobile, touchpad.

## Drive-by fixes
None.

## Follow-ups
None.

## For the owner's wording
The issue says a wheel used to scroll the note changes the value. On Chromium 150 that happened only when the note had nowhere left to scroll in that direction. The CHANGELOG bullet is worded to match ("for example when the note could not scroll any further").
