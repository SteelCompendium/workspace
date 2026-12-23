# gh347 r3 brief: docs (implementer)
Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh347-gs11/gh347-decisions.md` and the top of `gh347-r1-report.md` + `gh347-tally.txt` there.
$W = `/home/scott/code/steelCompendium/worktrees/gh347-gs11` (superproject), $DSE = `$W/draw-steel-elements`; both on branch `gh347-gs11`, already rebased. EVERY file you edit is under $W, never under `/home/scott/code/steelCompendium/workspace/`.
`git -C <abs>` always. No code change, no tracker, no push, no AI attribution in commits. Do NOT commit the submodule pointer. A reviewer is checking the code in its own clone; the harness is not yours.

Say in every place, in short literal sentences, only what is true:
- #347 is FIXED (harness only, no plugin change). Cause: the plugin writes the anchor into the note first and opens the sidebar after it (its panel is there 4 to 12 ms later on GitHub runners, 280 pins); the harness read the sidebar at once.
  Fix: `t.sidebarPanel()` waits, right after the anchor is on disk, until the sidebar holds a panel (`G-S10`, `G-S11`, `G-S12`); no assertion changed. And after any FAIL the runner closes the sidebar (after the screenshot), so one failure no longer fails later sidebar scenarios.
- Proof: opening held 500 ms: old harness red 10/10 (`G-S11`), 5/5 (`G-S10`), 5/5 (`G-S12`) locally with the issue's message, and 5/5 on GitHub; new harness green in all. With NO delay, only the disk poll at 1 ms instead of 100 ms, the old harness was red in 1 of 10 GitHub cells (same message; 0 of 10 locally), the new one 0 of 10.
  Cascade: `G-S11` made to fail: old harness four reds, new one only `G-S11`, 5/5. GitHub run 51343713861 (branch deleted): part 2 x 40 on fresh VMs, 40 green, 640/640 scenarios.
- Limit: none of the 200 pins in those 40 cells met the race, so the 40 greens show no new flake (0 of 40 still allows up to 7.2 % per part, 95 % one-sided), they do not by themselves show the fix works; the forced runs do. No lifecycle flake is KNOWN open now.
- Found on the way, not fixed here: #351 (two pins before the sidebar has opened make two sidebar tabs).
- Recommendation unchanged in substance: `lifecycle` (the aggregate) may now be made a required check; that is Scott's step in the repository settings and is NOT done.
- Fix sha: write `<FIX_SHA>` (I fill it).

Places (find all with `python3 /tmp/claude-1000/s/064837149387/scratchpad/gh347-owner/refs.py $W`; afterwards no place may call #347 open or say "once #347 is fixed"):
 1. $DSE: `.repo-docs/ci-cd.md` (about 79, 89), `.repo-docs/troubleshooting.md` (about 100 to 114: the "fails a scenario that your change does not touch" entry now has no known open flake; keep the `G-S61` stall case, list #347 among the fixed ones, keep "a red is a result"), `visual-harness/README.md` (about 138; and one short sentence
    where it tells how to write a scenario, if such a place exists: after a pin, call `t.sidebarPanel()` before reading the sidebar). One commit: `docs: lifecycle G-S11 is fixed; no lifecycle scenario is known to be flaky (#347)`.
 2. Superproject: `.claude/skills/dse-verify/SKILL.md` (lines about 35, 158, 190 region: the #347 sentence becomes fixed + cause + how to force it + ledger path `docs/superpowers/dse-overhaul/build-ledgers/gh347-gs11/`; and a new CURRENT block at about 1654 above the present one, which becomes PREVIOUS: head `<DSE_HEAD>`, date 2026-12-23,
    leave gate numbers as `<GATES>`; note develop also gained 7.0.5 `c764bc5b`, #343 `2271b697` and #344 `7f683f1c` since `63ec9cfb`; if main's copy already has a newer CURRENT block, put yours above it), `.claude/orchestrate/PROJECT.md` (about 84 to 86), `docs/handoffs/HANDOFF.md` (a new short entry at the top of the dated entries, same shape as the #333 one, status
    `LANDED 2026-12-23, dse develop <DSE_HEAD>`; and mark the #333 entry's open line "Fixed 2026-12-23, see above"; do not rewrite the rest of that entry). One commit: `docs: lifecycle G-S11 is fixed (dse #347)`.
No CHANGELOG entry. `plugin-ci.yml` does not mention #347 (checked): leave it.
Return: shas, files, the refs.py output after your edits, any place you were unsure about. Raw facts. You cannot message me: end with STATUS: NEEDS_CONTEXT if you need input.
