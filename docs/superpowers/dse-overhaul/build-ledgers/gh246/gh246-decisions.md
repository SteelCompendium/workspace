# gh246 decisions ledger (draw-steel-elements #246, montage round values out of range)

Worktree `/home/scott/code/steelCompendium/worktrees/gh246`, plugin dir `<worktree>/draw-steel-elements`, branch `gh246`, base develop `29829577`.

## Issue text (verbatim, no comments on the issue as of 2026-12-25)
> Found by the SC-629 review. This was already broken before SC-629. All cases come from round values typed by hand.
>
> 1. **Reopen does nothing visible.** On a 2-round montage with `current_round: 99` typed by hand, the board is complete and offers Reopen. Reopen adds one round (`rounds: 3`), but `current_round` is still past it, so the board stays complete. Back to round 2 does reopen it.
> 2. **Odd round counts are shown as typed.** `rounds: -1` shows "-1 rounds used" and `rounds: 2.5` shows "2.5 rounds used". Both now read Total Failure, which is correct by the book for a montage that is over.
> 3. `rounds: 0` with `current_round: 0` shows a live "Round 0 / 0".
>
> Expected: Reopen always gives back a live round, and the round counts are whole numbers of 0 or more. Clamp on read or refuse with an error card; the SC-628 pattern is the model to follow.
>
> Agent notes: `montageReopenable` / `addMontageRound` are in `src/elements/montage/model.ts`. "N rounds used" is in `OutcomeBandView.buildTop` (`Math.min(current_round, rounds)`). SC-628: a number key must be set through `setNumber`.

## Scott's rulings
None yet. He is away; the run is unattended. Owner decisions below are veto points.

## Owner decisions (2026-12-25)
- D1: clamp on read, no error card. The issue allows either; SC-628 already reads a wrong-typed number leniently and keeps the typed text, and a card that will not draw is worse mid-session than one that reads 2.5 as 2.
- D2 (the rules):
  - `rounds` reads as a whole number of 0 or more: a fraction is rounded DOWN (2.5 is 2), a negative is 0.
  - `current_round` reads as a whole number from 1 to `rounds` + 1 (`rounds` + 1 = the rounds have run out, exactly what End round on the last round writes). A fraction is rounded down first.
  - A value that is not finite (`.inf`, `.nan`) reads as the default an absent key gets (2 / 1), as SC-628 does for `banana`. ~~`rounds: .inf` on develop would loop over endless columns.~~ superseded by r2's measurement: on develop it draws an error card ("Invalid array length").
  - A quoted number follows the same rules.
- D3: the note keeps what was typed until the montage changes it (SC-628). BUT the card after a save must be the card before it: re-reading the saved block must give the same `rounds` and `current_round`. So Reopen on `rounds: 2` / `current_round: 99` must write `rounds: 3` AND `current_round: 3`; leaving 99 in the note would make the next read complete again.
- D4: Reopen and "Add a round" stay one function: on a montage whose rounds ran out, one press gives one live round, the new last one.
- D5: scope is `rounds` and `current_round`. The tallies and limits (`successes: -1`, `failure_limit: 2.5`) are not in the issue: left alone.
- D6: no CSS, no visual change for a normal montage; freeze baseline must not move. CHANGELOG bullet under Unreleased; the two rows of the field table in `docs/gm-trackers.md`.

## Round log
- 2026-12-25 dispatcher relay (workspace main `8055c5cd`): lifecycle `G-S61` is no longer a known flake from `29829577` on; any G-S61 red is a real finding. Lifecycle is 66/66 (new `G-S342`, part 7 has 5).
- r1 (implementer) dispatched 2026-12-25. Plan: r1 fast gates plus the montage e2e specs; r2 independent review; full battery once, on the reviewed head.
- r1 DONE: head `0328c011` on `29829577`, 3 commits. jest 16348 / 2 skipped (+58), montage e2e 156/156, tsc / lint / lint:review as baseline. Red on the old model: 50 tests. Owner read the whole src, docs and CHANGELOG diff.
- Accepted: End round is capped at `rounds` + 1 (no control reaches the cap); Reopen on `rounds: 0` / `current_round: 0` writes `rounds: 1` and leaves the typed 0, which reads as round 1 (D3).
- Follow-up rulings: folded line says "round 3" on a finished 2-round montage -> FILED #372. Huge finite `rounds` draws that many columns -> DROP (predates this, nobody types it). Tallies and limits out of range -> DROP as a ticket, named in the closing comment (D5).
- r2 (independent review, fresh Opus identity) dispatched 2026-12-25 on `0328c011`.
- r2 verdict LAND on `0328c011` (gh246-r2-review.md), three INFO notes, no change needed. Round trip 56376 model steps and 232 clicks on the drawn card, 0 mismatches; `MONT-W12` red on develop's model in real Obsidian; every rule broken once goes red. INFO-1 (the comment on the now second guard in `montagePreviousRound`): DROP, still true as a guard.
- r3 (full battery, chore) dispatched 2026-12-25 on `0328c011`.
- 2026-12-25 dispatcher: #358 landed, develop `fa4dc3e2` (12 commits removing pre-framework element code; tests moved; `styles.css` unchanged). Baselines: jest 16274 / 2 skipped, e2e 1039/1046, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. The r3 battery on `0328c011` was in its last gate, so it was left to finish; r3 told to rebase onto `fa4dc3e2` and run the whole battery again. #358 touches none of this branch's files (`test/dom/elements/montage.test.ts` is the only montage file in it).
- r3 first battery on `0328c011` (logs in scratch `gh246-battery-final/`): lifecycle 66/66, e2e 1040/1047 0 failed 564/564, freeze 320/320, parity exit 0, jest 16349 / 1 skipped; shots 656 without a FAIL line but exit 1 on `HOST COPY DRIFTED` = known #349 (Obsidian 1.16.2 installed here), not the branch. The rebased run does shots strict with the documented private HOME (1.15.1 asar).
- r3 worker ended without the rebase (it did not accept follow-up messages as part of its brief). r4 (fresh chore worker, gh246-r4-brief-rebase-battery.md) dispatched 2026-12-25: rebase `0328c011` onto `fa4dc3e2`, then the full battery with shots strict on the private HOME.
- r4 DONE: rebased head `b16117e2` on `fa4dc3e2`, range-diff all `=`. Full battery there, one run, no reruns: jest 16333 / 1 skipped, lifecycle 66/66, e2e 1040/1047 0 failed 7 known-bug 564/564, shots strict OK 656, freeze 320/320, parity 0/0/24, tsc / lint / lint:review as baseline. The `findDriftedTokens` TypeError in the jest log is printed by a harness script the tests run on bad input; same 7 lines in the run on `0328c011`, 0 failures.
- **LAND-READY 2026-12-25: head `b16117e2` on develop `fa4dc3e2`.** After landing (owner's step): check the sha in gh246-closing-comment.md, post it, close #246, remove `in progress`. Numbers for dse-verify: gh246-dse-verify-paste.md.
- 2026-12-25: LANDED, dse `b16117e2`, workspace merge `da009d41`. Comment posted, #246 closed, `in progress` removed. Second dse-verify paste: gh246-dse-verify-paste-2.md (one replacement, uniqueness checked at `89f47c52`).
