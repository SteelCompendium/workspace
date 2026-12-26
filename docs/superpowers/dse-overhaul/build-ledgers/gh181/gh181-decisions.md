# gh181 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #181)

Worktree `/home/scott/code/steelCompendium/worktrees/gh181`, plugin dir `<worktree>/draw-steel-elements`, branch `gh181`, base develop `beae1017`.
Only the owner posts on GitHub. No AI attribution anywhere (Scott's global rule). Nobody pushes.

## Issue #181, verbatim core
> Found by the SC-408 functional-test survey. ds-hero is experimental-gated in 7.0.0, so no released user hits this yet.
> **Repro:** a `ds-hero` whose `class` does not resolve (typo, unsynced compendium, or `scc.v1:mcdm.heroes.v1/class/no-such-class`) with `state.stamina.current: 31`. The bar reads "(31/0)" and is clickable. Open the modal, Apply 5, press Damage, press Apply.
> **Expected:** `current: 26`. **Actual:** the label says "Lose 5 Stamina" but the note gets `current: 0`. Full Heal also writes 0.
> **Cause:** `src/elements/hero/view.ts:371` passes `maxStamina.value ?? 0`; `StaminaEditModal.clampStamina` then clamps everything to `min(x, 0)`.
> **Fix direction:** when max is unavailable, mount the bar read-only (or refuse to open the modal) with a visible reason. At minimum skip the max-side clamp when max ≤ 0.

Comment (2026-10-20, moved from Linear): SC-427 fixed the Full Heal half; the Damage half is open, its `[Q05]` / `[E06]` Damage rows are `test.failing`.

## Scott
- Away (via dispatcher): "Make sensible calls yourself and list each as a veto point in your final report." No rulings from Scott on this issue.

## Owner decisions (2026-12-26)
- D1: take the issue's fix direction: with no usable max Stamina the hero sheet's Stamina bar is READ-ONLY, with a visible reason. Not "open the window without a max": the dying floor (minus half of max), Healing, Full Heal and the preview bar all need a max. Same rule SC-393 set for the tracker ("Stamina not set"). So the "Expected: current 26" of the issue becomes "nothing is written, and the sheet says why". (veto point)
- D2: "no usable max" = null (unavailable), not finite, or 0 or less. An authored `max_stamina: 0` counts: SC-393 item 5 already reads a typed 0 as "not set" in the tracker.
- D3: the reason is a visible line of text in the Stamina region under the bar, not only a tooltip: "Max Stamina is not set, so Stamina cannot be changed here. Fix the hero's class, or add max_stamina to the block." The bar's tooltip says the same (the plugin's normal read-only tooltip still wins on a read-only host).
- D4: an unknown max is drawn as "?" not "0": "(31/?)". Shared bar code, so a max that is not a finite number draws "?" everywhere; a typed 0 still draws 0. (veto point)
- D5: backstop in the shared window: `StaminaEditModal` refuses a max of 0 or less as it already refuses NaN (`NO_MAX_MESSAGE`). This also covers the shipped `ds-stamina` with a typed `max_stamina: 0`, where Damage wrote `current_stamina: 0` over 31. The cost: temporary Stamina cannot be edited there on such a bar. (veto point)
- D6: Respite with no usable max leaves the current Stamina alone (it already does for null; a typed 0 must not write 0).
- D7: the freeze baseline must not move (all hero fixtures author `max_stamina: 48`). No new fixture.
- D8: CHANGELOG describes shipped elements only (SC-407), so its bullet is about `ds-stamina` with `max_stamina: 0`; the hero part goes on the issue, not in the CHANGELOG.

## Authorship
- r1: implementer A (Sonnet). r2: reviewer B (Opus).

## Round log
- r1 dispatched 2026-12-26 on `beae1017`.
- 2026-12-26 dispatcher: #379 landed, develop `e79bb5b1`. New baselines in the common brief. r1 told to rebase before its final gates; the ban on #379's files is lifted. The dse-verify paste goes against the `e79bb5b1` CURRENT entry.
- 2026-12-26 dispatcher: #367 landed, develop `fae3f94f` (lifecycle now 67). Baselines updated again; r1 told. The dse-verify paste goes against the `fae3f94f` CURRENT entry.
- 2026-12-26 dispatcher: #200 landed, develop `ebc24649` (e2e now 1062/1068, no shared files with gh181). Baselines updated; r1 told. The dse-verify paste goes against the `ebc24649` CURRENT entry.
- r1 DONE: head `efc7e2ed` on `ebc24649`, 7 commits (gh181-r1-report.md). jest 16678 / 2; stamina-bar e2e 91/91; 9 jest tests and both e2e scenarios red on the unfixed source. Owner read the whole src, CSS, docs and e2e diff and one screenshot: matches D1 to D8.
- Rulings on r1's follow-ups: (1) Catch Breath with `max_stamina: .inf` writes `current: .inf` -> FOLD (same bug, another button). (2) Respite's label promises to restore Stamina with no usable max -> FOLD. (3) `recoveryValueUnknown` has no shipped caller now -> DROP, harmless option of a shared window. (4) a negative `max_stamina` in a hero draws "31/-5" -> DROP, nothing is written and the reason is shown.
- r1b (implementer A resumed) for the two folds, then r2.
- r1b DONE: head `2a699171` on `ebc24649`. jest 16681 / 2, STAM-N01/N02 2/2, `main.js` `a455a732...`, `styles.css` `264d5aa6...`.
- r2 (independent review + full battery, Opus) dispatched on `2a699171`.
- r2 DONE: verdict LAND on `2a699171` (gh181-r2-review.md), full battery green: jest 16681 / 2, lifecycle 67/67, e2e 1064/1070 0 failed 6 known-bug 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24. No CRITICAL or HIGH.
- Rulings: M1 (`ds-stamina` with `max_stamina: .inf`: Catch Breath writes `current_stamina: .inf`) FOLD: shipped, same bug, one line. L1 (aria-label goes back to "of 0" after a refresh) FOLD. L2 (reason box splits the bar plate from the Recoveries strip) FOLD: draw the reason after the strip. L3 (folded line says "31/Infinity") FOLD: same "?" rule. All four are in files this ticket already owns or one line next to them.
- Brief item 9 (a hero with no `state:` opens at 0 Stamina, "Dying", and the first click saves that 0) -> separate GitHub issue, deferred element. Out of scope here.
- r3 (implementer A resumed): the four folds. Built `main.js` changes, so r4 (r2 identity) re-reviews the delta and re-runs the full battery.
- Filed the no-state follow-up as a GitHub issue (see gh181-followup-no-state.md).
- r3 DONE: head `647e826d` on `ebc24649`, all four folds. jest 16685 / 1 (shots cache), stamina-bar e2e 91/91, `main.js` `dcd36e61...`, `styles.css` unchanged `264d5aa6...`. Follow-up filed as #380. r4 (r2 identity): delta review + full battery.
- r4 (r2 identity): LAND on `647e826d`, no findings, full battery green on that commit (e2e: first run aborted at start-up hang, second full run 1064/1070). **LAND-READY 2026-12-26: head `647e826d` on develop `ebc24649`.** After landing: check the sha in gh181-closing-comment.md, post it, close #181, remove `in progress` (owner step). Paste: gh181-dse-verify-paste.md.
- 2026-12-26: LANDED, dse `647e826d`, workspace merge `a6f956fa`. Closing comment posted, #181 closed, `in progress` removed. Paste applied by the dispatcher.
