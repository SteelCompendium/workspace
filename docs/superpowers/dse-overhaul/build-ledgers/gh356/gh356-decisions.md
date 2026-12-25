# gh356 decisions ledger (GitHub SteelCompendium/draw-steel-elements#356)

## Issue (verbatim)
Title: "Sidebar: a pinned statblock is cut off at the right edge (Free Strike and Presence)"
> In the Draw Steel sidebar at its normal width, a pinned `ds-statblock` is cut off at the right edge. The fifth stat, Free Strike, is mostly outside the card, and Presence is cut at the end of the characteristics row.
> To see it: pin any statblock to the sidebar and leave the sidebar about 275 to 300 px wide.
> Expected: every stat and characteristic is readable at sidebar width, for example by wrapping the row.
Agent notes: seen in real Obsidian 1.14.4 (#251); card width about 276 px, `sbStats` grid and ledger both affected; #98 is the same kind of problem on the hero sheet; narrow browser harness can probably reproduce it (`?element=statblock&width=300`), not tried.

No comments, no Scott rulings on this ticket as of 2026-12-25.

## Owner decisions (2026-12-25; Scott is away, all are veto points)
- D1. Wrap, do not scroll and do not shrink the type. The issue itself names wrapping, and the site already does it: `v2/docs/stylesheets/steel-statblock.css` :632 (3 columns at <= 34em) and :663 (2 columns at <= 23em) for the five stats. The site does not wrap its characteristics; we do, with the same 3 + 2 shape, so both rows read alike.
- D2. Fold only where the five cells no longer fit, not at the site's 34em: a card that reads fine today keeps its look.
- D3. Scope is `ds-statblock` wherever it is drawn narrow (sidebar, popout, split pane, phone). `ds-char` and the hero sheet share the characteristics row (`.dse-sb__chars`) and already have a sideways scroll; how the hero sheet folds is #98 and is Scott's design decision. Do not change either.
- D4. No `container-type` on `.dse-sb` (standing rule in styles-source.css, near :8050).
- D5. Existing print bytes must not move. New freeze lines (a new narrow statblock shot) are additions and need no sanction.

## Round log
- 2026-12-25: worktree `gh356` created, base `29829577`.
- 2026-12-25: r1 implementer dispatched (brief `gh356-r1-brief-implement.md`).
- 2026-12-25, dispatcher relay from the #342 owner (dse-verify + PROJECT.md, workspace main `8055c5cd`): from `29829577` on, lifecycle `G-S61` is no longer a known flake; any G-S61 red is a real finding, including the lines that used to mean "rerun part 4". Lifecycle is 66/66 (new `G-S342`, part 7 has 5). Common brief updated; r1 implementer told.
- 2026-12-25, dispatcher relay: develop moved to `fa4dc3e2` (#358). Rebase `gh356` onto it before the final gates. Base numbers (from the #358 owner): jest 16274 / 2 skipped without the shots cache, e2e 1039/1046 ok 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Common brief updated; r1 implementer told.
- 2026-12-25 09:23: r1 has commits `63476b15` (fix) and `c3ce68c5` (docs) on the old base; its lifecycle part 1 was queued on the gate lock there. Told r1 to drop it, rebase onto `fa4dc3e2`, and run all final gates on the rebased commit.
- 2026-12-25, dispatcher relay: develop moved to `b16117e2` (#246; no CSS). Rebase onto it before the final gates. Base numbers (from the #246 owner): jest 16333 / 1 skipped, e2e 1040/1047 ok 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. Common brief updated; r1 implementer told.
- 2026-12-25: owner looked at the real-Obsidian before/after sidebar screenshots (300 px, dark): both rows fold 3 + 2, nothing cut off. OK.
- 2026-12-25 11:20: r1 was on `fa4dc3e2` with lifecycle part 3 running when develop moved. Decision: r1 rebases onto `b16117e2` and runs only the short gates plus its own e2e test; the r2 reviewer runs the full battery (full e2e, lifecycle 1 to 7) on the rebased commit, and those are the final gates.
- 2026-12-25: r1 DONE at `f06726ab` (fix `6bb52c5c`) on develop `b16117e2`. Short gates green there (jest 16333/1, shots 656 strict OK, freeze 320/320, parity 0/0/24). Full e2e and lifecycle 1-3 ran only on the `fa4dc3e2` base; lifecycle 4-7 never ran. The r2 reviewer runs both in full. Owner looked at the preference sheet (276 px, dark): all ten values inside the card in all 8 variants.
- D6. Accepted from r1: one shared fold point, so between about 341 and 369 px the characteristics fold although they would fit alone (V1); ledger and centred secondary stats go to one column where two were cut off (V3).

### Rulings on r1 follow-ups
- Narrow PRINT still cut off (V2): DROP. The fix is screen only to keep frozen print bytes (D5); a print page is normally wide. Named as a veto point.
- 200 px leftovers (feature Target cell 30.8 px past the card, its value 14.8 px, header right chip 8.75 px; villain band 30 px hidden scroll at 240 px; plain Grid secondary words broken mid-word at 200-240 px): out of scope, narrower than the issue's 275-300 px. ONE GitHub issue once r2 confirms the numbers.
- "One line" characteristics wrap "Might / +2" on the first line only: DROP, opt-in setting, everything readable.
- `.dse-feature__meta-key` 109 px hidden scroll at every width: r2 to say whether anything visible is lost; otherwise DROP.
- `ds-char` / hero sideways scroll: already #98.
- 2026-12-25: r2 review of `f06726ab`: CHANGES REQUESTED (F1 MEDIUM, F2-F4 LOW). All gates green on that head (full e2e run 1 had one INIT-W10 failure at load 20-39; 3/3 alone and full run 2 clean 1043/1050; lifecycle 66/66). develop still `b16117e2` at review end.

### Rulings on r2 findings
- F1 (4 + 1 rows just above the fold): FIX now. Owner confirmed it in the real-Obsidian hover preview picture. Stats fold width `15.5em + 6rem` (cards below 394 px at default settings, was 370). **D2 amended:** an ordinary card between 370 and 394 px now folds although it would still fit, so that companions ("= yours", "1 + M") never show 4 + 1 at default settings. Veto point. Characteristics: a fold width per preference pair, as in `evidence/gh356-r2-proposed-fix.css`.
- Accepted leftovers: 10-17 px wide 4 + 1 bands at Large text 120%; four champions with Stamina "SPECIAL" up to 426 px. Nothing is cut off there.
- F2 (ledger value past its cell at a 24 px note font), F3 (e2e measures to the card edge, not the row), F4 (CHANGELOG wording): FIX now.
- INFO items: ACCEPT (small bands where ledger/centred stats take one column early).
- `.dse-feature__meta-key`: DROP, a screen-reader label, nothing visible lost.
- 200-240 px leftovers: confirmed, same on base. One GitHub issue; out of scope here.
- r4 re-review goes to a FRESH reviewer: the r2 reviewer wrote the CSS being applied.
- 2026-12-25: filed #375 for the 200-260 px leftovers. Out of scope for #356.
- 2026-12-25: r3 fix round dispatched to the r1 implementer (`gh356-r3-brief-fix.md`).
- 2026-12-25, dispatcher relay: develop moved to `5c15674e` (#249, negotiation; styles.css unchanged). Rebase onto it before the final gates. Base numbers (from the #249 owner): jest 16348 / 1 skipped, e2e 1045/1052 ok 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. The land-ready report must include paste-ready dse-verify text as exact old -> new pairs, format of `docs/superpowers/dse-overhaul/build-ledgers/gh342-press-lost-on-redraw/gh342-dse-verify-paste.md`.
- 2026-12-25: r3 DONE at `55718df9` on develop `5c15674e` (F1 to F4). Short gates green there (jest 16348/1, shots 656 strict OK, freeze 320/320, parity 0/0/24, own e2e 4/4). Owner looked at the real-Obsidian companion hover preview: 3 + 2, OK.
- D7. Accepted from r3: "Letter and word" on one line also scales with Small text; the opt-in characteristics settings fold earlier (below 411 px for boxes on two lines, "Letter and word" on two lines, and one line without boxes; below 648 px for one line with "Letter and word") because five such cells need that room. Veto point. Leftovers accepted: 1 px companion steps at 12 and 20 px fonts; "= yours" on two lines inside its cell; 200-227 px cut-offs only with 20/24 px fonts.
- 2026-12-25: r4 re-review + final battery dispatched to a fresh reviewer.
- 2026-12-25 16:15, dispatcher relay: develop moved to `22a84995` (#368: card host press/key handling, tests, lifecycle harness; styles.css unchanged). Base numbers (from the #368 owner): jest 16421 / 1 skipped, e2e 1045/1052 ok 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. The r4 reviewer had not started the full e2e or lifecycle: told it to do the mechanical rebase (range-diff in its report) and run every gate on the new head. Its probes on `55718df9` stand.
- 2026-12-25: closing comment drafted (`gh356-closing-comment.md`; fill in the sha after landing, re-check claims against r4). `in progress` label added to #356.
- 2026-12-25: r4 APPROVE, 0 HIGH/MEDIUM/LOW, 3 INFO. Rulings: I1 accepted leftover, 2 + 2 + 1 rows on cards too narrow for three cells (16 px font: ordinary stats 200-229 px, companions 200-275, default characteristics 200-217, one line + "Letter and word" 285-394; the 300 px sidebar at default settings is 3 + 2). I2: real "SPECIAL" champions show 4 + 1 at 394-411 px, 426 is a worst case; no change. I3 accepted.
- **LAND-READY 2026-12-25: branch `gh356`, head `2ed07425712ff9dcb333d6445b528276dd90d4c2` on develop `22a84995`, 5 commits, fast-forward, not pushed.** Full battery on that head: jest 16421/1, e2e 1049/1056 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656 strict OK, freeze 320/320, parity 0/0/24; main.js `39c8ccaa` (= develop), styles.css `663a73e9`.
- After landing (owner): fill the sha into gh356-closing-comment.md, post, close #356, remove `in progress`. dse-verify paste: gh356-dse-verify-paste.md.
- 2026-12-25: LANDED, dse `2ed07425`, workspace merge `54ffaf7b`, dse-verify `9606c0bf`. Before/after picture pushed to the orphan `issue-assets` branch (`f955fbb`, `github/356/`; its README now covers GitHub-opened issues too). Closing comment posted, #356 closed, `in progress` removed. Open follow-up: #375.
