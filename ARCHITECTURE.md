# Architecture

## Pipeline Overview

All content flows through a single pipeline: annotated source markdown is processed by `steel-etl` into structured data and a deployable website.

```
                              steel-etl gen
                          (pipeline.yaml config)
                                  │
    ┌─────────────────────────────┼──────────────────────────────────┐
    │                             │                                  │
    ▼                             ▼                                  ▼
 Input                      Classification                      Output (one repo + 2 targets)
 steel-etl/input/           classification.json                 data/data-unified/
 <book>/Draw Steel             (generated,                      ├─ en/books/<book>/{md,json,yaml,
   <Book>.md                    gitignored)                     │    md-linked,md-dse,md-dse-linked,
                                                                │    clean}   (Read: book-faithful)
                                                                ├─ en/unified/{md,json,yaml,md-linked,
                                                                │    md-dse,md-dse-linked}  (Browse:
                                                                │    cross-book aggregate, all formats)
                                                                ├─ steelCompendium.github.io/docs/api/
                                                                └─ steel-etl/output/scc-to-path.json
                                  │
                                  │  steel-etl site
                                  │  (v2/site.yaml config)
                                  │
                                  ▼
                       data/data-unified/en/books/<book>/md-linked
                                  │
                                  ├── section mapping (Browse; Read grouped by book, source-ordered)
                                  ├── book-faithful subtree render (RenderSubtree → PageBody)
                                  ├── index generation
                                  └── SCC permalink stubs
                                  │
                                  ▼
                              v2/docs/
                                  │
                                  ▼
                          MkDocs Material build
                              (mkdocs.yml)
```

## Step-by-step: `just deploy`

The `deploy` recipe runs `gen --all` **once**, commits the SCC API to the org repo, builds and commits the v2 site, then commits and pushes the regenerated data repos, and finally publishes a **GitHub Release on data-unified** (`just release-data`): tag `v4.<UTC-timestamp>`, asset `md-dse-unified-en.zip` = the committed `en/unified/md-dse` tree content (cut via `git archive`, so it always matches the pushed HEAD). The DSE plugin's compendium sync pins these releases; `release-data` is also runnable standalone after any data push. (The standalone `deploy-api` / `deploy-v2` recipes each self-`gen`; `deploy` inlines a single shared `gen` so the `time.Now()` "generated" stamp in `docs/api/*.json` is committed once — a second `gen` would re-stamp those files and leave the org repo dirty with an uncommitted timestamp-only diff.) The full sequence:

### 1. `steel-etl gen` (pipeline)

Reads the annotated source markdown, parses sections using the content-type parsers registered in `steel-etl/internal/content/registry.go`, assigns SCC codes via the classifier, and writes structured output to multiple targets.

**Input:** `steel-etl/input/heroes/Draw Steel Heroes.md` -- hand-annotated markdown with `<!-- @type: ... -->` comment tags that identify content sections (classes, abilities, kits, ancestries, etc.). Each book has its own `input/<book>/Draw Steel <Book>.md`.

> **Onboarding a new book from PDF.** Supplement PDFs are converted via the fidelity-gated tool `steel-etl/tools/pdf-extract/` (replaces marker-pdf). It extracts the publisher's text **deterministically and font-aware** (so custom icon glyphs can't masquerade as prose) — that text is the sole source of words; AI only structures + annotates it, never retypes a word; and `fidelity_check.py` proves the annotated markdown contains exactly the publisher's word-multiset (zero dropped/changed/added). The Summoner book was the first onboarded this way — see `tools/pdf-extract/README.md` and `docs/superpowers/plans/2026-06-09-summoner-ai-pdf-conversion.md`.

**Config:** `steel-etl/pipeline.yaml`

> **Gotcha — multi-book gen.** `pipeline.yaml` defines a primary book (`mcdm.heroes.v1`) plus secondary books in its `books:` list (`mcdm.beastheart.v1`, `mcdm.monsters.v1`, `mcdm.summoner.v1`). A bare `steel-etl gen --config pipeline.yaml` regenerates **only the primary book** — the secondary books' `data/data-unified/en/books/<book>/` output stays stale, and the cross-book `en/unified/` aggregate is only rebuilt under `--all`. To regenerate everything use `--all` (every book) or `--book <id>`. The `just deploy*` recipes already pass `--all`; only manual `gen` runs hit this. Symptom: edits to `input/beastheart/...` appear ignored because you're reading stale output, and the primary-book "Sections: N parsed" line is heroes-only. (`selectBookConfigs` in `internal/cli/gen.go`.)

