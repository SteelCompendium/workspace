# SC-778 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc778-treasure-card-closing-quote/sc778-decisions.md` (cause, facts, rulings R1 to R5). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc778-treasure-card-closing-quote`, branch `sc778-treasure-card-closing-quote` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md`; never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (13c65d5 when this was written); same for the superproject (687bae91). Two other efforts are changing book sources in steel-etl (SC-776, SC-777), so main may move. Record the base you used, and build base and tip from the same one.
- Read `W/steel-etl/AGENTS.md` and `W/steel-etl/docs/site-builder.md`.

## Task

The ticket: "On the treasure list pages under Browse, the description on the three Color Cloak cards ends `meaning "ice.` with no closing quote mark. Displacing Replacement Bracer has the same fault." The cause is in the ledger. "The function is used by every card and page type, so a fix needs a before and after comparison of the whole site."

1. R1, in `W/steel-etl/internal/site/`: one helper that turns a raw frontmatter scalar into its value. A value in double or single quotes is decoded as YAML (`gopkg.in/yaml.v3` is already a dependency); anything else is returned as it is, so `10`, `true`, `null` and `[a, b]` behave as now. If decoding fails, return the raw value. Use it in `parseFrontmatterField`, in `parseFrontmatterList` and in the two trims in `bestiary_cards.go`. Grep for other code that strips quote marks from frontmatter by hand and treat it the same way.
   - `parseFrontmatterList` recognizes an inline list by a leading `[`. A quoted string that starts with a markdown link also starts with `[` once decoded, so test the raw value there. An inline list item may itself hold a comma inside quotes or a link.
   - The function runs for many fields on thousands of pages. Decode only quoted values, and report the `site` build time before and after.
2. R2: remove `unquote()` where it wraps a decoded value. Keep it where the input is something else, and say where that is.
3. R4: the five quoted ability names stay as they show today. Every place that reads `name` for display goes through one helper. Check by diff that no title, heading, menu entry, card name, table row, `data-` attribute or search title changes for these five.
4. Values can now contain quote marks, `<`, `&` or a backslash at their ends. Check every place the value goes into HTML attributes, JSON or YAML (`yamlScalar` does not escape a backslash) and fix what would break.
5. Tests, each shown to fail on the base code: a value ending in a quoted word, plain and single-quoted; a value wholly in quote marks; doubled apostrophes; a double-quoted value with `\"` and `\U0001D160`; a quoted string starting with a link, through both the field and the list reader; list items with the same shapes; a treasure card taken through the real index path; one of the five names. Also a test that unquoted values and a missing key behave as before.
6. Docs: correct the comments this makes wrong, and add to `site-builder.md` a short note on how frontmatter values are read, if it has a fitting place. `W/CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors: the four treasure cards, the spoken lines on ability pages and cards, and anything else a reader would notice. Say what a reader sees, not how it works.
7. v2: change and commit nothing there. If you find that a hand-written v2 source has to change, stop and return `STATUS: NEEDS_CONTEXT`.

## Builds and evidence

Build base and tip yourself, from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then run `mkdocs build` in `W/v2` for each (4 to 10 minutes). Copy each result to your scratch folder. Report:

- Data: no file differs from the base.
- Docs: compare every file. Sort all changed lines into groups by reason, with a count and one before/after example each. The groups the owner expects: a closing or surrounding quote mark restored, `''` now `'`, the musical symbol on Radical Fantasia. Every changed line must fit a group; list each one that does not. For the changed text, compare with the book source in `W/steel-etl/input/` and say whether the new text matches the book. List every page whose visible text changes.
- Built site: no broken link or anchor that worked in the base, and no search index entry that disappears or changes title.
- Screenshots at desktop width from the built site served locally, base and yours: the Color Cloak cards on `Browse/treasure/1st-echelon/trinket/`, and the Terror Manifest ability page. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each one yourself before reporting it.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (code count the same as the base). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok; the last run on main was 98.4%. If something fails, show whether it fails on the base too.

Commit in steel-etl, then the superproject (pointer, CHANGELOG) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc778-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc778-treasure-card-closing-quote/sc778-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` (obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
