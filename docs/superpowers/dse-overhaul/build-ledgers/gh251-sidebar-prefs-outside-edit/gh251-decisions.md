# gh251 — decisions ledger (GitHub issue SteelCompendium/draw-steel-elements #251)

Worktree `/home/scott/code/steelCompendium/worktrees/gh251-sidebar-prefs-outside-edit`, plugin dir `<worktree>/draw-steel-elements`, branch `gh251-sidebar-prefs-outside-edit`, base develop `76b5d63a`.
Tracker is GitHub: only the owner posts (`gh issue comment`), no AI attribution. Workers never touch it.

## Issue, verbatim core
> When a block is open in the sidebar and you change its `prefs:` map or its `collapsed:` line in the note (an outside edit), the sidebar card keeps showing the old look and the old collapse state until it is reopened.
> Since SC-652 the next write from the sidebar does use the new lines, so nothing is lost from the note. Only the open card is stale.
> Expected: the open sidebar card picks up the new `prefs:` overrides and `collapsed:` value, the same way an in-note block does after an outside edit.

Sidebar is behind the `experimental` switch; no released user reaches it.

## Scott
- 2026-12-24 (via dispatcher, session note): at work, few design questions; "make the call yourself wherever the ticket and project conventions allow, and put a question to him only when the decision is genuinely his". No ruling on this issue itself.
- Standing (SC-644, 2026-11-22, "Go with recommendation"): "Start collapsed" does not collapse or expand a block already on screen.
- Standing (SC-169 ruling 2, collapsedKey.ts header): ladder = reader's own toggle (session) > block keys > global preference.

## Cause (read from source at 76b5d63a)
- `SidebarPanel.handleExternalChange` fast path calls `prepareModel` and uses its `prefOverrides` / `collapseKeys` only for the serializer (SC-652).
- `ElementPipeline.run` applied the overrides once (`applyPrefOverrides(root, view, ...)`, pins owned by the view, never removable) and its `mountPipelineChrome` / `mountChromeFor` closures hold the FIRST read's `collapseKeys`; every chrome rebuild also carries the live collapsed state (`carriedCollapsedFor`).

