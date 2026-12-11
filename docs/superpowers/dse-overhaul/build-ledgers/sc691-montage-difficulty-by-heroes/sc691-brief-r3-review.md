# SC-691 R3 brief — independent adversarial review: difficulty buttons in the Montage "Set limits…" sheet

You are the independent reviewer for the SC-691 ticket-owner. You did not write this code. **Execute and probe; do not
just read.** The change is landing-bound for the DSE 7.0.0 release.

## 1. Context loading

1. Decisions ledger (the spec and every ruling):
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md`
   Implementer briefs and reports, same folder: `sc691-brief-r1-mock.md`, `sc691-r1-mock-report.md`,
   `sc691-brief-r2-impl.md`, `sc691-r2-impl-report.md` (read each report's executive summary first).
   **You never call the tracker (Linear).**
2. Worktree `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes`; plugin submodule
   `…/draw-steel-elements`, branch `sc691-montage-difficulty-by-heroes`, head **`7d49e5aa`** on base `1c7e9c73`
   (`origin/develop`). Superproject branch head `0c8bfdcb` on `3e77ecd2` (`origin/main`).
   Review the diff `1c7e9c73..7d49e5aa` in the plugin and `3e77ecd2..0c8bfdcb` in the superproject.
   **You change no source file.** If you must build or run, do it in this worktree without committing; leave it clean
   (`git -C <path> status --short` empty apart from what you found there) and say so.
   The main checkout `/home/scott/code/steelCompendium/workspace` is off limits for writes except the ledger folder above;
   its dse dirt (`demo-vault/Welcome.md`, `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault, expected.
3. Gate skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` ("The battery, in order").

## 2. What was asked for (verbatim)

Ticket title: "set the test difficulty (easy, medium, hard) based on the number of heroes". Scott, 2026-12-10, on the mock:

> sc-691: yeah this is right.  go with your recommended

The ledger records what that settles: Easy / Moderate / Hard buttons in the "Set limits…" sheet that fill the two limit
fields from the book's table for the board's hero count; a one-time fill (no `difficulty` YAML key, the limits never move
when a hero is added or removed); empty board shows the five-hero numbers and a hint; the menu item keeps its name; two
pre-existing cosmetic faults in the sheet get fixed. The book's rule is quoted in the ledger.

## 3. What to probe (not a checklist to tick: find what is wrong)

- **The arithmetic** against the book text in the ledger, every hero count 0–10, including the per-limit minimum of 2
  and non-integer / negative / huge counts reaching the function.
- **The sheet's behaviour in real Obsidian** (drive it through the e2e driver or your own script): pressed state vs the
  fields in every order of press / type / clear; a field left empty or holding `0`, a negative, a decimal, `1e3`; the two
  identical presets at 1 hero; limits already stored that equal a preset; an unset (0 / 0) montage; a finished montage
  (a limit already reached) where a press + Save moves the finish line — does the board end up in a coherent state?
- **Live hero count** (brief R2 §3a): outside edits while the sheet is open, heroes sharing a name, a hero removed so
  the board is empty while the sheet is open. Can a press ever write numbers different from the ones it shows?
- **Integrity of the user's note** (this writes into user files): content above and below the block survives; two
  montage blocks in one note do not cross-talk; hand-added keys and hand-edited values survive a Save; a block in a
  callout / under a list item; a read-only host (canvas) offers nothing that silently discards.
- **Accessibility and focus**: accessible names, keyboard reachability and activation, focus after a press, focus
  return on close, the pressed state not resting on colour alone (Scott is colorblind).
- **CSS**: tokens only; the cosmetic fixes did not move any other sheet or any frozen print file; phone width; both themes.
  Regenerate the shots yourself and diff against a clean base build rather than trusting the report.
- **Tests**: are the new jest and e2e tests able to fail? Mutate the implementation (in the worktree, uncommitted,
  reverted after) — flip the clamp, cache the count, swap success/failure — and confirm tests go red. Report any
  mutation that survives.
- **Docs and changelogs**: `docs/gm-trackers.md`, plugin `CHANGELOG.md`, the worktree's workspace `CHANGELOG.md` — true
  to the behaviour you observed, plain language, "Moderate" not "Medium", no angle brackets, no internal names.
- **Gates**: re-run tsc, lint, jest and the full e2e yourself and compare with the implementer's numbers
  (see §3a below). Lifecycle, shots, freeze, parity: re-run if anything you find touches them; otherwise state that you relied on the report.

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r3-review-report.md`.
It **opens with an executive summary of at most 10 lines**: VERDICT (LAND / FIX-THEN-LAND / DO-NOT-LAND), count of
findings per severity, your measured gate numbers. Then findings ordered by severity (BLOCKER / HIGH / MEDIUM / LOW /
INFO), each with `file:line`, a concrete failure scenario (steps a Director would take, what they see), and a prescribed
fix. Then: mutations tried and their results, what you did not check. If the report-file write is blocked, return it inline.

