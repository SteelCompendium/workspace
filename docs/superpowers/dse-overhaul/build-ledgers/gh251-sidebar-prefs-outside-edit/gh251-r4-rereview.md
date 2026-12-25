# gh251 r4 re-review of `b3937d20`: verdict LAND

- Scope: the rebase of the r1 commits (range-diff) and the r3 delta `31a47a94..b3937d20`, in my own clone. No HIGH, MEDIUM or LOW findings; one doc nit and two notes.
- F1 is fixed. A changed collapse key reaches the chrome exactly once per edit, an unchanged key never adds a build, and the window stays open and saves. Shown in jsdom and in real Obsidian, montage and initiative.
- F2 is closed. M5, M8, M9, M18 and F1 reverted (two ways) are all red; SIDE-OE17 is red in real Obsidian without the fix.
- tsc clean, lint 0 errors / 1 warning, jest 15906 passed / 4 skipped / 15910 total, `SIDE-OE13..OE17` 5/5.
- Not done, as instructed: r3's gate logs, the rebase onto `ceb80e08`, full e2e, lifecycle.
- The worktree branch had already moved to `47eeb32b` when I finished. I did not review that sha.

`$B` = `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r4-rereview-x7`

## Findings

HIGH, MEDIUM, LOW: none.

**Nit (optional, no re-review needed).** `.repo-docs/integration.md:244` says the montage and the initiative tracker "keep a window of theirs open over a refresh and do not rebuild then". That holds only when the edit left the model unchanged; an edit that changes the model closes the window and rebuilds (`montage/view.ts:201`, `initiative/view.ts:293`). The comment in `pipeline.ts` has the condition. Fix: insert "when the edit left the model unchanged".

**Notes, no change requested.**
- N1: if the finisher itself threw (the chrome build failing), the panel remounts with the right fold, the note is intact and the next edit works, but the montage / initiative window closes without a Notice. Only reachable with a forced throw.
- N2: when a Log is saved from a montage that was folded meanwhile, focus ends on `<body>`, because the Log button is hidden by the fold. This is the focus-on-fold behaviour already ruled "no change".

## 1. Range-diff

`git range-diff 76b5d63a..4b91cae2 480d0381..31a47a94`: all four commits `=`, `integration.md` included. The branch removes no line from `integration.md`, so #266's text is intact. No duplicate `SIDE-*` id in `e2e/specs`.

## 2. The finisher

The fix differs from the r2 patch: a `collapseKeysPending` flag, cleared by whichever chrome build comes first, instead of "the handle is undefined". This is better: an element without a `chrome` slot never has a handle, so the r2 patch would have built its pencil twice.

Rebuilds counted with a MutationObserver:

| View | Changed key | `prefs:` only, unreadable value to another unreadable value, comment, edit elsewhere |
|---|---|---|
| counter, stamina, montage closed, initiative closed (rebuild themselves) | 1 | not counted separately (the view's own rebuild) |
| statblock (`onUpdate`, child on the same root) | 1 | not counted separately |
| montage, initiative with their window open (return early) | 1 | 0 |

- **Child re-renders the root**, after and from inside the refresh: the fold is resolved once, then carried; one panel, one bar.
- **Block deleted while `refreshFromOutside` waits** (montage with a slow brief): degrade card, no chrome. After an undo the card is back with the new fold and `prefs:`.
- **Panel removed while it waits:** no error, note unchanged. Subscriptions fall to the same 12 as a plain close.
- **Same tick, window open, block deleted or panel removed:** window closed, no error, nothing written.
- **`refreshFromOutside` throws / finisher throws:** remounted with the new fold, one panel, line kept once, next edit works.
- **Two quick edits, window open:** add then remove, add then `prefs:`, change then a second key all end right with the window still open. A key and a model change in one edit: one build, window closed, one Notice.
- **D4 with the window open:** the reader's toggle beats a changed line.
- **Sweep:** montage and initiative, 6 seeds each, 70 random steps (key edits, windows, model edits, toggles, "Start collapsed" flips) matched an independent model of D2-D4 at every step.

## 3. Window open, folded, saved

Real Obsidian 1.14.4, montage and initiative (`$B/logs/real-probe.jsonl`):

- Builds after open / `collapsed: true` / `prefs:` / `collapsible: false` / edit elsewhere / `collapsed: true`: 0, 1, 1, 2, 2, 3.
- Focus stays in the window at every step, on the same control. No Notice. Same root node.
- The save adds exactly one vault `modify`; `collapsed: true` is in the note once, and the action and the outside text are both kept.
- The Expand control on the rebuilt bar works after the save.
- Screenshots viewed: `$B/shots/R4-MONT-1-collapsed-true.png` (pinned card and note card both folded, Log window open), `$B/shots/R4-MONT-7-expanded.png`.

## 4. Mutants (`$B/logs/mutants.log`)

| Mutant | `sidebarReservedKeys.test.ts` |
|---|---|
| control | 22 passed |
| F1 reverted: finisher not called | red: RK15 RK16 RK17 RK18 |
| F1 reverted: `src` at `31a47a94` | red: RK15 RK16 RK17 RK18; SIDE-OE17 red in real Obsidian |
| M5 keys and serializer before the settle | red: RK20 |
| M8 pins as a view child | red: RK21 |
| M9 pins not unloaded with the view | red: RK22 |
| M18 refreshed pins not loaded | red: RK22 |
| extra: finisher always builds | red: RK19 |
| extra: pending flag never cleared | red: RK19 |
| extra: finisher run before the refresh | red: RK19 |
| extra: finisher skipped when the card is folded | red: RK16 RK18 |

## 5. Gates (clone at `b3937d20`)

- tsc: exit 0
- lint: exit 0, `✖ 1 problem (0 errors, 1 warning)`
- jest: exit 0, `Test Suites: 1 skipped, 347 passed, 347 of 348 total` / `Tests:       4 skipped, 15906 passed, 15910 total`. Total = 15888 at `480d0381` + 22. The two extra skips are the bare-clone ones r2 also saw.
- e2e: exit 0, `OBSIDIAN-E2E done: 5/5 ok, 0 failed, 0 known-bug, coverage: 0/564 pairs (partial run: gate skipped)`
- e2e, OE17 with `src` at `31a47a94`: exit 1, `SIDE-OE17 FAIL: timed out waiting for the pinned montage to fold while its window is open`
- my jsdom probes: 33 passed. My real-Obsidian probes: 2/2. Their first run was red because of my own spec: it edited text outside the block, which the driver forbids, and used a wrong close-button selector. The product assertions it reached had passed.

## Not verified

- `47eeb32b` or any commit on `ceb80e08`; r3's gate logs; `lint:review`, build hashes, full e2e, lifecycle, shots, freeze, parity.
- Popout windows, mobile. A whole-block reference resolved through a real compendium (the child-on-root case was an inline statblock).
- Real pointer presses: my real-Obsidian probes used in-page `.click()` and `.focus()`.

## Artifacts

- jsdom probes `$B/gh251r4probe.test.ts.txt`, subscription check `$B/gh251r4leak.test.ts.txt`; real-Obsidian probe `$B/gh251-r4-probe.e2e.ts.txt`
- mutant script `$B/scripts/r4_mutants.py`
- logs in `$B/logs/`: `tsc.log`, `lint.log`, `jest.log`, `probe.log`, `leak.log`, `mutants.log`, `e2e-oe.log`, `e2e-oe17-f1reverted.log`, `e2e-probe-1.log` (first run), `e2e-probe.log`, `real-probe.jsonl`
