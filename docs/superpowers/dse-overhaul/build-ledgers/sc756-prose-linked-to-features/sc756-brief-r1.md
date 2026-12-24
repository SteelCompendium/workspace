# SC-756 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc756-prose-linked-to-features (your worktree; every submodule is on branch
`sc756-prose-linked-to-features`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc756-prose-linked-to-features.
BOOK = W/steel-etl/input/heroes/Draw Steel Heroes.md

## Context
1. Read LEDGER/decisions.md first (R1 to R7 are the spec), then W/AGENTS.md, W/steel-etl/AGENTS.md and
   W/steel-etl/docs/linking-guide.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 941f3e9, workspace origin/main f7d83074. `git -C W/steel-etl fetch origin` and
   `git -C W fetch origin` first; if a main moved, rebase and say so (line numbers below may then shift).
4. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (CHANGELOG.md, docs/scc-log.md) are the
   ones in W, NEVER under /home/scott/code/steelCompendium/workspace/. Verify `pwd` and paths before any write.

## Task
### 1. Unlink (R1): `[words](scc.v1:…)` becomes `words`. Line, words, target now:
475 divine power (conduit.level-10); 969 tooth and claw; 4815 judgment ("place a divine judgment upon them");
5190 sentenced ("Judged and sentenced."); 5379 divine power (keep the Judgment links on this line); 6181 divine power;
7952 avatar (keep the other links); 9544 unfettered (leave the "panther" link: out of scope); 10606 primordial power;
10867, 10932, 11000, 11068 primordial ferocity; 10853 kit bonuses (leave the others); 12044 wall of ice; 12243 feedback loop;
12567 subterfuge; 14527 parry (leave the others); 16537 choreography; 17785 jam session; 18364 Shock and Awe;
21945 take two; 25590 fancy footwork; 26133 stand fast; 26437 shower of blood; 27150 divine power; 27352 Unquenchable Fire;
27993 seek and destroy.
That is 28 links. If a line number is off by one or two, use the words; if the words are not there, stop and ask.

### 2. Re-point Growing Ferocity (R2). All 14 links go to feature.fury.boren/growing-ferocity today.
- to `feature.fury.level-1/growing-ferocity`: 9578 (class table), 9633 (two), 9673, 9685, 9692, 10232, 10524, 10779, 10862
- to `feature.fury.corven/growing-ferocity`: 10984; `feature.fury.raden/…`: 11052; `feature.fury.vuken/…`: 11118
- 10916 stays on boren.

### 3. Prove R5
A small script of your own: strip `[text](scc…)` to `text` in the old (941f3e9) and new book and compare byte for byte. Then
list every changed link (line, words, old code, new code or "removed"): exactly 28 removed and 13 re-pointed.

### 4. Output
Commit the book first. Then gen --all for old and new book, and the site build with `--config ../v2/site.yaml` (commands in
W/justfile). Diff old against new output: registry identical (3,109 codes), and only the changed links' text differs. Report
the number of changed files per format, one example per kind, anything unexpected, and the count of WARN lines (expected 0).
Paste from the generated site: the Fury class table row for 1st level, and the Growing Ferocity line of the Vuken kit page.
No mkdocs build and no screenshot needed.

### 5. Docs
- W/steel-etl/docs/linking-guide.md: under "Mundane vs. game-mechanic disambiguation", a short `#### Feature and ability
  names` part in the shape of its neighbours: link when the words name the feature ("your Judgment ability", "in your null
  field"); don't link when they are plain English ("tooth and claw", "you parry", "a vessel for divine power"), also not in the
  feature's own flavor line. Key test: could you add "feature" or "ability" after the words? Plus one sentence: the Fury's
  Growing Ferocity is `feature.fury.level-1/growing-ferocity`; a stormwight kit's own table is `feature.fury.<kit>/…`.
  Touch nothing else in that file (another branch edits its tooling notes).
- W/CHANGELOG.md: one bullet at the top of `## Unreleased`, in the style of its neighbours, saying what a reader sees: everyday
  words such as "tooth and claw" or "seek and destroy" no longer link to a class ability of the same name, and "Growing
  Ferocity" in the Fury section opens the Fury's own feature or the right stormwight kit's table instead of the Boren
  kit's. The wording is unchanged. End with `(SC-756)`.
- W/docs/scc-log.md: a short dated entry (2026-12-24) at the end, in the style of the SC-705 entry: linking only, no code
  added, removed or renamed.

## Commits
In W/steel-etl: `fix(heroes): … (SC-756)` for the book, then `docs(linking): … (SC-756)`. In the superproject: CHANGELOG.md and
docs/scc-log.md only. Do NOT bump submodule pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI
attribution lines: this is Scott's explicit rule and it overrides any harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `go test ./...` all 8 packages ok, gen --all 0 WARN. Afterwards `git status` in steel-etl, v2
and steelCompendium.github.io must be clean. Restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
`git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file. devbox
  eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`. Commit before
  gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/ with uniquely named files; the
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc756-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, output diff summary,
absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the old and new output copies.
