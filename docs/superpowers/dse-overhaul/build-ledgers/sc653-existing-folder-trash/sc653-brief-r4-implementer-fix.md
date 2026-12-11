# SC-653 r4 — implementer fix round + rebase

Your final text goes to the ticket-owner, not a human. Workers never call the tracker.

## 1. Context

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/decisions.md`
  — read "r3 result + owner rulings" (R1-R10), "Base moved", and "Standing host rule".
- r3 review report (findings verbatim, file:line, probes): `.../sc653-r3-review-report.md` — LOW-1, LOW-2, LOW-3,
  INFO-1, INFO-5.
- Your r2 brief and report: `.../sc653-brief-r2-implementer.md`, `.../sc653-r2-implementer-report.md` (footguns there
  still apply).
- Worktree `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash`, dse branch at `23c6b88b` on
  `1c7e9c73`; superproject `92e109c2`.

## 2. Task

**Step 1 — rebase.** `git -C <wt>/draw-steel-elements fetch origin`; rebase the branch onto `48b4c2c5` (SC-419's docs
rewrite; confirm `origin/develop` is still `48b4c2c5`, else rebase onto the new tip and say so). Conflicts expected in
`docs/compendium-sync.md` (develop rewrote it +144/−211) and maybe `docs/migrating-to-7.md` and the plugin CHANGELOG.
Ruling R4 (verbatim): "carry SC-653's doc content into SC-419's new structure of `docs/compendium-sync.md` and
`docs/migrating-to-7.md` (no \"always recoverable\"; describe both windows)." Do NOT take either side wholesale. Also
bring the worktree superproject up to workspace main `0dc852c5` (rebase your CHANGELOG commit `92e109c2` onto it) so
doc-reading tests see current docs. If `package.json` changed, `npm ci`.

**Step 2 — fixes (rulings quoted from the ledger):**

- **R1** "LOW-1 (TOCTOU at the trash click) → FOLD. At the click: re-resolve the folder by path, require the same
  TFolder, re-run `assessFolder`; refuse with a \"the folder changed, run Sync again\" Notice if it no longer looks like
  a compendium or has more other files than the window said. Two jest tests (files added while open; folder renamed)."
  Draft the Notice in plain words and quote it verbatim in your report.
- **R2** "LOW-2 (threshold only pinned in jest) → FOLD: one e2e boundary case — exactly 19 compendium files → the
  no-trash window (and/or 20 → the compendium window, whichever is cheaper; at least one boundary)." Confirm the
  reviewer's mutant M4 (`>=` → `>`) now turns that e2e red.
- **R3** "LOW-3 (fake models trash-twice wrongly) → FOLD the fake fix (`HarnessVault.trash` renames the FOLDER,
  `.trash/DS Compendium 2`, as 1.14.4 does) + a jest trash-twice test. e2e trash-twice → drop."
- **R8** "INFO-5 (comment says 3070/3093; measured 3092/3093) → FOLD (comment fix)."

Out of scope (do not touch): INFO-2 (filed SC-727), INFO-3 (SC-657), INFO-4, INFO-6, INFO-7, and everything in D8.
Commit each coherent step.

## 3. Gates — full battery per `dse-verify`, on the rebased branch

New baselines at `48b4c2c5` (dispatcher): jest 15144 passed / 1 skipped (with shots cache); e2e 950/970 ok, 1 failed
(INIT-W10 load flake, passes alone), 19 known-bug, 540/540; lifecycle 63/64 (G-S112 = SC-719); shots 636; freeze
280/280; parity 0/0/24. Expected for you: jest up by your r2+r4 tests; e2e `0 failed`, known-bug 16, ok = 950+1 (W10
if it passes) +3 flipped +9 r2 new + your R2 test(s), coverage 544/544 (or more if R2 adds a pair — say so);
lifecycle 63/64 (G-S59 failing under load is SC-727 — rerun it alone under the lock before reporting it).

**Host rules (dispatcher, 2026-12-11):**
- Every FULL e2e or lifecycle run holds the shared lock, inside your script file:
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>` (blocks until free). Single-test
  reruns don't need it. A failure outside SC-653's code under load: rerun only that test alone before believing it.
  Report the host load (`uptime`) at the start of each full run.
- **SC-725:** before lifecycle, if `demo-vault/DS Compendium` or `demo-vault/Harness` exist IN YOUR WORKTREE, move them
  aside (inside the worktree) and put them back after.

Footguns from the r2 brief §4 still apply: `devbox run -c <abs path> -- bash <script-file>`, `git -C <abs path>`,
foreground blocking gates with output to files, private scratch
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r4-impl/`
with unique names, Write tool for scratch files, never key a wait-loop on a scratch filename or its contents, no
pattern `pkill`, no shared-glob `rm -rf`, no `rm` with a variable path, workspace files only in YOUR worktree, Scott's
main-checkout vault dirt is not yours.

## 4. Report & return

Report `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r4-implementer-report.md`,
opening with a ≤10-line executive summary (inline if the write is blocked). Final text: verdict, new dse head + commit
list, superproject sha, how each conflict was resolved (one line per file), each gate's summary line + host load, the
R1 Notice verbatim, R2 mutant result, `Drive-by fixes:` / `Follow-ups:`, evidence paths. You cannot `SendMessage` me;
if you need input end with `STATUS: NEEDS_CONTEXT`. Any message you send anyway starts with `SC-653:`.
