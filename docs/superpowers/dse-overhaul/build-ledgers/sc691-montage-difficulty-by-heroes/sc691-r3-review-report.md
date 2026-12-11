# SC-691 R3 independent review: difficulty buttons in the Montage "Set limits…" sheet

- **VERDICT: FIX-THEN-LAND.** One MEDIUM to fix (where focus starts when the window opens), plus two LOWs that fit in the same fix round. No BLOCKER, no HIGH. The arithmetic, the one-time fill, the write path and the note's text around the block all hold up in real Obsidian.
- Findings: BLOCKER 0 · HIGH 0 · MEDIUM 1 · LOW 4 · INFO 7.
- Gates I measured at `7d49e5aa`: tsc (incl. `-p e2e`) clean · lint clean · jest **15136 passed / 1 skipped** (matches the implementer) · e2e full run 2 (under the host lock): **`OBSIDIAN-E2E done: 964/983 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs` (rc 0, 520 s, lock held 00:52:35-01:01:15, load 4.8-11.9)** · e2e full run 1 (no lock, load 15-47): `OBSIDIAN-E2E done: 963/983 ok, 1 failed, 19 known-bug, coverage: 549/549 pairs` (INIT-W10, an initiative test, failed; it passes alone: `1/1 ok`).
- Lifecycle: G-S97 **green** on the head when the demo vault has no leftover `DS Compendium` / `Harness` folders (a fresh `git archive` copy), so SC-725 explains it. G-S59 failed twice on the head copy under load ("(c) … not the geometry under test", load 5-9 while my locked full e2e was starting) and **passed** on the head copy at load 3.6-4.4 (01:03-01:05); base `1c7e9c73` copy also ok at load 4.5-7.4. A load flake, as R2 said; not this change.
- Mutations: 17 tried. 13 caught by jest; CSS-only ones checked by e2e too. **Survivors: M8 (count from the raw participant list instead of the board), M11 (check glyph never shown), M14 (pressed name not bold).** M11 and M14 survive jest AND the 13 new e2e tests: nothing pins the non-colour cues of the pressed state.
- Brief §3a item 4 ("an outside edit closes the sheet, so a stale count cannot reach a press") is **false** for an edit made in a second view of the same note (a split pane or a popout window). The window stays open with the old numbers. Save is then refused with a Notice, so nothing wrong is written. Base `1c7e9c73` does the same with its plain window: it predates this ticket.
- Worktree left as found: plugin `git status --short` empty, head `7d49e5aa`; superproject ` M draw-steel-elements` (the unstaged pointer, as found).

---

## Findings

### MEDIUM-1: The window opens with the focus ring on Easy, so an unpressed button looks more "chosen" than the pressed one. This happens on a mouse open too, not only on a keyboard open

`src/elements/montage/ConfigModals.ts:203` (the Difficulty row is now the first control) together with `src/framework/kit/managedModal.ts:183` (initial focus goes to the first focusable control). Pinned by `e2e/specs/montage/limits-difficulty.e2e.ts:230` (MONT-S19 expects `montage.limits.difficulty.easy`).

The ticket-owner's four questions, answered in real Obsidian 1.14.4 (probe runs `ZRV-P01..P03`, `ZRV-Q03`, `ZRV-Q04`; output in `probe-out-p1.jsonl`, `probe-out-q-head.jsonl`, `probe-out-q4b-head.jsonl`):

