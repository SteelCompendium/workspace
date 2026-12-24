# SC-760 round 2: review fixes and rebase

Same worktree, rules, footguns and return contract as sc760-brief-r1.md in this folder (LEDGER). Read LEDGER/decisions.md first;
"Review r1" there is what this round does. Scratch: /tmp/claude-1000/s/281410877227/scratchpad/sc760-impl-r2/.

1. Rebase first. steel-etl onto origin/main 9d8e18d (SC-759, output writer only; it touches neither the book nor
   docs/linking-guide.md). Superproject onto origin/main eff629f7; expect a conflict at the top of CHANGELOG.md
   `## Unreleased`: keep all bullets, ours first. If an origin/main is newer than these shas, take the newer one and say so.
   `git -C <path> rebase origin/main`, no push. The superproject shows ` M steel-etl` (pointer): if that blocks the rebase use
   `--autostash`, and check afterwards that W/steel-etl is still on our branch and HEAD. Do not commit the pointer.
2. LEDGER/sc760-changes.tsv is regenerated: 283 rows, 268 REMOVE and 15 re-pointed, line and link numbers against the BASE book
   (= the book at origin/main). Produce the new book by applying all 283 rows to the base book with your round-1 script, then
   commit the difference to the current book as a new commit, no amend. Expected difference to round 1: 30 more links removed,
   2 re-pointed (135 Artisan, 473 Sage, now rule.general/follower-types), 1 restored (2668 "Prone").
3. Re-prove R6 against the book at origin/main: 268 fewer links (17,730 left), 15 with a new code, all resolving.
4. Docs, new commits: linking-guide section "Rules, complications, titles, careers, kits and perks": add "classes" to the
   heading and first sentence. W/docs/scc-log.md: counts 268 and 15, the follower-types target added, the heading reference
   updated, "four groups of targets" made true. W/CHANGELOG.md bullet: check it is still true.
5. All gates on the rebased branch: build, vet, test, gen --all (0 WARN), site. Compare the output of origin/main with ours:
   registry (3,109) and file sets identical, only links differ. The absolute file count changes with SC-759; report it.
6. Report to LEDGER/sc760-impl-r2-report.md. Also paste the final list of commits on both branches over origin/main.
