# gh367 r4 — fix round for your own findings

You reviewed; now you fix (the owner's rulings are in `gh367-decisions.md`, last block). Someone else reviews your changes. Work on branch `gh367` in `/home/scott/code/steelCompendium/worktrees/gh367/draw-steel-elements`, now yours to write; it is at `e55d1239`. Do not rebase. Commit per finding, no AI attribution.

1. **H1 and M1:** your `r3-fix-A.diff`, with red tests, and one new `G-S367` cell for H1 (gates, no timers): red on `e55d1239`, green after. Add an M1 cell if gates can express it without timers.
2. **M2 with L1.** Rule: an outside edit that leaves the place uncertain gets develop's behaviour, for the claim, the hand-over AND the pin. Choose the smaller of:
   (a) your fix B plus refusing the old pin that lands on the twin;
   (b) a plain test: if anything other than the bodies of card blocks changed in the note since the edits began (line structure outside the fences, or the number of blocks), no hand-over and no refused claim, and the pin comes from where develop takes it. Rule 9 (a deleted block's edit never reaches its twin) must still hold.
   Limit: about 40 source lines, and the fuzz row "a later click that goes into a wrong block" no higher than develop's. If you cannot meet both, commit 1 and stop with NEEDS_CONTEXT and what you learned.
3. **L2:** if 2 does not cover it, try it in real Obsidian once and report.
4. **The nine lines** nothing notices when broken, and the "needed but untested" ones: a test that shows why each is needed, or remove it. Re-run fuzz after removals.
5. The docs paragraph in `.repo-docs/architecture.md` and the CHANGELOG bullet must stay true.

**Proof on the final head, develop beside it:** fuzz table (same seeds, all four kinds); in real Obsidian `slowall`, `claim`, `foreign`, r1's forced reach plan (a full pass of r1's 24 layouts at 60, 150 and 500 ms), and a sample of at least 100 of r1's outside-edit pairs. Every trial where the head does worse than develop is listed and explained.

**Gates:** tsc, `tsc -p e2e`, lint, `lint:review`, jest in full, build, and lifecycle `--only=G-S367,G-S61,G-S64,G-S83,G-S342`. No full lifecycle, e2e, shots or parity: they run after the re-review.

Report: `gh367-r4-fix.md` in the ledger dir. Head sha, one line per finding with its proof, the tables, source lines added and removed, what you did not verify.
