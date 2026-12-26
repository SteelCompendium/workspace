# gh367 r5 — scoped re-review of the fix round

Read `gh367-brief-common.md`, the ledger, `gh367-r3-review.md` (findings) and `gh367-r4-fix.md`. Review ONLY the delta `e55d1239..<head>` (sha in your dispatch message) and what it touches. You wrote none of it. Own checkout, read-only on the branch.

1. H1, M1, M2, L1: does each fix close its finding for the reason given, in real Obsidian, and not only for the trial that showed it? Vary it: which twin is above, 2 / 3 / 4 blocks, one callout, embed, Live Preview, saves of 400 to 1000 ms.
2. What did the fixes break? A rightful `claim` now refused (focus, an open window, a draft lost); clicks lost that `e55d1239` kept.
3. D2 with fresh eyes: fuzz with seeds r3 and r4 did not use, develop beside it. Any write into a wrong block, or over an outside edit, that develop does not make: HIGH.
4. Removed lines: was any of them needed? Pick the three riskiest and try to show a case.
5. New tests: each red without its fix.
6. The CHANGELOG bullet, the docs paragraph, and `gh367-closing-comment.md` in the ledger dir: is every sentence true of this head?

jest in full once; no full lifecycle, e2e, shots or parity.
Report: `gh367-r5-rereview.md` in the ledger dir. Verdict LAND or FIX, findings by severity with file:line and a run scenario, numbers, what you did not verify.

## Added after r4 (delta `e55d1239..c2be4421`)
- r4 replaced text diffing by a place rule (`placeIn`, `isSamePlace`). Attack the rule itself: an outside edit that keeps the outline but changes which block is which (swap of two blocks of one language with equal spacing, inside one callout or between two; a body retyped to the twin's; nested fences; a fence that never closes; blocks in lists; frontmatter; CRLF), always with a click during a slow save. Oracle: never worse than develop.
- r4 report section 4 names the lines it had wrongly dropped, and says jsdom misses such faults: use real Obsidian with held saves for them.
- `takenFrom` links a host to the one before it: can a chain grow in a long session, or be followed after it should have ended?
- `leaving` is no longer cleared at unload, and `continueFrom` no longer resets `replacedBodies`: check both.
- Another worker is rebasing branch `gh367` and running the battery meanwhile. Review the sha, not the branch, and do not touch that worktree.
- Rerun the unforced clicks at normal speed (r3's plan `unf`), and r3's cost table for 50 identical counters in one callout.
