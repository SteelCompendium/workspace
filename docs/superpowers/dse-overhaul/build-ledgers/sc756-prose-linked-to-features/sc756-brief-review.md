# SC-756 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc756-prose-linked-to-features (branch `sc756-prose-linked-to-features`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc756-prose-linked-to-features.
BOOK = W/steel-etl/input/heroes/Draw Steel Heroes.md

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.
Never call the tracker (Linear).

## Order matters: do step 1 before you read the ledger or the diff
1. Independent sweep. With your own script, list every link in the CURRENT book to a `feature.*` code that is not
   `feature.*common*` and not in a table row (about 440), with the words around it. Read them all and write down each link
   where the words are plain English rather than the name of the feature, or where the target is the wrong feature for the
   place it stands in. Policy: W/steel-etl/docs/linking-guide.md. Do the same quick read for the common maneuver/action
   links in prose, and for table rows whose words differ from the target's name.
2. Then read LEDGER/decisions.md (R1 to R7 are the spec) and `git -C W/steel-etl diff 941f3e9..HEAD`. If a rebase moved the
   base, use `git -C W/steel-etl merge-base HEAD origin/main`. Compare with your own list: say which removed links you would
   have kept, and which remaining ones you would remove or re-point. SC-760 covers complication/title/career/kit/perk links:
   out of scope here.

## Probe
3. R5 with your own script: old and new book with links stripped are byte-identical. Exactly 28 links removed, 13 re-pointed.
4. Every feature link in the book resolves to a registered code. Registry identical before and after (your own gen run).
5. Output: gen --all plus site for old and new; every difference is explained by a changed link. Look at the Fury class page,
   the four stormwight kit pages, and the pages of three abilities whose flavor text changed (e.g. Seek and Destroy's namesake
   text in the gods chapter, Instant Retaliation, Raider's Awe). The Growing Ferocity links open the right page or table.
6. Docs: the linking-guide part, the CHANGELOG bullet and the scc-log entry are true and plainly worded.
7. Gates: go build, go vet, go test ./... (8 packages ok), gen --all 0 WARN. No Co-Authored-By or AI attribution in commit
   messages. No v2 commit, no submodule pointer bump, trees clean.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only `--config ../v2/site.yaml`.
- `git -C <abs path>` for every git command. Leave the trees clean: restore v2 ONLY with `git -C W/v2 clean -fdq docs site`
  and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout
  -- docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc756-review-r1/, unique file names. No `rm` with a
  variable or glob, no pkill by pattern. Gates as blocking foreground calls, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc756-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
