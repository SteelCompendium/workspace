# gh332 r3: product fix, G-S83 pin, GitHub proof

**Summary. STATUS: NEEDS_CONTEXT (one expected-green arm is red on GitHub).**
1. Commits on `gh332-gs83` (local, not pushed), on develop `1ff42546`: `0bde6d97` product, `62d7f1b1` harness. develop has since moved to `16d204f3` (7.0.4 prepared); not rebased again.
2. Diagnosed bug: fixed. Old product red 40/40 on GitHub (U1 30/30, U2 10/10). New product: "never hits" / "vanished" 0 in 130 runs (F1 50, F2 50, part5 30). part5 30/30 green.
3. **F1 at 250 ms is 3/10 red**, all "timed out waiting for lp: the edit form opened". Likely cause, shown deterministically but not observed in those runs: a press whose button goes down before the redraw and up after it gets no click from Chromium. The hold cannot fix it; the old product does it too (3/3 each).
4. **F1 at 200 ms 1/10 and F2 1/50 red in setup**, before any + press: "the link to the previewed note is drawn" timed out in the first trial of the job's first Obsidian start. Cause not known.
5. Local gates: tsc clean, lint 0 errors (1 warning), lint:review 0 / 42, jest 15721 passed / 1 skipped, part 5 7/7, strict shots OK, freeze 320/320, parity 0 / 0 / 24.
6. Question for the owner: is the lost press (3) accepted as a separate ticket, or must it be fixed here?

## Probe run 51106764795 (head `b109a834`, attempt 1, 58/58 jobs, not re-run)

| arm | harness | product | delay | cells | runs | red runs | FAIL lines |
|---|---|---|---|---|---|---|---|
| U1 | old + lever | old | 100 | 2 | 10 | 10 | never hits: rv 10, lp 10 |
| U1 | old + lever | old | 150 | 2 | 10 | 10 | never hits: rv 10, lp 10 |
| U1 | old + lever | old | 200 | 2 | 10 | 10 | never hits: rv 9, lp 10 |
| F1 | old + lever | new | unset | 2 | 10 | 0 | |
| F1 | old + lever | new | 100 | 2 | 10 | 0 | |
| F1 | old + lever | new | 150 | 2 | 10 | 0 | |
| F1 | old + lever | new | 200 | 2 | 10 | **1** | `form rv: timed out waiting for rv: the link to the previewed note is drawn` (copy 2, iteration 1) |
| F1 | old + lever | new | 250 | 2 | 10 | **3** | `form lp: timed out waiting for lp: the edit form opened` (copy 1 iteration 3; copy 2 iterations 4, 5) |
| U2 | new | old | - | 2 | 10 | 10 | vanished: rv 10, lp 10, pane rv 10 |
| F2 | new | new | - | 10 | 50 | **1** | `form rv: timed out waiting for rv: the link to the previewed note is drawn` (copy 5, iteration 1) |
| part5 | new | new | - | 30 | 30 | 0 | 7/7 in each |

- U2 state, the same in all 30 failures: `cardHover:false, root:same, parent:other, at:div.markdown-preview-sizer.markdown-preview-section, panel:pointer-events:none opacity:0`; the pencil is still at the aimed point. Its screenshot (pane rv, looked at): the card reads 6 and no panel is drawn above it.
- The F reds carry no state: both messages come from waits outside `reveal`. Their only screenshot is the end-of-scenario one. It shows the `other` note and nothing of the failure (byte-identical in all of them).
- sha256 of the files each cell ran (first 8): harness old+lever `b004133d`, new `3eb01749`; adoptView.ts old `3b6f0b40`, new `67ec217d`; styles-source.css old `763b8355`, new `276a4c46`. Every cell matches its arm.

## The three F1 d=250 reds: a press under way when the redraw lands
- At 250 ms the redraw comes at about +667 ms and the old harness presses at about +665 to +675 ms (local recorder).
- Scratch test with a fixed order, not committed: button down on the pencil, release the write, wait for the claim, button up. No click event and no form in form rv, form lp and pane rv, on the new product (`gap-straddle.log`) and on the old one (`gap-straddle-oldproduct2.log`). With down and up both after the redraw the form opens, 3/3 (`gap-plain.log`).
- So the form does not open on that press; the pencil stays, and I did not test a second press. The exposure is the length of a press, about 0.1 s for a person, against one redraw per write.
- Locally, 50 trials at 230 to 270 ms with r1a's recorder gave 0 red (`diag/`), so the red itself was not reproduced by timing.
- The new G-S83 does not meet this: it presses after the redraw. That is also a limit of what it pins.

