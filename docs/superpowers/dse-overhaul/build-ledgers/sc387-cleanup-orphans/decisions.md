# SC-387 — Cleanup the orphans — decisions ledger

Owner: ticket-owner (Opus 5.5), dispatcher session e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: /home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans (dse branch `sc387-cleanup-orphans` @ 44bab481 = develop).
Base at start: dse origin/develop 44bab481, workspace origin/main a9bc0105.

## Standing requirement (ticket description, Scott, verbatim)

> There were a ton of agents spun up to get this work done and I worry that some work got fully (or partially) implemented, but remains out on a worktree.  Goal of this ticket is to look at all the worktrees and branches of the DSE plugin and make sure they are all merged in or intentionally left unmerged.
>
> THIS WORK SHOULD NOT BE DONE UNTIL WE ARE JUST ABOUT READY TO RELEASE 7.0.0

Context (2026-11-27): 7.0.0-rc.3 is out (BRAT); Scott asked this session to work through the DSE 7.0.0 tickets two at a time, and the dispatcher queued SC-387.

## Rulings

- 2026-12-10 (Scott, via dispatcher relay, verbatim): "sc-387: go with recommended for each"
  - Applied to the r1 ask: (1) push wip/ backups of SC-471/663/667/691 — YES; (5) remove the 7 finished-ticket worktrees + stale merged local dse branches, recording shas first — YES; (2)/(3) SC-471/SC-667 had no recommendation — settled by the next ruling (deferred); (4) SC-663 no ask; (6) old GitHub branches linked-compendium / schema-update — I stated "no preference", so no ruling: KEEP (non-destructive default), say so in the closing comment.
- 2026-12-10 (Scott, via dispatcher relay, verbatim): "The deferred tickets will be worked on after 7.0.0 - do not delete them"
  - Dispatcher gloss: applies to SC-367, 368, 471, 486, 571, 604, 663, 667. Keep their worktrees and branches.
- 2026-12-10 dispatcher: owners stay on Opus 5.5 (footer --model opus-5.5). Removals and pushes are dispatcher landing steps; owner supplies the exact ordered command list with verification. Current: dse develop 545a4804, workspace main a8e7976d.

## Owner decisions

- 2026-11-27: Round 1 is a READ-ONLY inventory, split in two scoped surveys (R1a = the workspace worktrees under ../worktrees/; R1b = main-checkout dse local branches, origin remote branches, dse-internal git worktrees, stashes). Nothing is deleted, landed, or pruned until Scott rules on the inventory.
- Worktrees belonging to live tickets are classed ACTIVE and left alone: sc441 (in flight), sc691 (parked on Scott), sc538 / sc393 (Needs Review on Scott), sc387 (this one).

## Rounds

- r1a (reviewer, worktree survey): done 2026-11-27. Report sc387-r1a-worktrees.md. LANDED 6, EMPTY 6, ACTIVE 4, ORPHAN-WORK 3 (SC-471 d7c3ad56, SC-663 0fe92037, SC-667 f8f54362). Copies under refs/sc387/<wt>/* in the sc387 dse clone.
- r1b (reviewer, branch survey): done 2026-11-27. Report sc387-r1b-branches.md. 83/83 main-checkout local branches LANDED (test 1); origin 28 LANDED, gh-pages excluded, 2 ORPHAN-WORK (origin/linked-compendium 01761516, origin/schema-update b1b35b9b; both Scott-authored, pre-agent, replaced on develop). 0 stashes, 0 unreachable reflog work. hotfix/6.0.2 = origin/main = e38d4de4, all on develop.

## Owner findings (2026-11-27)

- Tracker states: SC-471 Awaiting (stale — parked since 10-23, nobody working); SC-663 In Progress + Needs Review (on Scott); SC-667 Awaiting (stale — r3 reviewer left nested worktrees sc667-r3-rev-q5z8/{base,head} but no report). All three carry `Deferred from 7.0.0`. EMPTY parked: SC-367/368/486/571/653 all In Progress + Needs Review. LANDED leftovers: SC-191/201/277/300 Done.
- SC-471 blocker (its ledger 2026-10-23 + HANDOFF:101): Scott must clear the reviewer leftover himself (refused at a permission prompt; never via another agent): untracked worktrees/sc471-sidebar-hotkey-fence/draw-steel-elements/test/dom/framework/zzSc471RevProbeQ8z.test.ts (still present, verified) + 3 prunable nested worktree registrations (dirs already gone; `git worktree prune` in that clone). r7 brief pre-written: .superpowers/sdd/sc471-sidebar-hotkey-fence/sc471-brief-impl-r7.md.
- Superproject REBASE_HEAD (sc667) / AUTO_MERGE (sc471) under .git/worktrees/ are stale files; `git status` shows no operation in progress.
- Posted consolidated ask r1 to Scott (6 items) — awaiting rulings.
- 2026-12-10: Command list written for the dispatcher: sc387-cleanup-commands.md (+ sc387-archive.sh, sc387-prune-local-branches.sh; both `bash -n` clean; prune dry run = 81 candidates, 0 unmerged). Re-verified live shas: SC-471 d7c3ad56 / super 2dc6d8b6, SC-663 0fe92037, SC-667 f8f54362 / super 3ae5a601, SC-691 34308f70. sc201-finish and sc-300 have only v2 initialised. No wip/* branches existed on either origin before. Ticket -> Awaiting (Needs Review removed). Closing comment after the dispatcher reports the steps done.
- 2026-12-10: Dispatcher ran all 8 steps; owner spot-checked (6 wip/* shas on origin, 6 archive refs, dse local = develop+main, worktree list). SC-691 live tip had moved to af9e6196; only surveyed 34308f70 backed up (its owner lands normally). Closing comment posted; SC-387 Done.
