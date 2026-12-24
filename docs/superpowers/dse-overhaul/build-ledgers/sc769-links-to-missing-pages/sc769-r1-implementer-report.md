# SC-769 round 1: implementer report

**Summary**
- DONE, after round 2. steel-etl `f5297a4` (on `f395be0`, on `c5b4cd0`); superproject `539e4911` on `8eafe283`. Not pushed, landed or deployed; all trees clean.
- Fix per R1: `projectProse` resolves links with `cardHref`. No other cause was found, and no v2 change is needed.
- Built site: links to missing pages 1,688 before, 0 after. All 1,688 had a missing old target; none opened a wrong page (R3).
- Every changed link matches the md-linked source: 1,688 checked, 0 mismatches.
- Round 2 (review fixes F1, F2, F4, F5, F6): the test now also checks 2,161 browser data links; a wrong depth there fails it. Generated docs are identical to f395be0's.
- Gates pass at f5297a4. Bench #1 98.2%, PASS (run at f395be0). Validate 2,980 sections.

## What changed (steel-etl)

- `internal/site/project_cards.go`: `projectProse` rewrites hrefs with `cardHref`, with a short comment. `rewriteHrefs` is unchanged for `inlineMD`/`blockMD`.
- `internal/site/project_cards_test.go`: `TestProjectCardPageLinks`, `TestProjectCardRulePageLinks`, `TestProjectCardCopiedLinks` (chapter, and a rule page in another folder). All three failed against the unfixed code.
- `internal/pipeline/scc_api_urls_test.go`: `TestSCCAPIURLs_RealCorpus` is renamed `TestRealCorpusSite`, with subtests `api_urls` and `raw_html_links` on the one build. Skip conditions are unchanged. The link check fails below 40,000 links checked; it prints the total and up to 3 examples a page (30 pages at most).
- `internal/site/build.go`: the protected-names map moved out of `cleanDocsDir` to a package variable, with an exported `site.IsHandWritten(rel)`. This is the answer for links to hand-written pages: a link under one of those names resolves against the real `v2/docs` (read only). It is the builder's own list, not a list of exceptions.
- `docs/site-builder.md`: how project card links are written; a "Links in a new card renderer" paragraph under `card_head.go` that names the test; the old test name corrected.
- Superproject: pointer and one CHANGELOG bullet at the top of Unreleased.

Against the unfixed code (fa4403b) the new real-corpus check reported `1688 of 53741 raw HTML links open no page, on 20 pages`, which agrees with `sc769-rawhref.py`.

## Round 1, before the rebase: fa4403b against 610c69a

The base built site is SC-764's `new3` build. Its `docs` and `data` trees were identical to the base I generated (`diff -rq` empty).

| Check | Result |
|---|---|
| Docs files changed | 20 of 7,334; only `<a href>` values differ |
| Data output | no difference |
| SCC API | only the `generated` timestamp |
| Built site | 6,703 HTML pages, 427,347 links compared, no page with a different link count |
| Links to missing pages | 1,688 on 20 pages before, 0 after |
| Links whose target changed | 1,688: old target missing 1,688, old target a real but wrong page 0 |
| Against md-linked source | 1,688 checked, 0 mismatches, 0 link texts naming more than one target, 0 targets without an scc |
| `#anchor` on changed links | no changed link has one, so this check had nothing to test |
| Other HTML differences | 0 |
| Non-HTML files in the site | none differ; search index identical (9,950 entries) |
| MkDocs log | same as base, 0 WARNING lines |

Changed files (link count): Browse/project: build-airship 3, build-or-repair-road 22, community-service 20, craft-teleportation-platform 10, craft-treasure 5, discover-lore 4, find-a-cure 7, fishing 39, hone-career-skills 17, imbue-treasure 327, learn-from-a-master 23, learn-new-language 1, learn-new-skill 1, perfect-new-recipe 13, spend-time-with-loved-ones 13. Browse/rule: downtime/crafting-project 403, downtime/research-project 59, treasure/enhancement 112, treasure/implement 104. Read/heroes/downtime-projects 505.

## Round 1, after the rebase: c5b4cd0 against f395be0

Rebase had no conflict. The new superproject base also moves the `draw-steel-elements` pin, so I fast-forwarded that clone's branch to `ceb80e08`. The v2 pin is unchanged (`86f1b889`).

