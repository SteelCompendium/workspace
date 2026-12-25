# gh366 r6 — last scoped review, the r5 delta only

You reviewed `ab87d7ce` in r2 and wrote neither this delta nor r4's prototype for it. Read the end of `gh366-decisions.md` (r3a to r5), `gh366-r5-brief-fixes.md` and `gh366-r5-fixes.md`. Review only pre-squash `93b00453` to the r5 head (shas in the r5 report). Leave the worktree unchanged; use your scratch clone.

1. M1: a state written by 7.0.7 never hands a user's file to Sync while an old path of that page still exists; a page 7.0.7 really moved is still adopted (interrupted 7.0.7 run included). Every function that creates, resets or saves a state keeps the old / new marker right.
2. L1, L2, L3 done, each new guard killed by a mutation. L1 cannot hide a failed MANIFEST write.
3. No new way to lose a user's file, and no new way to freeze a moved page: rerun r4's upgrade cases, its exhaustive probe (window of 5) and the fuzz with new seeds.
4. Looking up old paths for every claim costs little with about 2,000 claims (measure).
5. The squash changed no file; two commits, each passes tsc; no attribution trailers; messages, comments, docs and both CHANGELOG entries describe the final behaviour.

Run tsc, lint, jest. No full e2e or lifecycle. Final text: LAND or FIX, findings with file:line, numbers, what you did not verify, artifact paths (evidence in `gh366-r6-evidence/`).
