# SC-783 round 1: implementer report

**Summary** (updated for round 2)
- DONE. Rebased: steel-etl `cb77815` on `222024e`, superproject `07c1c07d` on `9b52f071`; not pushed; all trees clean.
- R1 and R2 are in: `richInline` renders `*text*` as `<em>`, sharing `mdItalicRe` with `traitInline`; `richSb` renders as before.
- Docs diff against the new base is the same 16 places in 13 files; data files identical.
- Search: 8 entries lose just their two asterisks; no entry added or removed.
- Gates pass on the rebased tip: tests ok in all packages, SCC 3110, bench #1 98.4% with all named cases ok.
- The four cards look as in round 1; the title is italic, with no overflow at 390px.
- One new edge, no current text hits it (dropped by R5/R8): asterisks inside a link target would corrupt the `href`.
- The five round 1 screenshots were re-rendered by mistake during round 2; see the end of the Round 2 section.

The sections from here to "Round 2" describe round 1, with its shas and bases.

## Bases and commits

- Bases after `fetch`: steel-etl `88c43e9`, superproject `100b0db4` (both already equal to `origin/main`; no rebase needed). A second fetch just before the superproject commit showed both unchanged, so SC-782 had not landed.
- steel-etl `88f8b99` `fix(site): show italics on ability and featureblock cards, not asterisks (SC-783)`
- superproject `f033663e` `fix(site): italics for the Monsters book title on four ability cards (SC-783), steel-etl 88f8b99` (pointer and CHANGELOG)
- Neither message has a co-author trailer or AI attribution.

## Change

- `internal/site/ability_cards.go`: `mdItalicRe = \*([^*\s](?:[^*\n]*[^*\s])?)\*` beside `mdBoldRe`; applied in `richInline` after bold, before links. `gofmt` realigned the four regexp lines above it.
- `internal/site/trait_cards.go`: `traitItalicRe` removed; `traitInline` uses `mdItalicRe`; comment corrected.
- `internal/site/statblock_card.go`: both notes comparing `richSb` with `richInline` now name the italics difference. Comments only.
- `internal/site/ability_cards_test.go`: `TestRichInline_Italics` (10 cases, run against both `richInline` and `traitInline`) and `TestRenderAbilityCard_ItalicBookTitle` (tier and effect paragraph through `renderAbilityCard`). Both failed on the base code: 6 `richInline` cases, 3 `traitInline` lone/spaced cases, and both card assertions.
- `site-builder.md`: not changed. It does not describe what `richInline` renders, and its `richSb` sentence is still true.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.
- v2: nothing changed or committed; no hand-written source needed a change.
- `\s` in Go is ASCII whitespace, so a non-breaking space just inside an asterisk counts as a non-space.

## Asterisks in link targets and attributes

- HTML attributes: italics run before links are built, so no attribute exists yet at that point (`<b>` and `<br>` carry none).
- Link targets: it **can** happen. `[a](x*y*z.md)` puts `<em>` inside the target, which then lands in `href`. Two targets or a target plus prose can pair the same way if no space touches the asterisks. `traitInline` already had this; it is new for `richInline`. Bold has the same pre-existing shape.
- No current text does it: a search for a `*` inside `](...)` found nothing in `data/data-unified`, `steel-etl/input` or the generated docs.

## Builds and comparison (base against tip)

- Data: 37348 files each, 0 differ.
- SCC API (`docs/api`): 3114 files each; only the `generated` timestamp in `v1/index.json` and `v1/scc.json` differs.
- Docs: 7336 files each, 13 differ, 16 replacements of `*Draw Steel: Monsters*` by `<em>Draw Steel: Monsters</em>`, 0 other changes.
  - `Browse/class/{censor,elementalist,tactician,talent}.md` (1 each)
  - `Browse/feature/ability/censor/level-3/edict-of-perfect-order.md` (1)
  - `Browse/feature/ability/elementalist/level-8/muse-of-fire.md` (1)
  - `Browse/feature/ability/tactician/level-9/counterstrategy.md` (1)
  - `Browse/feature/ability/talent/level-8/doubt.md` (1)
  - `Browse/feature/censor/level-3/7-wrath-ability.md` (1)
  - `Browse/feature/elementalist/level-8/11-essence-ability.md` (1)
  - `Browse/feature/tactician/level-9/9th-level-doctrine-ability.md` (1)
  - `Browse/feature/talent/level-8/11-clarity-ability.md` (1)
  - `Read/heroes/classes.md` (4)

## Asterisk scan

- Method: parse each generated page, take the text of elements whose class matches `(^|\s)(sc|sb|fb|pj)(-|__|\s|$)`, drop tags (so italics around a link count), skip `template`, `script`, `style`, `code`, `pre`, glyph spans and `markdown=` blocks, then apply `(?<![*\w])\*(?![\s*])[^*\n]*?(?<![\s*])\*(?![*\w])`.
- Docs (3594 md files): paired asterisks base 16 in 13 files, tip 0.
- Built site (6705 html pages): base 16 in 13 pages, tip 0; pages showing the literal title with asterisks base 13, tip 0.
- Left on the tip: 7 lone asterisks in 3 files, all footnote marks on project goals (`45*`, `90*`, `240*`, `30*`).

