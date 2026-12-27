# gh378 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #378)

Worktree `/home/scott/code/steelCompendium/worktrees/gh378`, plugin dir `<worktree>/draw-steel-elements`, branch `gh378`, base develop `fae3f94f` (#367).
Tracker is GitHub: only the owner posts (`gh issue comment`), no AI attribution anywhere (Scott's global rule). Workers never touch it.

## Issue #378, verbatim
> In a note that embeds a whole other note, a click on one counter can change a different counter. There is no notice, and the note is saved with the wrong numbers.
> **How it happens**
> 1. Note A holds two identical callouts, each with one counter in it. The counters are identical too.
> 2. Note B embeds all of note A (`![[A]]`). Open note B.
> 3. Click `+` on the lower counter. Wait a second.
> 4. Click `+` on the upper counter twice, waiting about a second between clicks.
> 5. The last click is added to the lower counter.
> **Measured** (Obsidian 1.15.1, develop `53d5ae53`, normal save speed): 8 of 8 tries, in Reading view and in Live Preview.
> **Expected:** each click changes the counter it was made on.
> Related: #376, an embed of one heading. There the clicks are refused with a notice. Here they land in the wrong counter with no sign of it.
> Found while reviewing #367. The #367 fix does not cover it.

No comments on the issue as of 2026-12-26.

## Issue #376, verbatim (sibling, NOT assigned)
> In Live Preview, two identical counters in an embed of one heading can swap cards. After that, clicks on the first one show on the card but are not saved.
> 1. A note holds two identical counters under one heading. Another note embeds that heading (`![[note#Heading]]`), open in Live Preview.
> 2. Click `+` on the second counter and let it save (6).
> 3. Click `+` on the first counter so it reaches the same number (6), and keep clicking both quickly.
> 4. The notice "the block changed on disk first" appears. The first counter's card keeps counting, but the note stops at 6.
> **Expected:** both counters keep every click, or the card shows what the note holds.

## Scott
- Away, unattended session (via dispatcher): make sensible calls, list them as veto points in the final report. Stop only for a design decision only he can make: post options and a recommendation on the issue, and report. Never tag, release, publish or deploy. Push nothing (no branches, no `issue-assets`).

## Dispatcher
- "#376 is a sibling and is NOT assigned; if one fix naturally covers both, say so in your report rather than widening scope silently."
- In flight elsewhere: #370 (`gh370`), #181 (`gh181`), #200 (`gh200`). Avoid their files where possible. Checked 2026-12-26: none touches `src/framework/host/ReadingModeBlockHost.ts`, `viewRegistry.ts` or `remountReused.ts`. #370 adds `draftBoxes.ts` and touches `pressCarry.ts`. #370 and #200 both edit `visual-harness/obsidian-lifecycle.mjs`; #370 also `lifecycle-parts.mjs`: a new scenario here will conflict there textually.

## Owner's reading of the cause (2026-12-26, from the code and the r3 trace of #367; r1 confirms or refutes)
1. The lower counter B is saved as 6. Its host records `lastWrite` = {6, the note, B's line}.
2. The upper counter A is saved as 6. Both callouts now have the same text, so Obsidian hands B's old element, with B's live card (v1), to A, and draws a new card for B. No processor call for v1. `reconcile` sees nothing: the body v1 knows (6) is the body of the block it is on.
3. A click on v1 (now drawn as A): `takePinFromSection` finds an embed and a section whose first line is no plain fence (a callout), so it takes `pinFromLastWrite()`, which is still B's line. The click is written into B.
Outside an embed the pin comes from the section, which is why the same clicks are right there. In an embed of one heading, `rebaseCardPin` compares the link's line (A) with the own write or mount record (B) and refuses: probably #376.

## Owner decisions (2026-12-26)
- D1 (safety first): a click never lands in another block than the one the card is drawn on. In doubt a refusal with the Notice beats a wrong write. An outside edit is never overwritten where develop does not overwrite it today.
- D2 (goal): in the issue's layout every click is saved in the counter it was made on, no refusal.
- D3 (scope): the wrong write, wherever a card in an embed or a hover preview can make it: whole note, one heading, one block id; callouts, quotes, lists. #376 (a refusal, plain blocks in a heading embed) is not assigned: fixed only if the same small change covers it, and then said so.
- D4: smallest fix that holds. #367 made this code large; about 60 source lines is the point to stop and ask.
- D5: no CSS, freeze must not move. CHANGELOG bullet under Unreleased.
- D6: one new lifecycle scenario `G-S378`, no forced timing needed (the bug shows at normal speed), red on `fae3f94f`. Count 67 becomes 68.

## Round log
- Worktree made 2026-12-26 on `fae3f94f`; origin/develop is the same commit.
- r1 (probe with prototype, reviewer role, Opus) dispatched 2026-12-26 on `fae3f94f`, branch `gh378-r1-proto`. Issue labelled `in progress`. r3 review brief drafted.
- 2026-12-26 dispatcher: #200 landed, develop `ebc24649` (on `fae3f94f`; initiative tracker, `obsidian-lifecycle.mjs`, `pressCarry.test.ts`; `gh200` no longer in flight). Baselines there (from the #200 owner): jest 16672 / 1 skipped, lifecycle 67/67, e2e 1062/1068 0 failed 6 known-bug 564/564 (+7), shots 656, freeze 320/320, parity 0/0/24, `main.js` changed, `styles.css` unchanged. The dse-verify CURRENT entry is `ebc24649`: the paste is written against that. r1 (running) keeps its base; r2 starts with the rebase. Common brief and r3 brief updated.
- r1 DONE (gh378-r1-probe.md): cause confirmed as read. Slow, waited-for clicks right / wrong / refused of 1568: base 1440 / 70 / 58; (a) 1488 / 0 / 80; (a)+(b) 1568 / 0 / 0. Owner read the report and the source diff.
- **D7 (design): (a) and (b) both, as two commits.** (a) = a card's record of its own write counts only on the block it was written on (`ba50721f`). (b) = a card that Obsidian handed to an identical twin in an embed or preview is drawn again (`c16fceae`, nine lines). Why (b) belongs to #378 and not only to #376: with (a) alone 3 of 234 trials with an outside edit still ended in a wrong block (a refused click carried to the twin), and callouts in a heading embed, a wrong write of this ticket, would become refusals. (b) alone is rejected (6 wrong writes).
- **#376 is covered as a side effect** (0 of 12 bad, base 6 of 12). Not assigned here, so: said openly in every report, (b) stays its own commit so it can be dropped alone, #376 is not closed by this effort. VETO POINT.
- Accepted cost of (b): in a heading embed or hover, lower counter clicked first, both reading the same, the upper one then deleted from outside: later clicks on the one left are refused with the Notice; base saves them (by luck, a stale record). VETO POINT.
- Follow-up rulings: focus lost when the upper counter reaches the lower one's number (plain notes too, base alike): added as a comment on #256 (gh378-comment-256.md), no new issue. `inEmbed` read early (jsdom only, base alike, not seen in 72 real trials): DROP, no change to that line without a real case. #376's text: moot if (b) lands.
- r2 READY_FOR_REVIEW (gh378-r2-implement.md): head `68b0a51a` on `ebc24649`, four commits: `3131ea4b` (a), `aaac9655` (b), `cb722e98` G-S378 a-d, `68b0a51a` cells e, f of (b). jest 16691 / 2 without the shots cache (+20), quick gates clean. `G-S378` red in all six cells on the base, exactly e and f red without (b), 5/5 green on the head; part 1 (now 22). Owner read the source diff.
- **D8: (b) only in an embed or preview of PART of a note**: ACCEPTED. A whole note's pins need no redraw, and with one callout of 50 counters the redraw cost 2 to 4 times base's save time. r3 checks that no refused or misplaced click is left in whole-note embeds because of it.
- **D9: an open block edit form stays open** when its card is drawn again for (b) (`handedOn`): ACCEPTED, the prototype lost typed text there.
- Cost of (b), 50 plain counters in a heading embed: 38 to 96 ms and 50 to 156 ms per save: ACCEPT.
- Follow-ups of r2: (1) a stamina / initiative / montage WINDOW open on a handed card closes in part embeds: r3 measures it, base against head, then ruling. (2) the same closing of a block form on base when the element goes to a block with another body: r3 looks if cheap, else DROP. (3) 2 to 4 s per save with 50 counters in one callout, base alike: DROP (as #367 L3).
- CHANGELOG wording "never written into another card's block" promises more than was measured (slow saves plus outside edits); reworded in the next round.
- r3 verdict FIX on `68b0a51a` (gh378-r3-review.md). Waited-for clicks: 0 of 6463 in a wrong block (base 259); whole-note embeds and hovers 2513 of 2513 saved: **D8 and D9 hold**.
- **Owner rulings on r3 (2026-12-26):**
  - M1 (a line or block added under the embedded heading: the handed card is not drawn again, clicks refused; 120 of 560, base 108 refused + 40 wrong) FIX with r3's tried patch (`evidence/r3/r3-tried-fix-moved.diff`, five lines). Condition: the two fuzz seeds with an extra count (5255, 5333) are traced first; a click in a wrong block there that base does not have stops it.
  - M2 (Undo toast or open Stamina window after the card was handed on writes the other bar, no Notice; for callouts in embeds base was right by its stale record, everywhere else base is wrong too): NOT fixed here, filed as #381 for all surfaces. It takes a pin at open time, a separate mechanism in the element views, and #378 brings embeds in line with what plain notes do. VETO POINT (a rare case in embedded callouts gets worse).
  - L1 (open Stamina window in a heading embed closes, staged change lost, no Notice; base saves callouts, refuses plain): ACCEPT here, part of #381. VETO POINT together with M2.
  - L2: tests for the three real gaps (r3 wrote two). L3: CHANGELOG as r3 words it. Comment "Read-only" at `reusedBlockBody` corrected.
  - L4 (refusals after one of two equal blocks is deleted from outside last until the note is reopened): ACCEPT, as SC-621 accepted it for embeds that are not redrawn; r3's idea (draw again after a refused click) not taken: another mechanism, wider than this ticket.
- r4 (r2 identity) applies this, traces the seeds, adds a `G-S378` cell for M1 and then runs the full battery. No further review round if the seeds are clean: r3 wrote and tried the patch in real Obsidian, r4 checks it, the owner reads the diff.
- r4 NEEDS_CONTEXT (gh378-r4-fix.md): seed 5255 shows r3's patch writing two clicks into an identical block that was added above from outside inside the 400 ms before the save (heading embed, jsdom; head and base refuse). Seed 5333 is the same block: fine.
- **Owner ruling (2026-12-26): option 1.** r3's patch plus r4's guard: when the outline changed and any edit of the note is not on disk yet, the card is not drawn again. D1 outranks saving M1's clicks. The guard must also see a card that is gone but whose write is still on its way (`leaving`), so it asks the registry's `editing` list, not `pendingWrites()`. If the 1500 fresh seeds still show a write into a wrong block that the head does not have: M1 is dropped (option 3), its text goes into the closing comment, and the battery runs without it. No more rules on top.
- The same wrong write in a WHOLE-NOTE embed exists on base (seed 5255): DROP. It takes an outside insert of an identical block inside one debounce, was seen in jsdom only, and is not changed here.
- 2026-12-26 dispatcher: #181 landed, develop `647e826d` (on `ebc24649`; hero sheet and Stamina bar; `main.js` and `styles.css` both changed). Baselines there (from the #181 owner): jest 16685 / 1 skipped (16684 / 2 fresh), lifecycle 67/67, e2e 1064/1070 0 failed 6 known-bug 564/564, shots 656, freeze 320/320, parity 0/0/24. The dse-verify CURRENT entry is `647e826d`: the paste is written against that. r4 (running) told to rebase before its battery.
- 2026-12-26 dispatcher: #370 landed, develop `b3f6e448` (on `647e826d`; party and project cards keep typed values; `obsidian-lifecycle.mjs`, `pressCarry.test.ts`; `main.js` changed, `styles.css` unchanged). This is the last ticket in flight, no other landing queued. Baselines there (from the #370 owner): jest 16712 / 1 skipped, lifecycle 68/68 (`G-S370` in part 1, 22 scenarios), e2e 1064/1070 0 failed 6 known-bug 564/564, shots 656, freeze 320/320, parity 0/0/24. The dse-verify CURRENT entry is `b3f6e448`: the paste is written against that. With `G-S378` the count becomes 69 and part 1 has 23. r4 told.
- Owner asked r4 for one real-Obsidian check with #370's `draftBoxes.ts`: a typed, unused value in a card that is handed to a twin (heading embed and whole-note embed, base against head). By reading, the value follows its block; not yet run.
- Seen on the branch (not yet reported): M1 is dropped, as the ruling allowed (`evidence/r4/m1-dropped.diff`).
- r4 DONE_WITH_CONCERNS (gh378-r4-fix.md): head `86eb9129` on `b3f6e448` (develop's tip, checked). Owner read the battery logs and the src diff: src equals the reviewed `68b0a51a` except one comment. Every gate green, one run each: jest 16735 / 1 (+23), lifecycle 69/69, e2e 1064/1070 0 failed 564/564, shots 656 strict OK, freeze 320/320, parity 0/0/24, `main.js` `db3bbc20...`, `styles.css` = base.
- M1 DROPPED per the ruling (fresh seed 21104: with patch and guard, a click after an outside undo went to the block next to it; the head refuses). Consequence: **#376 is fixed for its own steps, not after a line or block is added or removed under that heading.** So #376 should stay open for that rest: a comment, no new issue. VETO POINT.
- #370 interaction: typed value stayed in the lower card, 16 of 16 trials (8 on base, 8 on the head; the report's "16 each" and "32" are wrong, the log has 16 lines).
- r5 (same worker): CHANGELOG #376 bullet promises "every click"; reworded as a docs-only commit on top. And one real check: does reopening the note end the refusals?
- r5 DONE: head `c3bf15d7` = `86eb9129` plus one commit that changes only CHANGELOG.md (checked). Reopening the note ends the refusals in 8 of 8 trials; the refused click is not saved.
- **LAND-READY 2026-12-26: head `c3bf15d7` on develop `b3f6e448`** (develop's tip, checked). Gates ran on `86eb9129`. After landing: post gh378-closing-comment.md on #378 and close it, gh378-comment-376.md on #376 (stays open), remove `in progress` from #378.
- 2026-12-26: LANDED, dse `c3bf15d7`, workspace merge `ff51460c`; paste applied by the dispatcher. Closing comment posted, #378 closed, `in progress` removed, #376 commented (stays open). Plugin CI run 52033269980 was in progress.