- **(a) Mouse open of Set limits.** A Director clicks in the note (the text, or a hero's name on the board), hovers the card and clicks **Set limits…** with the mouse. Easy then has focus **and** matches `:focus-visible`, with a `solid 2px` accent outline at a 2px offset. Measured in both realistic flows (`Q04.text.limitsOpen`, `Q04.card.limitsOpen`: `fv: true`) and in 3 of 3 repeated opens (`Q03.limits.0..2`). The menu item does not take focus on a mouse click, and Obsidian's reading-view container keeps a focus-visible state, so the focus that the window moves by script keeps the ring. There was no ring in only two runs: the first open right after a mouse Cancel, and a Live Preview open (`P02`, `P07`). So the ring is the normal case for a mouse user. Screenshot: `shots/sc691r3-q4b-head-q04-text-then-mouse-open.png`. In that picture Easy has a double teal outline. Moderate is the pressed one, and it shows only a thin teal border, a check and a bold name.
- **(b) Remove a hero (the precedent).** Its first hero button behaves the same way: focus-visible on a mouse open in the realistic flows (`Q04.*.removeOpen: fv true`, `Q03.remove.0..2`). Remove a hero has no "pressed on open" state, though, so a ring there misleads nobody. Set limits opens with a pressed button whenever the stored limits equal a preset, which is the common case after one use. A ring on another button right beside it is what reads as a selection. Base `1c7e9c73` opened Set limits on the Success limit field, which also gets the ring (it is a text input), but a ring in a field does not compete with a pressed button.
- **(c) After a mouse click on a button,** focus is on that button and there is **no** ring (`P01.clickhard: focus true, fv false`). The pressed look is correct (accent border, check, bold, tinted background).
- **(d) Enter or Space with focus on Easy at open fills the fields with Easy's numbers.** Nothing is saved, and the window stays open. Measured: MID 4 / 3 becomes 4 / 4 on both Enter and Space (`P03.enterOnOpen`, `P03.spaceOnOpen`). **Enter in either number field does nothing:** no save, the window stays open, the note is unchanged (`P03.enterInSuccess`, `P03.enterInFailure`). Base had no Enter-to-save either: the window has no Enter handler (code unchanged), and Obsidian's Modal adds none. So nothing about Enter regressed.

What a Director who types numbers has to do differently now: click a field, or press Tab three times, before typing. A stray Enter or Space as the window opens overwrites the stored limits in the fields with Easy's numbers. It is not saved, but if they then press Save without reading, Easy is written.

Severity MEDIUM: it misleads on almost every open (mouse or keyboard), and the cue that separates focus from pressed is a check glyph and a weight change in the same hue. Scott is colourblind.

**Prescribed fix:** open with focus in the **Success limit** field, as before this change. Add a small kit hook in `DseModal.open()`, for example a protected `initialFocus(): HTMLElement | null` that defaults to the current `FOCUSABLE` query, and override it in `MontageSetLimitsModal` to return `successInput`. Do not special-case the montage inside the kit. Update MONT-S19: the first control is `montage.limits.success`; Tab goes to Failure limit, then Cancel, then Save; Shift+Tab from Success reaches Hard, then Moderate, then Easy. Add a probe that a mouse open puts no ring on any Difficulty button. Alternative if the owner wants focus to stay on the buttons: focus the pressed button when there is one, otherwise Success limit. That is more code and still puts a ring on a button.

### LOW-1: Nothing pins the non-colour cues of the pressed state (mutations M11 and M14 survive jest and e2e)

`styles-source.css:5936` (`[aria-pressed='false'] .dse-mt__sheet-chipglyph { visibility: hidden }`) and `styles-source.css:5939` (bold name when pressed). Mutation M11 hides the check on every button, pressed or not, and M14 drops the bold. Each leaves the 2 jest files at 10/10 or 19/19 and the 13 MONT-S tests at 13/13 (`sc691r3-e2emut.out`). After either mutation the pressed state rests on colour alone (accent border and tint), which is exactly what the ledger forbids for Scott. The jest test only checks that a glyph element exists (`test/dom/elements/montage-limits-difficulty.test.ts`, "a check as well as aria-pressed"), not that it is visible.

**Fix:** in MONT-S10 (real CSS), assert computed `visibility` of `.dse-mt__sheet-chipglyph`: `visible` on the pressed button and `hidden` on the others. Also assert the name's `font-weight` is 600 or more when pressed. Probe P01 measured both (`glyph: "visible"` / `"hidden"`, `fw: "600"` / `"400"`).

### LOW-2: A typed decimal shows no button as pressed, but Save writes the truncated value, which can be a preset

`src/elements/montage/ConfigModals.ts:248-252` (`reflect` uses `Number(v) || 0`) against `:277` together with `model.ts setMontageLimits`, which applies `Math.trunc` and clamps at 0. Steps on FRESH (2 heroes, Easy is 2 / 2): type `2.5` and `2`. No check shows, Save writes `2 / 2`, and the reopened window shows Easy checked (`P04.decimal.*`). In the same way, `-3` reads as no preset and is saved as `0` (no limit). `2.0` is already judged right.

**Fix:** have `reflect` use the same normalisation as the write, `Math.max(0, Math.trunc(Number(v) || 0))`, so the check shows what Save would store. Add a jsdom row for `2.5 / 2`.

### LOW-3: The hero count is not pinned to the board's rows (mutation M8 survives)

`src/elements/montage/view.ts:659` passes `montageRoster(this.model).length`. Mutation M8 counts `model.participants.length` instead, and it passes all 19 jest tests (no e2e run). `parse` keeps a participant item that has no `name` (for example `- player: Sam`, per `isEmptyItem`), but the board leaves it out (`isHero`). So M8 would show the numbers for one hero more than the board shows. That is a plausible regression if someone "simplifies" the call.

**Fix:** add one jsdom case: a block with two named heroes and one `- player: Sam` item, where the chips read the two-hero numbers and the hint reads "For the 2 heroes on the board."

### LOW-4: "An outside edit closes the sheet" is false for a second view of the same note, so the buttons can show the old count. Pre-existing: base does the same

This is the brief's §3a item 4. The view lifecycle is in `src/elements/montage/view.ts:495-520` (`openTrackedModal`); the closing rule is SC-650. Probe `ZRV-Q02` (head) and the same probe on base `1c7e9c73`:

1. Open Montage/fresh.md (2 heroes) in Reading view in pane A, and the same note in Live Preview in pane B (a split, or a popout window; with a popout the editor stays reachable while the window is open).
2. Open **Set limits…** in A.
3. In B, add a hero to the block in the editor.

What happens: A's board redraws within 200 ms with 3 heroes (a new root), but **the window stays open** (no Notice). Its buttons still read Easy 2 / 2, Moderate 3 / 2, Hard 4 / 2 and "For the 2 heroes on the board." 6 s later, with the edit saved to disk, nothing has changed. Pressing Hard fills 4 / 2, the two-hero number, even though the board behind the window shows three heroes. Save is then **refused**, with the Notice "Draw Steel Elements: a change to a block in fresh was not saved — the block changed on disk first." The note keeps 3 / 2 and Osric. Base `1c7e9c73` (no buttons) also keeps the window open, and its Save is refused with the same Notice.

So no wrong numbers reach the note, and the window staying open is SC-650's gap, not this ticket's. But the claim in the R2 report and the ledger ("cannot reach a press") is wrong. The SC-691 "live count on every press" cannot help here: the old window still reads the old view's model, which nothing updates. Edits from the same view were checked and do close the window: an editor change in the same Live Preview pane closes it with the Notice (`P07.afterEdit`), and so does editor undo (`P07.afterUndo`), as does a `vault.process` (MONT-S18).

**Fix:** not in this ticket. File a Backlog ticket: "a montage (and probably every element) window stays open over an orphaned view when another view of the same note rebuilds the block; Save is refused." Correct the ledger and R2 claim. The rewritten develop docs page now says "A window closes if the note changes elsewhere" (see INFO-7), which this case contradicts.

### INFO

1. **The arithmetic is right for every count 0 to 10.** I checked each count against the book text in the ledger: 1 hero gives 2/2, 2/2, 3/2; 2 gives 2/2, 3/2, 4/2; 3 gives 3/3, 4/2, 5/2; 4 gives 4/4, 5/3, 6/2; 5 gives 5/5, 6/4, 7/3; 6 gives 6/6, 7/5, 8/4; 7 gives 7/7, 8/6, 9/5; 8 gives 8/8, 9/7, 10/6; 9 gives 9/9, 10/8, 11/7; 10 gives 10/10, 11/9, 12/8. Each limit is floored at 2 on its own. A count of 0 or less, a non-integer, NaN or Infinity gets the five-hero numbers. A huge count is linear: 1000 heroes gives Easy 1000/1000. Only `count` values that are whole numbers of 1 or more can reach the function from the board. Jest pins 1-6 and 8, and mutations M1, M1b, M6, M7 and M15 are all caught.
2. **Finished montages.** Done (2 of 2 successes) plus Hard (4 / 2) plus Save: the montage goes live again. The band reads "Partial Success" ("if it ended now"), the chip "Round 1 / 3", and Log an action is disabled (both heroes acted in round 1) with End round offered. That is coherent, and typing 4 on base gives the same. Done plus Easy (2 / 2, already stored): no change. Over-limit (4 of 2, 3 of 1) plus Hard (3 / 2): still Total Success. Unset (0 / 0) plus Moderate: 6 / 4 written. The docs could say that a button can reopen a finished montage, as the Remove-a-hero passage does.
3. **List-item block.** The menu offers Set limits… on a block under a list item. A press and Save shows the existing Notice "blocks inside lists can't be edited yet" and writes nothing (`ZRV-P08` events). This is pre-existing and not silent. A block in a callout writes correctly in both Reading view and Live Preview, and the `> ` prefixes and the text after the block are kept (`P08`). Canvas: `view.ts:567` gives no chrome items when `!canPersist`, so nothing is offered (code read only, not driven).
4. **Hand-edited block** (`ZRV-P09`). `success_limit: "3"` reads as 3, and a flow-style roster with two heroes called Kira counts 3 heroes. Save keeps `gm_note` and `player`, but rewrites the flow-style roster in block style. That is the montage serializer's existing behaviour.
5. **Phone width and both themes.** At 390 px wide (CDP device metrics) the labels stack above their controls. The three buttons stay on one row at 89 px each. The modal body has scrollWidth = clientWidth = 286, so nothing scrolls sideways. Buttons, Success limit and Failure limit share x = 56. At 1440 px they share x = 566, with labels on one line at x = 457, in both dark and light (`P10.*`; `shots/sc691r3-p10-narrow-hard-{dark,light}.png`, `sc691r3-p10-wide-hard-light.png`). The R2 evidence PNGs agree. The label column is right. One small cosmetic point: the check's reserved slot shifts each name about 8 px right of its numbers (visible on Easy and Hard in every shot). That is intended ("nothing shifts on a press").
6. **Accessibility.** Each button's accessible name is "Easy: success limit 4, failure limit 4". The group is labelled "Difficulty". The hint line ("For the 4 heroes on the board.") is not tied to the group (no `aria-describedby`), so a screen reader hears the numbers but not who they are for. At one hero, Easy and Moderate both show the check (by design); the docs do not mention this. After a keyboard Save, focus returns to the menu item (MONT-S19). After a mouse Cancel, focus goes to the reading-view container (`Q03.afterMouseCancel`), as on base.
7. **Docs collide with develop `48b4c2c5` (SC-419 docs rewrite).** `docs/gm-trackers.md` was rewritten whole on develop (124 lines became 382, new structure). The SC-691 passage (`docs/gm-trackers.md:120-143` on the branch) will conflict and must be re-homed in the new page: the menu table row "**Set limits…** (an hourglass) | Opens a small form for the **Success limit** and **Failure limit**" (develop line 199), the "### 3. Rounds and limits" sentence "You can also change all three at the table with **Add a round** and **Set limits…**" (line 269), and the "What works and what doesn't yet" list. That list's entry "**The tracker doesn't know the difficulty.** The **Test tiers** strip is a reminder" (develop `gm-trackers.md:368` and `docs/known-limitations.md`, the Montage section) will read as contradicting the new buttons. It means a single test's difficulty, so reword it, for example "The tracker doesn't know a test's difficulty", and say that the montage's own difficulty is now in Set limits…. The new "A window closes if the note changes elsewhere" entry is not true for LOW-4's case. The plugin `CHANGELOG.md` gets an SC-419 bullet at the top of the Unreleased list, while SC-691's bullet sits above SC-690's further down, so a conflict is unlikely there. The workspace `CHANGELOG.md` is untouched by develop. Content check of the SC-691 text: it is true to what I observed, and it uses "Moderate", plain language, no angle brackets and no internal names apart from the usual (SC-691) tag.

---

## Gates (my runs, `7d49e5aa`)

| Gate | Result | Log |
|---|---|---|
| tsc (`tsc --noEmit && tsc --noEmit -p e2e`) | rc 0, clean | `sc691r3-tsc.log`, `sc691r3-tsce2e.log` |
| lint | rc 0 (only the usual `.eslintignore` deprecation warning) | `sc691r3-lint.log` |
| jest (`--maxWorkers=4`) | `Tests: 1 skipped, 15136 passed, 15137 total`; 326 suites + 1 skipped | `sc691r3-jest.log` |
| e2e full run 1 (no lock; load 6 to 47 with 2-3 other full e2e runs) | `963/983 ok, 1 failed, 19 known-bug, coverage: 549/549 pairs`. INIT-W10 failed (initiative Live Preview Sync burst, "Expected: 1 Received: 0"); alone: `1/1 ok` | `sc691r3-e2efull1.log`, `sc691r3-initw10.log` |
| e2e full run 2 (under `/tmp/dse-full-gate.lock`) | `OBSIDIAN-E2E done: 964/983 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs` (rc 0, 520 s, lock held 00:52:35-01:01:15, load 4.8-11.9) | `sc691r3-e2efull2.log`, `.lock.log`, `.load` |
| MONT-S01..S20 in full runs | all ok in run 1 | as above |
| lifecycle G-S97 (fresh copy, no leftover demo-vault folders) | ok, all 9 cells | `sc691r3-lc-s97s59-head.log` |
| lifecycle G-S59 | FAIL twice under load ("(c) scroll to the second tracker: not the geometry under test"); **ok** on the head copy on a quiet host; ok on the base copy | `sc691r3-lc-s97s59-head.log`, `sc691r3-lc-s59b-head.log`, `sc691r3-lc-s59c-head.log` (ok), `sc691r3-lc-s59-base.log` (ok) |
| shots / freeze / parity | not re-run: nothing I found touches them; I relied on the R2 report (636 / 280/280 / 0-0-24) | n/a |

## Mutations (in a scratch `git archive` copy of `7d49e5aa`; the worktree was never mutated)

| id | change | jest (2 SC-691 files, 19 tests) | e2e MONT-S08..S20 |
|---|---|---|---|
| M1 | floor 1 instead of 2 | 6 failed | not run |
| M1b | no floor on the failure limit | 6 failed | not run |
| M2 | the press reuses the count from open (cached) | 2 failed | not run (S18 closes the window, so e2e cannot see it) |
| M3 | fill swaps success and failure | 4 failed | **8 failed** (S10 S11 S14-S19) |
| M4 | pressed compares the success limit only | 2 failed | not run |
| M5 | pressed state not updated on typing | 1 failed | **2 failed** (S10 S15) |
| M6 | sign of the per-hero shift flipped | 12 failed | not run |
| M7 | 0 heroes is not treated as "five-hero numbers" | 3 failed | not run |
| **M8** | **count = raw `participants.length`** | **0 failed (survives)** | not run |
| M9 | the press re-reads the count but does not redraw | 2 failed | not run |
| M10 | label column rule removed (CSS) | 1 failed (source-text contract) | interrupted by a session-launch timeout under load, not re-run |
| **M11** | **check glyph hidden on every button (CSS)** | **0 failed** | **13/13 ok (survives)** |
| M12 | hint for 0 heroes says "For the 0 heroes" | 2 failed | not run |
| M13 | no `aria-label` | 3 failed | not run |
| **M14** | **pressed name not bold (CSS)** | **0 failed** | **13/13 ok (survives)** |
| M15 | Moderate is 6 / 3 for five heroes | 10 failed | not run |

Unmutated: 19/19 jest. Every mutation was reverted with `cmp` against the head files (`sc691r3-mutate.py restore`, then `cmp` showed the 4 files identical).

## What I did not check

- Shots, freeze and parity: not re-run (relied on R2). The CSS change is scoped by `--limits`, and the Log an action sheet does not carry it (read in the CSS; MONT-S20 and the jest contract cover it).
- A real popout window. LOW-4 used a split pane and a script `editor.replaceRange` as the stand-in for an edit from a popout. The code path (another MarkdownView of the same file) is the same.
- Canvas: code read only (`view.ts:567`), not driven.
- The full lifecycle battery: only G-S97 and G-S59, as the owner allowed.
- Mobile (a real phone): only desktop Obsidian with a 390 px device-metrics override.

## Artifacts

Scratch folder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r3-review/`:
- Gate logs: `sc691r3-{tsc,tsce2e,lint,jest,e2efull1,e2efull2,initw10}.log` with `.rc`, `.load`, `.start`/`.end`, `sc691r3-e2efull2.lock.log`.
- Probes: `probewt/e2e/specs/montage/zz-r3-probe.e2e.ts`, `probe2.e2e.ts.txt`, outputs `probe-out-p1.jsonl`, `probe-out-q-head.jsonl`, `probe-out-q4b-head.jsonl`, `probe-out-q-base.jsonl`, `probe-out-q4b-base.jsonl`, logs `sc691r3-probe-*.log`.
- Screenshots: `shots/` (`sc691r3-q4b-head-q04-text-then-mouse-open.png`, `sc691r3-q4b-base-q04-text-then-mouse-open.png`, `sc691r3-p01-*.png`, `sc691r3-p03-*.png`, `sc691r3-p05-*.png`, `sc691r3-p10-*.png`, `sc691r3-q-head-Q02-afterSave.png`, `sc691r3-q-base-Q02-afterSave.png`).
- Mutations: `sc691r3-mutate.py`, `sc691r3-jestmut.out` and `sc691r3-jestmut-*.log`, `sc691r3-e2emut.out` and `sc691r3-e2emut-*.log`.
- Lifecycle: `sc691r3-lc-*.log`.
- Copies: `probewt/` (head `7d49e5aa` plus probe files), `basewt/` (`1c7e9c73` plus probe file); both are `git archive` exports with `node_modules` symlinked to the worktree's.
