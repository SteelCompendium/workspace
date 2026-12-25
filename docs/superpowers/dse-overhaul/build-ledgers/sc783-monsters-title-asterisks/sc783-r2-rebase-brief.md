# SC-783 round 2: rebase brief

Read `sc783-decisions.md` in this folder again (R6 and any later rulings). Everything in `sc783-r1-implementer-brief.md` still applies: the worktree, the build commands, the gates, the cleanup, the working rules and the return format. Differences:

1. SC-782 landed. Rebase `W/steel-etl` onto `origin/main` = 222024e, and the superproject onto `origin/main` = 9b52f071 (fetch first; if either has moved, use the newer sha and record it). SC-782 touches `ability_cards.go`, `ability_cards_test.go` and `CHANGELOG.md`, all of which this branch also edits. Keep both sides of any conflict; the SC-783 bullet goes at the top of `## Unreleased`.
2. Amend the superproject commit so that its pointer and its subject name the rebased steel-etl sha. Compared with its new base, the superproject may differ only in the steel-etl pointer and `CHANGELOG.md`: check with `git -C W diff --stat origin/main HEAD`. No other submodule pin may move.
3. Fix the review findings listed in the dispatch message, if any.
4. Build base (222024e) and tip again in a new scratch folder, `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r2-impl`; the round 1 builds are stale. Repeat the full data and docs comparison (expected: data identical, the same 16 places in 13 files), the search comparison, and every gate including the bench. New screenshots are needed only if the four cards look different from round 1.
5. Append a "Round 2" section to `sc783-r1-implementer-report.md` and update its summary.