## Owner decisions (2026-12-24)
- D1 (prefs): after the refresh the card's `data-dse-*` attributes are exactly what a fresh draw of the block would have: new and changed overrides stamped and pinned, a removed override back to the global value and following the global setting live again.
- D2 (collapse, keys CHANGED by the edit): if any of the authored values of `collapsed:` / `collapsible:` / `collapse_default:` differs from the last read, the state is resolved again down the ladder (session toggle > keys > preference), as an in-note redraw does. So `collapsed: true` added folds the open card, removing it unfolds it, `collapsible: false` removes the control and expands.
- D3 (collapse, keys NOT changed): the live collapsed state is carried, as today. An outside edit to another line must never fold or unfold the card, including after "Start collapsed" was flipped (SC-644).
- D4 (reader toggled it by hand first): the reader's toggle keeps winning over a changed `collapsed:` line, IF that is what the in-note block does. The implementer must MEASURE the in-note block in real Obsidian (Reading view) first; if it differs, stop and report, the owner re-decides.
- D5: the view's pending save is still written with the OLD serializer before anything is swapped (SC-662); the card stays an in-place refresh (same root node, no remount).
- D6: no user docs, no CHANGELOG entry (sidebar has no user-doc footprint until #173, SC-407; same as gh266 D6). `.repo-docs/integration.md` is updated.
- D7: no CSS change expected; freeze baseline must not move.

## Neighbours
- gh266-sidebar-anchor-nonmap touches `sidebar/registration.ts`, `anchor.ts` and may touch `.repo-docs/integration.md`. Do not edit those two source files here.

## Round log
- r1 (implementer, Sonnet) dispatched 2026-12-24.
- r1 DONE_WITH_CONCERNS, head `4b91cae2` on `76b5d63a` (report gh251-r1-implement.md). Step 0 measured in real Obsidian: the reader's toggle wins over a changed `collapsed:` line in the in-note block, so D4 stands.
- Owner rulings on r1's concerns: (1) saved fold after an outside `collapsible: false`: NOT cleared, confirmed; the in-note block measured the same (control gone and expanded, folded again when the line is removed). SC-644 O1's clear stays for preference flips only. (2) change test on the values the framework reads (`yes` -> `1` both unreadable = no change): accepted. (3) shots with the 1.15.1 asar in a private HOME: accepted (dse-verify, #332). (4) `printMedia.ts` change: in or out is a question for the r2 reviewer (is it needed, is it safe on the Reading-view path?).
- r2 (reviewer, Opus) dispatched 2026-12-24.
- Follow-up ruling: statblock cut off at sidebar width -> filed #356 (out of scope here).
- Owner read the src diff at `4b91cae2` and looked at shot-before / shot-after-prefs: stats and keyword layout change as the new `prefs:` say, same card.
- 2026-12-24 dispatcher: #266 landed, develop is `480d0381`. Baselines there: jest 15886 / 2 skipped (346 + 1 suites), e2e 1031/1038, 0 failed, 7 known-bug, 564/564, lifecycle 65/65. Rebase AFTER r2 reports (r2 reviews `4b91cae2`), then re-run the gates on the rebased head before land-ready. Expected then: jest 15900 / 2 (+14), e2e 1035/1042 (+4).
- r2 verdict FIX on `4b91cae2` (gh251-r2-review.md). Gates there all green incl. lifecycle 65/65.
- Owner rulings on r2: F1 (MEDIUM, montage / initiative with their own window open ignore a changed collapse key, then fold late) FIX with the reviewer's finisher patch. F2 (LOW, mutants M5 M8 M9 M18 survive) FOLD: add RX2-RX4. `printMedia.ts` change: KEEP (RK06 needs it; Reading view and Live Preview render dumps byte-identical). Focus going to the page body when an outside edit folds the card: no change, the in-note card does the same.
- r3 (fix round, r1 implementer resumed) dispatched 2026-12-24, starts with the rebase onto `480d0381`. r4 = scoped re-review of the delta by the r2 reviewer (the F1 patch is the reviewer's own design, so r4 goes to a DIFFERENT identity).
- 2026-12-24 dispatcher: SC-745 landed, develop `1ca93051` (Markdown only; built main.js / styles.css identical to `480d0381`; same baselines). Rebase onto it before land-ready.
- 2026-12-24 dispatcher: #339 landed, develop `ceb80e08` (code: main.ts, CompendiumMigration.ts, CompendiumMigrationModal.ts). Baselines: jest 15913 / 2 skipped, e2e 1031/1038, 0 failed, 7 known-bug, 564/564, lifecycle 65/65. r3's gate run on `b3937d20` stopped after lifecycle part 2 (all green so far); rebase onto `ceb80e08`, full battery there.
- Owner rule for any further develop move: if the incoming commits do not touch `src/framework/**`, `src/elements/**`, `styles-source.css` or the lifecycle / shots harness, rebase and re-run tsc, lint, lint:review, jest, build and full e2e only; lifecycle, shots, freeze and parity carry from the full battery. Otherwise full battery again. Say in the land-ready report which ran where.
- r4 verdict LAND on `b3937d20` (gh251-r4-rereview.md), 0 HIGH / MEDIUM / LOW. Owner rulings: nit on integration.md (montage / initiative keep their window "when the edit left the model unchanged") FOLD, docs only, after r3's gates end. Note 1 (finisher throwing closes a window without a Notice; forced only) DROP. Note 2 (focus on the page body after saving from a folded montage) DROP, same as the in-note card ruling.
- 2026-12-24 dispatcher: SC-740 landed, develop `24f96596` (`src/framework/roll/parse.ts`, `src/elements/roll/model.ts`, tests, docs, CHANGELOG). Baselines: jest 15923 / 2 skipped, e2e 1031/1038, 0 failed, 7 known-bug, 564/564, lifecycle 65/65.
- Owner decision, an EXCEPTION to the carry rule above (which would call for a full battery, as the path is under `src/framework/`): lifecycle finishes on `47eeb32b` and carries; on the head rebased onto `24f96596` run tsc, lint, lint:review, jest, build, full e2e, shots, freeze, parity, and the sidebar lifecycle scenarios G-S10, G-S11, G-S12, G-S33, G-S40, G-S45. Reason: SC-740 only changes how roll text is parsed. State the exception in the land-ready report so the dispatcher can overrule it.
- 2026-12-24 dispatcher: #352 landed, develop `bb88d9b0` (`src/model/StatblockConfig.ts`, tests, statblock docs, CHANGELOG). Baselines: jest 15936 / 2 skipped, e2e 1031/1038, 0 failed, 7 known-bug, 564/564, lifecycle 65/65. Same plan as for `24f96596`, new base. Lifecycle finished 65/65 on `47eeb32b` (17:33). The `24f96596` message never reached the r3 worker; stopped and resumed with r5 brief.
- r5 DONE: all listed gates green on `2f72ad3b` (base `bb88d9b0`).
- 2026-12-24 dispatcher: #221 landed, develop `cd331874` (e2e tests only, built files unchanged). Baselines: jest 15936 / 2, e2e 1033/1040, 0 failed, 7 known-bug, 564/564, lifecycle 65/65. No other dse effort in flight; the lock is ours.
- r6: rebase onto `cd331874`; tsc, lint, lint:review, jest, build, full e2e AND full lifecycle (seven parts) on the landing head, so the lifecycle exception is withdrawn. Shots, freeze, parity carry from `2f72ad3b` if main.js and styles.css are byte-identical.
- r6: head `484c31e4` on `cd331874`; all green except lifecycle G-S61 case (b), red once (the third + click never arrived), then 7 greens. main.js / styles.css identical to `2f72ad3b`. Owner: not accepted as a flake without a comparison against base. r7 = attribution, base `cd331874` vs head `484c31e4` (independent reviewer, r4 identity).
- r7 verdict SAME ON BASE (gh251-r7-gs61.md): G-S61's lost click is #342 (redraw between press and release), same trace on `cd331874` and `484c31e4`. Owner rulings: harness patch NOT folded in (other area, it is a trade-off of its own) -> filed https://github.com/SteelCompendium/draw-steel-elements/issues/365 with the patch; measurement added to #342.
- LAND-READY 2026-12-24: head `484c31e4` on develop `cd331874`. After landing: put the landed sha into gh251-closing-comment.md, post it on #251, close #251 (owner's step; the dispatcher reports the sha).
