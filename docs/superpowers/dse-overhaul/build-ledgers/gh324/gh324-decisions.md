# gh324 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #324)

Worktree `/home/scott/code/steelCompendium/worktrees/gh324`, plugin dir `<worktree>/draw-steel-elements`, branch `gh324`, base develop `22a84995`.
Tracker is GitHub: only the owner posts, no AI attribution anywhere (Scott's global rule). Workers never touch it.

## Issue #324, verbatim ("Lifecycle: the FAIL screenshot is taken after the scenario has cleaned up, so it never shows the failing state")
> When a lifecycle scenario fails, the harness saves `<id>-FAIL.png`, but it takes the screenshot after the scenario has already cleaned up. The image shows the note the scenario navigated to at the end (for example `other.md`), not the state that failed.
> Seen while investigating `G-S52` and `G-S62` for #323: none of the kept FAIL screenshots showed the failing cell.
> This matters more once lifecycle runs in CI (#323), because the uploaded failure artifact is the only thing a contributor has to look at.
> Fix direction: take the screenshot at the point the first assertion of a cell fails (or before the scenario's cleanup runs), and keep the current end-of-scenario shot as a second file if it is still useful.
> Found during #323.

No comments as of 2026-12-25. Label: tooling.

## Scott
- Away, unattended (via dispatcher): make sensible calls, list them as veto points in the report and closing comment. Never tag, release, publish, deploy or push.

## Owner's reading of the harness (develop `22a84995`, `visual-harness/obsidian-lifecycle.mjs`)
Failures arise in three ways: (A) `t.expect` throws (synchronous); (B) `t.waitFor` times out, or one of about 20 hand-written `throw new Error('... timed out ...')`, or `t.ev` rejects; (C) a cell pushes text onto a list (`problems`, `fails`, `bad`, `failures`: about 45 arrays, 326 pushes) and the scenario asserts the list is empty after its cleanup. In (C) the final assertion runs after cleanup, so hooking `t.expect` alone is not enough. `main()` takes the shot after the scenario promise rejected, that is after every `finally`.

## Owner decisions (2026-12-25)
- D1 ONE mechanism in the harness, no edits to what any scenario checks. At the moment a check fails, start `Page.captureScreenshot` and hold every later CDP command until it has finished (bounded), so no cleanup can reach the page first. This works from the synchronous `t.expect` and from an array push.
- D2 The picture is kept in memory. It is written only if the scenario fails, and only if the final error's text contains the text of the check that took it. A wait that times out and is swallowed on purpose must leave no file: the scratch dir is kept only when a FAIL screenshot exists, and a green run must still delete it.
- D3 Names: `<id>-FAIL.png` = the first failure, at the moment it failed (same name as today, now the right content). Further failing cells: `<id>-FAIL-2.png`, `-3` ... with a small cap. The old end-of-scenario shot stays as `<id>-FAIL-end.png`. When no picture of the failure exists, say so in the FAIL line and write only the `-end` file: never pass the end shot off as the failing state.
- D4 One failing cell = one picture. A cell error pushed again on the outer list (`problems.push(label + e.message)`) contains the first text and must not take a second.
- D5 A failed or slow screenshot never changes a scenario's outcome, its message, or the exit code, and never hangs the run.
- D6 With no failure, `cdp.call` sends exactly as before (same tick). Green runs must not change timing.
- D7 The selection/holding logic lives in its own small module with jest tests (pattern: `lifecycle-parts.mjs` + `test/unit/build/lifecycleParts.test.ts`).
- D8 No product code. `main.js` and `styles.css` byte-identical. No CHANGELOG bullet (precedent #323, #347: harness-only work is not in the plugin changelog).
- D9 No new lifecycle scenario; count stays 66. Proof in real Obsidian is done with deliberately broken copies, not committed.
- D10 Gates (precedent #347): tsc, lint, lint:review, jest, `--check-parts`, full lifecycle, full e2e; shots, freeze, parity carried from `22a84995` because the diff touches no `src/`, stylesheet, fixture or `e2e/`.
- Known limit accepted: the picture is of the main window; a failure in a popout window shows only the main window.

## Round log
- r1 (implementer) dispatched 2026-12-25.
- r1 DONE_WITH_CONCERNS: head `f9aae276` on `22a84995`; lifecycle 66/66, e2e 1045/1052, jest 16433/2, hashes = base. Concern: 8 trial scenarios judge their record after the trial's own cleanup.
- Owner checked the deciding pair by eye (G-S52 (a)): before = the note `other`, "Just another note."; after = the host note with the tracker. Good.
- **Ruling on r1's concern: FOLD.** G-S83 and G-S115 are among the eight and were the scenarios that went red on GitHub; a picture after cleanup under the name `<id>-FAIL.png` breaks D3. D1 is amended:
  - **D1a** The WORDING and CONDITIONS of every check stay as they are. WHEN a trial's record is judged may move: inside the trial, just before its cleanup (the same code, passed in as a callback). No picture is taken in a green run, no extra CDP call.
- r1's extra rules (shared picture when no command was sent in between; retake on the same words; `cellProblems`; keep 40 / write 5; `DSE_LIFECYCLE_SHOT_LOG`): ACCEPT, subject to review.
- Follow-up "G-S1 leaves its modal open when it fails": decide after review.
- r2 (r1 implementer resumed): judge before cleanup. Review becomes r3.
- 2026-12-25 dispatcher: #356 landed, develop `2ed07425` (5 commits, statblock CSS, `styles.css` changed to `663a73e9...`, `main.js` unchanged, 4 new e2e tests). Base numbers from the #356 owner: jest 16421 / 1, e2e 1049/1056 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. r2 rebases before its final gates and runs the full e2e there. Shots, freeze and parity are now carried from `2ed07425`. Common brief and r2 brief updated.
- r2 DONE_WITH_CONCERNS: head `3aa7d9e2` on `2ed07425`. 11 scenarios now judge before cleanup (the eight, plus G-S8, G-S77, G-S342 two-pane). jest 16436 / 2 fresh, lifecycle 66/66, e2e 1049/1056 0 failed 564/564, `main.js` = base, `styles.css` = base. Bug of r1 fixed: a second cell failing with the same words got no picture.
- **Ruling on r2's concern: ACCEPT as a known limit, no ticket.** G-S83 form, G-S87 and G-S91 record values in several steps and judge them at the end; the last step (a click outside) closes the preview, so a wrong VALUE from an early step is pictured after that step. That is a step of the test, not its cleanup, and the message carries the value. Waits, throws and `pointer-FAIL-*` shots do show the right moment. Name it in the closing comment.
- r3 (independent review, fresh Opus identity) dispatched on `3aa7d9e2`.
- r3 verdict FIX on `3aa7d9e2` (gh324-r3-review.md): 0 HIGH, 1 MEDIUM, 4 LOW, 2 nits. Gate not weakened, green runs unchanged, every changed line accounted for.
- **Owner rulings on r3:** MEDIUM 1 FOLD, the reviewer's fix (it also makes the rules simpler). LOW 1 to 4 FOLD (README sentences, tests). Both nits FOLD.
- "G-S1 leaves its modal open when it fails": DROP, the next scenario passes anyway, measured, same on develop.
- r4 (r1 implementer resumed): the fixes. The full lifecycle runs again (harness changed); the full e2e carries from `3aa7d9e2` (bundle and `e2e/` the same) unless develop moves. r5 = scoped re-review of the delta by the r3 identity; the MEDIUM fix is its own proposal, so the owner reads that part of the diff.
- r4 DONE: head `9e399530` on `2ed07425` (`24e1176f` fix and tests, `9e399530` docs and nits). jest 16441 / 2 fresh (+21), lifecycle 66/66, hashes = base; G-S42 (d) and G-S52 (c) now show both panes. e2e carried from `3aa7d9e2`.
- r5 (scoped re-review, r3 identity resumed) dispatched on `9e399530`.
- r5 verdict LAND on `9e399530`: 0 findings, 2 INFO (DROP: an extra picture that no scenario can reach today; a cleanup failing with the check's own words). 17186 random failing sequences: wrong picture 1017 before the fix, 0 after.
- LAND-READY `9e399530` on `2ed07425`. Closing comment draft (`gh324-closing-comment.md`, fill `@@SHA@@`) and `gh324-dse-verify-paste.md` ready; the comment is posted after the landing.
- LANDED by the dispatcher: develop `9e399530`, workspace merge `064ed76b`. Closing comment posted, #324 closed. Plugin CI run 51879928117 in progress, watched by the dispatcher.
