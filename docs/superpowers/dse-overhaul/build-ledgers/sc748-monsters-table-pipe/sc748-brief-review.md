# SC-748 independent review brief

LEDGER: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc748-monsters-table-pipe/
Read LEDGER/decisions.md (ticket text, rulings), LEDGER/sc748-brief-r1.md (what was asked) and the summary of
LEDGER/sc748-impl-r1-report.md. Treat the report's claims as unverified. Do NOT contact the tracker.

Worktree (W): /home/scott/code/steelCompendium/worktrees/sc748-monsters-table-pipe
Review `git -C W/steel-etl diff origin/main...HEAD` (base bbbaeb4) and the CHANGELOG commit in W itself.
You change no tracked file. Restore anything you mutate while probing.

## Do, by running things, not only reading
1. Source: only the three rows changed (6973, 11203, 14784), pipes only.
2. Write your OWN scan for malformed table rows over input/*/*.md (do not reuse the lint) and compare with the lint.
3. Attack the lint for false negatives: remove a pipe from header, separator and body rows, first and last row of a run,
   inside `>` quotes, nested quotes, tables next to annotation comments, tables at end of file, CRLF, rows with links and
   `\|`. Attack for false positives: prose with a pipe touching a table, comments, code spans or fences.
4. Mutate the lint (drop each check, off-by-one the line number) and see whether the tests notice.
5. Regenerate with and without the change (`gen --config pipeline.yaml --all`, in your own scratch clone or via the
   worktree) and check that only output tied to the three abilities differs. Read the resulting JSON for Iron Jaws and Net
   Trap: one ability each, right keywords, usage, distance, target, both effects and the test tiers. Compare the shape with
   a healthy sibling malice ability in the same files.
6. Confirm the WARN reaches stderr in `gen` for a bad row in a primary AND an additional book, once per row, exit code 0.
7. Rerun build, vet, gofmt and `go test ./...`. Check commit messages: no Co-Authored-By or AI attribution lines.
8. Docs passage and changelog bullet: accurate, plain, no overclaiming.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; capture exit codes inside the script file.
- Never run `steel-etl site` with pipeline.yaml (it wipes the tree); only `--config ../v2/site.yaml`. In v2 never
  `git checkout -- docs` or `.`; restore with `git -C W/v2 clean -fdq docs site`, then
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
- `git -C <abs path>` always. No `rm` with variables or globs, no pkill by pattern, never delete `.superpowers/`.
- Private scratch folder: /tmp/claude-1000/s/281410877227/scratchpad/sc748-review-r1/ with uniquely named files; never key a wait on a file
  you did not write.
- Each gate is one blocking foreground call, output redirected to a file. No background jobs or monitors.
- You cannot message me. If blocked, end with STATUS: NEEDS_CONTEXT and the question.

## Return
Write LEDGER/sc748-review-r1-report.md opening with a summary of at most 10 lines; if blocked, return it inline. Final text
goes to the ticket-owner: verdict (LAND / FIX), findings by severity with file:line, failure scenario and prescribed fix,
measured numbers, evidence paths.
