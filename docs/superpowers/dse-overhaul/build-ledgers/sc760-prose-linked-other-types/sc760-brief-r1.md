# SC-760 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc760-prose-linked-other-types (your worktree; every submodule is on branch
`sc760-prose-linked-other-types`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc760-prose-linked-other-types.
BOOK = W/steel-etl/input/heroes/Draw Steel Heroes.md

## Context
1. Read LEDGER/decisions.md first (R1 to R7 are the spec), then W/AGENTS.md, W/steel-etl/AGENTS.md and the "Linking Rules"
   part of W/steel-etl/docs/linking-guide.md. SC-756 did the same job for feature links; its report shows the method:
   /home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc756-prose-linked-to-features/sc756-impl-r1-report.md
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 01c7be5, workspace origin/main 76e1d315. Fetch both first (`git -C W/steel-etl fetch origin`,
   `git -C W fetch origin`). If a main moved, rebase and say so; if the BOOK changed, line numbers in the TSV shift, so match
   by context and report it.
4. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (CHANGELOG.md, docs/scc-log.md) are the
   ones in W, NEVER under /home/scott/code/steelCompendium/workspace/.

## Task
### 1. Apply LEDGER/sc760-changes.tsv to BOOK
One row per link: line, nth_link_on_line (counting every `[…](scc…)` on that line from 1, before any edit), words, old_code,
action, context (links stripped, the link in double square brackets). 252 rows.
- action REMOVE (239 rows): `[words](scc.v1:code)` becomes `words`.
- action = a code (13 rows): the link keeps its words and gets that code. In two rows the link text also grows to the whole
  name: 5240 `[Saint](…)'s Vigilance` becomes `[Saint's Vigilance](…saints-vigilance)`, 6897 likewise `[Saint's Tempest](…)`.
Do it with a script that checks words and old_code on every row before it writes, and fails on any mismatch. While you go
through the contexts: if a row looks wrong under R2 to R5, apply it anyway and list it in your report.

### 2. Prove R6
A separate script: strip `[text](scc…)` to `text` in the old (01c7be5) and new book, compare byte for byte. Count links:
exactly 239 fewer, 13 with a new code. All 13 new codes exist in the registry.

### 3. Output
Commit the book first. Then gen --all and the site build for old and new book, in mirrored copies under your scratch folder as
the SC-756 report describes (commands in W/justfile), so W/v2 and W/steelCompendium.github.io are not written. Compare:
registry identical, file sets identical, and with links stripped the outputs identical except the API `generated` timestamps.
Report the baseline registry count you measure, changed files per format, and WARN lines (expected 0). If a non-link field
changes anywhere (for example a parsed value), stop and report it. Paste from the generated site: the 2nd-Level Order Features
table, the Fury's Furious Change effect line, and the Level/XP table header ("XP for Double Speed").

### 4. Docs
- W/steel-etl/docs/linking-guide.md: under "Mundane vs. game-mechanic disambiguation", after "Feature and ability names", a
  short `#### Rules, complications, titles, careers, kits and perks` part in the shape of its neighbours. Link: "at the start
  of your turn", "your familiar", "the Monarch title". Don't link: "turn invisible", "vines burst forth", "lightning speed",
  "no interest in", "followers of Cavall", "a bounty hunter". Key test: would the page the link opens explain the word as it is
  used in this sentence? Plus one sentence: "animal form" is `feature.elementalist.level-2/disciple-of-the-green` in the
  Elementalist's rules, `feature.fury.stormwight-kits/aspect-benefits-and-animal-form` in the Fury's, and the complication only
  in its own section. Touch nothing else in that file (another branch, SC-755, edits its tooling notes).
- W/CHANGELOG.md: one bullet at the top of `## Unreleased`, in the style of its neighbours: in the Heroes book, everyday words
  no longer link to a rule, complication, title or other entry of the same name ("turn invisible", "a bounty hunter",
  "lightning speed" are plain text), and "animal form" in the Elementalist and Fury rules opens the class's own feature instead
  of the Animal Form complication. The wording is unchanged. End with `(SC-760)`.
- W/docs/scc-log.md: a short dated entry (2026-12-24) at the end, in the style of the SC-756 entry: linking only, no code
  added, removed or renamed; 239 links removed, 13 re-pointed (name the four targets groups).

## Commits
In W/steel-etl: `fix(heroes): … (SC-760)` for the book, then `docs(linking): … (SC-760)`. In the superproject: CHANGELOG.md and
docs/scc-log.md only. Do NOT bump submodule pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI
attribution lines: this is Scott's explicit rule and it overrides any harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `go test ./...` all packages ok (8 with tests), gen --all 0 WARN. Afterwards `git status` in
steel-etl, v2 and steelCompendium.github.io must be clean.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file. devbox
  eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`. Commit before
  gen/site runs. Never `git checkout -- docs` or `.` in v2.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc760-impl-r1/ with uniquely named files; the
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc760-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, output diff summary,
absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the old and new output copies.
