# GH #360 - decisions ledger (rival statblocks labelled "Summon")

Issue: https://github.com/SteelCompendium/draw-steel-elements/issues/360 (written by Scott; no comments as of 2026-12-24)
Worktree: /home/scott/code/steelCompendium/worktrees/gh360 (branch gh360) - base dse origin/develop 484c31e4

## Scott's spec (issue body, verbatim)
- "**Fix:** remove the `rival` test. The Rival Summoner's minions have `summoner` in their code, so they still get "Summon"."
- "The unit test in `test/unit/model/statblockHeader.test.ts` that expects "Summon" for a rival needs to change too, ideally to real codes"
- "Test `summoner` first, so they get "Summon". The Devil Detective itself stays "Retainer"."
- "The Elementalist's Source of Earth (`mcdm.heroes.v1/monster.summon.elementalist.statblock/source-of-earth`) is labelled "Monster" and should be "Summon". Its code has `monster.summon.` but not `summoner`."

## Owner calls (Scott unavailable, 2026-12-24)
- D1 Mirror the site's landed fix exactly (steel-etl c5b4cd08, SC-771): companion -> (summoner | `monster.summon.`) -> retainer -> Monster.
  Checked against every statblock type path in steel-etl/classification.json: only rivals, the 3 Devil Detective
  summons and Source of Earth change label.
- D2 Unit tests use real registry codes, not the invented ones in the file today.
- D3 No shots fixture has a rival / retainer-summoner / monster.summon scc and no stylesheet changes, so shots, freeze and
  parity are not run locally (reviewer verifies the premise); CI runs them.
- D4 Lifecycle and e2e are run by the owner's own background script under the shared gate lock.

## Rounds
- r1 implement: dbe058d8 on 484c31e4. tsc/lint/review clean, jest 15963/2, styles.css unchanged (9209e985...). Red first: 4 cases.
- r2 review (independent, returned inline): LAND. 0 critical/high/medium, 1 low, 3 info. Old vs new over 527 real statblock codes: 36
  labels change (32 rivals -> Monster; gorrre, razor, violent and source-of-earth -> Summon). Matches the site's Go function on all
  3,097 registry codes. 7 mutants, all killed. Full jest green in its own copy.
  - LOW-1 commit subject says "three kinds of summon" (it is two): FIX by amending the message after the gates (tree unchanged).
  - INFO-1 D3 wording: visual-harness/entry.ts:2162 does have a rival-summoner-minion scc, but it is "Summon" before and after. Noted.
  - INFO-2 visual-harness/entry.ts:2157 uses a code that is not in the registry (gorrre under summoner.fey): DROP, label unaffected, harness only.
  - INFO-3 main checkout demo-vault dirt: expected (adapter section 5). DROP.
- r3: message-only amend dbe058d8 -> 9117187e (identical tree). Gates at dbe058d8, no reruns: lifecycle 65/65 (21 16 9 4 7 4 4), e2e 1038/1045 ok,
  0 failed, 7 known-bug, 564/564 pairs. main.js c449991e..., styles.css 9209e985... (unchanged). develop still 484c31e4. LAND-READY.
