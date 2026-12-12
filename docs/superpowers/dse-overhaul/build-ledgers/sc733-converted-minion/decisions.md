# SC-733 decisions ledger — may a summoner minion with its own max_stamina be an enemy?

Origin: split out of SC-393 (landed dse develop 5561e4c3) at close-out, 2026-12-11. SC-393 ledger (background):
docs/superpowers/dse-overhaul/build-ledgers/sc393-stamina-nan/ and .superpowers/sdd/sc393-stamina-nan/ (main checkout).

## The ask (SC-733 description, owner's recommendation = "Yes")
"Yes (recommended): a summoner minion in Enemy groups whose entry has a hand-typed `max_stamina:` counts as a converted
enemy and is tracked normally. Without that line, it is still refused. The book's conversion always sets a new Stamina,
so the line is a fair signal. Small change."

## Scott ruling 2026-12-12 (relayed verbatim by the dispatcher; applies to all In Progress tickets)
"There are still sc tickets that are marked "in progress" - can we land those?  Im not gonna lie, I dont have much energy
to look at all that text.  Can you go with the recommended approach for them unless they desperately need my attention"
Owner reading: SC-733 -> "Yes" as recommended. Code needed. Keep changes small (7.0.0 staged at 326bc19c, not released;
any landing moves the release sha).

## Baselines (dispatcher, 2026-12-12) — dse develop 326bc19c, workspace main 1627a5e5
jest 15432 passed / 2 skipped; e2e 1008/1024 ok, 0 failed, 16 known-bug, 560/560; lifecycle 63/64 (G-S112 = SC-719);
shots 656; freeze 280/280; parity 0/0/24. Full e2e/lifecycle under `/home/linuxbrew/.linuxbrew/bin/flock
/tmp/dse-full-gate.lock`; check `uptime` first. SC-725 demo-vault step before lifecycle.

## Round log
- 2026-12-12: worktree sc733-converted-minion created (dse 326bc19c, superproject c9725262). SC-733 -> Awaiting,
  Needs Review removed. r1 = implementation (fresh orchestration:implementer), brief sc733-r1-brief-impl.md.
  Review goes to a fresh orchestration:reviewer (author-independence).
- 2026-12-12: r1 DONE. dse 5e6d6994 (1 commit on 326bc19c), superproject 42f05581 (CHANGELOG only). Gates: jest 15471/1,
  lifecycle 63/64 (G-S112), e2e 1008/1024 ok 0 failed 16 known-bug 560/560, shots 656, freeze 280/280, parity 0/0/24.
  Retainer-summoner minions are summoner-minion kind -> lifted too (accepted: same book logic).
  Owner rulings on follow-ups:
  - Message "Summoner minions can't be tracked yet. To use it as an enemy, give it its own max_stamina." reads as a
    contradiction -> FOLD (r1b): "Summoner minions can't be tracked on the hero side yet. To use it as an enemy, give it
    its own max_stamina." Rerun jest + shots only (no e2e/lifecycle covers the text; reviewer runs a fresh full e2e).
  - Rejected authored max shows the same refusal as none -> DROP: the hint already says what to do; value visible in note.
  - No shot of a converted squad -> DROP: jsdom render test covers it; 7.0.0 keep-small.
- 2026-12-12: r1b DONE. dse b1e2edb6 (wording fixed), superproject unchanged 42f05581. jest 15471/1, shots 656, freeze 280/280. r2 = independent review (fresh orchestration:reviewer).
- 2026-12-12: r2 review LAND-READY at b1e2edb6. Fresh full e2e 1008/1024 ok 0 failed 16 known-bug 560/560; jest 15471/1.
  Owner rulings: LOW-1 (docs/initiative-tracker.md:225-227 "can't go under heroes" is false) FOLD; LOW-2 (docs :221-223,
  :233-235 should say a retainer's summoner minions are lifted) FOLD — docs-only, owner checks the diff, no re-review.
  INFO-1/2/3 no action.
- 2026-12-12: r1c DONE: dse 2822d4ab (docs/initiative-tracker.md only, 4+/4-; owner checked the diff; docs tests 26 passed).
  Posted short note on SC-733 (state stays Awaiting until landed). REPORTED LAND-READY: sc733-converted-minion,
  dse 2822d4ab on develop 326bc19c (3 commits), superproject 42f05581 (CHANGELOG only, dse pointer unstaged).
  Close-out after landing: landed note + Done.

## LANDED / close-out (2026-12-12)
- Landed by the dispatcher: dse develop 2822d4ab, workspace merge f9c9d17f; ledger copied (workspace c9ae5954);
  worktree removed. Owner posted landed note; SC-733 -> Done.
