# gh254 r5 — rebase, landing gates, docs (implementer)

Read `gh254-brief-common.md` and the newest entries of `gh254-decisions.md` (this folder). Worktree
`/home/scott/code/steelCompendium/worktrees/gh254-gs61`, plugin branch `gh254-gs61` (submodule), superproject
branch `gh254-gs61`. No push of any kind, no tracker, no attribution trailers.

1. If the owner's message lists review findings to fold, do those first (one commit).
2. Rebase the plugin branch onto `origin/develop` (fetch; it was `e0e7b92d`). A conflict in
   `obsidian-lifecycle.mjs` outside G-S61 means a sibling landed: keep theirs. Check the G-S61 block is unchanged by
   the rebase (`git range-diff`). Rebase the superproject branch onto `origin/main` too.
3. Gates at the rebased head (`dse-verify` skill for commands), one run each: tsc, lint (0/1), lint:review (0/42),
   jest (record the count), `--check-parts` (`7 parts, 64 scenarios`), FULL lifecycle in seven `--part=N/7` calls
   (64/64; one blocking call per part, under `flock /tmp/dse-full-gate.lock`), full e2e (`0 failed`, coverage Y/Y).
   Shots, freeze and parity carry: prove it by sha256 of `main.js` + `styles.css` against a build of the
   `origin/develop` you rebased onto. A red in G-S7a (#331), G-S115 (g) (#237) or G-S83 `form lp` (#332) is a known flake
   of a sibling ticket: record it, re-run that part once, report both. Any other red: stop and report.
   Do the docs (4) while gates run only if you can poll safely; otherwise after.
4. Docs, in the WORKTREE superproject (never the main checkout), one commit, plugin gitlink bump as a second commit:
   - `.claude/skills/dse-verify/SKILL.md`: (a) line ~35, "Standing probe controls": point at the new patch, saved as
     `docs/superpowers/dse-overhaul/build-ledgers/gh254-gs61-torn-read/gh254-tool-probe-patch.py` (it replaces the SC-557
     patch on the new recorder); T's verdict = all 9 phases FAIL, each by the torn-run text or by counted-stale (which
     one depends on whether a write is in flight in some torn frame; both were seen); add T0, W0/W1, W2, W3, W4 with
     verdicts and one line each on what they prove. (b) lines ~35 and ~165-180: #254 is fixed: cause (the truncate
     inside `open(O_TRUNC)` waits for the filesystem's write-back of the previous write; harness-only), fix, GitHub
     proof (run 51101279542: 60/60 green, 8 copies the old rule would have failed). Three flakes still hold #333. Correct the
     old cause text there ("half done"), do not touch the other three scenarios' text. (c) add a CURRENT entry for this
     head with the gate numbers; mark the old one PREVIOUS, in the file's existing style.
   - `docs/handoffs/HANDOFF.md`: a short dated entry for #254 in the existing style, and update the #323 entry only
     where it says #254's fix is unproven.
   - `CONTRIBUTING.md`/`AGENTS.md` in the plugin: only if they name #254 or G-S61 as flaky (grep); same correction.
   - Copy the ledger to `docs/superpowers/dse-overhaul/build-ledgers/gh254-gs61-torn-read/`: decisions, the briefs, the
     reports, the probe patch, parser, TSV, summary, workflow diff, and the r3 control logs. NOT the runner-logs
     tarball, not r1b's logs (list them as dropped).
   - Plain short sentences. No CHANGELOG entry (no user-visible change).

Report `gh254-r5-land-gate-docs.md` here (10-line summary first): shas (plugin, superproject), every gate number, the two
sha256 pairs, load per part, docs touched. End your turn only when everything is finished; if a run outlives a call,
poll its own rc file yourself.
