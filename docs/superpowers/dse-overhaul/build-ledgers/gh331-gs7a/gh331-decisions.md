# gh331-gs7a — decisions ledger (GitHub issue SteelCompendium/draw-steel-elements #331)

Owner: ticket-owner (Fable). Worktree `/home/scott/code/steelCompendium/worktrees/gh331-gs7a`, plugin clone
`.../gh331-gs7a/draw-steel-elements`, branch `gh331-gs7a`, cut at develop `5eca7d82`. Tracker for this effort is the
GITHUB issue #331 (not Linear); only the owner comments there (`gh issue comment`), with no AI attribution.

## Rulings (verbatim, dated)

### 2026-12-20 — the task as given to the owner (from the dispatcher; Scott's words relayed)

> Goal: find the actual cause of the red with evidence, fix it, and show the fix holds on GitHub runners. First decide
> what it is: a harness race (the scenario acts before the app is in the state it assumes), runner timing, or a real
> product race a user could hit. If it is a product bug, fix the product and keep the scenario honest. Never get green
> by weakening an assertion, adding a blanket retry, or lengthening a sleep without showing what the wait is for; wait
> on a state, as the repo's e2e rules require.

> Proof standard: since it does not reproduce locally, prove on GitHub. Use a throwaway probe branch on origin with the
> lifecycle jobs restored (revert 26f9e1fa on the probe branch only) and run the affected part enough times to be
> meaningful against a base rate of roughly 1 red in 14 runs for this scenario (say so numerically: runs, reds, and what
> that does and does not show). If you can make it fail on demand (injected delay, CPU throttle, a forced ordering) and
> then pass with the fix, that is stronger than counting green runs; try for it. Delete probe branches when done.

