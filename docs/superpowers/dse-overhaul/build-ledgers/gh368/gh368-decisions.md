# gh368 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #368)

Worktree `/home/scott/code/steelCompendium/worktrees/gh368`, plugin dir `<worktree>/draw-steel-elements`, branch `gh368`, base develop `29829577` (#342 landed).
Tracker is GitHub: only the owner posts (`gh issue comment`), no AI attribution anywhere (Scott's global rule). Workers never touch it.

## Issue #368, verbatim core
> Pressing Space on a focused card button does nothing if the card is redrawn between key down and key up. The usual cause is the card's own save, 0.4 s after the last change.
> It is the keyboard version of #342. The browser clicks the button when Space is released, but only if that same button was in the page the whole time. The redraw takes it out.
> **Measured** (Obsidian 1.15.1, develop `484c31e4`): with the redraw forced while Space was down, the press was lost in Reading view and in Live Preview, one press each. Enter was not tested. The browser acts on Enter at key down, so it should not be affected.
> **Expected:** the press counts, once, on the same button of the same block.
> The #342 fix covers the mouse only.

No comments on the issue as of 2026-12-25.

## Scott
- Away, unattended session (via dispatcher): make sensible calls, list them as veto points in the report and the closing comment. Never tag, release, publish, deploy or push.

## Owner decisions (2026-12-25)
- D1: extend `src/framework/host/pressCarry.ts` (#342), do not build a second mechanism. Same block / same control / same row rules (`find`), reused unchanged. #342's rule stands: a press must NEVER act on a different control or block; in doubt, no click.
- D2 (which presses): Space only, first key down (not a repeat), no Ctrl/Alt/Meta, on a control the BROWSER clicks at key up: `button`, `summary`, checkbox / radio inputs. Controls with their own keydown handler (stamina bar, montage cell, tracker name, undo) already act at key down and must not get a second action: a key down whose default was prevented is not carried.
- D3 (where the release must be): in place of the mouse's hit test, focus. The same control of the redrawn card has the focus, or nothing has it (`body` / null: the redraw dropped it and the user moved it nowhere). Focus on anything else: no click.
- D4 (what cancels): focus moved elsewhere, any other key down (modifiers alone excepted), a pointer press, the window losing focus.
- D5: exactly one click per press. When the browser sends its own click (it can, if key repeat re-arms the new button), nothing is added.
- D6: the click must read as a keyboard click (`detail` 0, `isKeyboardClick`), so focus rings and hand-offs behave as for a normal Space press.
- D7: Enter is measured, not assumed. Expected: not affected, no code.
- D8: no CSS change; freeze must not move. CHANGELOG bullet under Unreleased (extend #342's if it reads better).
- D9: the lifecycle check extends G-S342 with keyboard cells rather than adding a scenario, if it stays readable; count stays 66.
- D10: pinned sidebar card stays out of scope, as in #342.

## Round log
- 2026-12-25 dispatcher relay: from `29829577` on, `G-S61` is no longer a known flake; any G-S61 red is a real finding, including lines that used to mean "rerun part 4". Lifecycle is 66/66 (G-S342 in part 7, which has 5). In dse-verify and PROJECT.md on workspace main `8055c5cd`.
- r1 (implementer) dispatched 2026-12-25.
- 2026-12-25 dispatcher: #358 landed, develop `fa4dc3e2` (12 commits: leftover pre-framework element code and comments removed, tests moved; no user-visible change, `styles.css` unchanged). Baselines there (from the #358 owner): jest 16274 / 2 skipped without the shots cache, e2e 1039/1046 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Common brief updated; r1 told to rebase before its final battery.
- 2026-12-25 dispatcher: #246 landed, develop `b16117e2` (3 commits: `src/elements/montage/model.ts`, CHANGELOG, `docs/gm-trackers.md`, new e2e `MONT-W12`; no CSS). Baselines there (from the #246 owner): jest 16333 / 1 skipped, e2e 1040/1047 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Supersedes the `fa4dc3e2` numbers. Common brief updated; r1 told.
- r1 interim (gh368-r1-implement.md, Gates pending): rebased head `e7cba191` on `b16117e2`; code commits identical to `6d4d7263` (range-diff: only CHANGELOG context differs). Measured on `29829577`: forced redraw, Space lost 36/36 before, 0/36 after; natural timing 37/64 before, 0/64 after; Enter counted once 36/36 without any code (D7 confirmed); key repeat never doubled; 0 clicks in every negative. A complete battery ran on the `fa4dc3e2` base; the final one is running on `e7cba191`.
- Owner rulings on r1's veto list: focus stays where the redraw left it (never moved by the fix): ACCEPT. Shift+Space carried: ACCEPT, the browser clicks on it too. #342's CHANGELOG bullet extended: ACCEPT, both unreleased.
- r2 (independent review, fresh Opus identity) dispatched 2026-12-25 on `e7cba191`, in its own checkout, while r1's final battery runs.
- Follow-ups to rule on after r2: (1) Live Preview, Enter on + while that card's save is in flight leaves focus on `body`; (2) a neighbour's redraw drops the focus of the card next to it. Search for an existing issue first.
- r2 verdict LAND on `e7cba191` (gh368-r2-review.md): 0 HIGH, 1 MEDIUM, 4 LOW. About 500 real key and mouse trials: no double, nothing on a wrong control. r1's final battery on that head: tsc / lint / jest 16386 / 1 and lifecycle 66/66 with G-S61 ok; e2e onward unfinished.
- **Owner rulings on r2:**
  - MEDIUM-1 (collapse headers and tabs still lose the press, because `aria-controls` is new at each mount) FOLD. They are card buttons, so without it "the press counts" is untrue. Fixes the mouse too. Costs one more battery.
  - LOW-1 (a `<details>` the reader closes with Space ends open) FOLD, because for Space this branch introduced it. **Not the reviewer's patch:** listing every `<details>` in `draftsOf` would refuse a press on + whenever some other `<details>` in the card had been opened and the redraw closed it, which #342 delivers today. Only the PRESSED summary's own `<details>` is compared.
  - LOW-2 (Tab 1 to 12 ms after key up) DROP: develop loses it too, a hand does not do it.
  - LOW-3 (one press lost on a card collapsed and expanded since its last redraw) DROP as a ticket: one press at most, refused safely; name it in the closing comment.
  - LOW-4: FOLD the two Space clauses (`:214`): remove `n === target ||` if no wanted case needs it, pin `!n.isConnected` with a test. The two mouse mutants are #342's: DROP.
- Follow-up 1 (Live Preview: a second change while the first is being saved leaves focus on the page): FILE. Follow-up 2 (a neighbour's save drops focus): same cause as #256, add the measurement there as a comment, no new issue.
- r3 (fix round, r1 implementer resumed) dispatched 2026-12-25. r4 = scoped re-review of the delta by the r2 identity: it tried the `aria-controls` regex but the owner prescribed the LOW-1 rule and r1 writes both.
- Filed #373 (Live Preview, focus lost on a second change during a save); commented on #256 (neighbour save drops focus).
- r1 final battery on `e7cba191`: e2e 1040/1047 ok, 0 failed, 7 known-bug, 564/564; stopped before shots as told (superseded by r3).
- r3 fix committed: `c6fbec4b` on `b16117e2`. Owner read the src diff: matches the three rulings (aria-controls out of the signature; `openOf` for the pressed summary only; `n === target` clause removed). Tests, real-Obsidian checks and the full battery pending.
- r3 DONE (gh368-r3-fix.md): head `c6fbec4b` on `b16117e2`. Full battery there: jest 16403 / 1 (+70), lifecycle 66/66 with G-S61, e2e 1040/1047 0 failed 564/564, shots 656, freeze 320/320, parity 0/0/24, `main.js` `d9902fc5...`, `styles.css` = base. Real Obsidian: collapse headers and tab 16/16 (0/16 on `e7cba191`), reader's `<details>` ends closed 8/8 (0/8).
- r4 (scoped re-review, r2 identity resumed) dispatched on `c6fbec4b`.
- dispatcher: #249 landed, develop `5c15674e` (5 commits, negotiation options menu and Reset notice; also `viewRegistry.hasTicket`, `ReadingModeBlockHost.ownWriteAwaitingRedraw`; `styles.css` unchanged). Baselines there: jest 16348 / 1, e2e 1045/1052 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Land-ready report must include a dse-verify paste file in the format of gh342-dse-verify-paste.md.
- r5 (chore) dispatched: rebase onto `5c15674e`, start the final battery (`gates5`). Expected jest 16418 / 1. r4 told; extra probe: Space on the ⋮ button across a redraw, on the two changes together.
- r5 DONE: head `f419d93b` on `5c15674e`, 7 commits, range-diff identical; final battery (`gates5`) started 14:59, owner watches PID 2119390.
- r4 verdict LAND on `c6fbec4b`, alone and combined with #249 on `5c15674e` (returned inline). 0 HIGH / MEDIUM. Headers and tabs 36/36 once; summary ends as asked 20/20; tab panel `aria-labelledby` cannot lose or move a press; ⋮ menu with #249: opens once and stays open 32/32, Reset resets and says so once (Space on it: 0/6 on `5c15674e` alone). 166 r2 trials repeated, same outcomes. The owner's `<details>` ruling confirmed.
- r4 LOW-1 (two correct rules without a test: focus moved after the key up but before the card is back; a summary closed at the press and open on the new card). FOLD: test file only, `main.js` cannot change, so `gates5` stays valid for lifecycle, e2e, shots, freeze and parity; tsc, lint, `lint:review` and jest run again on the final head.
- r6 (fresh implementer) dispatched: the two tests, in its own clone; the owner takes the commit into the worktree once `gates5` has ended.
- r6 DONE: `22a84995` (test file only, +3 tests; each red when its rule is broken). Its clone skips 2 token-coverage tests because it is outside a workspace. Expected in the worktree: jest 16421 / 1.
- `gates5` on `f419d93b`: all exit 0. jest 16418 / 1, lifecycle 66/66 with G-S61, e2e 1045/1052 0 failed 7 known-bug 564/564, shots strict OK, freeze 320/320, parity 0/0/24, `main.js` `39c8ccaa...` (= r4s combined build), `styles.css` = base. Test commit `22a84995` fast-forwarded into the worktree; tsc / lint / jest / build rerun on it.
- Paste file gh368-dse-verify-paste.md and closing comment written; waiting for the rerun (`gh368-owner-final/g6-*`) on `22a84995`.
- **LAND-READY 2026-12-25: head `22a84995` on develop `5c15674e`.** Rerun there: tsc, lint, lint:review, jest 16421 / 1, build all exit 0; `main.js` identical to the one the battery ran on. After landing: put the landed sha in gh368-closing-comment.md, post, close #368, remove `in progress` (owner step; the dispatcher reports the sha).
- LANDED: develop `22a84995`, workspace merge `1268f22b`, dse-verify `c56c30a2`. Closing comment posted, #368 closed, `in progress` removed.
