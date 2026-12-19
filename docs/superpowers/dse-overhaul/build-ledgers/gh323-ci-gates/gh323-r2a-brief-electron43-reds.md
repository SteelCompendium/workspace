# gh323 r2a — investigate: G-S52 and G-S62 are red on the Obsidian that CI will run (read + measure; NO repo edits)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger and the executive summary of `gh323-r1a-lifecycle-survey.md` (its §1, §2 and
"Commands and evidence" tell you how the harness finds Obsidian and how to run a part against launcher files).
Investigation only: no commits, no pushes, no edits to tracked files (experiments on a scratch COPY of
`visual-harness/obsidian-lifecycle.mjs` or of the built bundle are fine; say exactly what you changed).

## What happened

Owner decision D1 (ledger): CI's lifecycle pin is Obsidian app 1.15.1 + installer 1.15.1 (Electron 43.8.9 /
Chrome 150), downloaded by obsidian-launcher, because 1.16.1 is an Insiders build nobody else can download.
Every earlier local lifecycle number was measured on Scott's `/usr/bin/obsidian`, installer 1.1.16 = Electron
21.4.1 / Chrome 106. The owner then ran all seven parts on the launcher's 1.15.1 binary + 1.15.1 asar, private
HOME, develop `230514d0` bundle, host load 1.3–2.8, under the host lock:

| part | result | wall |
|---|---|---|
| 1 | 21/21 | 178 s |
| 2 | 16/16 | 301 s |
| 3 | **8/9** — G-S52 FAIL | 377 s |
| 4 | **3/4** — G-S62 FAIL | 259 s |
| 5 | 7/7 | 372 s |
| 6 | 4/4 | 289 s |
| 7 | 3/3 | 199 s |

Failure lines (full logs `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1a-survey/r1a-life-F1151p3.log` and
`...-F1151p4.log`; kept temp dirs with FAIL screenshots `/tmp/dse-obsidian-lifecycle-LB7jUH` and
`/tmp/dse-obsidian-lifecycle-ptu69m` — read them, do not delete them):

- `G-S52 FAIL: (d) the host's scrollTop did not take the growth above the viewport: 7510 -> 7620, embed 3190 -> 3299 px`
- `G-S62 FAIL: (a) + in a callout: Runtime.evaluate: Promise was collected | (c) the callout's own controls:
  Runtime.evaluate: Promise was collected` (cells (b), (d) passed)

The task's rule (ledger, verbatim): "Do not weaken or delete scenarios/baselines to get green." and "If a gate
is not stable enough on GitHub runners to be required, say so with numbers (run it several times) rather than
hiding it."

## Establish, with evidence

For EACH of G-S52 and G-S62:

1. **Deterministic or flaky, and on what.** Run the scenario ALONE (`--only=G-S52`, `--only=G-S62`; each run is
   start-up + one scenario, roughly 1–2 minutes) on this grid, at least 3 runs per cell where the result is not
   unanimous after 2:
   - A: launcher binary 1.15.1 (Electron 43) + asar 1.15.1 — the CI combination;
   - B: Scott's `/usr/bin/obsidian` (Electron 21) + asar 1.15.1 (`DSE_LIFECYCLE_ASAR=1.15.1`, his real
     `~/.config/obsidian` is fine to READ; use a private HOME copy as r1a did if the harness writes there);
   - C: the e2e cache's 1.14.4 installer binary (`~/.cache/dse-e2e-obsidian/obsidian-installer/linux-x64/Obsidian-1.14.4/obsidian`,
     READ ONLY; report its Electron/Chrome version) + asar 1.15.1 — a middle Electron, tells us whether it is
     "anything newer than 21" or specific to 43.
   Reuse r1a's script pattern (`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1a-survey/r1a-life.sh`: private
   HOME, `DSE_LIFECYCLE_BIN`, `DSE_LIFECYCLE_ASAR`, `DSE_LIFECYCLE_BUNDLE=<that folder>/bundle`) with your own
   labels and your own scratch folder for logs. Record pass/fail per run, the FAIL line, wall-clock, loadavg.
2. **Product or harness.** Read the scenario's code in `visual-harness/obsidian-lifecycle.mjs` and the product
   code it exercises. For G-S52 cell (d) (the "scroll hold": a block ABOVE the viewport grows inside an embed and
   the host scroller's scrollTop should take the growth so what the reader sees does not move — find the SC
   ticket it cites and the product code): on Electron 43, does the READER actually see the content jump (a
   product regression for every user on a current Obsidian installer — most users), or does Chrome 150's own
   scroll anchoring already hold the position so the product's compensation is no longer needed / double
   counts, or is the measurement itself wrong on the new engine? Measure what the reader sees (e.g. the
   viewport-relative `getBoundingClientRect().top` of a visible anchor element before and after), not only
   scrollTop. For G-S62 `Runtime.evaluate: Promise was collected`: which evaluate call, why the promise is
   collected on Chrome 150 (an awaited promise with nothing holding it; a navigation / context teardown under
   the call; the page function awaiting an event that never fires on the new engine), and whether the product
   behaviour the cell checks ("+ in a callout", "the callout's own controls") is actually correct on Electron 43
   when checked by hand through the same CDP session (drive it step by step and look).
3. **Prescribe the smallest honest fix for each** (do not implement in the repo): file:line, what to change,
   and why it keeps the scenario's meaning on BOTH engines. If it is a product bug, say what a user sees, on
   which Obsidian installers, and how to reproduce by hand. If you can cheaply prove the fix on a scratch copy
   (harness copy run with `node <scratch copy>` from the worktree cwd, or a patched bundle folder), do so and
   report N runs.
4. **Anything else in the seven parts that only passed by luck on Electron 43?** One clean pass per part is thin.
   If time allows after 1–3, run parts 3 and 4 once more each on combination A and report.

## Budget

About 80 tool calls. Single-scenario and single-part runs only (no host lock needed); check `uptime` first
(another worker may be running `npm run shots` in the worktree; do not touch `visual-harness/shots/` or
`visual-harness/dist/`, do not run `npm run build*` in the worktree — use the scratch bundle).

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r2a-electron43-reds.md` — executive
summary (≤10 lines): for each scenario, the grid counts (A/B/C pass/fail of N), verdict (product bug / harness
assumption / flake), what a user sees if product, the prescribed fix with file:line, and whether the fix was
proven on a scratch copy. Then details. Final text: raw facts + artifact paths.
