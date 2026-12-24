# SC-418 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc418-conduit-domain-links (your worktree; every submodule is on branch
`sc418-conduit-domain-links`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc418-conduit-domain-links.

## Context
1. Read LEDGER/decisions.md first. Its findings and rulings R1 to R6 are the spec. Then W/AGENTS.md, W/steel-etl/AGENTS.md,
   and W/steel-etl/docs/linking-guide.md (link format and "covers whole words" rules).
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main fe61e56. `git -C W/steel-etl fetch origin` first; if main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (AGENTS.md, CHANGELOG.md, docs/scc-log.md,
   docs/scc-reference.md) are the ones in W, NEVER under /home/scott/code/steelCompendium/workspace/.

## Task
1. BEFORE snapshot: gen for all books, then the site build with `--config ../v2/site.yaml`; copy the output aside for
   diffing (exact commands in W/justfile; gen writes to W/data).
2. Content, W/steel-etl/input/heroes/Draw Steel Heroes.md (line numbers are for fe61e56):
   - R1: the twelve headings under "4th-Level Conduit Domain Features Table" (7181-7240). Copy the shape of the Conduit
     1st-level section (6352 on) and the Censor 4th-level section (5477 on), including the @subclass of each domain.
     Expected ids are those of `feature.censor.level-4/*` for the same names, e.g. saints-epiphany.
   - R2: all 32 links. Conduit chapter is lines 6178-7972. When done, no link in it points at a censor code.
   - R3: the nine unlinked rows, the "Improved Hands of the Maker" row, and the two "Invocation of the Heart" mentions.
   - R4: the six "free [triggered action]" links (6858, 7016, 7272, 7634, 7639, 7646) and the two "morning light" ones
     (4975, 6427). Read the three other links to feature.conduit.level-1/triggered-action in context and report whether
     they mean the class feature; change nothing there.
   - R6: write a small check that strips `[text](scc...)` to `text` and drops `<!-- @… -->` lines, and shows old and new
     differ only in the twelve heading levels. Report the result.
3. Test (R5), next to the existing corpus tests in internal/content (see the SC-705 mid-word link lint tests for how they
   find the books). Show that it fails on the old source (list how many it reports) and passes on the new one. Keep it a
   test; no new lint in gen or validate.
4. AFTER: gen + site again and diff against BEFORE. Expected: twelve new codes, nothing removed or renamed, changed link
   targets, and the 4th-level Domain Feature page now built like the 1st- and 7th-level ones. Report the registry total and
   the heroes total before and after (expected 3,097 -> 3,109 and 1,963 -> 1,975; if they differ, say why), the number of
   added/changed files per format, every KIND of change with one example, and anything unexpected. Paste the md and the json
   of one new feature and compare it field by field with its Censor counterpart. Check that every link target in the
   Conduit chapter exists in the registry. Confirm gen prints 0 WARN lines.
5. Site look: build the site HTML only if W/justfile or v2 docs give a cheap way to serve one page; if so take a screenshot
   of the Conduit 4th-level Domain Feature page before and after. If it takes the full mkdocs build, skip it and paste the
   generated v2 markdown of that page before/after into the report.
6. Docs, in W: a dated entry (2026-12-24) at the end of docs/scc-log.md in the style of its neighbours; docs/scc-reference.md
   and the AGENTS.md SCC summary where they state the code counts (AGENTS.md: numbers only); a bullet at the top of
   `## Unreleased` in CHANGELOG.md in plain words, what a reader sees (the Conduit domain tables now open the Conduit version
   of each feature, and the twelve 4th-level domain features have their own pages), ending `(SC-418)`. In
   steel-etl/docs/linking-guide.md one short rule: when several classes have a feature of the same name, link the one that
   belongs to the class whose section you are in.

## Commits
In W/steel-etl: the content fix, then test + docs (two commits, style `fix(heroes): … (SC-418)`). In the superproject:
AGENTS.md, CHANGELOG.md, docs/scc-log.md and docs/scc-reference.md only. Do NOT bump submodule pointers and do NOT push.
Commit nothing in v2. NO Co-Authored-By or any Claude/AI attribution lines in commit messages: this is Scott's explicit rule
and it overrides any harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `gofmt -l` clean on touched files, `go test ./...` all 8 packages ok. No generated output
committed: afterwards `git status` in steel-etl, v2 and steelCompendium.github.io must be clean. Restore v2 ONLY with
`git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file.
  devbox eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`. Commit before
  gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc418-impl-r1/ with uniquely named files. The
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc418-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, output diff summary,
absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the BEFORE and AFTER output copies.
