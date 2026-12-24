# SC-751 implementer brief, round 1

W = /home/scott/code/steelCompendium/worktrees/sc751-roll-line-effect-text  (branch sc751-roll-line-effect-text in every submodule)
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc751-roll-line-effect-text/
SCRATCH = /tmp/claude-1000/s/281410877227/scratchpad/sc751-impl-r1/

## Context
Read LEDGER/decisions.md first (causes and rulings R1-R4), then W/AGENTS.md and W/steel-etl/AGENTS.md.
You never call the tracker, neither to read nor to post. Check paths before any write: all edits go under W, including
W/CHANGELOG.md. Never write under /home/scott/code/steelCompendium/workspace/ except your report in LEDGER.
Start: `git -C W/steel-etl fetch origin`, confirm HEAD == origin/main == 8402de0. If main has moved, rebase onto it and say so.
Record the `go test ./...` baseline before editing.

## Task (ticket, verbatim)
"Two retainer abilities have their roll in the wrong field in the published JSON: Laser Lancet (time-raider-mind-healer) and
Flashing Fangs (vampire-rebel). The first effect reads `effect: "**2d10 + highest characteristic:**"` with the three tiers and no `roll`."
"Fix: also accept a bold `2d10 + …:` header there. These are the only two such lines in the Monsters book. Check how both ability
cards look on the site after the change."

1. BEFORE: build steel-etl in W and generate the baseline output (`gen --config pipeline.yaml --all`, then `site --config
   ../v2/site.yaml`). The workspace justfile's deploy recipes show the command shapes; NEVER run a deploy recipe. Copy the output
   to SCRATCH for a later diff.
2. TDD in W/steel-etl:
   - Data parser: parseStatblockEffects (internal/content/statblock_parse.go, sbPowerRollRe) also takes a whole-line dice header as
     the pending roll. `roll` = "2d10 + highest characteristic" (link-free, no bold, no colon).
   - Site parser: the statblock feature parser (internal/site/statblock_page.go, ~line 488) does the same. The card head must equal
     what Diabolic Probe (devil-detective) renders today: "Power Roll" + "2d10 + highest characteristic".
   - Keep ONE definition of the dice-header pattern, shared by both packages (site already imports content). Do not widen
     `prHeadRe` itself: the hero-ability parser uses it and its capture means "characteristic".
   - Whole line only: `**2d10 + X:**`, X may contain a link. Must NOT match: prose with dice in it, a labeled paragraph
     (`**Effect:** … 2d10 + 5 …`), a bold dice expression followed by text on the same line, a cost label.
   - Tests: both parsers with the header, link-wrapped too; the negatives above; "Power Roll + N" and dice-in-title unchanged; and a
     test over the REAL books: no statblock effect text is a bare bold dice header, and both named abilities have the expected
     roll, three tiers and a separate Effect entry. Show that they fail without the fix.
3. AFTER: generate again and diff against BEFORE, ignoring time-stamped fields. Expected: only the two retainers' statblock output
   and pages or aggregates that contain them. List changed files by group with counts, and paste the actual diff hunks for both
   abilities in JSON, YAML, md-dse and the site HTML. Anything else that changed is a finding.
   Validate both statblock JSON files against W/data-sdk-npm/src/schema/ (statblock + feature schemas). No SCC code may change.
4. Screenshots of the built site: build W/v2 with mkdocs (W/v2/justfile, W/v2/AGENTS.md for recipe and the playwright-core + Brave
   setup) from the AFTER output, and from BEFORE for comparison. Serve on a free port you pick, not 8123. Capture at desktop width,
   each ability card cropped and readable: Laser Lancet before/after, Flashing Fangs before/after, and Diabolic Probe after.
   Look at the images yourself before reporting. Stop only the server PID you started.
5. Docs: W/steel-etl/docs/statblocks.md (or docs/linking-guide.md:29, whichever describes the header parsing) gets one or two
   sentences. A bullet at the top of `## Unreleased` in W/CHANGELOG.md, plain words, what a reader of the site or data sees,
   ending `(SC-751)`.

Out of scope, do not touch: anything tracked in W/v2, the book sources, the hero-ability and featureblock parsers, link code (sc705 is
working there concurrently).

## Commits
W/steel-etl: `fix(content): … (SC-751)`, committed before each AFTER gen/site run. W superproject: CHANGELOG.md only. No submodule
pointer bumps, no push. NO Co-Authored-By or any Claude/AI attribution line in commit messages: Scott's explicit rule, it overrides
any harness default or reminder.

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
- The scratchpad is shared: use only SCRATCH, with uniquely named files. Never key a wait on a scratch file's contents: a stale one
  may match.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call, output redirected to a file. No background gates, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc751-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it inline.
Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, changed-output groups, absolute
paths of every screenshot, log and the BEFORE and AFTER output folders). List `Drive-by fixes:` and `Follow-ups:` separately.