## Other places the texts reach

- Preview cards and ability tables on list pages: do not carry effect or tier text.
- Search & Filter JSON and other scripts: no hit for the title.
- Page descriptions: no `description` key holds it.
- Still raw Markdown, on purpose and not shown to a reader: page frontmatter (`effect`, `tier1`, as in the data files) and the `data-src` of the Markdown export `<template>`.
- Search index (9895 entries both sides): 8 entries change (four ability pages, four class feature pages), each only by losing the two asterisks. Base had 8 entries with them, tip 0.

## Screenshots (in this folder)

All looked at. Served from the built sites; licensed fonts are not available locally, so the Zilla Slab fallback shows.
- `sc783-r1-muse-base-light-desktop.png`: asterisks visible in the 11-or-lower tier.
- `sc783-r1-muse-tip-light-desktop.png`, `sc783-r1-muse-tip-dark-desktop.png`, `sc783-r1-muse-tip-light-390.png` (light): title italic.
- `sc783-r1-doubt-tip-light-desktop.png`: title italic in the effect text.
- Computed style on tip: the `em` is `italic`, its parent `normal`, horizontal overflow 0.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | tip list identical to base (8 files, none touched here) |
| `go test -count=1 ./...` | exit 0, all packages with tests ok |
| `validate --scc-stable` | passed, output identical to base; registry 3110 codes |
| `bench.cjs --gate` (tip index) | exit 0, #1 98.4% (492/500), all named and absent cases ok |

## Drive-by fixes

None.

## Follow-ups

- Asterisks inside a link target can be turned into tags by `richInline` and `traitInline` (bold too). No current text does it; the fix would be to protect link targets before the emphasis passes.

## Left behind

- `v2` and `steelCompendium.github.io` generated files restored. The gitignored `data/data-unified` and `steel-etl/classification.json` from the builds are still in the worktree.
- Base and tip outputs, built sites and scripts: `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r1-impl`.

## Round 2: rebase onto the SC-782 bases

### Rebase

- Fetched first and again at the end: `origin/main` was steel-etl `222024e` and superproject `9b52f071` both times.
- steel-etl rebased without conflicts: `cb77815` `fix(site): show italics on ability and featureblock cards, not asterisks (SC-783)`.
- Superproject: two conflicts. `CHANGELOG.md` keeps both bullets, SC-783 first, then SC-782. The `steel-etl` pointer is set to `cb77815`. Git also printed `Could not read e29f64e...` while merging the submodule; that commit exists in steel-etl (`cat-file -t` says `commit`).
- Amended commit: `07c1c07d` `fix(site): italics for the Monsters book title on four ability cards (SC-783), steel-etl cb77815`. No trailer or attribution on either commit.
- `git diff --stat origin/main HEAD` shows only `CHANGELOG.md` and `steel-etl`; no other submodule pin moved.
- No review findings to fix (R7 and R8 dropped).

### Fresh base and tip builds

Base binary built from a `git archive` of `222024e` in scratch, so the checkout never left the branch. `data/data-unified` was removed before the base build.

- Data: 37348 files each, 0 differ.
- SCC API: only the two `generated` timestamps differ.
- Docs: 7336 files each, the same 13 differ, 16 expected replacements, 0 other changes.
- Card asterisk scan: paired, base 16 in 13 files and tip 0 (docs and built site, 6705 pages). The 7 lone footnote marks remain.
- Search index: 9895 entries each, 8 changed, each only by the two asterisks; 0 entries with them on the tip.
- No `*` inside a link target in data, sources or generated docs.

### Gates

| Gate | Result |
|---|---|
| New tests on `222024e` | fail, as intended (both tests) |
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | identical to the new base's list (8 files, none touched here) |
| `go test -count=1 ./...` | exit 0, all packages with tests ok |
| `validate --scc-stable` | passed, output identical to base; registry 3110 codes |
| `bench.cjs --gate` | exit 0, #1 98.4% (492/500), all named and absent cases ok |

### Screenshots

- The four ability pages in generated docs are byte-identical to round 1's tip.
- The round 2 renders of the five round 1 views are byte-identical to the files in this folder, so no new screenshots were added.
- Edict of Perfect Order and Counterstrategy were also rendered and looked at (scratch only, `sc783-r2-impl/shots/`): title italic, no asterisks.
- Mistake: one command of mine also ran the round 1 screenshot script, which rewrote the five `sc783-r1-*.png` files (not the reviewer's `sc783-r1-rev-*` ones) from the round 1 builds. Their sizes are unchanged and they match the round 2 renders byte for byte; only their modification times moved.

Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r2-impl`. The gitignored `data/data-unified` and `steel-etl/classification.json` from the tip build are still in the worktree.
