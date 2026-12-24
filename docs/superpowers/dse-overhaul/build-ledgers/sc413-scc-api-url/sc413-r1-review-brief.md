# SC-413 round 1 review brief: independent reviewer

## 1. Context

- Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/decisions.md` (rulings and
  owner calls), then `sc413-r1-brief.md` beside it (what was asked). Form your own view of the diff BEFORE
  reading the implementer's `sc413-r1-report.md`.
- Worktree `/home/scott/code/steelCompendium/worktrees/sc413-scc-api-url`. Review
  `git -C <wt>/steel-etl diff cb2f05cf61e872cff9d042eb45ea29e6aa25e3ce..HEAD` and the superproject commit(s)
  over `cbb6d42118584d8abd6cb406658e3fa5b518eab0`.
- You do not edit the branch and never call the tracker.

## 2. Task

Ticket ask, verbatim: "make the API `url` match the site's actual Browse path (the same flatten rules the site
builder applies, e.g. the `statblock/` segment drop and advancement-features flatten), with a test that every
emitted `url` resolves to a built page."

Execute and probe; do not only read. At least:

1. Run gen `--all` and site yourself and check, with your own script rather than the implementer's test, that
   every entry in scc.json, types.json, resolve/* and the alias files points at a page that exists and whose
   frontmatter `scc` is that entry's code. Cross-check against the redirect target in `v2/docs/scc/<code>/index.html`.
2. Confirm the site output is byte-identical between base and branch over the same data (the refactor touches
   the function that places every page on the site).
3. Try to make the tests pass while the behaviour is wrong: break each path rule in turn in a scratch copy and
   check a test fails. Check the real-corpus test cannot pass vacuously or skip silently where it should run.
4. Check no test can write outside its temp dir (`site.Build` wipes its `docs_dir`).
5. Edge cases: a primary-only `gen` (no `--all`) from an empty `data/`; a missing or malformed `site.yaml`; a code
   whose book is absent from `books:`; a kit id that matches a non-kit ability parent, or a kit in another book;
   a code matching no section or more than one.
6. Is there still any second copy of the path rules anywhere?
7. Docs: `site-builder.md` and the CHANGELOG bullet are accurate; commit messages carry no AI attribution.

## 3. Gates

`go build ./...`, `go vet ./...`, `go test ./...` in steel-etl: 0 failures. API entries: 3,097 expected, 0
unresolved (it was 685 at base).

Mechanics:
- Go is only inside devbox: `devbox run -c <abs worktree path> -- bash <script file>`; record exit codes inside the
  script file; never pipe a gate into `tail`.
- `site` is run ONLY with `v2/site.yaml` or a temp copy of it, never `pipeline.yaml`.
- `git -C <absolute path>` for every git command. Run gates as blocking foreground calls with output redirected to a
  file; no background jobs or monitors; never key a wait-loop on a scratch filename or its contents.
- Scratch only in `/tmp/claude-1000/s/281410877227/scratchpad/sc413-r1-review/`. No `rm` with a shell variable or
  glob, no `pkill` by pattern. For mutation probes use a scratch copy of the repo, not the worktree.
- Leave the worktree clean. Restore generated files only with:
  `git -C <wt>/v2 clean -fdq docs site`, `git -C <wt>/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`,
  `git -C <wt>/steelCompendium.github.io checkout -- docs/api/v1/`.

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/sc413-r1-review.md`, opening with
an executive summary of at most 10 lines (inline if the write is blocked). Findings by severity with file:line, a
failure scenario and a prescribed fix. Your final text goes to the ticket-owner, not a human: raw facts only
(verdict, shas, measured numbers) plus the path of every artifact. You cannot message me; if you need input, end your
turn with `STATUS: NEEDS_CONTEXT` and the question.
