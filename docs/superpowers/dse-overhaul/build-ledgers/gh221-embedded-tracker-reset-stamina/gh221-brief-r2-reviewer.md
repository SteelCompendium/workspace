# GH221 r2 brief: independent review of a tests-only commit, plus the full landing gates

## 1. Context to load
- Ledger dir (`$L`): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh221-embedded-tracker-reset-stamina/`. Read `decisions.md`, `gh221-brief-r1-implementer.md` (its section 6 footguns bind you too) and the executive summary of `gh221-r1-implementer-report.md`.
- Plugin repo (`$D`): `/home/scott/code/steelCompendium/worktrees/gh221-embedded-tracker-reset-stamina/draw-steel-elements`, branch `gh221-embedded-tracker-reset-stamina`, one commit `323512cb` on develop `ceb80e08`. `git -C $D fetch origin` first; if develop moved, report it and do NOT rebase.
- Workers never call the tracker (GitHub or Linear).
- You did not write this commit. Do not change it: report findings, I route the fixes. Revert any probe edit exactly and end with a clean `git -C $D status`.

## 2. Review (execute and probe, do not only read)
The claim: GitHub #221 (an embedded tracker shows 0/30 after "Reset encounter state") was already fixed by SC-576, and INIT-X08 (Reading view) / INIT-X09 (Live Preview) pin it. Try to refute both halves.
1. Can the tests pass while the bug is present? Check the selectors, that the tracker under test really is inside the embed, and that the assertions read the live card and not a stale or second copy.
2. Is the bug still reachable in an embed by a path the tests do not take? Read `rebuildFromWrittenReset` in `$D/src/elements/initiative/view.ts` and probe in a real Obsidian at least: Reset pressed right after the damage, before its write has landed; the same tracker embedded twice in one note (does the OTHER copy show full stamina?); a section embed (`![[note#heading]]`). Compare any oddity with the same steps in a plain note, so an embed fault is told apart from general behaviour.
3. Are the new cases stable? Run the two of them 5 times. Judge whether the "2 s without a DOM change" wait can hang or time out under load.
4. Fixture, manifest and README entries: correct and consistent with their neighbours.

## 3. Gates (full, required for landing)
Follow the `dse-verify` skill (`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`; read "The battery, in order", "Devbox wrapping", "Lifecycle and e2e notes", "THE exit-code footgun" and the first CURRENT entry only) for command shapes.
- Full `npm run e2e`: expected `OBSIDIAN-E2E done: 1033/1040 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` (develop's 1031/1038 plus the two new cases; the total is my arithmetic, not measured). Known load-time failures on this host: INIT-W10, POOL-C08, POOL-E06; if one fails, re-run it alone and report BOTH results.
- Lifecycle, all seven parts, one call per part (`npm run obsidian-lifecycle -- --part=N/7`): expected 21 · 16 · 9 · 4 · 7 · 4 · 4 = 65/65, 0 failed.
- `main.js` sha256 expected `226bc0f8cf0d0f181f4361d4d2f5ee9f27b86f4e2536c80ebee7d24b4e7c08c4`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`. If both match, shots, freeze and parity carry; do not run them.
- tsc, lint and jest were run by the implementer (jest 15913 passed / 2 skipped); do not repeat them unless you find a reason.
- The host lock is contended today by three other efforts. Wrap each heavy gate: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`, one lock hold per part. Never remove the lock file and never kill its holder. The wait for the lock can outlast the 10-minute tool limit: use `flock -w 540` and, when it gives up without the lock, simply call it again. Split the gates so that lock wait plus run time fits one foreground call; if the full e2e cannot fit, run it in the background with its exit code and log in uniquely named files in your scratch folder and poll those with short foreground calls until it ends. Do not end your turn while a gate is running.
- Scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh221-r2/`.

## 4. Report
`$L/gh221-r2-review-report.md`, opening with an executive summary of at most 10 lines. Findings by severity (HIGH / MEDIUM / LOW / INFO) with file:line, a failure scenario and a prescribed fix. Copy the gate logs into `$L` with a `gh221-r2-` prefix. If the report write is blocked, return it inline.
Return contract: your final text goes to the ticket-owner, not a human. Raw facts: verdict (LAND / FIX FIRST), findings, exact gate summary lines including any red run or re-run, develop sha at the end, and the absolute path of every evidence file. Say plainly what you did not run. If you need input, end with `STATUS: NEEDS_CONTEXT` and the question.
