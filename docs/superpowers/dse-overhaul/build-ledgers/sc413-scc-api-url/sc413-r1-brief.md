# SC-413 round 1 brief: implementer

## 1. Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/decisions.md`
  (rulings and owner calls O1 to O4), then `steel-etl/AGENTS.md` in the worktree.
- Work only in `/home/scott/code/steelCompendium/worktrees/sc413-scc-api-url`. Code changes go in its
  `steel-etl/` submodule, branch `sc413-scc-api-url`, base `cb2f05cf61e872cff9d042eb45ea29e6aa25e3ce`
  (= steel-etl origin/main). Before anything: `git -C <worktree>/steel-etl fetch origin`, then rebase on
  `origin/main`; tell me if it has moved past that sha.
- Workspace-level files (`CHANGELOG.md`) live in YOUR worktree's superproject,
  `/home/scott/code/steelCompendium/worktrees/sc413-scc-api-url/CHANGELOG.md`, never under
  `/home/scott/code/steelCompendium/workspace/`.
- You never call the tracker (Linear), to read or to post.

## 2. Task

Ticket ask, verbatim: "make the API `url` match the site's actual Browse path (the same flatten rules the
site builder applies, e.g. the `statblock/` segment drop and advancement-features flatten), with a test that
every emitted `url` resolves to a built page."

Root cause (verified): `internal/site/build.go` `buildSection` (about lines 370 to 393) places a page with
`groupLandingIndexDest` / `GroupByBook` / `applyGroups`, then `hoistStatblockPath`, then
`flattenAdvancementFeaturesPath`. `rewriteSectionLinks` (about 1272 to 1302) holds a second copy of the same
sequence. `internal/output/scc_api.go` `resolveURL` applies none of it. Today's misses, 685 of 3,097: 527
statblock, 51 monster group, 48 featureblock, 29 chapter, 25 kit ability, 5 skill-group.

Required shape:

1. One path-mapping function in `internal/site`, used by `buildSection`, `rewriteSectionLinks` and the API
   writer. `internal/output` keeps no rules of its own: `matchesSectionIncludes` goes too, in favour of
   site's `matchesSection`. Preserve `buildSection`'s `parentName` result and its missing-book error, and
   `rewriteSectionLinks`'s current behaviour.
2. The disk check in `applyGroups` (does `<sourceDir>/kit/<x>.md` exist) becomes a caller-supplied predicate.
   `buildSection` and `rewriteSectionLinks` keep answering it from disk exactly as now. The API writer
   answers it from the SCC codes it was given, for the same book source, so its URLs do not depend on what is
   already in `data/`. That needs the full code set, so compute URLs in `Finalize`, not `WriteSection`.
3. URL suffix through the existing `mdPathToURLPath` (an `index.md` page is served at its folder).
4. `internal/pipeline/pipeline.go` (about line 508) swallows a `LoadSiteConfig` error, which makes every URL
   silently wrong. Report it on stderr as a `WARN:` line, matching how that package already warns.
5. Leave `sccmap.go` alone: `scc-to-path.json` maps to data-tree paths by design.

Tests (write them first and watch them fail):

- a. Table test for the mapping: statblock hoist, retainer, fixture featureblock hoist, advancement-features
  flatten, monster group landing, skill group landing, kit ability flatten, a non-kit ability left alone, a
  chapter in each of two books, a plain page.
