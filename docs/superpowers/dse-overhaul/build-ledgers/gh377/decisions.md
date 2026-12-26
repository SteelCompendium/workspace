# GH #377 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #377, "Montage: a success or failure limit of .inf draws boxes without end". Labels: bug, DS Montage, priority: low.
Worktree: /home/scott/code/steelCompendium/worktrees/gh377 (branch `gh377`). Base: dse origin/develop `53d5ae53`.
No Scott rulings on the issue (0 comments, checked 2026-12-25). Scott is away; everything below is an OWNER call he may veto.
Never deploy, tag, release, publish or push. The dispatcher lands.

## Issue text (verbatim)
> Typing `success_limit: .inf` or `failure_limit: .inf` in a montage makes the plugin draw boxes for the track without end, which should freeze Obsidian as soon as the note is shown. `.inf` is YAML for infinity, so someone could type it to mean "no limit".
>
> **Expected:** the montage draws. A limit that is not a finite number reads as 0, which the card already shows as "no limit set". #246 did the same for the two round values.
>
> Agent notes:
> - The loop is `for (let i = 0; i < limit; i++)` in `buildTrackRow`, `src/elements/montage/OutcomeBandView.ts:140`.
> - Fix: `readAs` in `src/elements/montage/model.ts` returns the limits as typed; read a non-finite one as its default. The note keeps the typed text until the montage changes it (#244, SC-628).
> - Seen in jsdom on develop `a1e7fc3b`: both keys went past 50000 boxes before the test stopped them. Not tried in real Obsidian.
> - A huge finite limit has the same cause; decide a cap or leave it.
> - Found by the review of #372, which did not cause it.

## Owner calls (2026-12-25)
- **D1:** `.inf`, `-.inf` and `.nan` as `success_limit` or `failure_limit` read as 0, "no limit set". Fixed in `readAs`, not in the drawing loop.
- **D2:** the same one rule covers `successes` and `failures`: a tally that is not finite reads as 0. `readAs` then has one rule for all six number keys, which is less code than an exception for two of them. Before, `successes: .inf` could never be changed by + or - (infinity plus one is infinity).
- **D3:** the note keeps the typed `.inf` until the montage changes that value (SC-628). Saving Set limits writes the plain number.
- **D4:** no cap on a huge finite limit. #246 left a huge `rounds` alone for the same reason: nobody types it, and a cap needs a design for what the card shows. r2 measures how long large limits take in real Obsidian so the closing comment can say so.
- **D5:** negative and fractional limits and tallies are unchanged (#246 D5).
- **D6:** no CSS, no fixture, no freeze change.

## Authorship
- r1: implementer A.
- r2: reviewer B (review + battery).

## Log
- r1 dispatched on `53d5ae53`, brief `gh377-r1-brief.md`.
- r1 done (A): head `b184eab0` on `53d5ae53`, 2 commits (`72fdd797`, `b184eab0`). jest 16513 / 2 (+63: 54 model, 8 DOM, 1 census); 25 + 2 red on the base model. Real Obsidian on the base FROZE (`success_limit: .inf`; renderer about 10.7 GB when the run was killed at 150 s). At head `wrong-values.e2e.ts` 13/13. `styles.css` unchanged.
- r1 task 2: no control can put a non-finite number in the model (a number input gives "" for them). Nothing changed.
- Accepted beyond the brief: a 2000-slot cap in the montage block of `test/dom/e2eCensus.test.ts`, so a regression is red and not a hang.
- r1 follow-ups: a typed `1e999` is written back as `.inf` -> DROP (same value, base does the same). Huge finite limit -> D4. Similar loops in other elements -> r2 probes them (brief 2.8), ruling after that.
- Owner read the whole src, docs, CHANGELOG and e2e diff at `b184eab0`: no change asked. r2 (reviewer B) dispatched on `b184eab0`, brief `gh377-r2-review-brief.md`.
- 2026-12-26 dispatcher: #349 landed, develop `ee569d82` (shots / e2e / lifecycle tooling, no plugin code; no file in common with this branch). r2 told to rebase onto it before the battery; its review of `b184eab0` stands. Expected now: jest 16529 / 2 fresh (16530 / 1 with the shots cache), e2e 1051/1058, lifecycle 66/66, shots 656 strict with the ordinary HOME, freeze 320/320, parity 0/0/24. If r2 is replaced, its brief's base and private-HOME step are out of date: use this line.
- r2 (B): PASS, 0 findings to fix, 4 info. Rebased onto `ee569d82`: head `426b9cee` (`19987cbf`, `426b9cee`), range-diff all `=`, same `main.js` as before the rebase. Full battery there, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16530/1 (shots cache); lifecycle 66/66; e2e 1051/1058, 0 failed, 7 known-bug, 564/564; shots 656 strict OK (ordinary HOME); freeze 320/320; parity 0/0/24. Owner checked the summary lines in the logs. All mutants red, none hung; 456 ordinary values identical to the base. B's harness blocked the report file; logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh377-r2-review/logs-426b9cee/` and `.../logs/`.
- r2 measured D4 in real Obsidian: limit 1000 draws in 0.17 s (boxes run off the card and over the tail text, owner saw the picture), 10000 in 4.6 s, 100000 never in 7 min. D4 stands (what to show instead is a design choice), named as a veto point on the issue.
- r2 outside finding (`recoveries_max: .inf` crashes the tab, `ds-stamina-bar` and `ds-hero`): FILED #379, out of scope here. Info I-1 (boxes off the card): covered by the D4 veto point. I-2 (`.Inf` / `1e999` come back as `.inf`): DROP, same value. I-3 (`failure_limit` not seen in real Obsidian): said on the issue; CHANGELOG stays, same loop. I-4: DROP, about the r1 report only.
- LAND-READY: `426b9cee` on develop `ee569d82`. Paste: `gh377-dse-verify-paste.md`. Closing comment for after the landing: `gh377-closing-comment.md` (check the sha first; then close #377 and remove `in progress`).
- 2026-12-26: LANDED, dse `426b9cee`, workspace merge `d8ff114e`, dse-verify paste applied (`481d5c49`). Closing comment posted, #377 closed, `in progress` removed. Plugin CI run 51923561521 in progress, watched by the dispatcher.