**Outputs (all generated, cleaned on each run):**

All book/aggregate output lands in the single consolidated `data/data-unified` repo, with
`<locale>` as the top path segment (`en/` today). Per-book trees ("Read") and the cross-book
aggregate ("Browse") are siblings under each locale; `<book>` is one of `heroes`, `monsters`,
`beastheart`, `summoner`.

| Target | Format | Purpose |
|--------|--------|---------|
| `data/data-unified/en/books/<book>/md` | Markdown with YAML frontmatter | Primary structured output (Read) |
| `data/data-unified/en/books/<book>/json` | JSON | SDK consumption |
| `data/data-unified/en/books/<book>/yaml` | YAML | SDK consumption |
| `data/data-unified/en/books/<book>/md-linked` | Markdown with resolved `scc:` links | Input for site builder |
| `data/data-unified/en/books/<book>/md-dse` | Draw Steel Elements plugin format | Obsidian plugin |
| `data/data-unified/en/books/<book>/md-dse-linked` | DSE + resolved links | Obsidian plugin |
| `data/data-unified/en/books/<book>/clean` | Stripped markdown (no annotations) | Distribution / reading (where enabled) |
| `data/data-unified/en/unified/<format>` | All six formats, aggregated by type + md `_index` | Cross-book browsing (Browse) |
| `steelCompendium.github.io/docs/api/` | SCC resolution API (JSON) | External tool integration |
| `steel-etl/output/scc-to-path.json` | SCC-to-filepath mapping | Internal tooling |
| `steel-etl/classification.json` | SCC registry (gitignored) | Generated from parsed content |

**Unified paths.** A file's path comes from its SCC code with the book left out (`mcdm.heroes.v1/chapter/introduction` → `chapter/introduction.md`). In `en/unified/`, when codes from different books derive the same path, every one of them moves into a folder named for its book (`chapter/heroes/perks.md`, `chapter/beastheart/perks.md`) and nothing sits at the shared path. The rule covers all six formats, the md `_index`, relative links in the `*-linked` formats, `scc-to-path.json` and the `file_dpath` frontmatter of `md-dse`/`md-dse-linked` (which always names the folder the file is in). `gen --all` fails, before touching the unified tree, if two codes still share a path or a code that has to move belongs to a book with no `output.dir` in `pipeline.yaml`. The per-book trees and the SCC API never move a file. A `gen` without `--all` writes `scc-to-path.json` from one book alone, with unmoved paths. (`scc.NewLayout`, `scc.Layout.Path`.)

When resolving `scc:` links into the `*-linked` outputs, the resolver honours the registry's `scheme_version`: it accepts an optional `scc.vN:` prefix (bare `scc:` ≡ `scc.v1`) and a reserved `#format` qualifier, strips the qualifier to the canonical identity, and leaves a mismatched-version link unresolved rather than binding it to v1 content. Format is never part of SCC identity. Scheme rules: [`docs/scc-reference.md`](docs/scc-reference.md) and `reference/scc-specification.md` §2.0/§8/§9; resolver mechanics: `steel-etl/CLAUDE.md` → "Scheme version".

### 2. `steel-etl site` (site builder)

Transforms the `md-linked` output into the MkDocs directory structure that the v2 site serves.

**Input:** `data/data-unified/en/books/<book>/md-linked` (output from step 1; `site.yaml` lists one `source_dirs` entry per book)

**Config:** `v2/site.yaml`

**Output:** `v2/docs/` (cleaned before each run, preserving `stylesheets/`, `javascripts/`, `Media/`)

