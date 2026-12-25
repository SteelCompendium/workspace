# gh251 r1 implement report

**Status: DONE_WITH_CONCERNS.** The outside edit of `prefs:` / collapse keys now updates the pinned card. All gates green on `4b91cae2` (base `76b5d63a`, develop unmoved). Not pushed.
**D4 confirmed:** in Reading view the reader's toggle wins over a changed `collapsed:` line, so no stop.
**Concern 1:** the SC-644 O1 session-slot clear does not run on a keys-changed re-resolve (to match the note card). Owner should confirm.
**Concern 2:** first `shots` run exited 1 (HOST COPY DRIFTED, installed Obsidian 1.16.2). The documented private-HOME rerun is strict OK.

## Commits (branch `gh251-sidebar-prefs-outside-edit`, plugin repo)

- `21bcc241` test (red first)
- `7b1f94eb` fix
- `e92e982e` e2e `SIDE-OE13..OE16` + two fixture notes
- `4b91cae2` `.repo-docs/integration.md` bullet

## Step 0: in-note block, real Obsidian 1.14.4, Reading view, `ds-counter` in a plain fence

Throwaway spec (never committed), plugin reloaded before each case. Reader presses were in-page `.click()` on the chrome buttons, not pointer events.

| Case | Before the outside edit | Outside edit | Folded after redraw |
|---|---|---|---|
| a1 | never toggled, open | adds `collapsed: true` | yes |
| a2 | folded by the line | removes it | no |
| b | Collapse then Expand by hand | adds `collapsed: true` | **no** (toggle wins) |
| c | Collapse by hand | `current_value` 1 -> 2 | yes |
| d | Collapse by hand | adds `collapsed: false` | **yes** (toggle wins) |
| e1 (extra) | Collapse by hand | adds `collapsible: false` | no, control gone |
| e2 (extra) | after e1 | removes it | yes (toggle still remembered) |

Every redraw was a new root node. Data: `step0-results.jsonl`.

## Implementation

- `pipeline.ts`: `applyReservedKeys(view, prepared)`, registered by `run()` for each view. It replaces the pref pins (own `Component`, not a view child, because `update()` unloads those), swaps the collapse keys, and rewires the serializer. If one of `collapsible` / `collapsed` / `collapse_default` changed, it drops the chrome handle, so the next rebuild resolves instead of carrying. A second hook run in the same refresh then carries the resolved state.
- `SidebarPanel.ts`: calls it where `nextSerializer?.()` ran (after the pending save settled, before `refreshFromOutside`). Its own `withReservedKeys` wiring is gone.
- `prefOverrides.ts`: `replacePrefOverrides` puts removed keys back to the global value.
- `printMedia.ts` (not named in the brief): `watchPrintMedia` now returns `restamp(write)`, so a refresh during a print neither strips the print scheme nor leaves a stale value to restore.
- No change to CSS (`styles.css` sha `9209e985...`, same as base), `registration.ts`, `anchor.ts` or Reading view.

## Judgement calls for the owner

1. **O1 clear skipped on a keys change.** The brief's watch list names "the session slot is cleared when the control disappears (SC-644 O1)"; D2 says resolve "as an in-note redraw does". The note card keeps the reader's fold across `collapsible: false` added then removed (e2), so the pinned card now does too. The O1 clear still runs for a preference flip. Pinned by RK11. If O1 should win, it is a one-line change.
2. **"Changed" means the boolean the framework reads.** `yes` -> `1`, or absent <-> an unreadable value, counts as unchanged and the live fold is kept. A redraw would differ only if "Start collapsed" or "Collapsible by default" had been flipped since the card was drawn.
3. **Whole-block reference card** has its own case (RK12, `ds-scc` with a peeled `collapsed:` line). `prefs:` cannot be written on a reference body, so there is no prefs case.

## Red evidence

- jest, final test file with `src` at base: `Tests:       13 failed, 1 passed, 14 total` (`jest-red2.log`). The one pass is RK10 (D3, "as today").
- e2e, `src` checked out at `76b5d63a`: `OBSIDIAN-E2E done: 0/4 ok, 4 failed, 0 known-bug, coverage: 0/564 pairs (partial run: gate skipped)` (`e2e-red.log`).

## Gates on `4b91cae2`

- tsc: exit 0
- lint: `✖ 1 problem (0 errors, 1 warning)`
- lint:review: `✖ 42 problems (0 errors, 42 warnings)`
- jest: `Test Suites: 1 skipped, 346 passed, 346 of 347 total` / `Tests:       2 skipped, 15856 passed, 15858 total` (base 15842 + 14; no shots cache)
- build: exit 0, `main.js` sha256 `f68c5bab1da335953b207dd262330cecee7b6483ec83552e1428c4da036a82dd`
- lifecycle, parts 1-7 under the host lock: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 4/4 = 65/65, 0 failed
- e2e full, under the lock: `OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`
- shots (`DSE_SHOTS_STRICT=1`, private HOME with the 1.15.1 asar): `shots strict: OK (0 skipped gates; ... host-copy pin OK)`, 656 PNGs, no FAIL
- freeze (right after that run): `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`
- parity: `**0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).**`

The first shots run (default HOME) exited 1 on `HOST COPY DRIFTED` against `~/.config/obsidian/obsidian-1.16.2.asar`; the dse-verify skill records this (#332). Log: `gates/shots-first-host-drift.log`.

## Screenshots (looked at)

Pinned statblock, sidebar about 275 px wide. Before: boxed Immunity/Weakness/Movement, keyword chips. After the `prefs:` edit: those three are ruled ledger rows, keywords and usage sit in labelled grid cells. After `collapsed: true`: one-line bar "Statblock: Goblin Warrior".

## Drive-by fixes:

None.

## Follow-ups:

- At about 275 px sidebar width the statblock's top stat row and characteristics row are clipped at the right edge (Free Strike, Presence). Same before and after the edit, so it is layout, not this change. Visible in `shot-before.png`. I did not check for an existing issue.

## Not verified

- A real print / PDF export with a refresh during it (jsdom with a stubbed `matchMedia` only).
- Popout windows, mobile.
- A whole-block reference resolved through a real compendium (jsdom, unresolved card only).
- `collapse_default:` on `ds-stamina` in real Obsidian (jsdom only).
- Step 0 and the reader-toggle e2e used in-page `.click()`, not real pointer presses.

## Artifacts

All under `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r1-impl-1153994-1798123614/`: `step0-results.jsonl`, `step0-e2e.log`, `jest-red.log`, `jest-red2.log`, `jest-green.log`, `e2e-new.log`, `e2e-red.log`, `shot-before.png`, `shot-after-prefs.png`, `shot-after-collapsed.png`, `gates/` (tsc, lint, lint-review, jest, build, lifecycle-part1..7, e2e, first shots), `gates2/` (strict shots, freeze, parity).
