# gh251 r5 — final rebase and gates (replaces every earlier message about bases and gate order)

Common rules: `gh251-brief-common.md`. Code is reviewed and approved: change no code.

1. Your script `gates-gh251r3b.sh` (gate folder `gates-ceb80e08`) is still running e2e, or a later gate, on `47eeb32b`. Stop it: only your own PIDs, script first, then its children, each checked by `/proc/<pid>/cwd` or parentage. No pkill. Confirm nothing of yours is left and the lock is not held by you. Lifecycle parts 1-7 on `47eeb32b` are done and carry; the rest does not.
2. `.repo-docs/integration.md`, "What a refresh re-applies": the montage and the initiative tracker keep a window of theirs open and do not rebuild only WHEN THE EDIT LEFT THE MODEL UNCHANGED; an edit that changes the model closes the window and rebuilds the card. Reword, commit as `docs: ... (#251)`.
3. Fetch, rebase onto `origin/develop`, expected `bb88d9b0`. Another sha: stop and report. We do not touch CHANGELOG.md, so every entry there stays develop's. `git range-diff ceb80e08..<head before rebase> bb88d9b0..HEAD`: every commit `=`; keep the output.
4. On that head, fresh gate folder, record the sha before and after: tsc, lint, lint:review, jest, build (sha256 of main.js and styles.css), full e2e (lock), shots (private HOME with the 1.15.1 asar), freeze, parity, and `npm run obsidian-lifecycle -- --only=G-S10,G-S11,G-S12,G-S33,G-S40,G-S45` (lock).
   Expected: jest 15936 + 22 = 15958 passed / 2 skipped; e2e 1036/1043 ok, 0 failed, 7 known-bug, 564/564; lifecycle 6/6; freeze 320/320; parity 0 / 0 / 24.
5. `git status` clean, HEAD unchanged. Write `gh251-r3-fix.md` (r3 + r5: summary, what changed, mutants, table of gate / sha / exact line / log path). Then finish. Do not rebase again, whatever develop does.

Progress line per gate in `gh251-r3-progress.md`.
