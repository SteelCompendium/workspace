# SC-757 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc757-domain-feature-card-text (branch `sc757-domain-feature-card-text` everywhere).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc757-domain-feature-card-text.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.

## Context
1. LEDGER/decisions.md (rulings R1 to R6 are the spec), then LEDGER/sc757-impl-r1-report.md (summary first; treat its claims
   as unproven).
2. Diff: `git -C W/steel-etl diff f1db0fd..HEAD`, and `git -C W diff origin/main...HEAD` for the superproject (the ledger says so
   if the branch was rebased onto something newer).
3. Never call the tracker (Linear).

## Probe
1. Build base and branch yourself (gen --all, then site with v2/site.yaml) and diff the outputs. Only the text line of
   trait/feature cards on Browse listings, and the matching `flavor` values in the Search & Filter data on
   Browse/feature/index.md, may change, plus the one Beastheart source line of rulings R5 and R6 (site pages and data that carry it).
2. With your own script, not the implementer's: for every trait/feature leaf page, work out the feature's own opening
   paragraph from the frontmatter-stripped source page and compare it with the text on its card, in the listing and in the
   Search & Filter data. Report every mismatch, every empty card, and every card whose text comes from a nested feature.
3. Read the changed cards. Name any whose new text is worse for a reader than the old one, or shows leftover markup (link
   code, asterisks, `scc:`, HTML entities, a table row, an attribute list).
4. Code: can a feature's own text stand after its nested features, or its opening paragraph be inside a callout, table,
   list or tier panel? What happens when an ability is nested directly (`<article class="sc-ability">`)? Is the change the
   smallest one that does the job, and do the comments and site-builder.md tell the truth?
5. Tests: do they fail on the base code (check it: put the old function back in a scratch copy)? Do they use real markup?
6. CHANGELOG wording is true.
7. Gates: go build, go vet, go test ./... (8 packages ok), gofmt no worse than base, gen 0 WARN. Commit messages carry no
   Co-Authored-By or AI attribution. No v2 commit, no submodule pointer bump.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only v2/site.yaml.
- `git -C <abs path>` for every git command. For the base build use a scratch `git worktree`/clone at an absolute path you
  created, or the implementer's BEFORE copy after checking a sample of it. Leave the trees clean: restore v2 ONLY with
  `git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc757-review-r1/, unique file names. No `rm` with a
  variable or glob, no pkill by pattern. Gates as blocking foreground calls, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc757-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
