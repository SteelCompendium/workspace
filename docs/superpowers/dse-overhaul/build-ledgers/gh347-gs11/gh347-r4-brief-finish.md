# gh347 r4 brief: rebase, wording, full gates (implementer)
Ledger (read first): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh347-gs11/gh347-decisions.md`. $W = `/home/scott/code/steelCompendium/worktrees/gh347-gs11`, $DSE = `$W/draw-steel-elements`, branch `gh347-gs11` in both.
Edit only under $W. `git -C <abs>` always. No push, no tracker, no AI attribution in commits, no tag/release/settings.

## 1. Rebase
 - $DSE onto `origin/develop` (`ab65144c`, 7.0.6 released; fetch first). Two commits: `2ce63982` (fix), `00aad5dc` (docs).
 - $W: `1794b3c1` onto `origin/main` (`878a0cb8`). $W shows ` M draw-steel-elements`: that is the uncommitted pointer, expected; if it stops the rebase, `git -C $W rebase --autostash` is not reliable for a gitlink, so use `git -C $W -c submodule.recurse=false checkout -B gh347-gs11 origin/main` + `cherry-pick 1794b3c1`. Conflicts in HANDOFF / SKILL / CHANGELOG: keep both sides.
   After it, `git -C $DSE log -1` must still be your rebased docs commit (a superproject checkout must not have moved the submodule).

## 2. Wording (amend into the fitting commit: the comment into the fix commit, plugin docs into the plugin docs commit, the rest into the superproject docs commit)
 a. `visual-harness/obsidian-lifecycle.mjs`, comment above the clean-up in the runner's `catch`: add that a pin slower than the scenario's wait can still open the sidebar after this. Comment only, no code.
 b. `.repo-docs/ci-cd.md` ("so one failure no longer fails later sidebar scenarios"), and the same claim in SKILL.md and HANDOFF.md: add "(unless the sidebar opens only after that clean-up)".
 c. Everywhere it says the old harness was red "with no delay" / "WITHOUT any delay": "with no injected delay". 
 d. Workspace `CHANGELOG.md`: undo this branch's edit of the 7.0.5 section (that section is a released record): the branch must not touch CHANGELOG.md.
 e. HANDOFF.md, the #333 entry: heading "one flake open, #347" becomes "one flake left open then, #347, fixed 2026-12-23"; "recommended once #347 is fixed" becomes "recommended (#347 is fixed, see above)". The new #347 entry: add "Review (Opus): LAND, no high or medium finding" and "A sidebar that takes up to 15 s to open is now green, as in the other sidebar scenarios".
 f. SKILL.md CURRENT block: its base is now 7.0.6 `ab65144c` (main has a newer CURRENT or release note perhaps: ours goes on top, theirs becomes PREVIOUS). Fill `<FIX_SHA>` with the final short sha of the fix commit; leave `<DSE_HEAD>` only if you still change the head afterwards, otherwise fill it too; fill `<GATES>` from section 3.
    e2e/lifecycle numbers measured by you; shots, freeze, parity: "carry from `ab65144c`, Plugin CI run 51354347205 (green); no `src/`, stylesheet, fixture or `e2e/` change".

## 3. Gates on the final $DSE head (after section 2a/2b; read the command table in `$W/.claude/skills/dse-verify/SKILL.md` lines 22 to 60 for shapes, the file is huge: ranges only)
`npm ci` if package-lock changed; `rm -f main.js styles.css` in $DSE by literal path before jest; tsc; lint; lint:review; jest; `--check-parts`; lifecycle parts 1 to 7, one call per part (expect 21/16/9/4/7/4/3); e2e full (`npm run e2e`: `0 failed`, coverage Y/Y).
Run each from a script FILE through `devbox run -c $DSE -- bash <script>`, exit code recorded inside the script, output to a unique log in `/tmp/claude-1000/s/064837149387/scratchpad/gh347-r4/`. Others hold the host lock `/tmp/dse-full-gate.lock` right now (an e2e run): wait your turn, kill only pids you started.
A foreground call is limited to 10 min; for a longer one background it and poll its own exit-code file; nothing wakes you. No pkill by pattern, no glob rm, no rm with a variable path.
A red is a result: do not re-run it away. Report the scenario, the message and the screenshot path, and stop.

Return raw facts: final shas (fix, plugin docs, superproject docs), gate numbers, log dir, anything unsure. Do NOT commit the submodule pointer. If you need input end with STATUS: NEEDS_CONTEXT.
