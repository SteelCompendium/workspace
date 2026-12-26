# gh324 r2 — judge a trial before it cleans up

Read the new lines at the end of `gh324-decisions.md` (ruling on your concern, D1a). Same worktree, on top of `f9aae276`.

1. In G-S83, S87, S91, S92, S96, S99, S115 and S340: the code that turns a trial's record into `bad.push(...)` / `problems.push(...)` runs inside the trial, on the finished record, just before the trial's cleanup. Suggested: the trial takes a `judge(record)` callback, called right before its `return`, inside the `try`; the call site passes the existing judging code unchanged. Conditions, texts, their order in the final message, the retry in G-S91 and the `outcomes` lines stay the same. No new CDP call and no new sleep. A field that the record gets only after the cleanup (if there is one) stays judged after it: say which.
2. A judge that throws must behave as the same throw did at the call site (which cell reports it, does the scenario go on to the next cell).
3. Audit ALL 66 scenarios, not only these eight: for every failure site, does a cleanup (a reset, a leaf closed, another note opened, a modal closed, a plugin toggle) run between the state being wrong and the check? Fix the ones that need only a move like the above. Checks made after cleanup by nature (Notices, page errors, "the note is unchanged at the end") stay. Report a table of what is left and why.
4. Prove it: G-S83 form lp (your case 6), G-S115, G-S96 and one more of your choice, each with one judged value broken. Look at the PNGs; replace `gh324-6-after-2.png`, add the others as `gh324-7..9-after.png`.
5. A mechanical check that no condition or text changed: compare the multiset of all `push(` / `expect(` / `fail(` argument texts with develop's; list every difference.
6. Correct the docs and comments that state the limit you documented, as far as it no longer exists.
7. Gates on the final commit: tsc, lint, `lint:review`, jest, `--check-parts`, build + the two sha256, full lifecycle under the lock (all 66). Rebase onto `origin/develop` `2ed07425` BEFORE these gates (see the common brief for the new expected numbers). Because the base changed, run the full e2e once too, under the lock, after the lifecycle.

Report `gh324-r2-implement.md`, same rules as r1.