## The two setup reds
- `openHost` in the first trial (form rv), before the + press, so neither product change nor the new order had run. That code is the same in the old and new harness.
- Both were iteration 1, right after the 365 MB download: 2 of 28 first iterations, 0 of the 112 later ones. In part 5 G-S83 runs fifth, and 30/30 were green.

## What was built
**Product.** `adoptView` reads, before the move, whether the root is under a hovering pointer, and after it sets `data-dse-chrome-hold`; the reveal rule accepts it in the same Steel, non-print scope. It ends on the first `mousemove` with the root connected, on `mouseleave` of documentElement, or after 10 s. A second adoption ends the old hold and starts a new one. The document is captured before the move, since the new section can belong to another one (popout).
- Touch: Obsidian mobile stamps `data-dse-chrome-mobile="on"` (from `Platform.isMobile`) and that CSS shows the panel always, so a hold changes nothing there. `(pointer: coarse)` only enlarges the buttons. The case that needed the guard is a touch device running desktop Obsidian; the hold needs `(hover: hover)`.
- Pointer left still for 12 s: `:hover` is back on the card at the first sample (the held panel can be hit, so Chromium re-hovers it), and the pencil is still hit after the hold expires. 3/3 cells, `longrest-1.log`.
- Tests: 6 in view-adoption.test.ts, 1 in chrome.test.ts. Each of 9 code removals turns at least one red (`mutants.log`).

**Harness.** As briefed: `reveal` / `clickRevealed`, state and screenshot on give-up, `restThroughRedraw` (held write), the rebuilt root after Save, the `form pane rv` cell, labels at every caller, Footguns. A held write must be released within the registry's 3 s claim window.

## Local checks
| check | result |
|---|---|
| 1. new harness, old product | red in form rv, form lp, form pane rv, all "vanished" (`new-old-1.log`) |
| 2. G-S83,G-S87,G-S91,G-S112 / G-S83 alone | 4/4 twice / 1/1 five times |
| 3. old harness + 150 ms | new product 3/3 green, old product 1/1 red |
| 4. static | tsc, build, check-parts (7 parts, 64 scenarios) ok; lint 0 errors (1 warning); lint:review 0 errors / 42 warnings |
| 4. jest | 15721 passed / 1 skipped (15720 / 2 before the shots cache existed) |
| 4. shots, freeze, parity | strict OK, 656 PNGs; 320/320; 0 gaps / 0 undeclared / 24 declared |
| 5. part 5 | 7/7 |

- Checks 1 to 3 ran before the rebase onto `1ff42546` (as `dfd99736` / `a5c4c84e`); the GitHub arms, part 5 and the static, jest and shots gates ran after it.
- The first strict shots run exited 1 on "HOST COPY DRIFTED": the Obsidian installed on this machine updated itself to 1.16.2. The passing run used a private HOME with the 1.15.1 asar.

