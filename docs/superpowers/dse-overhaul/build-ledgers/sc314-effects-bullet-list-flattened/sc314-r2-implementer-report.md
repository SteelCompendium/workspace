# SC-314 round 2: implementer report

**DONE.** steel-etl `b21964f` (fix and tests), then `02fc1e6` (source typo), on c0c9fb6. Superproject `409f570f` on 2b295981. Not pushed; origin has not moved; all trees clean; no attribution lines.
Gates on 02fc1e6: build 0, vet 0, gofmt (touched files) clean, `go test -count=1` 8/8 ok, `validate --scc-stable` passed.
Base vs tip: the round 1 list changes (identical set) plus 52 "- Area" to "Area" lines in 29 files; no other differences.

## Commits

| Repo | Sha | Subject |
|---|---|---|
| steel-etl | `b21964fb68f2d849c45871e4fe76052773a13bb2` | fix: keep list items on their own lines in effects[] and draw them as lists on cards (SC-314) |
| steel-etl | `02fc1e6579874ebe17e9459cdef493e9cfc29c34` | fix(monsters): drop the stray list marker from the Area keyword of two siege engines (SC-314) |
| superproject | `409f570f2d614145d1da64a02e0cc2bff86cc4e9` | chore: bump steel-etl to 02fc1e6, lists stay lists in feature text (SC-314) |

The steel-etl rebase was clean. The superproject conflicted in `CHANGELOG.md` and the pointer, as expected: all bullets kept, ours on top, pointer at 02fc1e6.

## R12

`TestRenderFbFeat_RendersLists`, "Flat" case: added `Intro`, `Trailing`, one `Sections` and one `Enhancements` entry, each a list under its own lead line (folded into b21964f). The lead line matters for Sections: the old `renderSectionBlock` already drew a pure list.
Reverting each of the four lines in `renderFbFeatFlatFallback` alone, in a scratch export, fails the test on that field only (`flat intro:`, `flat sections:`, `flat enhancements:`, `flat trailing:`). Unreverted, it passes.

## R9

Both source lines now read `> | **Area, Ranged, Weapon**   |`, with two spaces added so the table pipes stay aligned.

Pages where a reader sees it (3, all under `v2/docs`): `Browse/dynamic-terrain/siege-engines/arrow-launcher.md`, `.../catapult.md`, `Read/bestiary/dynamic-terrain.md`. The keyword chip read "- Area". The CHANGELOG bullet now says so.

Data files (26): under both `data-unified/en/books/monsters/` and `data-unified/en/unified/`:

- `json/`, `yaml/`, `md/`, `md-dse/`, `md-dse-linked/`, `md-linked/`: `dynamic-terrain/siege-engines/arrow-launcher` and `catapult` (`features[].keywords[]`; in md and md-linked also the source table row in the body).
- `md-linked/chapter/dynamic-terrain.md`: the two table rows.

The full list of 29 is in `r9-files.txt`. Stray forms (`"- Area"`, `'- Area'`, `>- Area<`, `**- Area`): 52 lines in 29 files at base, 0 at tip.

## Base vs tip comparison (c0c9fb6 vs 02fc1e6, `gen --all` then `site`)

- No files added or removed.
- Differing files: data-unified 48 JSON, 48 YAML, 142 md; v2/docs 20 md; api 2 JSON (`generated` timestamp only).
- List changes: 394 changed values counting every format (frontmatter and md-dse fenced copies included), each only ' ' to '\n'. The set of (file, field, new value) is identical to round 1's.
- The changed card lines on the four list pages equal round 1's.
- Other differences: 0.
- Ledger scan: only the not-lists remain (class potencies, bugbear "8 - the number"); the two keyword hits are gone. Mid-line item markers: 57 to 0. Site card scan: 36 hits to 26.

No `mkdocs build` or screenshots, per the brief. The R7 CSS patch from round 1 was not touched or re-checked against the new base.

## Extra check, not a gate

`steel-etl validate "input/monsters/Draw Steel Monsters.md" --scc-stable` exits 1 ("frozen SCC codes missing from new registry: mcdm.beastheart..."). The base source gives the same error: one book is being compared against the four-book registry. `gen --all` succeeded for all four books.

## Artifacts

- This report, in `L`.
- `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r2-impl/`: `base/`, `after/`, `cmp.py`, `cmp.log`, `r9-files.txt`, `after-scan.txt`, `base-sitescan.txt`, `after-sitescan.txt`, `gates.log`, `gate-test.log`, `gate-validate.log`, `gate-validate-monsters.log`, `gate-validate-monsters-base.log`, `mut/`, `mut-*.log`.