- b. Fixture end-to-end test: a small temp source tree covering those shapes goes through `site.Build`, the
  API writer runs on the same codes and config, and every emitted `url` (scc.json, types.json, resolve/*,
  alias files) names a page that exists in the built docs dir AND whose frontmatter `scc` is that entry's
  code. "A page exists" alone would pass a URL that points at the wrong page.
- c. Real-corpus test: the same assertion over the real books and the real `../v2/site.yaml`, all outputs in
  `t.TempDir()`. Skip with a message when the inputs or `site.yaml` are absent, or under `-short`. Assert the
  entry count is well above zero so it cannot pass vacuously. Tell me its runtime.
- Then show the tests bite: temporarily break one rule, confirm b and c fail, restore.

⚠️ `site.Build` WIPES its `docs_dir`. In tests, override `DocsDir`, `SourceDirs`, `StaticContent` and
`Registry` as needed so no test can write outside its temp dir. After running them,
`git -C <worktree>/v2 status --short` must be empty.

Docs (part of done):
- `steel-etl/docs/site-builder.md`: "applied in the same two places" (about line 371) and the related lines
  near 16 to 22 now describe one shared function and three callers.
- `CHANGELOG.md` (worktree superproject), under `## Unreleased`, one user-facing bullet: SCC API `url`
  values for statblocks, featureblocks, monster and skill group pages, chapters and kit abilities now open
  the right page; 685 entries were wrong (SC-413).
- Do not commit generated output (`steelCompendium.github.io/docs/api`, `v2/docs`, `data/`). Do not deploy.

## 3. Gates (state the real numbers)

- `go build ./...`, `go vet ./...`, `gofmt -l` on the files you changed (expect no output),
  `go test ./...` in steel-etl: 0 failures. Record the pass count on the base sha first, for comparison.
- Real run: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml` (NEVER `pipeline.yaml`
  for `site`; it can wipe the tree). Commit your work before running it. Then count API `url`s with no built
  page (expect 0 of 3,097; report the total if it differs) and `url`s whose page carries a different `scc`
  (expect 0). Also compare each entry's old and new `url`: old = committed
  `steelCompendium.github.io` HEAD `docs/api/v1/scc.json`. Expect exactly the 685 broken ones to change; list
  any other change.
- Site output must be unchanged by the refactor. Build the site from the base sha and from your branch over
  the same data and `diff -r` the two docs trees; expect no difference. Use a separate steel-etl binary built
  from the base sha, and a temp copy of `site.yaml` with an absolute temp `docs_dir`.
- Afterwards restore generated files, with exactly these (never `git checkout -- .` or `docs/` in v2, which
  destroys hand-written source):
  `git -C <wt>/v2 clean -fdq docs site`, `git -C <wt>/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`,
  `git -C <wt>/steelCompendium.github.io checkout -- docs/api/v1/`, and `clean -fdq docs/api/v1/` there.

Mechanics:
- Go is only inside devbox. `devbox run -c /home/scott/code/steelCompendium/worktrees/sc413-scc-api-url -- bash <script file>`.
  Exit codes through `devbox run -- bash -c '...; echo $?'` are unreliable: record them from inside a script
  file, and never pipe a gate into `tail`.
- `git -C <absolute path>` for every git command, never `cd X; git ...`.
- Run each gate as one blocking foreground call, output redirected to a file. No background jobs or monitors.
  Never key a wait-loop on a scratch filename or its contents.
- Scratch: only in your own folder `/tmp/claude-1000/s/281410877227/scratchpad/sc413-r1-impl/`. No `rm` with
  a shell variable or a glob; no `pkill` by pattern. Never touch other efforts' folders under `.superpowers/`.

## 4. Commits

Two commits: the steel-etl change (code, tests, site-builder.md) inside the submodule, then in the superproject
the steel-etl pointer bump plus `CHANGELOG.md`. Stage only those paths. Do not push. No co-author trailers and
no AI attribution in commit messages: this is Scott's explicit rule and it overrides any default.

## 5. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/sc413-r1-report.md`,
opening with an executive summary of at most 10 lines. If that write is blocked, return the report inline.
List `Drive-by fixes:` and `Follow-ups:` separately. Your final text goes to the ticket-owner, not a human: raw
facts only (verdict, shas, measured numbers) plus the path of every artifact. You cannot message me; if you need
input, end your turn with `STATUS: NEEDS_CONTEXT` and the question.
