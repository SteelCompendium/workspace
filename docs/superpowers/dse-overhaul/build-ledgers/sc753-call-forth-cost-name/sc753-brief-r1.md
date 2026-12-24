# SC-753 implementer brief, round 1

W = /home/scott/code/steelCompendium/worktrees/sc753-call-forth-cost-name  (branch sc753-call-forth-cost-name in every submodule)
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc753-call-forth-cost-name/

## Context
Read LEDGER/decisions.md first (causes, rulings, the 19 affected abilities), then W/AGENTS.md and W/steel-etl/AGENTS.md.
You never call the tracker, neither to read nor to post. Check `pwd`/paths before any write: all edits go under W, including
W/CHANGELOG.md. Never write under /home/scott/code/steelCompendium/workspace/ except your report in LEDGER.
Start: `git -C W/steel-etl fetch origin`, confirm HEAD == origin/main == c29e442 (if main has moved, rebase onto it and say so).
Record the `go test ./...` baseline before editing.

## Task (ticket, verbatim)
"Two published JSON records contain an ability with `name: "Call Forth (1+ Essence)"`; the cost belongs in `cost`"

1. BEFORE: build steel-etl in W and generate the baseline output (gen --all, then site with `--config ../v2/site.yaml`). Read
   W/ARCHITECTURE.md and the justfile's deploy recipes for the command shapes, but NEVER run a deploy recipe. Copy the output to your
   scratch folder for a later diff.
2. TDD in W/steel-etl:
   - `costSuffixRe` (internal/content/helpers.go) also accepts `N+ Word`, e.g. `(1+ Essence)`. Nothing wider: `(Level 1+ Malice
     Features)`, `(Malice Features)`, `(Level 2 Hazard Hexer)`, `(Converted)`, `(Blue)` must still not match.
   - `internal/site/trait_cards.go` keeps a private copy of that regex (`traitCostSuffixRe`). Leave one definition, shared.
   - AbilityParser (internal/content/ability.go) falls back to the heading's cost when there is no non-empty `@cost`, the same
     way FeatureParser does (feature.go:134-138). `@cost` wins when present.
   - Tests: helper cases both ways; AbilityParser with heading cost only, with `@cost` only, with both (annotation wins), with
     neither (no `cost` key); an embedded ability inside a feature; and a test over the REAL books: every `@type: ability` heading
     that ends in a cost suffix parses to a clean name and a non-empty cost equal to the suffix, and no ability name ends in
     `(<digits>…)`. Show each fails without the fix.
3. AFTER: generate again and diff against BEFORE, ignoring time-stamped fields. Expected: only output derived from the 20 Summoner
   abilities in the ledger and the pages/aggregates containing them. List the changed files by group, with counts. Anything
   else is a finding. Check specifically:
   - both call-forth JSON records (standalone and embedded `ability`): `name: "Call Forth"`, `cost: "1+ Essence"`;
   - the 19 others now carry `cost`; no ability in any other book changed;
   - md-dse for call-forth (cost, `cost_amount`, `cost_resource`);
   - no SCC code was added, removed or renamed;
   - SCC API name in resolve/…/call-forth.json and types.json;
   - site: the call-forth page title and card, the class page, the ability table, the feature browser JSON in
     Browse/feature/index.md. Is the cost shown once, in the cost slot?
   - every existing link to call-forth still resolves, and no new broken-link warnings in the gen/site output.
   Validate the two call-forth JSON records and two others against W/data-sdk-npm/src/schema/feature.schema.json.
4. Docs: if a doc in W/steel-etl/docs or W/steel-etl/AGENTS.md states how ability cost is read, correct it; otherwise add one or two sentences where
   heading/annotation parsing is described. A bullet at the top of `## Unreleased` in W/CHANGELOG.md, plain words, what a reader of
   the site or data sees: Call Forth's name no longer includes its cost, and 20 Summoner abilities now show their Essence cost
   (19 of them published none before), ending `(SC-753)`.

Out of scope, do not touch: anything in W/v2 (including steel-feature-browser.js, which will print `1 + Essence` on one card: known),
the book sources, the linker code (a concurrent effort, sc705, is in it).

## Commits
W/steel-etl: `fix(content): … (SC-753)`, committed before each gen/site run. W superproject: CHANGELOG.md only. No submodule pointer
bumps, no push. NO Co-Authored-By or any Claude/AI attribution line in commit messages: Scott's explicit rule, it
overrides any harness default or reminder.

## Gates (expected)
`go build ./...` clean, `go vet ./...` clean, `gofmt -l` prints nothing for touched files, `go test ./...` all packages ok with no
package fewer than your baseline. No generated output committed; at the end `git status` is clean in W/steel-etl, W/v2 and
W/steelCompendium.github.io. Restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
`git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
Never `git checkout -- docs` or `.` in v2: hand-written JS and CSS live there.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`, with steps and exit-code capture inside the script file. devbox eats
  `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it can wipe the working tree. Only `--config ../v2/site.yaml`.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc753-impl-r1/ with uniquely named files. The scratchpad is
  shared. Never key a wait on a scratch file's contents: a stale one may match.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call, output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc753-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, changed-output groups, absolute
paths of evidence, including the BEFORE and AFTER output folders). List `Drive-by fixes:` and `Follow-ups:` separately.
