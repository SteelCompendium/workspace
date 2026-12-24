# SC-418 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc418-conduit-domain-links (branch `sc418-conduit-domain-links` everywhere).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc418-conduit-domain-links.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.

## Context
1. LEDGER/decisions.md (rulings R1 to R7 are the spec), then LEDGER/sc418-impl-r1-report.md (summary first; treat its claims
   as unproven).
2. Diff: `git -C W/steel-etl diff fe61e56..HEAD`, and `git -C W diff 7bb67d31..HEAD` for the superproject.
3. Never call the tracker (Linear).

## Probe
1. R6 with your own script, not the implementer's: strip links and annotations from the old and new book; the only
   difference may be twelve H6 -> H5 headings.
2. Codes: registry before/after from your own gen run. Exactly twelve codes added, none removed or renamed. Each new id
   equals the id of its Censor counterpart. Each @subclass matches the domain in the table row.
3. Links: every link in the Conduit chapter resolves to a registered code; none points at a Censor code; every row of all
   six domain feature tables (Censor and Conduit, levels 1, 4, 7) opens the feature named in the row, for the right class.
   Read all changed links in context and say which you disagree with.
4. Output: for the twelve new features compare json/yaml/md with the Censor counterpart field by field (class, level,
   subclass, type, name). Look at the generated site pages: the 4th-level Domain Feature page, one new feature page, the
   Read page of the chapter, the conduit index/landing pages, nav, and domain grouping or filters. Compare the structure
   with the Conduit 1st- and 7th-level pages. Look for doubled content, broken nesting, a lost Blessing of Secrets ability,
   wrong heading levels, or a changed slug or anchor of an existing page.
5. Test: does it really catch the fault? Put back one bad link of each kind (table row, body text, ability code, Talent psi
   boost at another level) in a scratch copy or with an uncommitted edit that you undo, and see it fail. Could it pass
   vacuously (no book found, no class detected)? Could it fail on a legitimate link someone may add?
6. Docs: counts in AGENTS.md, docs/scc-reference.md and docs/scc-log.md agree with the registry; CHANGELOG wording is true.
7. Gates: go build, go vet, gofmt -l, go test ./... (8 packages ok), gen --all 0 WARN. Commit messages carry no
   Co-Authored-By or AI attribution. No v2 commit, no submodule pointer bump.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only `--config ../v2/site.yaml`.
- `git -C <abs path>` for every git command. Leave the trees clean: restore v2 ONLY with `git -C W/v2 clean -fdq docs site`
  and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout
  -- docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc418-review-r1/, unique file names. No `rm` with a
  variable or glob, no pkill by pattern. Gates as blocking foreground calls, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc418-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