> Constraints:
> - develop is at 5eca7d82 or later (fetch). Lifecycle runs on a pinned public Obsidian 1.15.1 by default now. Work only
>   in an isolated worktree (`just wt-new <name>` via devbox); never edit the shared main checkout.
> - The lifecycle harness takes a host lock; other agents are running it on this machine too, so runs queue. Never kill
>   processes by broad pattern (no `pkill -f jest` or similar): only pids you started.
> - A patch release is being cut from develop during your work. Do not touch CHANGELOG.md version headings,
>   manifest.json, versions.json or package.json version; never create a tag or release; do not change repository
>   settings; do not re-add the lifecycle jobs to plugin-ci.yml on develop (that is #333, after all four are fixed).
> - No Claude/AI attribution or co-author trailers in commits, PR text or issue comments.
> - You may land on develop (land-stack flow) once independently reviewed and proven; post the outcome on #331 and
>   close it if fixed. Docs are part of done (dse-verify skill, handoff), in the repo, nothing in machine-local memory.

> Three other agents own those three [#254 G-S61, #237 G-S115 cell (g), #332 G-S83 `form lp`], working at the same time
> as you, each in its own worktree; all four of you edit the same large file (visual-harness/obsidian-lifecycle.mjs),
> so keep your diff confined to your scenario and its helpers, rebase before landing, and do not refactor shared
> helpers unless your fix needs it (if it does, say so in your report).

## What is known at the start (from #331 and the gh323 ledger, `gh323-r10-runner-reds.md`)

- Red: `G-S7a FAIL: no Increase button on counter #1`, first scenario of part 1, 3.2 s and 6.0 s after `start:`;
  PR #326 run 50561713181 attempts 6 and 8, Obsidian 1.15.1 / Chrome 150, ubuntu-24.04. Part 1 on runners: 27 green, 2 red.
- Green G-S7a takes 4.4-4.5 s on runners. The click is at about 3.0 s on the normal schedule.
- The attempt-8 FAIL screenshot shows `twins` in Reading view, both counters drawn with + buttons, both values 5 (owner
  looked at it). NOTE (owner): that screenshot is a `Page.captureScreenshot`, which itself forces a frame, so it does not
  show that the buttons would have appeared without it.
- Not reproduced locally: 0/30 (quiet, one CPU, one CPU + 3 busy loops). Runners were not slower in the red runs.
- Prescribed, unproven fix in the issue: `clickIncrease` waits up to 5 s for its own button, then clicks once.
- r10's diag harness copy: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r5b-review/r10/obsidian-lifecycle.diag.mjs`
  (laps + a page-state dump on a miss); its repro script `repro.sh` in the same folder.

## Owner decisions

- 2026-12-20: the prescribed fix is NOT accepted as-is. It names no cause, and "wait for the button" at one helper does
  not say what state the app was in. Round 1 is a diagnosis on GitHub runners (a diag harness on a throwaway branch,
  fresh VMs, many launches), then a forced local reproduction. The fix is chosen from what that shows.
- Candidate causes handed to round 1 (candidates, not conclusions): H1 the plugin's `onLayoutReady` `replug.run()` pass
  redraws the cards; H2 Obsidian's start-up index / `resolved` re-renders the note; H3 the window is not painting yet
  (no animation frames), so the reading view's re-render after the edit is pending until something forces a frame;
  H4 `getMostRecentLeaf()` is a different leaf at the click.
- Probe branch names: `gh331-probe-*` only. The owner deletes them at the end; list kept below.

## Rounds

- r1 (reviewer ad165aadd47db3072, Opus): diagnosis on GitHub + forced repro. Brief `gh331-r1-brief-diag.md`, report
  `gh331-r1-diag.md`. Dispatched 2026-12-20. Scratch `scratchpad/gh331-r1-diag/`. Probe branches `gh331-probe-diag-N`.

## Probe branches on origin (delete at the end)

- `gh331-probe-diag-1` (runs 50646296952 / 50647047630 / 50649667785)

## Takeover 2026-12-22 (new owner, Opus; the first owner and r1 were cut off by a usage limit, no r1 report)

- Scott: this work must not run on Fable. Workers: Opus/Sonnet/Haiku only.
- Unread results found: run 50647047630 (40 cells x 10 launches of G-S7a alone): 10 cells red. Run 50649667785 (same + /proc
  sampler): 7 cells red. Artifacts expire 14 days after 2026-12-20.
- r1's scratch `scratchpad/gh331-r1-diag/` holds analyze.py and partb-* (forced repro: SIGSTOP the GPU process) results.

## CAUSE ESTABLISHED (2026-12-22, owner re-analysis of r1's runs; script `scratchpad/gh331-r1-diag/sep331.py`)

- 80 cold first launches (one per fresh runner VM; runs 50647047630 + 50649667785): 17 red. 630 later launches on the same VMs: 0 red.
- First animation frame of the window vs the click: in all 17 reds the first frame came 218 to 3595 ms AFTER the click; in all 693
  greens it came at least 48 ms BEFORE. No overlap. (H3 confirmed; H1/H2/H4 not needed: state at click is `twins|preview|0|0`, note never drawn.)
- Mechanism: on a cold VM the GPU process / compositor comes up seconds after the page is scriptable (first frame up to 6.7 s after
  `start:`). Obsidian's reading-view renderer draws in requestAnimationFrame, so the note is not drawn; the scenario's fixed 1.2 s
  after its edit runs out first. After the first frame, rAF latency is normal (worst 21 ms over 346 probed launches).
- Forced locally (SIGSTOP the GPU process until 7 s after spawn): no gate 10/10 red with the same message; with a first-frame gate
  after plugin load 10/10 green (gate waited 3.8 to 5.7 s); no hold, gate on: 5/5 green, gate waits 2 to 4 ms.
- Harness, not product: no user can see or click a button in a window that has not painted.
- FIX RULING (owner): gate start-up on the window's first animation frame (state wait), not `clickIncrease`. Shared code touched: the
  start-up block of the harness (a few lines). `clickIncrease` and every assertion stay as they are.
- r2 (implementer, Sonnet): fix + forced red/green + GitHub probe `gh331-probe-fix-1` + docs + gates. Brief `gh331-r2-brief-fix.md`, report `gh331-r2-fix.md`. Dispatched 2026-12-22.

## r2 result (2026-12-22): fix 7ad2816a, docs 94f80672, superproject docs edb2e315 (shas before the owner's rebase onto develop e0e7b92d)
- Forced local: develop+7s GPU hold 5/5 red (ticket's message); fix+7s 5/5 green; fix+60s exit 2 with the wait's message.
- GitHub run 51099428925 (probe branch gh331-probe-fix-1 @ 597fb22c): 40 cold VMs of part 1, G-S7a 40/40, every cell 21/21; parts 2-7 once each green. First-frame wait min 2 / median 2152 / max 7686 ms;
  12 of 40 waited > 3900 ms (old click falls 3742-3891 ms cold, max 4223 overall) = would have been red before.
- Gates on the old base: tsc/lint/lint:review clean, jest 15682/1, lifecycle 64/64, e2e 1022/1030 0 failed 564/564.
- Probe branches on origin: gh331-probe-diag-1, gh331-probe-fix-1 (delete at the end).
- r3 (reviewer, Opus): brief gh331-r3-brief-review.md.
- 2026-12-22 owner rebased onto develop e0e7b92d: fix 951c0d6a, docs head 6395b3ad. Gates re-running on that head (script scratchpad/gh331-owner/gates331b.sh, results g2/rc.txt); r3 review running.
  Outcome comment drafted: gh331-outcome-comment.md (fill <LANDED_SHA>). Then: land (land-stack), comment + close #331, delete both gh331-probe-* branches, copy ledger to build-ledgers, wt-rm.
- r3 review (Opus, returned inline): harness fix right, cause independently re-derived (plugin's replug finished ~3.8 s before the click; GPU process in disk wait in all 7 sampled reds, ~77 MB read on a cold disk). FIX FIRST for docs + rebase:
  develop moved to 13b7cb06 (#237 landed). Rulings: MEDIUM-1/2 (rebase conflict, contradictory docs, two flakes remain: #254 #332) FIX; LOW-1 (one --obsidian=installed run) FIX; LOW-3 (comment wording) FIX;
  LOW-2 (page context replaced after arming) DROP: 710/710 launches kept the context, and the lines before the wait depend on it too. plugin-ci.yml held-jobs comment: goes with #333.
  Correction: run 50647047630 is 310 launches (10 red cells stopped after launch 1). At the original CI rate 2/29, 40 greens has ~6% chance; the strong evidence is the 12 cells that waited past the old click time and passed.
- Owner's battery on e0e7b92d stopped (stale base). r4 (r2's implementer resumed): rebase, doc fixes, installed-mode run, forced arm b again, full gates.
- r4 done: head 9f30cf0c on 13b7cb06, every gate green (jest 15764/1, lifecycle 64/64, e2e 1026/1033 0 failed 564/564), installed Obsidian 1.16.2 G-S7a ok, forced arm b 2/2. develop then moved to 0cbf6d4a (7.0.4, #332).
  RULING (owner): do not chase with the whole battery. My diff has no src/style/e2e change, so on the rebased head run static + jest + check-parts + lifecycle parts 1 and 5 (5 = #332's scenario), and land.
- Rebased again: dse head 172a1dff (fix 912c28b1) on 0cbf6d4a; superproject docs rebased on c985e5bb. Gates331c running (g3/).
- NEW on #331 (3 comments by sibling owners, 2026-12-22, unread until now): other scenarios failing FIRST after launch on GitHub: G-S115 / G-S83 alone, "timed out waiting for rv: the link to the previewed note is drawn"
  (1/120, 2/28 cold first starts, 0/112 later starts); G-S59 (part 5, 1/15, "Cannot read properties of undefined (reading 'getBoundingClientRect')", ~85 s after start). HOLD LANDING until checked: same cause or not?
- Logs checked: both link timeouts were the job's COLD first launch; G-S59 is first in part 5 and also cold. Test running: `scratchpad/gh331-owner/first331.sh` (GPU hold 7 s / 15 s, G-S115, G-S83, G-S59 run first; old vs fixed harness), results `first/summary.txt`.
  If old reproduces the reported messages and fix is green: same cause, land and say so. If not: land #331's G-S7a fix, say plainly the others are not shown fixed, and file/keep an issue.
- Gates on 172a1dff (develop 0cbf6d4a): static clean, jest 15772/1, parts ok, lifecycle part 1 21/21, part 5 7/7.
- First-position test: 7 s hold: G-S115/G-S83/G-S59 green in both harnesses (they have longer waits). 15 s hold: old G-S115 2/2 red with the reported message ("rv: the link to the previewed note is drawn"), fixed 2/2 green. G-S59/G-S83 at 15 s running (first331b.sh, summary2.txt).
- 15 s hold: old G-S59 2/2 red, G-S83 1/1 red, each with the exact message reported on #331; fixed harness 2/2 and 1/1 green. SHARED CAUSE SHOWN (by forcing; the first frame was not measured in those runner runs).
- develop moved to 202e6ff2 (#254). Final rebase, then static + jest + parts 1 and 4, then land.
- Final rebase done: dse head 418bfa1e (fix a4c94aec) on develop 202e6ff2; superproject docs 698e1030 on 66c3f212. Gates331d (static, jest, parts 1 and 4) running, results g4/. Outcome comment final in gh331-outcome-comment.md.
- Final gates on 418bfa1e: see the numbers in the landing commit's ledger; static clean, jest green, parts 1 and 4 green. Landing via land-stack (authorised by the task). Probe branches deleted after landing.