Key operations:
- **Section mapping** -- copies content into `Browse/` and `Read/` tab directories. The `Read/` tab is grouped per book (`Read/<book>/`, configured via `books:` in `v2/site.yaml`) and chapters are ordered by their position in the source document (`order:` frontmatter), not alphabetically. The modular Monsters-book pages (`monster/<category>/…`, `dynamic-terrain/…`, `retainer/…`) live on the **`Browse/`** tab; the book-faithful everything-inline monster view stays on `Read/`'s `chapter/monsters` page. The redundant `statblock/` folder is hoisted out of the site URL (`hoistStatblockPath`) while the SCC codes keep their `.statblock` segment — **code≠path**. The **`Bestiary/` tab is a client-side Search & Filter utility**: `bestiary_search.go` emits a `.sc-bestiary-mount` JSON data island that `v2/docs/javascripts/steel-bestiary-browser.js` mounts into search + facets + a sortable table. All of this is SITE-ONLY — read from existing frontmatter, no SCC re-mint, no data-repo change. Group-landing assembly, card renderers, and the per-file map: `steel-etl/docs/site-builder.md`; statblock placement + the code≠path hoist: `steel-etl/docs/statblocks.md`. Monsters generate to `data/data-unified/en/books/monsters/` (see the multi-book gotcha above; `just deploy*` passes `--all`).
- **Search coverage** -- Browse is fully indexed; Read is indexed only where no Browse page carries the text. `search_coverage.go` marks every Read heading whose section (or an ancestor's) has a Browse page with `data-search-exclude=""` (`v2/site.yaml` `search_uncovered_only: [Read]`, SC-329); Material opens an index section per heading, so each covered heading is marked. A section that later gains a Browse page drops out of Read's index automatically. This relies on a covered section's Browse page carrying its text: a Monsters group's echelon sections have no page of their own, so the group page body carries their prose and the landing shows it under each `## Nth Echelon` heading (SC-345). Outside this rule, the chapter card grid on each book landing (`Read/<book>/`) is excluded because chapter cards repeat chapter text (those landings carry `search: boost: 2` so their book's name still ranks them first), while `Read/` stays fully indexed because its book descriptions are on no other page; and headings with an id inside embedded cards are marked so they open no index section (SC-346).
- **Book-faithful pages** -- each `md-linked` page is a full book-order render of its source section's subtree (own body + all nested descendants inline, headings normalized, ability statblocks un-blockquoted). Produced by `RenderSubtree` → `ParsedContent.PageBody`, consumed by the `md-linked` generator. The site builder maps these directly into `Browse/` and `Read/` — no composite reassembly. The `md`/`json`/`yaml`/`dse` outputs remain per-section structured outputs.
  - **Per-heading SCC markers:** `RenderSubtree` stamps `{data-scc="<code>"}` (attr_list) onto every descendant heading whose section has an SCC code, so the v2 client (`scc-headerlinks.js`) can offer a stable `/scc/<code>/` permalink on that heading's ¶ icon; structural headings stay unmarked. Because a parent page is visited before its children are classified, `PageBody` rendering + generator writes are **deferred to a post-walk pass** in `internal/pipeline/pipeline.go` so the section→SCC map is complete first. See `v2/.repo-docs/decisions/2026-06-04-scc-heading-permalinks.md`.
- **Group remapping** -- nests kit abilities under `Kits/` subdirectory
- **Index generation** -- creates navigable index pages with natural sort
- **SCC permalink stubs** -- generates `scc/{code}/index.html` redirect files. The SCC URL is a stable, shareable redirect entry point; the friendly Browse page is the canonical, indexable location. (Do not reintroduce a client-side address-bar rewrite — `v2/.repo-docs/decisions/2026-05-31-retire-scc-address-bar-rewrite.md`.)
- **Static overrides** -- copies `v2/static_content/docs/` last (hand-authored pages override generated ones)

### 3. Commit and push

The v2 repo is committed with the steel-etl SHA in the commit message and pushed. The v2 CI (`v2/.github/workflows/ci.yml`) runs `mkdocs build` and publishes through a GitHub Pages artifact (Pages source "GitHub Actions"). The licensed body font is not part of the v2 build; the root site hosts it (see "Licensed fonts" below).

### 4. Commit and push the data repo

The single independent published data repo — `data/data-unified` (cloned by `just bootstrap`; a gitignored clone under `data/`, **not** a submodule) — holds the raw `gen --all` output for every book (`en/books/<book>/`) and the cross-book aggregate (`en/unified/`). `deploy` commits and pushes it (skipping if it isn't a clone or has no changes), so the published JSON/markdown never lags the API + site. (The former per-book repos `data-rules`/`data-bestiary` are deprecated — see their READMEs — and the old local-only `data-beastheart`/`data-summoner`/`data-rules-clean` dirs are retired.)

## Data flow summary

```
Annotated source (hand-edited)
  steel-etl/input/<book>/Draw Steel <Book>.md
       │
       ▼
  steel-etl gen ──► data/data-unified/en/books/<book>/  (6 formats + clean, per book)
       │          ► data/data-unified/en/unified/        (all-format aggregate)
       │          ► org-site/docs/api/                    (SCC API)
       │
       ▼
  steel-etl site ──► v2/docs/            (MkDocs source)
       │
       ▼
  MkDocs build ───► steelcompendium.io/v2
```

## What to edit vs. what is generated

| Path | Status | Edit? |
|------|--------|-------|
| `steel-etl/input/heroes/` | Source of truth | Yes -- all content changes go here |
| `steel-etl/pipeline.yaml` | Config | Yes |
| `steel-etl/internal/` | Go source | Yes |
| `v2/site.yaml` | Site builder config | Yes |
| `v2/docs/stylesheets/` | Hand-authored CSS | Yes |
| `v2/docs/javascripts/` | Hand-authored JS | Yes |
| `v2/static_content/` | Static overrides for generated pages | Yes |
| `v2/overrides/` | MkDocs theme overrides | Yes |
| `v2/mkdocs.yml` | MkDocs config | Yes |
| `data/data-unified/` | Generated by `steel-etl gen` (all books + aggregate) | No -- overwritten on each run |
| `v2/docs/Browse/` | Generated by `steel-etl site` | No |
| `v2/docs/Read/` | Generated by `steel-etl site` | No |
| `v2/docs/scc/` | Generated by `steel-etl site` | No |
| `steel-etl/classification.json` | Generated, gitignored | No |
| `steel-etl/output/` | Generated, gitignored | No |

## Licensed fonts: one host for the whole domain

The body face, **Berlingske Slab**, is a commercial Playtype web font (SC-320). Every
other face is OFL and comes from Google Fonts. The license allows self-hosting only,
under 250,000 pageviews a month, and forbids making the files downloadable anywhere
else. Since every repo here is public, the rules are:

- **Source of truth:** the private repo `SteelCompendium/licensed-fonts`
  (`web/berlingske-slab/*.woff2`, plus the license certificate, which must never be
  published because it holds Scott's address).
- **One host:** the root site (`steelCompendium.github.io`) serves the files at
  **`/fonts/licensed/berlingske-slab/`** (SC-335). Its CI checks out the private repo
  with a read-only deploy key (repo secret `LICENSED_FONTS_DEPLOY_KEY`), copies only the
  `.woff2` files into `docs/fonts/licensed/` (gitignored), deploys through a GitHub
  Pages **artifact** (never `gh-deploy`, which would commit them to the public
  `gh-pages` branch), then deletes the artifact.
- **Every other site on the domain** (v2, a future v3, the legacy site) points its
  `@font-face` rules at that root-relative path and needs **no secret, no private
  checkout and no special deploy**. Same domain and host, so it is still self-hosting.
  Copy the six `@font-face` rules from `v2/docs/stylesheets/custom_font.css`.
- **Never** commit the files to a public repo, serve them from a CDN, subset or modify
  them, or bundle them in the DSE plugin or a PDF. Both the root and v2 CI refuse to
  deploy if a licensed font file is tracked.
- **Local preview:** `just fonts` in the root repo (and in v2, for its local fallback
  copy) clones the private repo; without access, body text falls back to Zilla Slab.

Full EULA quotes and rejected alternatives:
`v2/.repo-docs/decisions/2026-09-23-licensed-berlingske-slab.md`.

## Schemas: two hand-synced copies (footgun)

The JSON schemas for the output format exist in **two places** and are **not** linked by any build dependency:

- `data-sdk-npm/src/schema/*.schema.json` — the published SDK contract consumed by third-party tools. **⚠️ The canonical mainline of `data-sdk-npm` is the `v3` branch, not `main`** (the GitHub default still points at `main`). Edit/branch from `v3`; a change landed on `main` will be on the stale line.
- `steel-etl/schemas/*.schema.json` — steel-etl's own copy (steel-etl is Go and cannot import the npm package).

steel-etl does **not** depend on the SDK: it emits SDK-shaped JSON by convention, and its conformance test (`internal/output/schema_validation_test.go`) checks against hand-maintained property allowlists, **not** the schema files at runtime. Nothing programmatically enforces that the two copies agree.

**⚠️ Any schema change must be applied to BOTH copies in the same change.** They drifted during the 2026-06-07 feature/ability/trait refactor (only the SDK copy was updated first); see `steel-etl/docs/superpowers/specs/2026-06-07-feature-taxonomy-design.md`.

**Downtime projects:** `project.go` promotes the four project requirements into optional string fields in all structured outputs; qualifiers and links remain intact. Both schema copies include `project.schema.json`. Untyped quoted H6+ headings stay in their owner’s body; only typed quoted entities open parser sections. Site project cards preserve grant ownership through nested ability cards (see `steel-etl/docs/site-builder.md` → “Downtime project cards”).

**Card ⇄ data parity:** index-card fields scraped from the page body must also be promoted into frontmatter + both schema copies, or the site shows data the data repos lack. See `steel-etl/docs/card-data-parity.md` (precedent: the 2026-06-08 `flavor` + treasure `project_goal`/`project_roll_characteristic`/`echelon` sweep).
