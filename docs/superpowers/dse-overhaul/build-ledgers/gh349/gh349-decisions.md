# gh349 ledger

Issue: SteelCompendium/draw-steel-elements#349, "A full local npm run shots fails HOST COPY DRIFTED once a newer Obsidian is installed on the machine". No comments, no Scott ruling (2026-12-25).

## Issue text (verbatim)
> A full `npm run shots` compares the harness's copy of Obsidian's button CSS with the newest Obsidian installed on the machine. On a machine that has picked up Obsidian 1.16.2, the run exits 1 with `HOST COPY DRIFTED`, on any branch.
>
> CI is not affected: it uses the pinned Obsidian.
>
> Seen 2026-12-23 while reviewing #343, #344 and #345 (run on their combined tree; develop itself was not run, but no PR touches that comparison).
>
> Options: compare against the pinned Obsidian version that CI and the lifecycle gate use, not the newest installed one; or refresh the host copy and bump the pin.
>
> Until then, a local full shots run on such a machine fails for a reason unrelated to the change under test, and the checks that come after the comparison do not run.

## Facts (owner, 2026-12-25)
- Base develop `2ed07425`. Worktree `/home/scott/code/steelCompendium/worktrees/gh349`, branch `gh349`.
- 1.15.1 against 1.16.2, the six button-reaching rules: ONE difference, the base `button` rule gained `-webkit-user-select: none` before `user-select: none`. Token definitions the same. 18 excluded rules became 19, 0 unaccounted. Nothing a button shows changes.
- 1.16.x is Insiders only: no public download. CI can only have 1.15.1.
- `~/.config/obsidian/` holds 1.15.1 and 1.16.2; `~/.cache/dse-e2e-obsidian/obsidian-app/` holds 1.14.4 and 1.15.1.

## Decisions (ticket-owner, Scott away; veto points)
- D1. Option 1: compare with the pinned version, `LIFECYCLE_OBSIDIAN.app` (1.15.1), the one CI and the lifecycle gate use. Option 2 rejected: 1.16.2 cannot be downloaded in CI, so a refreshed copy turns `shots-freeze` red, and the next Obsidian update breaks local runs again.
- D2. Where the pinned asar is looked for: `~/.config/obsidian/obsidian-<pin>.asar`, then the lifecycle/e2e cache (`$OBSIDIAN_CACHE`, default `${XDG_CACHE_HOME:-~/.cache}/dse-e2e-obsidian`, `obsidian-app/obsidian-<pin>.asar`). An unreadable first one falls through to the second. No new download in `shots`. Neither present: PARTIAL as today (passes; fails under strict), and the message names the fetch command.
- D3. The early warning is kept: when a NEWER Obsidian is installed and differs from the copy, `shots` prints a notice naming the differences and goes on, exit code unchanged. Same idea as the existing `OBSIDIAN APP.CSS PIN DRIFT` line.
- D4. A difference against the PINNED version still exits 1 with `HOST COPY DRIFTED`.
- D5. The host copy, `styles-source.css`, frozen shots and the baseline do not change. No CHANGELOG entry (harness only).

