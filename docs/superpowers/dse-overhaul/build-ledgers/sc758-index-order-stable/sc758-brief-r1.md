# SC-758 round 1: implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc758-index-order-stable/decisions.md
- Work ONLY in the worktree /home/scott/code/steelCompendium/worktrees/sc758-index-order-stable (branch `sc758-index-order-stable`
  in the superproject and in every submodule). Verify `pwd` before any write. The workspace-level files (CHANGELOG.md) live in
  YOUR worktree's superproject, never under /home/scott/code/steelCompendium/workspace/.
- Bases: steel-etl 0a3984f, superproject 9374a0de. First: `git -C <worktree>/steel-etl fetch origin` and
  `git -C <worktree> fetch origin`; if origin/main has moved past those, rebase your branch on it and state the new sha.
- You never call the issue tracker, not to read and not to post.
- Read <worktree>/steel-etl/AGENTS.md (dev environment, and "Keeping docs in sync").

## 2. Task
The spec, from the ticket: "Sorting by name and then by SCC code fixes it."

In steel-etl `internal/output/aggregate.go`, `AggregateGenerator.Finalize()` sorts each type's entries with `sort.Slice` on `name`
only. Entries with equal names (Censor's and Conduit's "Blessing of Life") have no defined order.

IMPORTANT correction to the ticket (ledger F1): repeated runs on the same source are identical. The tied entries get reshuffled when
the number of entries of that type changes. Do not write a comment, commit message or changelog line that says "on each run".

Do, test first:
1. Tests in `internal/output/aggregate_test.go`, both red before the fix:
   a. Same-named entries written in non-SCC order come out in SCC-code order, and names still sort first. Assert the exact line order.
   b. The user-visible fault: build an index with many entries (well over 12; Go's sort uses a stable insertion sort at 12 or fewer,
      so a small fixture proves nothing), including many tied names. Build it again with one extra, unrelated entry. The original
      entries' lines must keep the same relative order. Record the red output of (a) and (b) on the unfixed code in your report. If
      (b) is not red on the unfixed code, change the fixture until it is.
2. The fix: compare name, then `sccCode`. Keep the style of the file. One short comment giving the reason is enough.
3. CHANGELOG.md (superproject): one bullet under `## Unreleased`, in the main list (not Internal), in the style of the
   neighbouring "Data:" bullets, plain words. Content: the md `_index` lists in the data repo now keep same-named entries in a fixed
   order (by SCC code), so adding or removing one entry no longer moves unrelated lines; the next data update moves some
   same-named lines once. End with (SC-758).

Do NOT gofmt the whole file if that touches unrelated lines (check `gofmt -d` first). Do not change other sort sites. Any other problem you
notice goes in the report under `Follow-ups:`; obvious local fixes you made under `Drive-by fixes:`.

Commits (two): one inside steel-etl (`fix(output): ... (SC-758)`), one in the superproject containing CHANGELOG.md AND the
steel-etl pointer bump. No co-author trailer and no AI attribution in any commit message (Scott's rule). Commit after each
coherent step. Do not push.

## 3. Gates (all in the foreground, output to files; report the numbers)
Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc758-index-order-stable -- bash <script file>`. Go is not on the
system PATH. Devbox eats `$?` in inline commands, so record exit codes inside a script file.
- `go build ./...`, `go vet ./...`, `go test ./...` in steel-etl: rc 0, every package ok.
- Real output check. The unfixed output is saved in
  /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc758-index-order-stable/probe-base/run-1/ (never write there).
  Build your binary, run `gen --config pipeline.yaml --all` from <worktree>/steel-etl, then compare
  <worktree>/data/data-unified/en/unified/md/_index/ with run-1. Expected: the same set of files; for every file the same lines when
  both sides are sorted; only feature.md, statblock.md, trait.md, ability.md, chapter.md may differ in order; every tied group in
  the new output is in SCC-code order. State the number of moved lines per file.
- Afterwards restore generated dirt: `git -C <worktree>/steelCompendium.github.io checkout -- docs/api/v1/` and
  `git -C <worktree>/steelCompendium.github.io clean -fdq docs/api/v1`. End state: `git status --short` clean in the superproject
  and in steel-etl.

## 4. Rules
- Use `git -C <absolute path>` for every git command, never `cd X; git ...`.
- Use the Write tool for scratch files; private scratch folder:
  /tmp/claude-1000/s/281410877227/scratchpad/sc758-impl-r1/ . No `rm` with a variable or a glob. Never pkill/killall by pattern.
- Run each gate as one blocking foreground call. No background jobs, no monitors, no waiting for a notice.
- Never key a wait-loop on a scratch filename or its contents.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## 5. Report
Write /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc758-index-order-stable/sc758-impl-r1-report.md, opening with an
executive summary of at most 10 lines. If that write is blocked, return the report inline. Your final text goes to the ticket-owner:
raw facts only (verdict, shas, numbers, paths of every log), no prose.
