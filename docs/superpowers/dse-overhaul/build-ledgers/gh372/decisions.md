# GH #372 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #372, "Montage: the folded line of a finished 2-round montage says "round 3"". Labels: bug, DS Montage, priority: low.
Worktree: /home/scott/code/steelCompendium/worktrees/gh372 (branch `gh372`). Base: dse origin/develop `a1e7fc3b`.
No Scott rulings on the issue (0 comments, checked 2026-12-25). Scott is away; everything below is an OWNER call he may veto.
Never deploy, tag, release, publish or push. The dispatcher lands.

## Issue text (verbatim)
> A folded montage that ran out of rounds names a round that does not exist. A finished 2-round montage folds to "MONTAGE: Cross the Gap (round 3 · 3/6)". The open card says **Complete**.
>
> **Expected:** the folded line says the montage is complete, as the open card does.
>
> Agent notes: The line is built in `src/elements/montage/definition.ts` (`montageChrome.summary`) from `current_round`, which is `rounds` + 1 once End round is pressed on the last round. `HeadView` shows "Complete" when `montageTallies(m).complete`. `docs/gm-trackers.md` quotes the line for a live montage. Read from the code while working on #246; not reproduced in Obsidian.

## Owner calls (2026-12-25)
- **D1:** the folded line of a finished montage reads `Montage: Cross the Gap (complete · 3/6)`. "complete" takes the place of "round N", lower case like "round". The successes stay.
- **D2:** "finished" is the same test the open card uses (`montageTallies(m).complete`), so a montage that ended by reaching its success or failure limit also folds to "complete", not only one that ran out of rounds. Its open card says Complete too.
- **D3:** the line does not name the outcome (Total Success and so on). The issue asks for "complete".
- **D4:** a live montage's line does not change.
- **D5:** one jest table for the lines plus one real-Obsidian scenario, because the bug was only read from the code. CHANGELOG bullet; one sentence in each of the two docs pages that quote the line.

## Authorship
- r1: implementer A.
- r2: reviewer B (review + battery).

## Log
- r1 done (A): head `53d5ae53` on `a1e7fc3b`, one commit. jest 16450 / 2 (+11), 9 of them red on base; montage chrome e2e 8/8, `MONT-C08` red with `definition.ts` reverted ("round 3 · 3/5" in real Obsidian, so the bug is reproduced). `styles.css` unchanged. No follow-ups.
- r2 (reviewer B) dispatched on `53d5ae53`: review + full battery, brief `gh372-r2-review-brief.md`.
- r2 (B): LAND on `53d5ae53`, 0 findings in the diff. 4160 parsed-and-drawn states plus a 900-state walk, 0 disagreements between the folded line and the open card; 6/6 probe scenarios in real Obsidian (outside edits while folded, Reading view, Live Preview, pinned sidebar); 7 of 7 mutants red. Full battery, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16450/2; lifecycle 66/66; e2e 1050/1057, 0 failed, 7 known-bug, 564/564; shots 656 strict OK (private HOME); freeze 320/320; parity 0/0/24. B's harness blocked the report file; logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh372-r2-review/logs/`.
- r2 pre-existing bug (`OutcomeBandView.ts:140`: a limit of `.inf` never ends the track loop): FILED #377 (it should freeze Obsidian, so it earns a ticket; out of scope here).
- LAND-READY reported to the dispatcher: `53d5ae53` on develop `a1e7fc3b`. Paste: `gh372-dse-verify-paste.md`. Closing comment for after the landing: `gh372-closing-comment.md` (check the sha first).
- LANDED: dse develop `53d5ae53`, workspace main merge `3c5b999c`, dse-verify paste applied (`3630dc45`). Closing comment posted, #372 closed, `in progress` removed.