**Your final text goes to the ticket-owner, not a human**: VERDICT, findings count per severity with one line each,
your gate numbers, and the absolute path of the report and of every artifact (logs, screenshots) you produced. No prose.

## 5. Footguns

- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT
  and the question in your report — I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be `SC-691:`.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements -- bash <script file>`;
  never `cd` inside a compound command; devbox eats `$?` (record exit codes inside the script file); never pipe a gate through `tail`/`grep`.
- Each gate is one blocking foreground call with output redirected to a log; split e2e / lifecycle per dse-verify to stay
  under the 10-minute tool limit. No background jobs, no monitors.
- Every git command is `git -C <absolute path> …`.
- Scratch: private folder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r3-review/`,
  uniquely named scripts and logs, created with the Write tool. Touch only `sc691`-named paths in shared dirs.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- No `rm` with a variable or a glob; never `rm -rf` under `.superpowers/` or a shared `/tmp` glob.
- Never `pkill`/`killall` by pattern; kill only a PID whose `readlink /proc/<pid>/cwd` is inside this worktree.
- Stale superproject pin: a red doc-reading test (`token-coverage.test.ts`) may be the worktree's old copy of a
  workspace doc; compare copies before believing it. Not a code defect.
- Revert every mutation and confirm with `git -C <plugin path> status --short` and `git -C <plugin path> diff --stat` before reporting.

## 3a. Gate numbers to check against, and four things the implementer reported that you must verify, not trust

Base dse `1c7e9c73` (dse-verify CURRENT): jest 15116 passed / 2 skipped · lifecycle 63/64 (G-S112 red on a clean base,
SC-719) · e2e `OBSIDIAN-E2E done: 951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs` · shots 636 · freeze
280/280 · parity 0 / 0 / 24.

Implementer at `7d49e5aa`: tsc + lint clean · jest **15136 passed / 1 skipped** · shots 636, no file changed · freeze
280/280 · parity 0 / 0 / 24 · lifecycle **62/64** · e2e: **no clean single run** (see 1).

1. **e2e has no clean full line yet, and landing requires one.** The implementer's full run read
   `834/983 ok, 130 failed, 19 known-bug, coverage: 471/549 pairs`; it says all 130 were "did not run" session-launch
   failures while 4–5 other e2e runs loaded the host (load 20–28), and that the union with re-runs is 983/983 ok,
   549/549 pairs. **Your job: produce one uninterrupted full `npm run e2e` at `7d49e5aa` ending `0 failed` with
   `coverage: 549/549 pairs` (expected `964/983 ok, 0 failed, 19 known-bug`).** Check `uptime` and
   `pgrep -af "npm run e2e"` first and start when the host is quiet (load under ~8). If a run is spoiled by launch
   failures again, record the load and try again, up to three full attempts; then report exactly what you got. A test
   that fails for a reason other than "did not run" is a finding. AUTH-C12 / AUTH-S14 are known load flakes: re-run alone, report both results.
2. **Lifecycle 62/64.** G-S112 is SC-719. The implementer says **G-S97** is red in all 5 cells at `7d49e5aa` AND on a
   clean `1c7e9c73` checkout on this host (logs `sc691-gate-lcS97.log`, `sc691-gate-lcS97base.log` in
   `…/scratchpad/sc691-r2-impl/`), and G-S59 failed once under load then passed alone. Read those logs and decide
   whether "G-S97 is not from this change" is proven. Re-run G-S97 and G-S59 yourself on the branch if the host is quiet.
3. **Initial focus moved.** The sheet used to open with focus in the Success limit field; it now opens with focus on
   the Easy button ("the kit's first-control rule"). Probe the consequences: what a stray Enter or Space does on open,
   whether Enter in a number field still saves (if it did before), tab order, and whether this matches how the other
   montage sheets and kit modals place initial focus. Report what a Director typing numbers now has to do differently.
4. **"An outside edit closes the sheet (SC-650), so a stale hero count cannot reach a press."** Verify in real Obsidian.
   Find any path where the board's roster changes while the sheet stays open (a second pane on the same note, a second
   montage block, Add/Remove a hero from another view of the same block, undo/redo in the editor).

Also: the implementer's shots diff was taken against a clean `545a4804` build, not `1c7e9c73` (SC-694 reported
`styles.css` identical across the two). The cosmetic fix it made is a shared label column scoped to the Set limits
rows; it reports the title gap was a harness artefact and changed nothing for it. Look at
`…/evidence/sc691-r2-obsidian-limits-before.png` and `…-after.png` and the three `sc691-r2-limits-*` PNGs and say
whether the alignment is right in both themes and at phone width.
