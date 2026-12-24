# SC-758 independent review brief

## 1. Context
- Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc758-index-order-stable/decisions.md. Implementer's brief and
  report: sc758-brief-r1.md and sc758-impl-r1-report.md in the same folder. Treat their claims as unproven.
- Code: /home/scott/code/steelCompendium/worktrees/sc758-index-order-stable (branch sc758-index-order-stable). Diffs:
  `git -C <worktree>/steel-etl diff origin/main...HEAD` and `git -C <worktree> diff origin/main...HEAD`.
- You did not write this code. Do not edit tracked files or commit; work on copies for mutation checks. Never touch the issue tracker.

## 2. Task (small change, keep the review in proportion)
Spec, from the ticket: "Sorting by name and then by SCC code fixes it."
Execute, do not only read:
1. Mutation check: with the fix reverted in a scratch copy of steel-etl, are both new tests red? Does the test that adds one entry fail
   for the right reason?
2. Can two entries still tie on name AND SCC code (duplicate codes written twice, empty names)? Say what happens then.
3. Run `gen --config pipeline.yaml --all` twice: once as is, and once with one extra named entry of type `feature` added to a scratch copy of the
   Heroes source. Compare `_index/feature.md`: only the added line and the total may differ.
4. Is there any other generated file (all formats, SCC API, scc map, site output) whose order can change the same way? Check
   internal/site/ability_table.go (sorts on level, then name) for real ties in the generated class pages, and the other
   `sort.Slice` sites for non-unique keys. Report real cases only, as Follow-ups, with file:line and an example.
5. CHANGELOG bullet: true, plain, does not claim that the order changed "on each run" (ledger F1).
6. Commits: no AI attribution or co-author trailers, two-commit rule followed, pointer matches steel-etl HEAD, nothing generated is committed.

## 3. Gates
`go build ./...`, `go vet ./...`, `go test ./...` in steel-etl through
`devbox run -c /home/scott/code/steelCompendium/worktrees/sc758-index-order-stable -- bash <script file>`; record exit codes inside the script
file (devbox eats `$?` inline). Expected: rc 0, every package ok. After `gen`, restore generated dirt with
`git -C <worktree>/steelCompendium.github.io checkout -- docs/api/v1/` and `... clean -fdq docs/api/v1`.
Never run `steel-etl site` with pipeline.yaml (it can empty the tree); the only site config is ../v2/site.yaml.

## 4. Rules
- `git -C <absolute path>` for every git command. Private scratch folder:
  /tmp/claude-1000/s/281410877227/scratchpad/sc758-review/ . Write tool for scratch files. No `rm` with a variable or glob. No pkill/killall by pattern.
- Blocking foreground calls only, output to files. No background jobs or monitors. No wait-loop on a scratch filename.
- You cannot message me: for input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## 5. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc758-index-order-stable/sc758-review-report.md, opening with an executive summary
of at most 10 lines; if the write is blocked, return it inline. Findings by severity (HIGH/MEDIUM/LOW/INFO) with file:line, failure
scenario and prescribed fix. Final text: raw facts for the ticket-owner (verdict, numbers, artifact paths), no prose.
