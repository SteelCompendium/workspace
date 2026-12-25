# SC-313 round 1: implementer brief

Goal: the data files for plain features and traits carry a real `effects` list (one entry per paragraph, list, table or tier table, in book order), not one entry holding the whole text. Nothing in the text may be lost, and site cards must not change.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc313-featureparser-structured-effects`. Read `L/sc313-decisions.md` first: its facts and calls C1 to C10 are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc313-featureparser-structured-effects`, branch `sc313-featureparser-structured-effects` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (df253f3 when this was written); same for the superproject (670a945d). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md` and `W/steel-etl/docs/statblocks.md` from line 139.

## Task

1. `W/steel-etl/internal/content/feature.go`: `FeatureParser` builds `fm["effects"]` from the section body per C3 to C9. The closest model is `extractOrderedEffects` in `ability.go`, but that one skips tables, the first italic line and Trigger, and knows no headings, so it cannot be used as it is. Share the tier-attachment logic if you can do so cleanly; reuse `classifyOrderedTier`, `IsCostLabel`, `JoinProseLine`, `linkDisplay`. An empty body sets no `effects`.
2. `W/steel-etl/internal/output/sdk_transform.go`: `transformTrait` uses the parser's list, falling back to today's single entry when there is none, and `buildTraitMetadata` adds `content` with the raw body when it is not empty (C1). `dse.go`'s `buildEffects` already reads `fm["effects"]`; check it does the right thing.
3. Check that links inside the new `effects` strings are resolved in every format (`md-linked`, `md-dse-linked`, …) as they are for abilities.
4. Tests, beside the existing ones: Studied Commander (two header-less tier lists, each on its own paragraph's entry); a "**Power Roll + X:**" header; a labeled paragraph, a cost label and a linked label; heading then prose, heading then label, two headings in a row, heading then table; a table after prose; a tight list, a list right under a prose line, and the companion-rules shape with indented paragraphs; a blockquote with its annotation comment; a one-paragraph body; an empty body; the `metadata.content` field. Show they fail without the fix. Add a check that no text is lost: for a body holding every block kind, the entries put back together give the body.
5. Docs: a short current-state note in `W/steel-etl/docs/statblocks.md` next to the `effects[]` rules, plus any line there or in `W/steel-etl/AGENTS.md` that this makes untrue. One bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors ("**Data: …**"), saying what data users get, that anyone who read `effects[0].effect` as the full text should now read `metadata.content`, and what users of the Obsidian plugin's compendium will see. Do not claim anything about the plugin you have not seen in the screenshots below.

## Evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs (JSON, YAML, md, md-linked, md-dse, md-dse-linked, `v2/docs`, the API files) in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. Show:

- The full diff, base against after, by kind of change with counts. Expected: `effects` and `metadata.content` of plain features and traits; the `effects` frontmatter key in the md formats and on those features' site pages; the API's `generated` timestamp. Name every other difference. Page bodies under `v2/docs` must be identical.
- A script, saved in L, that checks all plain features and traits: words of the entries put back together equal the words of the body, apart from C7; every one-paragraph feature has the same single `effects` entry as before; no entry breaks `feature.schema.json`'s `anyOf`. Print counts. My survey of older data gave 972 features, 273 of them with more than one block.
- The number of features by entry count, and the full `effects` of these six: tactician `studied-commander`, summoner `minions`, `essence` and `5th-level-circle-feature`, beastheart `companion-rules`, dwarf `runic-carving`.
- Before and after pictures of `studied-commander`, `essence`, `minions` and `5th-level-circle-feature` as the Obsidian plugin draws them, Steel theme, dark, from their `md-dse` `ds-feature` blocks. Use the visual harness in `W/draw-steel-elements/visual-harness` (its README explains `npm run shot-url` and `aliases.json`); set it up as local, uncommitted scaffolding and remove it afterwards. Save as `L/sc313-r1-<name>-before.png` and `-after.png`, look at each one, and say plainly whether the after is better or worse to read, and why.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-313)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean, `draw-steel-elements` included. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>` (for the plugin, `-c W/draw-steel-elements`); record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep the base and after outputs there when you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each coherent step, and squash at the end.

## Return

Write the full report to `L/sc313-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

If the spec meets a case it does not cover, choose the option that loses no text, and list the choice. Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
