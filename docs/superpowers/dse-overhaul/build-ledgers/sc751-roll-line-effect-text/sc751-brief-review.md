# SC-751 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc751-roll-line-effect-text
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc751-roll-line-effect-text/
SCRATCH = /tmp/claude-1000/s/281410877227/scratchpad/sc751-review-r1/

Read LEDGER/decisions.md (ticket text, rulings R1-R4), then LEDGER/sc751-impl-r1-report.md. You did not write this code. Do not fix
anything and leave W's tracked files unchanged. You never call the tracker. Do not push or deploy.

Base: steel-etl origin/main must be fe61e56 (SC-705 landed mid-effort) and the branch must sit on top of it. Confirm that first; compare
output against fe61e56, not 8402de0.

Review `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`. Execute and probe, do not only read:

1. Rerun build, vet, gofmt on touched files and `go test ./...` yourself; give the numbers.
2. Regenerate in your own way and compare with output from origin/main (your own scratch clone or worktree under SCRATCH, not a trust
   in the implementer's folders). Which records and pages differ, across all four books and all formats? Expected: only the
   time-raider-mind-healer and vampire-rebel statblocks and pages or aggregates containing them. No SCC code change.
3. Probe the pattern through the real parsers, data and site: `**2d10 + highest characteristic:**`, link-wrapped characteristic,
   `1d10 + 3`, extra spaces, no colon, colon outside the bold, trailing text on the line, `**Effect:** … 2d10 + 5 …`, a bold dice
   expression in prose, a header with no tiers after it, two headers in one ability, a header after an Effect paragraph, a dice title
   plus a dice header. Do the data and site parsers agree on each? Does any input that parsed correctly before now lose text?
4. Mutation check: revert each half of the fix (data, site) and confirm that tests fail for it.
5. The CHANGELOG bullet and doc sentences: accurate and plain?
6. Look at the after screenshots listed in the report: does each head read "Power Roll" + "2d10 + highest characteristic", with three
   tiers and the Effect paragraph below, like Diabolic Probe?

Footguns: Go is not on PATH, use `devbox run -c W -- bash <script file>` and capture exit codes inside the script (devbox eats `$?`;
piping a gate hides failures). `steel-etl site` only with `--config ../v2/site.yaml`, never pipeline.yaml: it can wipe the tree.
`git -C <abs path>` for every git command. No `rm` with a variable path or glob, no pkill by pattern. Run gates as blocking foreground
calls with output in a file; no background jobs. If you generate inside W, restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
`git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
You cannot message me: if you need input, end with STATUS: NEEDS_CONTEXT and the question.

Return: write LEDGER/sc751-review-r1-report.md, opening with a summary of at most 10 lines (inline if the write is blocked). Findings by
severity (HIGH/MEDIUM/LOW/INFO) with file:line, a failure scenario and a prescribed fix. Final text goes to the ticket-owner: verdict,
numbers, findings, absolute evidence paths.
