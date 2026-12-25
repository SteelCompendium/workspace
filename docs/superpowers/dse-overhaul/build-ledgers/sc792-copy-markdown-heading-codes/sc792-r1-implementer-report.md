# SC-792 round 1: implementer report

**DONE.** steel-etl `58a0654` on `4a529a4`; superproject `261e4e9c` on `83f1bfd8` (after the fix round below). Not pushed. All trees clean.
Stored copies holding `{data-`: 243 -> 0. Headings changed: 1,057; 512 gain a cost, each equal to the old `data-cost`.
Generated output: 243 pages differ only in the stored-copy line, the 2 API files only in `generated`; data files identical.
Gates: build, vet, gofmt clean; tests 8/8 packages ok; `validate --scc-stable` passed. MkDocs copies match; MD button checked in Brave.
One thing to look at: Revenant headings read "Previous Life: 1 Point (1 Point)", which is how the Heroes book prints them.

## The change

- `steel-etl/internal/site/export_src.go`: `cleanExportHeadings` runs inside `appendSourceTemplate`. It changes only an ATX heading line that ends in a `{...}` block made of `data-*="..."` pairs. It matches any `data-*` name, so a later attribute is dropped too. A `data-cost` becomes ` (cost)` after the name.
- Comments there and the `export_src.go` section of `steel-etl/docs/site-builder.md` updated (`sourceMarkdown` is no longer called an inverse).
- `export_src_test.go`: a table test (code only; cost among other attributes; action type and subtype; several headings at different levels; text that must stay) and one test fed by `content.RenderSubtree`, which first asserts that all six attributes are in its input.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.

Before the fix, both new tests failed: 4 of the 5 table cases and the `RenderSubtree` test. The fifth case (text that must stay) passes before and after, as intended.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l` on the two Go files | no output |
| `go test -count=1 ./...` | exit 0; cli, content, context, output, parser, pipeline, scc, site all ok |
| `steel-etl validate --scc-stable --config pipeline.yaml` | exit 0, "Validation passed" |

## Builds (base `4a529a4`, then the change)

`gen --all` and `site` exit 0 both times. 47,798 files compared (data-unified, `v2/docs`, API):

- 245 differ: 243 pages and `api/v1/index.json`, `api/v1/scc.json`. No file added or removed.
- In the 243 pages, every differing line is the `<template class="sc-src">` line.
- The API files are equal apart from `generated`.
- No rule or project index card differs.

Stored copies, decoded (2,277 at both):

| | base | after |
|---|---|---|
| copies holding `{data-` | 243 | 0 |
| `{data-` occurrences | 1,057 | 0 |

- 1,057 headings changed on 243 pages: 227 `Browse/feature`, 14 `Browse/monster` (the Beastheart companion advancement-features pages), `Browse/rule/treasure/enhancement.md`, `Browse/project/imbue-treasure.md`.
- 512 gain a cost; 0 headings differ from "old name + (old `data-cost`)"; 0 non-heading lines changed; 0 old headings already ended in parentheses.
- Attributes removed: `data-scc` 1,057, `data-cost` 512, `data-subclass` 507, `data-subtype` 118, `data-action-type` 3.

## MkDocs and browser

- `mkdocs build` exit 0 in 172 s, no ERROR or WARNING lines. Built into the scratch folder with `-d`, not `v2/site`.
- Decoded `data-src` in built HTML equals the Markdown page's copy on all 243 changed pages, and on all 2,277 pages with a copy.
- Brave (headless, built site on a local server), MD button clicked, clipboard read; no page errors, no `{data-` in any:
  - This One's Yours: `## This One's Yours`
  - Trinity of Trickery (Censor): `## Trinity of Trickery (9 Wrath)`
  - Polder Traits (the "Points" page): `### Fearless (2 Points)`, `### Corruption Immunity (1 Point)` and so on
- The copied files hold `http://127.0.0.1:<port>/` links because the button makes links absolute.

## Notes

- "Previous Life: 1 Point (1 Point)" and "Previous Life: 2 Points (2 Points)": the source heading is literally `##### Previous Life: 1 Point (1 Point)`, so the copy now matches the book.
- On Polder Traits the nested `#### Shadowmeld` loses "Signature", as R2 rules.
- My scratch Python scripts ran on the system `python3` (standard library only), not devbox's. All Go, node and mkdocs runs used devbox.
- Left in the worktree, all ignored by git: `data/data-unified` (from `gen`) and devbox's `.venv` / `.devbox`.

## Artifacts

- Copied texts, in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc792-copy-markdown-heading-codes/`: `sc792-r1-copied-this-ones-yours.md`, `sc792-r1-copied-trinity-of-trickery.md`, `sc792-r1-copied-polder-traits.md`
- In `/tmp/claude-1000/s/281410877227/scratchpad/sc792-r1-impl/`: `base/`, `after/` (each `data-unified`, `docs`, `api`), `built/` (MkDocs site of the change), `verify.py` + `verify.txt`, `verify_built.py` + `verify-built.txt`, `browser.cjs` + `browser.log`, `red.log`, `gates.out`, `test.log`, `validate.log`, `mkdocs.log`

## Drive-by fixes

- `steel-etl/docs/site-builder.md`: the list of transforms that add the copy now includes `project` (named in the steel-etl commit body).

## Follow-ups

- None beyond the ledger's R4 (`<!-- @type: ... -->` comments in the summoner fixture copies; 14 still present, as expected).

## Fix round

Three corrections after the independent review. Commits amended: steel-etl `58a0654` (was `3d2b49c`), superproject `261e4e9c` (was `cd0174d3`). Neither `origin/main` had moved (steel-etl `4a529a4`, workspace `83f1bfd8`), so no rebase.

1. `CHANGELOG.md`: "On 243 pages" is now "On 241 pages" (Imbue Treasure and Enhancement have no "Copy as Markdown" button).
2. `docs/site-builder.md`: the last sentence of the new paragraph now says the cards are still built from the attributes and the data files keep them.
3. `export_src.go`: attribute names are `data-[\w-]+`. New table case `data-tier_2`, which failed with the old pattern (`red-fixround.log`). The `RenderSubtree` test comment now claims only the attributes its own sections set.

- Gates (`gates-fixround.out`): build, vet exit 0; gofmt no output; tests 8/8 packages ok; `validate --scc-stable` passed.
- Rebuild (`gen --all` + `site`, both exit 0, kept in `fixround/`): `docs` (7,336 files) and `data-unified` identical to `after/`; the two API files differ only in `generated`.
- No MkDocs build or browser run, as instructed; with identical `docs` output the earlier results still apply.
