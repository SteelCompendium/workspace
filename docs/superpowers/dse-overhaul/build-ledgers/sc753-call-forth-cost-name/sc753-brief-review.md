# SC-753 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc753-call-forth-cost-name  (branch sc753-call-forth-cost-name)
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc753-call-forth-cost-name/

You did not write this change. Review `git -C W/steel-etl diff origin/main...HEAD` and the CHANGELOG.md commit in the W superproject.
Read LEDGER/decisions.md (ticket text, rulings), sc753-brief-r1.md (what was asked) and sc753-impl-r1-report.md (claims, unverified).
You never call the tracker. Do not edit, commit or push anything on the branch; do probes in scratch or revert them.

## Execute and probe, do not only read
1. Run build, vet, gofmt and `go test ./...` yourself. Take the package counts from your own run at origin/main and at HEAD.
2. Generate output at origin/main and at HEAD yourself (a scratch git worktree or clone for the base, never re-pointing W) and
   diff. Every changed file must trace to one of the 20 Summoner abilities in the ledger. Check that no SCC code changed.
3. With your own script, not the implementer's test: over all four books, list each heading ending in a cost suffix, its `@cost`
   and its published JSON name and cost. Report any mismatch, missing cost, or name with a leftover `(…)`.
4. Try to break the pattern: what else can now match or stop matching, among all callers of CleanHeading / the cost
   extractor (monster, featureblock, dynamic terrain, project, rule, trait cards, render_subtree, feature_source_check)?
5. Mutate: undo the regex change, then the AbilityParser fallback, then the @cost-wins order. Does a test fail each time?
6. Rendered site: call-forth page, class page, ability table, Read page: cost once, in the cost slot, name clean? Is the copied
   source on the card (`data-src`) still sensible?
7. Schema-validate the 20 abilities against W/data-sdk-npm/src/schema/feature.schema.json.
8. Changelog wording true and plain; commit messages carry no AI attribution lines.

9. Scope addition (last section of decisions.md): Minion Bridge's `**1 Essence:**` effect must publish as `cost`, not `name`, in both
   records and on the site card. So the expected set in step 2 is 21 abilities. With your own script, compare every effect's
   name/cost across all JSON between base and HEAD: only this one may move. Mutate both places (data path and site card) too.

Known, out of scope: SC-754 (v2 feature browser JS prints `1 + Essence` on one card).

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`, exit codes captured inside the script file; never pipe a gate through tail.
- Never run `steel-etl site` with pipeline.yaml; only `--config ../v2/site.yaml`. Never run a deploy recipe.
- `git -C <abs path>` always. Restore generated files ONLY with `git -C W/v2 clean -fdq docs site`,
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md` and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
  Leave W clean.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc753-review-r1/. Never key a wait on a scratch file's contents.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Each gate is one blocking foreground call, output to a file. No background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc753-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it inline.
Findings by severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, a failure scenario and a prescribed fix; verdict LAND or FIX FIRST.
Final text goes to the ticket-owner: raw facts, and absolute paths of evidence.
