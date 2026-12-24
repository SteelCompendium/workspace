# SC-762 round 1: implementer report

DONE (after the final round, last section). steel-etl `3c507f1` (on origin/main `478caf4`), superproject `3b18ddaa` (on origin/main `f9e706a7`). Not pushed, no pointer bump, nothing in v2.
Gates on the final branch: build/vet exit 0, `go test ./...` 8 packages ok, gen --all 0 WARN, site 0 WARN. mkdocs and screenshots are from the fix round.
Output diff (478caf4 vs 3c507f1): data and registry identical; 12 v2 pages (10 with sidebars, plus Essence and Formation, title markup only); `<p>&gt;` 12 -> 0.
The sections from "Bases" to "Follow-ups" describe round 1; "Fix round" and "Final round" follow.

## Bases
The mains moved during the round. steel-etl: d677241 -> 0c6b329 (SC-345). Superproject: bcd7645b -> cc969cbc, then again -> fd06a2b4 (newer than the one you named; SC-745 docs ledger and a draw-steel-elements bump).
- The only conflict was CHANGELOG.md; both bullets kept, SC-762 on top.
- The `draw-steel-elements` branch in the worktree was fast-forwarded to the new pin 1ca93051 so the env carries no stale pointer.
- Gates and output diff ran at steel-etl c6d24e7 on 0c6b329. The later fd06a2b4 rebase changed no build input.
- v2 and org-site are at the workspace pins (86f1b889, e7101b1a); their own origin/main is one commit ahead (home-page banner), untouched.

## Change
- `steel-etl/internal/site/trait_cards.go`: `isCalloutBlock` also accepts a block whose every non-blank line starts with `>`. `renderTraitCallout` code unchanged; both comments corrected.
- `steel-etl/internal/site/trait_cards_test.go`: 4 tests. Before the fix: 3 FAIL (untagged aside, linked title, untitled), 1 PASS (the `>`-inside-prose guard). After: all pass.
- `steel-etl/AGENTS.md`: one sentence under "Callout suppression + aside rendering".
- `CHANGELOG.md`: one bullet, `(SC-762)`.
- `ANNOTATION-GUIDE.md` unchanged: its "Untagged blockquotes are never affected" is about `@owner` stripping, which is still true.

## Output diff
Changed v2/docs files (nothing else):
- Browse/class/{fury,summoner,tactician,troubadour}.md
- Browse/feature/{fury/level-1/ferocity,tactician/level-1/focus,troubadour/level-1/drama,summoner/level-1/minions}.md
- Read/heroes/classes.md (3 asides), Read/summoner/the-summoner-class.md (1)

In each, the single `<p>&gt; ...` line became the aside; tag-stripped text is identical apart from the removed `>` marks. Index and preview cards unchanged (R3).
data-unified (37,336 files): identical. classification.json: identical. API: index.json and scc.json differ only in `generated`.

Left over in new v2/docs:
- `<p>&gt;`: 0 (was 12, in 10 files).
- `&gt; `: 12,858 in 656 files, all inside hidden `<template class="sc-src">` elements (the copy-as-markdown source, real markdown blockquotes): Browse/monster 12,117, dynamic-terrain 683, feature 20, rule 20, project 18.
- `&gt; ` outside those templates: 0.

