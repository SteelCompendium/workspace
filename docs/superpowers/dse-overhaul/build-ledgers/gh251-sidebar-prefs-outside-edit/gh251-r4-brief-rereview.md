# gh251 r4 — scoped re-review of the r3 delta

Common rules: `gh251-brief-common.md`. Ledger: `gh251-decisions.md`. Read `gh251-r2-review.md` (findings) and `gh251-r3-fix.md` (what was done), all in this dir. You wrote none of this code, and the F1 fix is based on the r2 reviewer's own patch, so judge that design fresh.

Base is now `ceb80e08` (see the ledger). Scope: the rebase plus the r3 commits only, not a second full review.
1. `git range-diff 76b5d63a..4b91cae2 origin/develop..<head>`: the four r1 commits carried unchanged, apart from `integration.md`; #266's text still there.
2. The finisher: is the chrome rebuilt exactly once when a collapse key changed, never when none did (count the rebuilds), for a view that rebuilds itself, one that returns early (montage, initiative with a window open), one with `onUpdate`, and one whose child re-renders the root? What if the block is deleted or the panel removed while `refreshFromOutside` is awaiting, or `refreshFromOutside` / the finisher throws? Two quick outside edits with a window open?
3. With the window open, folded and saved: the save lands, the outside line stays, nothing is written twice, keyboard focus stays in the window.
4. Revert F1 and re-create mutants M5, M8, M9, M18 yourself: each must be red.
5. Run the new `SIDE-OE13..OE17` in real Obsidian and the full jest, tsc, lint. Check that the r3 gate logs name the head commit and that their summary lines match the report; re-run full e2e only if they do not hold up.

Probes in your own scratch clone; the branch stays as it is. Report `gh251-r4-rereview.md` in this dir: verdict LAND or FIX in the first line, at most 10 lines of summary, then findings by severity with file:line, scenario and fix.
