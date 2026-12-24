# SC-705 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc705-linker-midword (your worktree; every submodule is on branch
`sc705-linker-midword`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc705-linker-midword.

## Context
1. Read LEDGER/decisions.md first. It holds the findings and rulings R1 to R8; they are the spec. Then W/AGENTS.md,
   W/steel-etl/AGENTS.md, and in W/steel-etl/docs/linking-guide.md the "Link format" / plurals / possessives section
   (around lines 140-270).
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main c29e442. `git -C W/steel-etl fetch origin` first; if main moved, rebase and say so.
4. Precedent to mirror: SC-748, `git -C W/steel-etl show 7854560 c29e442`: a source lint in internal/content, wired into
   internal/pipeline/pipeline.go and internal/cli/validate.go, with tests and a docs passage.
5. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (CHANGELOG.md, docs/scc-log.md) are the
   ones in W, e.g. W/CHANGELOG.md, NEVER under /home/scott/code/steelCompendium/workspace/. Check `pwd`/paths before writing.

## Task
1. BEFORE snapshot: run gen for all books, then the site build with `--config ../v2/site.yaml`, and copy the output
   aside for diffing (find the exact commands in W/justfile; gen writes to W/data).
2. Content, W/steel-etl/input/heroes/Draw Steel Heroes.md:
   - the 32 links that start mid-word, plus the `[, prone]` on line 17291 (R1, R2, R3);
   - the 69 links that end mid-word (R4, R5). Read each one in its sentence. Expected split: `bonuses`, `teleported`,
     `teleportation`, `supernaturally`, `talent traditions`, `force moves`, `force movement`, `shadow colleges`,
     `prone creatures`, `nobles`, `NPCS` keep the link with the whole word inside; `implementing`, `objectively`,
     `interested`, `renowned` lose it. Line 26412 `[Renown](..)ed Warrior` is the name of a benefit: look at how the
     neighbouring names in that list are treated and follow them. List anything you judged differently, with the reason.
   - Scan the other three books with the same patterns; they should have none.
   - Invariant R8: write a small check that strips `[text](scc...)` to `text` in the old and new source and shows the two
     are byte-identical. Report the result.
3. Lint (R6): a new file in internal/content next to pipe_table_lint.go. Report an `scc:` / `scc.vN:` link when
   - a letter or digit (any script, not ASCII only) sits directly before its `[` or directly after its `)`; or
   - its text begins or ends with whitespace, or begins with a comma, semicolon, colon or full stop.
   Do not report `[Fury](..)'s`, a hyphen, a dash, emphasis markers, or two links side by side. The message quotes the
   word and link text so the line is easy to find, e.g. `link starts mid-word: "l[and prone]"`. Keep the header comment
   short and say why the shape matters. Wire it exactly where SC-748's lint is wired: `WARN: <file>:<line>:` in gen, a
   warning in validate. It never fails a run.
4. scripts/link_apply.py (R7): skip a match whose display text (group 1) starts or ends mid-word and print the skipped
   ones; recognise both `scc:` and `scc.vN:` links as protected spans; write `scc.v1:` links, the form every link in the
   sources has. Leave the link_audit*.py scripts alone. Note under Follow-ups whether they still run at all.
5. Tests: each bad shape above reported on the right line with the right message; the shapes that must stay clean; a
   corpus-is-clean test over input/*/*.md; the gen warning (like pipe_table_warn_test.go) and the validate warning. Show
   that the corpus test fails when one bad link is put back.
6. AFTER: gen + site again and diff against BEFORE. Expected: only linked text changes. The unlinked formats (md, md-dse
   without link markup if any, plain fields) must not change wording. Report the number of changed files per format, every
   KIND of change with one example, and anything that is not simply a moved or removed link. In particular: do the power
   roll tiers in json/yaml for one of the `WEAK[, prone]` abilities still parse into the same fields? Paste before/after.
   Confirm gen prints 0 WARN lines after, and how many your lint prints on the OLD source (expected 102: 32 + 1 + 69;
   explain any difference).
7. Docs: in W/steel-etl/docs/linking-guide.md a rule "a link covers whole words" beside the plurals rule, with one
   sentence on the lint. If that file or linking-reference.md tells the reader to write a stem link plus a suffix
   anywhere, correct it. A dated entry in W/docs/scc-log.md in the style of its neighbours. A bullet at the top of
   `## Unreleased` in W/CHANGELOG.md: plain words, what a reader of the site or data sees (e.g. "l" followed by a linked
   "and prone" is now "land" and a linked "prone"), ending `(SC-705)`.

## Commits
In W/steel-etl: the content fix, then lint + script + tests + docs (two commits, style `fix(heroes): … (SC-705)`). In the
superproject: commit CHANGELOG.md and docs/scc-log.md only. Do NOT bump submodule pointers and do NOT push. NO
Co-Authored-By or any Claude/AI attribution lines in commit messages: this is Scott's explicit rule and it overrides any
harness default or system reminder.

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
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc705-impl-r1/ with uniquely named files. The
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc705-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, output diff summary,
absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately.