## Screenshots (all looked at)
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc762-feature-card-sidebars/shots/`
- sc762-before-live-ferocity-dark.png (live site, raw `>` visible)
- sc762-ferocity-dark.png, sc762-ferocity-light.png, sc762-fury-class-ferocity-dark.png
- sc762-focus-dark.png, sc762-drama-dark.png, sc762-minions-dark.png

Every box is inside its card, the title is legible, and no raw markdown shows. On Focus, Drama and Minions the sidebar is the last block in its sub-card, so there is prose above it and only the card's bottom edge below.

## Evidence
All under `/tmp/claude-1000/s/281410877227/scratchpad/sc762-impl-r1/`:
- `old/` and `new/` (each: v2-docs, data-unified, api, classification.json)
- `sc762-v2-docs.diff`, `site/` (mkdocs build), `sc762-gates-rebased.log`, `sc762-unit-before.log`, `sc762-unit-after.log`, `sc762-mkdocs-build.log`
- `superseded-*-d677241/`: the pre-rebase copies, not used for any number above

## Notes
- Cleanup needed one command beyond the brief: gen leaves 12 untracked API JSON files (conduit level-4) in the org-site repo, which `checkout` does not remove. I used `git clean -fdq docs/api/v1/` there. All repos are clean; the only status line is the unbumped steel-etl pointer in the superproject.
- The pre-rebase mkdocs build was my own task; I stopped it when the rebase instruction arrived.
- A title counts only when the bold line is its own paragraph (a `>` blank line follows). All sidebars in the book sources do this, so no current case differs from R1.

## Drive-by fixes:
None.

## Follow-ups:
1. `.sc-callout__title` is `display:flex; gap:.5rem` (v2 steel-traits.css), so a link and the text beside it become separate flex items: "Tactician Abilities  Explained", "The Auteur  Troubadour". Fix either by wrapping the title text in a `<span>` in `renderTraitCallout` (this also changes the markup of the already tagged callouts) or in v2 CSS (held patch). I left it: it is a choice of place and it widens the output diff.
2. `gofmt -l internal/site` lists class_page_test.go, feature_index.go and kit_page_test.go, none touched here.

## Fix round
R4: the title text of every `.sc-callout` box now sits in one `<span>` after the diamond span. No CSS change.

**Commits** (steel-etl, on `ec86f60`): `19cd5aa` (round 1 fix, rebased), `67fbac6` `fix(site): a linked callout title keeps a single space beside the link (SC-762)` (touches trait_cards.go and trait_cards_test.go). Superproject: `4c505c0d` on `2bb00c85`.
**Bases:** both mains moved. steel-etl 0c6b329 -> ec86f60 (SC-765). Superproject fd06a2b4 -> 2bb00c85 (newer than fa395749). CHANGELOG.md conflicted; all bullets kept, SC-762 on top.
**Tests:** with the new expected markup, 2 tests failed before the code change (unlinked and linked title); all pass after.
**Gates** (final branch): gofmt lists only the three untouched files; build 0, vet 0, tests 8 packages ok, gen --all 0 WARN, site 0 WARN, mkdocs exit 0 (261.5 s, 0 WARNING/ERROR).

**Output diff**, fresh base ec86f60 vs 67fbac6 (`old-r3/`, `new-r3/`, `sc762-v2-docs-r3.diff`): data-unified 0 of 37,336 files differ, registry identical, API differs only in `generated`. 12 v2 pages:
- sidebar plus title span: Browse/class/{fury,summoner,tactician,troubadour}.md, Browse/feature/{fury/level-1/ferocity,tactician/level-1/focus,troubadour/level-1/drama,summoner/level-1/minions}.md, Read/heroes/classes.md, Read/summoner/the-summoner-class.md
- title span only: Browse/feature/summoner/level-1/{essence,formation}.md

The tagged boxes on the class page and the Read chapter are identical apart from the span. No Rivals page differs. `<p>&gt;` 12 -> 0; `&gt; ` outside hidden `sc-src` templates 60 -> 0.
The span change alone (round 1 copy `new/` vs `new-r2/`, both on 0c6b329): the same 12 pages, 18 title lines, nothing else.

**Screenshots** (looked at): sc762-focus-dark.png and sc762-drama-dark.png (overwritten), sc762-formation-dark.png (new). Measured space beside the link 5.4 px on Focus and Drama, equal to one space plus letter spacing; diamond gap 8.6 px on all three. Formation looks as before. The Ferocity and Minions shots are from the round 1 build; their titles have no link.

**State:** v2 and org-site restored and clean (plus the same `git clean -fdq docs/api/v1/` as in round 1). The only status line is the unbumped steel-etl pointer. Two mkdocs builds on superseded bases were my own tasks and I stopped them.

## Final round
Review r1: L1 and L3 folded; no change to non-test code.
- L1: `TestRenderTraitCard_GreaterThanInProseStaysParagraph` now also renders "\n> 10 is high.\nProse goes on.\n" and asserts no `sc-callout`. With `quoted = true` changed to `return true` the test fails (trait_cards_test.go:665); the mutation was reverted and the package passes. Own commit `3c507f1`.
- L3: the CHANGELOG bullet now names the class chapters under Books (Heroes "Classes", "The Summoner Class"). Amended into the changelog commit.

**Bases:** steel-etl ec86f60 -> 478caf4 (SC-766, SC-768); superproject 2bb00c85 -> f9e706a7. CHANGELOG.md conflicted; all bullets kept, SC-762 on top.
**Commits:** steel-etl `f721a1e` (fix), `d698455` (title span), `3c507f1` (test); superproject `3b18ddaa` (changelog).
**Gates:** build 0, vet 0, tests 8 packages ok, gen --all 0 WARN and site 0 WARN on both base and head. gofmt lists only the three untouched files.
**Output diff** (`old-r4/`, `new-r4/`, `sc762-v2-docs-r4.diff`): data-unified 0 of 37,336 files differ, registry identical, API differs only in `generated`, the same 12 v2 pages as in the fix round, no Rivals difference, `<p>&gt;` 12 -> 0.
**State:** v2 and org-site restored and clean; the only status line is the unbumped steel-etl pointer.
