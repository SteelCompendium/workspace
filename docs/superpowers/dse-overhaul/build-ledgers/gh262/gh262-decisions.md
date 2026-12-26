# gh262 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #262)

Worktree `/home/scott/code/steelCompendium/worktrees/gh262`, plugin dir `<worktree>/draw-steel-elements`, branch `gh262`, base develop `ee569d82`.
Only the owner posts on GitHub. No AI attribution anywhere (Scott's global rule). Nobody pushes.

## Issue #262, verbatim core
> After typing into a counter's number box, scrolling the mouse wheel over it (for example, to scroll the note) changes the shown value. The next click anywhere else writes that value to the note. The user never meant to change it.
> **Repro:** in a counter with no max, type 7 and press Enter. Scroll one wheel notch over the box: it shows 6. Click the note's heading: the note now holds `current_value: 6`.
> Expected: a wheel scroll over the box does not change the value. If you would rather keep wheel stepping on purpose, close this ticket; the SC-442 tests then need a `wheel` pair added to the counter manifest.
> Shared kit stepper code: every editable stepper (not only the counter) is affected.
> Fixture: `e2e/vaults/shipped/Counter/unbounded.md`. Marker: e2e `knownBug` citing this ticket, driven with a real wheel action (no manifest pair).

No comments on the issue. The marker is CTR-N01 in `e2e/specs/counter/counter-bugs.e2e.ts` (cites SC-680).

## Scott
- Away (via dispatcher): "Make sensible calls yourself and list them as veto points in your report and closing comment."

## Owner decisions (2026-12-26)
- D1: take the issue's "Expected": the wheel never changes a number box. Not the "keep it on purpose" alternative. (veto point)
- D2: the wheel must still SCROLL the note (or the window) with the pointer over the focused box, natively. So no `preventDefault` on the wheel, which would freeze the scroll there. The box keeps focus and a half-typed draft stays exactly as typed (no blur-on-wheel, which would commit it).
- D3: preferred means is CSS. The plugin already hides the browser's spinner arrows (`appearance: none`, `styles-source.css` "hide the native number spinner"), but the invisible spin button still takes the wheel. Hypothesis, to be proven in real Obsidian: `display: none` on it makes Chromium ignore the wheel and scroll the page, with nothing visibly changed. ArrowUp / ArrowDown must keep stepping.
- D4: scope is every number box the plugin draws, not only the stepper (party award, project, montage limits, Stamina windows, malice quick-add, the form editor): same browser behaviour, one shared rule. (veto point)
- D5: the freeze baseline must not move. If the rule moves a print byte, narrow the rule; do not touch the baseline.

## Round log
- r1 (implementer, Sonnet; probe first, then fix) dispatched 2026-12-26.
- 2026-12-26 dispatcher: #377 landed, develop `426b9cee` (montage `.inf` limits, new e2e MONT-W13, `styles.css` unchanged). Baselines: jest 16530 / 1, e2e 1051/1058 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Common brief updated; r1 told to rebase before its final gates.
- r1 DONE (gh262-r1-report.md): head `ca23ca76` on `426b9cee`. Hypothesis D3 proven on Chromium 150.0.7871.250: `display: none` on the spin button, wheel changes nothing, page scrolls, arrow keys step, 10 inputs pixel-identical. Full battery green: jest 16535 / 1 (+5), lifecycle 66/66, e2e 1054/1060 0 failed 6 known-bug 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24. `main.js` = base. Owner read the whole diff.
- Finding: the box stepped only where the page could not scroll that way (short note, top or bottom, window). A long note scrolled and did not step. The closing comment must say so.
- Incident (r1): `/opt/Obsidian/obsidian --version` started the installed app on Scott's DISPLAY with his profile, 02:02:50 to about 02:04:50, 2026-12-26. Owner's read-only check: `obsidian.json` (open vaults) unchanged since 2026-12-24; the log shows only the app loading; no `.md` in the two open vaults (`main`, `orf/vault`) changed after 02:00; his running 1.8.10 is still up. Whether a window showed is unknown. Tell the dispatcher. Rule added to the common brief.
- r2 (independent review, Opus) dispatched 2026-12-26 on `ca23ca76`.
- r2 verdict LAND on `ca23ca76` (gh262-r2-review.md), nothing above LOW. 55 number-box checks covering all 12 creation sites, real wheel: base steps 54, head 0. Popout, sidebar, hover preview, print preview, Live Preview, embeds confirmed. Pixels unchanged. CHANGELOG bullet confirmed true.
- Rulings: LOW-1 (jest title claims more than it checks; `setAttr` not matched) FOLD. NIT-2 (`shoot.mjs:5176` says the spin button does not exist under `appearance: none`; it does, 0 px wide) FOLD, comment only. LOW-2 (another plugin's number box inside our card also loses wheel stepping) ACCEPT, named as part of the D4 veto point. NIT-1 DROP (the detail is in the test comment and the CHANGELOG).
- r3 (r1 implementer resumed): one test/comment commit. No shipped byte may change, so lifecycle, e2e, shots, freeze and parity of `ca23ca76` carry if both hashes are identical. Delta check by the r2 identity.
- r3 DONE: head `beae1017` on `426b9cee`, 2 files 9+/9- (jest title and pattern, shoot.mjs comment). tsc, lint 0/1, lint:review 0/42, jest 16535 / 1, both built hashes identical to `ca23ca76`, so its full battery carries. r4 = delta check by the r2 identity.
- r4 (r2 identity): LAND on `beae1017`, no findings. **LAND-READY 2026-12-26: head `beae1017` on develop `426b9cee`.** After landing: post gh262-closing-comment.md (check the landed sha), close #262, remove `in progress` (owner step). Paste text: gh262-dse-verify-paste.md.
- 2026-12-26: LANDED, dse `beae1017`, workspace merge `344a7896`. Closing comment posted, #262 closed, `in progress` removed. Paste applied by the dispatcher.