## Not verified
- That the three d=250 reds were the lost press (same symptom, right timing; no state in the log).
- The cause of the setup timeout. The unread red of probe run 50645958227 may be either of these two; unknown.
- Popout windows and touch devices in a real Obsidian (jest and reading only).
- e2e and the full lifecycle (the owner's round). Nothing was run on develop `16d204f3`.

Drive-by fixes: none.

Follow-ups:
- The lost press, if not fixed here. Pressing + again while the first + is being redrawn should lose that press the same way (inferred, not tested).
- `openHost` timing out on a cold first start when G-S83 runs first.
- **Changelog at the next rebase:** 7.0.4 turned `## Unreleased` into a version section, so the #332 bullet needs a new `## Unreleased` above `## 7.0.4`.
- `.repo-docs/architecture.md`, the `host/adoptView.ts` row, does not mention the hold.
- dse-verify: strict shots now fail on this machine without the private HOME.
- Origin branches to delete at the end: `gh332-probe-arms`, `gh332-probe-diag`. Local branches: `gh332-probe-arms`, `gh332-r1a-wip`.

## Evidence (under `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/`)
- `logs/`: every local log named above. `diag/`: the 230 to 270 ms sweep.
- `probe-logs/tally.txt`, `probe-logs/all/`: the tally and all 58 job logs.
- `evidence/`: artifacts of arm-F1-200-2, arm-F1-250-1, F1-250-2, arm-F2-none-5, arm-U1-150-1, arm-U2-none-1, and `new-old` (local check 1).
- `arms/obsidian-lifecycle.old-lever.mjs`, `probe/plugin-ci.yml`: the arm inputs.

## Progress log
- Commit 1 (product) and commit 2 (harness) made on gh332-gs83: a5c4c84e test(lifecycle): G-S83 pins the panel under a resting pointer, in a fixed order (#332);dfd99736 fix: the chrome panel stays under a resting pointer when a card's own write redraws it (#332);
- Focused jest 94/94; mutants: every new test red without its code (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/mutants.log).
- New harness + new product, --only=G-S83: 1/1 ok (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/new-new-smoke-1.log).
- Local check 1: new harness + old product RED in form rv, form lp, form pane rv, all "the pencil vanished under the resting pointer" (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/new-old-1.log, shots /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/evidence/new-old/shots).
- Local check 2: --only=G-S83,G-S87,G-S91,G-S112 4/4 twice (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/four-{1,2}.log); --only=G-S83 1/1 five times (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/gs83x5-{1..5}.log).
- Local check 3: old harness + 150 ms write delay: new product 3/3 green (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/oldlever-new-{1,2,3}.log), old product 1/1 red "the pointer never hits" (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/oldlever-old-1.log).
- Scratch probe, not committed: pointer left still 12 s after the redraw. :hover is back on the card by the first sample in all three cells (the held panel is hit-testable, so Chromium re-hovers it), the hold ends at the 10 s backstop and the pencil is still hit (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/longrest-1.log).
- origin/develop moved to 1ff42546 (#335, #338, #336; no harness or adoptView change); rebased. Now: commit 1 0bde6d97, commit 2 62d7f1b1. Local checks 1-3 ran on the pre-rebase pair dfd99736 / a5c4c84e.
- After the rebase: tsc clean, lint 0 errors (1 warning), lint:review 0 errors / 42 warnings, --check-parts ok, build ok (logs in /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs).
- Probe branch gh332-probe-arms pushed (b109a834).
- Probe run 51106764795 (one attempt). Full local gates started: /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/gates.txt
- jest 15720 passed / 2 skipped (before any shots cache); part 5 locally 7/7 (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/part5.log).
- UNEXPECTED RED: F1 delay=250 copy 2 (job 157816126876), iterations 4 and 5, both "form lp: timed out waiting for lp: the edit form opened" (new product, old harness). Diagnosing.
- UNEXPECTED REDS 2 and 3: F1 delay=200 copy 2 iteration 1 and F2 copy 5 iteration 1, both "form rv: timed out waiting for rv: the link to the previewed note is drawn": trial setup (openHost), before any + press; both are the job's first Obsidian start right after the 365 MB download; the same openHost in old and new harness.
- Local shots: DSE_SHOTS_STRICT=1 exit 1 ONLY on "HOST COPY DRIFTED" (the installed Obsidian self-updated to 1.16.2); 656 PNGs written; freeze OK 320/320; parity exit 0. To be re-run with a private HOME holding the 1.15.1 asar.
- Diagnosis of the F1 d=250 red (scratch harness, not committed): with the NEW product, button down on the pencil BEFORE the redraw and up AFTER it gives no click and no form, 3/3 cells (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/gap-straddle.log); down and up both after it opens the form, 3/3 (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/gap-plain.log). Same symptom as the red. A local delay sweep 230-270 ms with r1a's recorder: 0 red in 50 trials (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/diag/).
- Probe run 51106764795 complete, 58/58 jobs, attempt 1, not re-run. Tally: /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/probe-logs/tally.txt; logs /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/probe-logs/all/; artifacts of unexpected + sample cells /tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/evidence/.
- The straddling press also gives no form on the OLD product, 3/3 (/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/logs/gap-straddle-oldproduct2.log).
