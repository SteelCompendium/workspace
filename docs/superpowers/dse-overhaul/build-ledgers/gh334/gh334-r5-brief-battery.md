# gh334 r5 — two small fixes, then the full battery

Rules: `gh334-brief-common.md`; rulings: `gh334-decisions.md`. No product code changes in this round (`src/` and the CSS stay byte-identical to `af109ecb` apart from what a rebase brings in).
0. Fold into the first commit (keep two commits):
   a. jest case (r4 LOW-1, verbatim): "Claim a hold, draw the panel, `fire('mousemove')`, then `carryOwnSaveChromeHold(makeEntry(root))` with `matches` answering false must return `false`." Show it red with `chromeHolds.delete(root)` (`src/framework/host/adoptView.ts:145`) removed, then restore that line.
   b. The #334 changelog bullet becomes exactly:
      - [FIX] **The menu panel above a card stays under the pointer after + or - in a Live Preview pane too** (#334).
        Before: while editing a note in Live Preview, if you pressed + or - and moved straight up onto the panel, it disappeared from under the pointer about half a second after the press, when the change was saved. A click on one of its buttons then went to the text behind.
        Now: the panel stays until you move the pointer off it, and its buttons work. In a popout window the panel also disappeared in Reading view and in a hover preview; it now stays there too.
   Then tsc, lint, lint:review, full jest (15997 passed / 2 skipped on `e612bbf1`).
1. `git fetch`; if `origin/develop` is past `e612bbf1`, rebase, give the new base sha, and re-run tsc, lint, lint:review and full jest first.
2. One after the other, each blocking or `nohup` plus polling its own log: full lifecycle (locked; 65/65; if only G-S61 fails as #365, rerun it alone and say so), full e2e (locked; `0 failed`, `coverage: 564/564 pairs`, 7 known-bug), full `npm run shots` (656 PNGs, no FAIL), `npm run freeze` right after (320/320), `npm run parity` last (0 gaps / 0 undeclared / 24 declared).
   Before each full run note `uptime`; above load 15 wait for it to fall rather than start.
3. A red that is not #365: rerun that test or scenario alone 3 times and report both results and the load; do not explain it away.
4. Leave the tree clean (`git status` in the plugin dir and the worktree's superproject).
Report inline: each gate's own summary line verbatim, base and head sha, log paths.
