# SC-740 decisions ledger

Repo: draw-steel-elements only. Worktree: /home/scott/code/steelCompendium/worktrees/sc740-roll-two-trailing-numbers
Branch: sc740-roll-two-trailing-numbers. Base: dse develop 76b5d63a (2026-12-24).

## Ticket text (verbatim)
"A roll line like "Power Roll + Reason + 2 + 1" adds only the 1, and "Power Roll + Reason - 1" ignores the -1. Found while reviewing
PR #305 (which made a single trailing "+ 2" count). It predates #305. No compendium roll line uses these shapes; it affects
hand-written lines only. Code: `src/framework/roll/parse.ts`."

## Session note from Scott (2026-12-24, via dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy, tag, release or publish.

## Findings (owner, 2026-12-24)
- Consumers of `parseRollExpression`: src/elements/feature/rollController.ts:70,146 and src/elements/roll/model.ts:52,67,71,75.
- model.ts:80 builds the shown text for a flat roll as `+${bonus}`. Once a bonus can be negative it would show "1d6+-2".
- engine.ts already adds a negative flatBonus correctly and its breakdown uses a `signed()` helper.
- Books and fixtures: the only numbered shapes are "Power Roll + N" and "2d10 + 2". Neither changes.

## Owner rulings (2026-12-24)
- R1 `flatBonus` is the sum of every signed number in the unbroken run at the END of the line. "+ 2 + 1" is 3, "- 1" is -1, "+ 2 - 1" is 1.
- R2 A number that is not in that end run stays ignored: "Power Roll + 2 + Agility" has no bonus. (Existing tested rule from #305, unchanged.)
- R3 Minus is accepted as hyphen "-", minus sign U+2212 and en dash U+2013 (what phones, macOS and copied text put there). "+ -1" is -1.
- R4 A flat roll with a negative bonus shows "1d6-2", never "1d6+-2".
- R5 No other behaviour change: a single "+ N" gives exactly what it gives today, and no number at the end leaves `flatBonus` absent.
- R6 No stylesheet or shots-fixture change, so shots, freeze and parity carry. tsc, lint, lint:review, jest, build, full lifecycle and full e2e
  are run.

## Base moved (dispatcher, 2026-12-24)
#266 landed: dse develop 76b5d63a -> 480d0381 (sidebar pin code plus jest and e2e tests). "Rebase onto 480d0381 before reporting land-ready."
New baselines at 480d0381: jest 15886 passed / 2 skipped (346 suites + 1 skipped), e2e 1031/1038 ok, 0 failed, 7 known-bug,
coverage 564/564, lifecycle 65/65.
- R7 Rebase before the full lifecycle and e2e runs, so those runs count for the landing head. If one already ran on the old base, it is rerun.

## State after the usage-limit stop (owner, 2026-12-24 13:42)
Implementer was cut off after rebasing onto 480d0381 (head f929f76c, 3 commits, tree clean) and running the static gates there.
Full lifecycle and full e2e have NOT run at f929f76c. The earlier lifecycle parts 1-3 were on the old base and do not count.
- R8 The review runs in parallel with the lifecycle and e2e runs, in the reviewer's own clone, so mutations cannot disturb those runs.

## Review r1 (2026-12-24) at f929f76c: APPROVE, no HIGH or MEDIUM, 4 LOW, 3 nits (returned inline; no report file)
3,706 distinct roll values compared, old parser against new: no existing content changes. 200,000 generated lines match an independent sum.
16 mutants, 13 killed; the 3 survivors are L1 and L2. tsc, lint, lint:review clean; jest 15891 / 4 skipped in a clone (2 extra skips: no token map there).
Rulings:
- L1 (no test that a flat roll without a bonus shows plain "1d6"): FOLD the tests.
- L2 (no ability-card test with a negative net bonus, the ticket's own example): FOLD the test.
- L3 (changelog mentions `ds-roll`, which is behind the Experimental switch): FOLD. Drop both `ds-roll` mentions; the plugin's AGENTS.md says
  the changelog describes only the shipped set (SC-407).
- L4 (a glued hyphen now subtracts: "Agility test 12-16" gives -16, "level-1 + 2" gives 1): ACCEPT. "Reason-1" must work, no known roll line has
  such a shape, and the result card shows the number. This is a known exception to R5.
- N1 (quadratic on thousands of terms): DROP, 5,000 terms take 0.56 s. N2 ("- -1" is -1): DROP. N3 (squash the type fix): DROP.
- R9 The fix round is tests and changelog only. main.js must stay byte-identical, so lifecycle and e2e from f929f76c carry.

## Base moved again (dispatcher, 2026-12-24)
SC-745 landed: dse develop 480d0381 -> 1ca93051 (11 Markdown files under .repo-docs/ and AGENTS.md, no code, bundle identical). "Rebase onto 1ca93051
before reporting land-ready; the gate numbers at 480d0381 still apply."
- R10 The rebase happens in the fix round, after lifecycle and e2e finish at f929f76c. Those runs carry if main.js and styles.css are byte-identical.

## Base moved a third time (dispatcher, 2026-12-24 14:51)
#339 landed: dse develop 1ca93051 -> ceb80e08 (migration report links; src/data/CompendiumMigration.ts, CompendiumMigrationModal.ts, main.ts, tests,
docs). "Rebase onto ceb80e08 before reporting land-ready." This changes main.js. New baselines at ceb80e08: jest 15913 passed / 2 skipped
(347 suites + 1 skipped), e2e 1031/1038 ok, 0 failed, 7 known-bug, 564/564, lifecycle 65.
At f929f76c lifecycle parts 1-5 passed (21, 16, 9, 4, 7; 0 failed); parts 6-7 and e2e had not started.
- R11 (replaces R10, and the carry in R9) Stop the f929f76c run, which is only waiting for the lock. Rebase onto ceb80e08, make the L1-L3 fixes, then run every gate once at
  the final head.

## Round 2 (2026-12-24): head 24f96596 on ceb80e08, all gates run at that head
tsc clean, lint 0/1, lint:review 0/42, jest 15923 / 2 skipped (15913 + 10), build clean, lifecycle 65/65, e2e 1031/1038, 0 failed, 7 known-bug, 564/564.
Follow-up rulings:
- The released #305 changelog entry names `ds-roll`: DROP, released text stays as it is.
- rollBar.ts prints negatives with U+2212, the result card with a hyphen: DROP, cosmetic and older than this change.

## Re-review (2026-12-24): APPROVE at 24f96596, no new findings; the three surviving mutants are now killed.
LAND-READY: draw-steel-elements 24f96596 (4 commits on ceb80e08). Superproject: no commit of its own, dse pointer left unstaged. No v2 change.
