# gh342 r5 — scoped re-review of the fix round

**Head: `cd8548ee` on `bc8497dd`.** You wrote none of this code. Read `gh342-brief-common.md`, the ledger, `gh342-r3-review.md` and `gh342-r4-fix.md`. Review only the change since `79e8ccff` (use `git range-diff` if the branch was rebased), plus anything it could break. Commit nothing; mutate in your own scratch copy.

1. **HIGH-1 closed?** Repeat r3's wrong-row cases in real Obsidian (its probes: `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r3-review-k4q/scripts/k4q_mod.mjs`, copy first): two panes on one tracker, natural timing and held write; Hero 1 / Hero 2 swapped; two entries both reading "Ogre #1". Wrong-row clicks must be 0.
2. **Try new wrong-row cases** on the elements r3 did not reach: party, encounter, project, hero, montage, negotiation, squads and minions. Look for a repeated row whose control has the same label in every row, with no key and a text that differs by a number only.
3. **Not too strict?** Presses that must still count: a plain value changed by another pane, forced redraws on Reading view, Live Preview, callouts and embeds (24 each), G-S61's stalled write (96 or more).
4. The five test gaps and LOW-1: mutate each, see red. The new two-pane trial in `G-S342`: does it prove the redraw fell inside the press?
5. Rebuild, compare hashes with r4's; run tsc, lint, jest; check r4's other gate logs against its claims. No full lifecycle, e2e, shots or parity.

6. **Together with #334** (landed in between, `bc8497dd`: `adoptView.ts`, `livePreviewChromeHold.ts`): a press on the pencil redrawn mid-press, by the own save and by a neighbour's, Live Preview and Reading view: one click, form open once, and `data-dse-chrome-hold` neither cleared early nor left behind. G-S83 and G-S342 alone, 3 runs each.

Verdict LAND or FIX, findings by severity with file:line, numbers, what you did not verify. Put it in `gh342-r5-rereview.md` in the ledger dir; if your harness blocks that, return it inline. About 2 hours of wall clock at most.