| Check | Result |
|---|---|
| Docs difference | the same 20 files and identical (old, new) href pairs as before the rebase; nothing else differs |
| Data output | no difference |
| SCC API | only the `generated` timestamp |
| Built site at the tip | 427,347 links, 0 to missing pages |
| MkDocs log | same as the fa4403b base, 0 WARNING lines |
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | 9 files, none touched by this change |
| `go test -count=1 ./...` | all packages ok |
| `TestRealCorpusSite` | 3,109 API entries; 53,741 links, 0 broken |
| `validate --scc-stable` | 2,980 sections, passed (c5b4cd0 itself: 2,980) |
| `bench.cjs --gate` | #1 98.2% (491 of 500), feature/ability 103/103, all named and absent queries ok, PASS |

`internal/pipeline` time: c5b4cd0 9.5 to 23.5 s over 8 runs, f395be0 10.3 to 17.1 s over 8 runs. The machine was loaded, so I see no measurable difference. The link subtest itself took 1.1 to 2.4 s.

## Round 2: review corrections (steel-etl f5297a4, superproject 539e4911)

The base had not moved (steel-etl c5b4cd0, workspace 8eafe283). F3 and F7 were left alone.

- F1: the CHANGELOG bullet now says "the Crafting Projects, Research Projects, Imbue Armor and Imbue Implement rule pages". The four page titles were checked in the built docs.
- F2: `raw_html_links` now also reads the `href` values in each `sc-browse-data` block and resolves them from the page's served folder. Both browser scripts put the value unchanged into `<a href>`, so the browser resolves it that way. An empty `href` there counts as broken. The check returns two counts, with floors of 40,000 raw HTML links and 2,000 browser links (the browsers hold 1,605 and 556, so losing either one fails). The comment says it does not check anchors, root-absolute links or single-quoted hrefs.
- F4: `site-builder.md` now says an `index.md` page's cards use `dirURL`, and that the test covers the browser JSON.
- F5: the `cardHref` comment says "for a card on a non-index page".
- F6: the `handWrittenDocs` and `IsHandWritten` comments say these are the names kept on cleaning, and that other hand-written pages come from `static_content`.

No non-test Go line changed except comments.

Mutation: with `"../"` added to the `href` in `feature_index.go` and in `bestiary_search.go`, the check reported `2161 of 55902 raw HTML and browser data links open no page, on 2 pages` (Browse/feature/index.md 1,605, Bestiary/index.md 556). Restored, it passed.

| Check at f5297a4 | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | 9 files, none touched by this change |
| `go test -count=1 ./...` | all packages ok; `internal/pipeline` 10.3 s |
| `TestRealCorpusSite` | 3,109 API entries; 53,741 raw HTML links and 2,161 browser links, 0 broken |
| `validate --scc-stable` | 2,980 sections, passed |
| Docs and data against f395be0 | identical (`diff -rq` empty) |
| SCC API against f395be0 | only the `generated` timestamp |

No new MkDocs build or bench was run, since the docs are identical. New artifacts in the scratch folder: `r2/` (docs, data, api, gate logs), `mutate.log`.

## Drive-by fixes

None.

## Follow-ups

- `raw_html_links` checks that a target exists, not that its `#anchor` does, nor that it is the right page.
- The test skips root-absolute and single-quoted hrefs, as its comment says (dropped by the ledger ruling).
- `cardHref` passes through only `#`, `http(s)` and `mailto`; a root-absolute (`/x`) or other-scheme link would get `../` prefixed. All 1,688 links changed here are ordinary relative links, and the corpus check finds nothing broken. `projectProse` now shares this behavior.

## Artifacts

All under `/tmp/claude-1000/s/281410877227/scratchpad/sc769-r1-impl/` (a reboot can clear it):

- `base/`, `new/` (round 1 docs, data, api, site); `c5base/` (docs, data, api), `tip/` (docs, data, api, site, gate logs, `bench.log`, `mkdocs.log`)
- `cmp_html.py`, `cmp_html-fa4403b.log`, `changed.json` (every changed link), `cmp_source.py`, `cmp_source-fa4403b.log`
- `docs_cmp.py`, `r1-docs.json`, `r2-docs.json`, `missing.py`, `red.log` (tests against the unfixed code)
