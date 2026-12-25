# GH358 r5 brief: rebase onto `29829577` (implementer)

Context: `decisions.md` and `gh358-r3-report.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/`; `gh358-r1-brief.md` sections 3 and 5 (gates, footguns) still apply. Worktree `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, branch `gh358` at `9030f837`. Never call any tracker, never push, no AI attribution in commits.

1. `git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop`. origin/develop must be `29829577`; if not, stop and report. Only `.repo-docs/architecture.md` is changed on both sides and a trial merge shows no conflict. If there is one, keep #342's text and our removals.
2. `git -C <plugin dir> range-diff 2a920d51..9030f837 29829577..gh358`: every commit must be `=`, apart from context lines in `.repo-docs/architecture.md`. Put the output in the report.
3. Grep the whole tree (Step G list in the r1 brief) and read the files #342 changed for any new text that describes a deleted thing as existing. If you find one, fix it in a new commit.
4. If `gh358-r4-review.md` in the ledger dir lists a finding that my resume message tells you to fix, fix it as prescribed in a new commit.
5. If `package.json` or the lock file changed between `2a920d51` and `29829577`, run `npm ci`.
6. Gates: tsc clean; lint 0 errors (base 1 warning); `lint:review` 0 errors, warnings no more than the base count (measure the base in a scratch copy if it is above 42); jest, expected 16290 - 16 = 16274 passed / 2 skipped without the shots cache, or one more passed and one fewer skipped with it, plus any test you add; build: `main.js` sha256 and size, `styles.css` sha256 (compare with a scratch build of `29829577`; it must be equal). Not lifecycle, e2e, shots, freeze, parity.
7. Report `gh358-r5-report.md`, executive summary of at most 10 lines first; inline if the write is blocked. Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r5-impl/`. Leave the tree clean, no process running. Final text to the ticket-owner: raw facts only.