## Log
- 2026-12-25: worktree cut, r1 implementer dispatched.
- 2026-12-25: r1 DONE at `10673630` on `2ed07425`. Strict shots with the ordinary HOME: base exit 1 DRIFTED, branch exit 0 OK. jest 16435/1 (+14), freeze 320/320, parity 0/0/24, build hashes unchanged. Owner read the diff: matches D1 to D5.
- Ruling on r1 follow-ups: FOLD both. **D5 amended:** the three `styles-source.css` comments this change makes false (about 16443, 17682, 17790) are corrected, comments only, `styles.css` sha256 must stay `663a73e9…`; and the stale `obsidian-lifecycle.mjs` comment near 8484.
- 2026-12-25: r1b DONE at `f0f847e3` (comments only, built hashes unchanged, jest 16435/1). r2 review dispatched. Full e2e and lifecycle (r3) follow on the approved head.
- 2026-12-25: r2 review of `f0f847e3`: APPROVE, 0 HIGH/MEDIUM, 3 LOW. Full strict shots, freeze, jest, tsc, lint green there.
- Rulings: L1 (missing test for the selector and at-rule comparison) FIX with the reviewer's test. L2 (three stale "floor" wordings) FIX. L3 (empty `OBSIDIAN_CACHE` / `XDG_CACHE_HOME` counts as set) FIX with `||`, lifecycle gets it too. Reviewer follow-up (stale e2e comment, `chrome-live-preview.e2e.ts:5`) FOLD. Remaining surviving mutants: DROP, minor or untested on base too.
- r3 = fix round (implementer) + scoped re-review (r2 reviewer) ; r4 = every gate on the final head (chore).
- 2026-12-25: r3 DONE at `ea499ce8`; owner read the diff. Scoped re-review and r4 gates dispatched on it.
- 2026-12-25: scoped re-review of `ea499ce8`: APPROVE, two new LOW. Rulings: L4 (`e2e/run.mjs:464` keeps its own `??` copy, so an empty variable now sends e2e and lifecycle to different folders) FIX: use the shared `obsidianCacheDir()`, one expression for all three. L5 (stale comment `obsidian-lifecycle.mjs:229`) FIX. Both before the gates: r4 gate worker stopped while still waiting for the lock (nothing had run), to be redone on the new head.
- 2026-12-25: r3b DONE at `c94b78ec`; owner read the diff. Delta check (r2 reviewer) and r4 gates (fresh chore worker) dispatched on it.
- 2026-12-25: delta `ea499ce8..c94b78ec` APPROVE, no findings. Waiting on r4 gates.
- 2026-12-25, dispatcher relay: develop moved to `9e399530` (#324: lifecycle harness, its jest tests, docs; built files identical). Base numbers (from the #324 owner): jest 16441 / 2 without the shots cache (16442 / 1 with it), e2e 1049/1056 0 failed 7 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. r4 gate worker stopped, branch rebased without conflicts: head `f2053588`, range-diff 3 of 4 identical, the first differs in import context only. r4 gates redispatched on `f2053588`, jest expected 16458 / 1.
- 2026-12-25, dispatcher relay: develop moved to `a1e7fc3b` (#371, negotiation parser removed; main.js now `15375c81…`, styles.css unchanged). Base numbers (from the #371 owner): jest 16439 / 2 fresh (16440 / 1 with the shots cache), the rest as before. r4 gate worker stopped, branch rebased without conflicts: head `d7174a0a`, range-diff 4 of 4 identical. r4 gates redispatched, jest expected 16456 / 1.
- 2026-12-25, dispatcher relay: develop moved to `53d5ae53` (#372, montage folded line; main.js now `64c6bf87…`, styles.css unchanged). Base numbers (from the #372 owner): jest 16450 / 2 fresh (16451 / 1 with the shots cache), e2e 1050/1057, the rest as before. r4 gate worker stopped, branch rebased without conflicts: head `ee569d82`, range-diff 4 of 4 identical. r4 gates redispatched, jest expected 16467 / 1.
- **LAND-READY 2026-12-26: branch `gh349`, head `ee569d82504a1ee17501c23d69d16dd1451b9657` on develop `53d5ae53`, 4 commits, fast-forward, not pushed.** Every gate once on that head, all green (owner checked the logs): jest 16467/1, e2e 1050/1057 0 failed 564/564, lifecycle 66/66, shots 656 strict OK with the ordinary HOME, freeze 320/320, parity 0/0/24; main.js and styles.css = develop's.
- After landing (owner): re-check the sha in gh349-closing-comment.md, post it, close #349, remove `in progress`. dse-verify paste: gh349-dse-verify-paste.md.
- 2026-12-26: LANDED, dse `ee569d82`, workspace merge `ded36b26`, dse-verify `321aa9be`. Closing comment posted, #349 closed, `in progress` removed. Plugin CI run 51912552357 watched by the dispatcher.
