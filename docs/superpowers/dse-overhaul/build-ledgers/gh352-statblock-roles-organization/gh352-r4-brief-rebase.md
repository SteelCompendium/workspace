# gh352 r4: rebase onto 24f96596, final static gates

`gh352-brief-common.md` and the ledger are binding. Plugin checkout P = `/home/scott/code/steelCompendium/worktrees/gh352-statblock-roles-organization/draw-steel-elements`. Your heavy script (PID 2351133) is alive: parts 1-6 are green, `lifecycle-part7` is waiting for the host lock, e2e comes after it. They must run on the REBASED head.

1. FIRST, at once: check that `lifecycle-part7.head` does not exist in your scratch folder (= part 7 has not started). Then `git -C P fetch origin` and rebase the two commits onto `origin/develop` = `24f96596`. `CHANGELOG.md` is the likely conflict: keep both entries whole, under `## Unreleased`. If part 7 HAS started, do not touch P until `lifecycle-part7.exit` exists, then rebase before e2e gets the lock; if e2e has started too, stop and return STATUS: NEEDS_CONTEXT.
   After the rebase: `git range-diff ceb80e08..4cf683b2 24f96596..HEAD`; only the changelog context may differ. Check no conflict markers remain and that part 7 had not started in between.
2. Do NOT build, delete `main.js`/`styles.css`, or run jest in P while the heavy script is alive. Run the final static gates in a fresh scratch clone of P at the new head (`git clone P <your private scratch>/gh352-r4-clone`, `npm ci`): tsc, lint, lint:review, jest, build, sha256 of `main.js` and `styles.css`. For jest set `DSE_TOKEN_MAP_PATH=/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/D3-token-map.md` so the two token-coverage tests run. Expected jest: 15936 passed / 2 skipped (15923 + 13), 347 suites + 1 skipped; explain any difference. `styles.css` must be `9209e985...`.
3. Write `gh352-r1-implement.md` (report for all rounds, executive summary of at most 10 lines) with everything but the part 7 and e2e results, which you mark as pending. No push.

End your turn with STATUS: REBASED, the new head sha, range-diff result, static numbers, both hashes. The owner reads part 7 and e2e from their logs.
