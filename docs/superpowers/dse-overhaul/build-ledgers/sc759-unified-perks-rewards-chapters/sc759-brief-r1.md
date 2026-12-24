# SC-759 round 1: implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc759-unified-perks-rewards-chapters/decisions.md (findings F1-F4, decisions D1-D5: they are the spec).
- Work ONLY in W=/home/scott/code/steelCompendium/worktrees/sc759-unified-perks-rewards-chapters (branch `sc759-unified-perks-rewards-chapters` in the superproject and
  every submodule). Verify `pwd` before any write. Workspace-level files (CHANGELOG.md, ARCHITECTURE.md, docs/) live in YOUR worktree's superproject, W/...,
  never under /home/scott/code/steelCompendium/workspace/.
- Bases: steel-etl 941f3e9, superproject f7d83074. First `git -C W/steel-etl fetch origin` and `git -C W fetch origin`; if origin/main moved, rebase on it and state the new sha.
- You never call the issue tracker, not to read and not to post.
- Read W/steel-etl/AGENTS.md (dev environment, "Keeping docs in sync").

## 2. Task
`SCCToFilePath` (internal/output/generator.go) and its twin `sccToRootPath` (internal/scc/resolver.go) leave the book out of the path. In the cross-book unified tree,
five codes then share two paths and the last book written wins. Implement D1-D4.

Suggested shape (deviate if the code argues for it, and say why):
- `RunSharedOutputs` (internal/pipeline/pipeline.go) has the full item list before anything is written. Compute there, once, the codes whose derived path is shared by
  another DISTINCT code, and the path each gets: `<parent>/<book dir>/<file>`. The book dir is the configured `output.dir` of the code's book (primary `book:` or an entry in
  `books:`), so it equals the en/books/<dir> folder name. Decide and report what happens for a code whose book is not in the config.
- One path function shared by all unified generators (md aggregate and its `_index`, json, yaml, md-linked, md-dse, md-dse-linked), the scc map, AND the link resolver
  used by the two linked variants. Both link directions must be right: links TO a moved chapter, and relative links written INSIDE a moved chapter (one folder deeper).
- The per-book generators keep today's behaviour (zero value = today's rule). The SCC API keeps today's behaviour.
- Final check (D4): after the rule, two distinct codes on one path is an error naming both codes and the path. The same code appearing twice is not a clash; keep today's
  behaviour for that. Consider paths that differ only by letter case: report whether any exist today, do not add handling.
- The result must not depend on book order.

Test first. At least: (a) two and three books with the same chapter code: every format has every chapter, nothing at the shared path, unshared paths unchanged; (b) `_index` links
each point at an existing file; (c) linked variants: a link to a moved chapter and a link from inside a moved chapter resolve to existing files; (d) reversed book order gives the
same tree; (e) the D4 error; (f) scc-to-path entries match real files. Record the red output on the unfixed code for (a)-(c).

Docs (part of done), current state only, short:
- W/ARCHITECTURE.md: the unified row/section states the path rule and the D4 failure.
- W/docs/scc-reference.md only if it states how a code maps to a unified path; the same for steel-etl docs (grep for SCCToFilePath and "unified" first). Doc comments on both path functions.
- W/CHANGELOG.md: one bullet under `## Unreleased`, main list, in the style of the neighbouring "Data:" bullets, in plain words: the unified data now has every book's Perks and
  Rewards chapters, in a folder per book (`chapter/heroes/perks.md`); `chapter/perks.md` and `chapter/rewards.md` no longer exist; links to those chapters used to open
  another book's chapter and now open the right one, in the data files and, after a compendium sync, in the Obsidian plugin. End with (SC-759).

Do not gofmt whole files if that touches unrelated lines. Other problems go in the report under `Follow-ups:`; small obvious local fixes you made under `Drive-by fixes:`.

Commits: in steel-etl `fix(output): ... (SC-759)`; then one in the superproject with the docs AND the steel-etl pointer bump. No co-author trailer and no AI attribution in any
commit message (Scott's rule; it overrides any harness default). Do not push. Touch no other submodule.

## 3. Gates (foreground, output to files; report numbers)
`devbox run -c W -- bash <script file>`. Go is not on the system PATH. Devbox eats `$?` inline, so record exit codes inside the script file.
- `go build ./...`, `go vet ./...`, `go test ./...` in steel-etl: rc 0, every package ok.
- Real output: BEFORE changing code, build the base binary, run `gen --config pipeline.yaml --all` from W/steel-etl, and copy W/data/data-unified/en, W/steel-etl/output/scc-to-path.json and
  W/steelCompendium.github.io/docs/api to your scratch folder. After the fix run it again and `diff -r`. Expected:
  - en/books: 0 differences. SCC API: only generated timestamps.
  - en/unified, each of the six formats: 2 files gone, 5 added (net +3). md: also `_index/chapter.md` (still Total: 29, 5 lines changed). md-linked and md-dse-linked: files that link
    to these chapters change, only in those link targets. md, json, yaml, md-dse: no other file changes.
  - each moved md/json/yaml/md-dse file is byte-identical to its en/books/<book>/<format>/ twin.
  - every relative .md link in unified md-linked and md-dse-linked that pointed at an existing file before still does; count dead links before and after.
  State the measured number for each.
- Site: build before and after with `./steel-etl site --config ../v2/site.yaml` (NEVER with pipeline.yaml: it can empty the tree) and compare v2/docs: 0 differences.
- Afterwards restore generated dirt: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md` (never a blanket checkout of docs/),
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`. End state: `git status --short` clean in the
  superproject and every submodule. Leave W/data as your final gen produced it, for the reviewer.

## 4. Rules
- `git -C <absolute path>` for every git command, never `cd X; git ...`.
- Write tool for scratch files; private scratch folder /tmp/claude-1000/s/281410877227/scratchpad/sc759-impl-r1/ . No `rm` with a variable or a glob. Never pkill/killall by pattern.
- Each gate is one blocking foreground call, output redirected to a file. No background jobs, no monitors, no waiting for a notice.
- Never key a wait-loop on a scratch filename or its contents.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## 5. Report
Write /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc759-unified-perks-rewards-chapters/sc759-impl-r1-report.md, opening with an executive summary of at most 10 lines.
If that write is blocked, return the report inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, paths of every log), no prose.
