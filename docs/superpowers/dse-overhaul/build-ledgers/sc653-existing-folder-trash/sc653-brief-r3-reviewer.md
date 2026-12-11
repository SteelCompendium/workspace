# SC-653 r3 — independent adversarial review brief

You are the independent reviewer for SC-653. You did not write this code. Your final text goes to the ticket-owner,
not a human.

## 1. Context loading

- Ledger (binding, current state): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/decisions.md`
  — D1-D8 and safety rule S1.
- The implementer's brief and report: `.../sc653-brief-r2-implementer.md`, `.../sc653-r2-implementer-report.md`
  (read the executive summary, then the parts you need).
- Background: `.../sc653-r1-survey-report.md` (old base; line numbers moved); SC-441 marker notes
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc441-e2e-sync-migration-modals/decisions.md`;
  SC-706 routing `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc706-destination-change-overwrites/decisions.md`.
- **Never call the tracker.**

Worktree: `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash`, dse branch
`sc653-existing-folder-trash` at `23c6b88b` on base `1c7e9c73`. Review range `1c7e9c73..23c6b88b` in dse plus the
superproject CHANGELOG commit `92e109c2`. `git -C <wt>/draw-steel-elements fetch origin`; if `origin/develop` moved past
`1c7e9c73`, say so (do not rebase — review the branch as is). Do not commit to the branch; probes and mutants go in
the working tree and are reverted by naming each file (`git -C ... checkout -- <file>`), and `git status` must be
clean when you finish. The main checkout's dse dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json`,
`demo-vault/*.md`) is Scott's live vault — not yours, do not touch or report it.

**S1 (verbatim):** "Never run a real Sync, move or trash against any vault but a throwaway test vault, and never click
the trash button in a real vault."

## 2. The task — execute and probe, not just read

Ticket spec (verbatim): "**Expected:** the window only offers to trash a folder that really looks like an old
compendium, or it asks again before trashing. It never deletes notes permanently."

Check the change against D1-D7 as quoted in the ledger. Attack especially:

1. **Can any folder of user notes still reach a trash button?** Both entry paths (first sync with no manifest; SC-706
   changed-Destination with a manifest for another root), the parent-folder case (`Notes/DS Compendium` → `Notes`),
   a child-folder case (`Notes` → `Notes/DS Compendium` when it already exists), a folder with ≥20 user notes at
   paths that happen to share compendium basenames, a folder whose notes carry copied compendium frontmatter.
2. **Can the folder trash ever delete permanently, or overwrite?** `vault.trash(folder, false)` under each "Deleted
   files" setting; an existing `.trash/<name>`; mobile vs desktop if the code branches. Decompile/inspect the
   vendored Obsidian 1.14.4 bundle as the survey did if you need to confirm a claim.
3. **The detector:** off-by-one at the 20 threshold; `metadataCache` not yet ready (start-up); paths relative to
   the Destination, not the vault; a moved own 7.0.0 compendium (SC-706 O4) still detected as a compendium; the
   "other files" count correct for a data-unified tree plus a few user notes.
4. **D5 window:** Cancel writes nothing; "Sync into" leaves every user note byte-identical; focus/default is Cancel;
   Escape/close behaves like Cancel; busy lock and setting re-read still guard the run.
5. **D7:** a folder holding only empty subfolders syncs with no window; a folder with one hidden/non-md file.
6. **Integrity probes** (required): content outside compendium paths survives "Sync into" and a later re-sync;
   two Destinations don't cross-talk; a user-edited note survives; a user-deleted compendium note regenerates.
7. **Tests are not vacuous:** mutate the product (e.g. revert to `trashFile`, drop the detector, flip the threshold,
   route the changed-Destination path around the check) and confirm a jest test AND an e2e test go red for each.
   SC-653 / SC-701 markers flipped correctly; no other ticket's marker moved (SC-695, SC-698..SC-700, SC-702, SC-708,
   SC-710, SC-719 are out of scope).
8. **Copy:** every user-facing string plain, accurate, no "downloaded by an older version", Notice says where the
   folder went. Docs (`compendium-sync.md`, `migrating-to-7.md`, plugin CHANGELOG, ADR, comments, superproject
   CHANGELOG) match the behaviour.
9. **Re-run the battery yourself** per the `dse-verify` skill
   (`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`): tsc, lint, jest, lifecycle,
   e2e, shots, freeze, parity. Baselines at `1c7e9c73`: jest 15116/2 fresh; lifecycle 63/64 with G-S112 the only
   failure (SC-719, not ours); e2e 951/970 ok, 0 failed, 19 known-bug, 540/540 pairs; shots 636; freeze 280/280;
   parity 0/0/24. The implementer measured: tsc/lint exit 0; jest 15160/2; lifecycle 62/64 (G-S112 = SC-719 as expected; G-S59 fails `scroll to the second tracker: not the geometry under test ... sizer 7897.83 -> 10556` with ~5.5 s write->redraw latencies, and the implementer says a clean `1c7e9c73` fails identically on this host — log `lc-base-gs59.log` in its scratch dir); e2e had NO single clean full run (59 `did not run` from Obsidian start failures under host load; union of full run + rerun = 963 ok, 0 failed, 16 known-bug, 544/544 pairs); shots 636; freeze 280/280; parity 0/0/24.

**Extra asks for this review:** (a) get ONE clean full e2e run ending `0 failed` with `coverage: 544/544 pairs` if the host allows (re-run once if a spec fails to start; report the host load you saw); (b) run G-S59 alone on head AND on a clean `1c7e9c73` (a `git worktree add` scratch checkout at an absolute path under your scratch dir, or an archive), at least twice each, and say whether it is load-dependent or a real base regression; (c) judge the implementer's follow-up "TOCTOU: the window shows counts as of when it opened; files moved while it is open are trashed as they then are" — should the trash click re-assess the folder (cheap?) before trashing? Prescribe or dismiss.

## 3. Footguns

- **Every FULL e2e or lifecycle run holds the shared host lock** (dispatcher rule, 2026-12-11):
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>` inside your script file. Single-test
  reruns don't need it. A failure outside SC-653's code under load: rerun only that test alone before believing it.

- Devbox: `devbox run -c <abs dse path> -- bash <script-file>`; never `cd` inside a compound command; exit codes from
  a script file; never pipe a gate into `tail`. `git -C <absolute path>` for every git command.
- Each gate one blocking foreground call (lifecycle in its parts per the skill); redirect output to a file (600 s
  stream watchdog). No `run_in_background`, no Monitor waits.
- Scratch: private folder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r3-rev/`,
  uniquely named scripts/logs, Write tool for scratch files. Never key a wait-loop on a scratch filename or its
  contents — the scratch dir is pre-populated across sessions; read the process's own output.
- Never `pkill`/`killall` by pattern (another effort, SC-710, runs the same gates concurrently); kill only a PID you
  verified is yours (`readlink /proc/<pid>/cwd`). Never `rm -rf` a shared glob or `.superpowers/`; no `rm` with a
  shell-variable path.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r3-review-report.md`,
opening with a ≤10-line executive summary (verdict LAND-READY / FIX REQUIRED, counts by severity). Findings by
severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, failure scenario, measured evidence, prescribed fix. If the
report write is blocked, return it inline.

## 5. Return contract

Final text: raw facts — verdict, findings one line each with severity and file:line, your measured gate summary
lines, mutant table (mutant → which tests went red), and the absolute path of every evidence artifact. If you need
input, end with `STATUS: NEEDS_CONTEXT` and the question; you cannot `SendMessage` me (`to: 'main'` reaches the
dispatcher). If you ever send a message anyway, its first word must be `SC-653:`.
