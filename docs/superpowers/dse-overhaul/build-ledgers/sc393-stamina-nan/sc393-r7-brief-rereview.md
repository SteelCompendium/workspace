# SC-393 r7 — scoped re-review (orchestration:reviewer, same identity as r4)

Your final text goes to the ticket-owner. **Workers never call the tracker.** Scope = the DELTA since your r4 review,
not a fresh full pass.

## Context
- Your own r4 review: `.../sc393-stamina-nan/sc393-r4-review.md`. Ledger `decisions.md` (owner rulings under
  "r4 review DONE", "r5 DONE", r6 plan). Fix reports `sc393-r5-fix-report.md`, `sc393-r6-report.md`.
- Worktree `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan`, dse clone `.../draw-steel-elements`,
  branch `sc393-stamina-nan`, head 810d577c on dse develop a6dc9321.
- Delta: the SC-393 commits after dd9ca970. Since the branch was rebased, compare by `git range-diff`
  (`git -C <dse> range-diff 1c7e9c73..dd9ca970 a6dc9321..HEAD`) and read the new commits' diffs.

## Check
1. Each r4 finding is fixed as the owner ruled (decisions.md): squad-with-refused (repro D4 now gives the captain a
   row/turn/Stamina; other minions in the squad keep working; all-refused → captain solo; tracker and builder agree);
   LOW-1 (Advance round / Reset turns / Reset encounter leave the refused entry byte-identical); LOW-2 docs; LOW-3
   matrix (re-run your P1/P1b parse matrix); INFO-2 builder wording; P5 (refused entry with instances != amount is
   never grown).
2. New regressions from the fixes: pool math when a squad loses a refused member; turn order; captain bonuses; the
   orphan-captain path; Reset encounter on a mixed squad; `.nan` repair still writes nothing on load.
3. Rebase conflict resolution: `docs/initiative-tracker.md` (SC-419 rewrite), `docs/known-limitations.md`,
   `CHANGELOG.md` — SC-393 content present, nothing of SC-419 or later tickets lost, accurate to the final behaviour.
4. MED-1 option (a) must NOT be built (it awaits Scott).
5. Gates: re-run jest yourself; for e2e/lifecycle/shots/freeze/parity, check the implementer's r6 logs (paths in its
   report) for the summary lines and re-run only what looks doubtful. Expected numbers: the latest "Baselines"
   section of decisions.md plus SC-393's additions (e2e +5 pairs = 558/558; shots +20 = 656).

## Report
`.../sc393-stamina-nan/sc393-r7-rereview.md`, ≤10-line executive summary first: verdict LAND-READY / FIX-ROUND,
findings by severity with file:line, failure scenario, prescribed fix. If blocked, return inline.
Final text: raw facts — verdict, sha reviewed, measured lines, findings count, artifact paths.

## Footguns
Same as your r4 brief §3 (devbox -c, script-file exit codes, private scratch
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r7-review/`,
one blocking foreground call per gate, flock `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock` on full
e2e/lifecycle, SC-725 demo-vault step, no pattern pkill, no glob/variable rm, no commits to the branch — throwaway
probe files deleted by literal path, no tags/pushes/deploys). Need input → STATUS: NEEDS_CONTEXT.
