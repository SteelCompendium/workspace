# SC-452 implementer brief, round 1

W = /home/scott/code/steelCompendium/worktrees/sc452-champion-stamina-footnote  (branch sc452-champion-stamina-footnote in every submodule)
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc452-champion-stamina-footnote/

## Context
Read LEDGER/decisions.md first (cause, rulings, the 4 champions), then W/AGENTS.md and W/steel-etl/AGENTS.md.
You never call the tracker, neither to read nor to post. Check paths before any write: all edits go under W, including
W/CHANGELOG.md. Never write under /home/scott/code/steelCompendium/workspace/ except your report in LEDGER.
Start: `git -C W/steel-etl fetch origin`, confirm HEAD == origin/main == fe61e56 (if main has moved, rebase onto it and say so).
Record the `go test ./...` baseline before editing.

## Task (ticket, verbatim)
"All 4 summoner champion statblocks in data-unified have `flavor: 'Stamina: Your maximum Stamina'`. That is the book's stamina footnote …
captured by the parser as flavor text. The statblock's own `stamina` field is `SPECIAL`." "Fix in the steel-etl summoner parser: do not
take the footnote as flavor. Consider whether the footnote text belongs on the stamina field instead."
Owner ruling: it does. Implement the "Owner rulings" section of the ledger exactly.

1. BEFORE: build steel-etl in W and generate the baseline output (gen --all, then site with `--config ../v2/site.yaml`). Read
   W/ARCHITECTURE.md and the justfile's deploy recipes for the command shapes, but NEVER run a deploy recipe. Copy the output to your
   scratch folder for a later diff.
2. TDD in W/steel-etl:
   - internal/content/statblock_parse.go (ParseStatblockFields): resolve SPECIAL cells from their footnote line, and keep that line out of
     flavor. Apply it before the label loops, so any stat label works. Leave firstFlavorParagraph's behaviour for its other callers unchanged.
   - internal/site/statblock_page.go (~line 305, Defenses): when a value ends in its own label, print it without the label
     (`Your maximum` over `Stamina`). Every other value must render byte-identically.
   - Tests: the champion shape; a SPECIAL cell with no footnote stays SPECIAL; real flavor before the grid plus a footnote after it keeps
     the flavor and resolves the cell; a `Label: …` prose line whose cell is not SPECIAL is still treated as today; a footnote on a
     label other than Stamina; and a test over the REAL Summoner book: the 4 champions have stamina "Your maximum Stamina" and
     no flavor key. Show each new-behaviour test fails without the fix.
3. AFTER: generate again and diff against BEFORE, ignoring time-stamped fields. Expected: only output of the 4 champions and pages/aggregates
   that contain them. List changed files by group, with counts. Anything else is a finding. Check:
   - all formats, books and unified: `stamina: Your maximum Stamina`, no `flavor`; md/md-linked BODY text unchanged;
   - md-dse and md-dse-linked: both the frontmatter and the ds-statblock code block;
   - site: the 4 champion pages, preview cards on the index pages, the class page and Read page; no champion card shows SPECIAL or
     the flavor line; no SCC code added, removed or renamed; no new gen/site warnings.
   Validate the 4 JSON records against W/data-sdk-npm/src/schema/statblock.schema.json.
4. Screenshots: serve the built site (W/v2 mkdocs; see W/v2/.repo-docs/development.md) and use the Playwright Chromium already in
   ~/.cache/ms-playwright. Take the demon-lords-aspect card BEFORE and AFTER at 1280px and 390px wide, the sticky header after scrolling at
   1280px, and one preview card. Report whether the Stamina cell's text overflows its box or collides with a neighbour at any
   of these widths (measure scrollWidth against clientWidth). Do NOT fix layout in v2; report it.
5. Docs: if a doc in W/steel-etl/docs or W/steel-etl/AGENTS.md describes statblock flavor or stamina parsing, add one or two sentences
   there. A bullet at the top of `## Unreleased` in W/CHANGELOG.md, plain words: what a reader of the site or data sees, including that
   tools reading `stamina: "SPECIAL"` on the 4 champions now get "Your maximum Stamina", ending `(SC-452)`.

Out of scope, do not touch: anything in W/v2, W/draw-steel-elements or W/data-sdk-npm; the book sources; roll-line/effect parsing (a concurrent
effort, sc751, is in it).

## Commits
W/steel-etl: `fix(content): … (SC-452)`, committed before each gen/site run. W superproject: CHANGELOG.md only. No submodule pointer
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
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc452-impl-r1/ with uniquely named files. The scratchpad is
  shared. Never key a wait on a scratch file's contents: a stale one may match.
- No `rm` with a variable path or glob; no pkill/killall by pattern (kill only a PID you started); never delete `.superpowers/`.
- Run each gate as one blocking foreground call, output redirected to a file. No background jobs, no monitors. The one exception is the
  local web server for screenshots: start and stop it inside the same script, on an unusual port.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc452-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, changed-output groups, absolute
paths of evidence, including the screenshots and the BEFORE and AFTER output folders). List `Drive-by fixes:` and `Follow-ups:` separately.
