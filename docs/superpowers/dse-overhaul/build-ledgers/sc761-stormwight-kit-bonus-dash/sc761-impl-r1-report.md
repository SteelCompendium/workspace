# SC-761 round 1: implementer report

**Status: DONE** (after fix rounds 1 and 2; nothing pushed, no pointer bump, no v2 change)
steel-etl `469ae93`, `7ad6b1a`, `69375d9`, `8235c7b` on `f1db0fd`; superproject `36c4674`, `b1ab227` on `64eb73c`.
Gates on the final HEAD: build 0, vet 0, test -count=1 0 (8/8 packages ok). Old/new output (baseline 1101c28): 0 WARN.
Output: 48 data files, 6 kit pages, kit index. Registry and scc map identical; API differs only in `generated`.
Both round-1 concerns are ruled: doubled titles stay (R9); Martial Artist and Pugilist fixed (R8).
Before landing: the worktree's `draw-steel-elements` checkout is older than main's pin (see "Fix round 2").
The sections below down to "Fix round 1" describe round 1 as it was (old shas, old base).

## What changed
- `steel-etl/internal/content/kit.go`: bonuses read from the body plus the direct annotated `Kit Bonuses` child. Equipment: own body,
  own annotated `Equipment` child, then the `Equipment` child of a non-kit member of the parent `feature-group`.
  `section.Parent` is set by `parser.buildSectionTree` (document.go:328). `result.Body` is unchanged.
- `steel-etl/internal/site/kit_page.go`: `kitSignatureMarker` picks the first `/feature.ability.` heading; new `kitFeatureMarkers`
  (other headings, without `/kit-bonuses`) written after it.
- Equipment link: `equipment_text` keeps its link in data (same as Martial Artist and Pugilist). On the four kit pages the
  raw-HTML href is rebased to `../../rule/combat/strike/`. On the four tiles the link is plain text (`cards.go`).
  Both are limited to kits with feature headings, so the other 21 kits stay byte-identical.
- Tests: 5 parser tests (tree parsed from book-shaped markdown), 2 page tests, 1 tile test. All red before the fix except
  the two guard cases (form bonuses not read; no shared Equipment stays empty), which pass on the old code by construction.

## Values (new JSON/YAML; all other bonus fields absent)
| Kit | stamina | speed | stability | melee dmg | disengage |
|---|---|---|---|---|---|
| Boren | +9 per echelon | - | +2 | +0/+0/+4 | - |
| Corven | +3 per echelon | +3 | - | +2/+2/+2 | +1 |
| Raden | +3 per echelon | +3 | - | +2/+2/+2 | +1 |
| Vuken | +9 per echelon | +2 | - | +2/+2/+2 | +1 |

`echelon` keeps its link in the data, as on the other kits.

## Output diff (old = 01c7be5 binary, new = 51d4ce6; same inputs)
- data: `en/{unified,books/heroes}/{json,yaml,md,md-linked,md-dse,md-dse-linked}/kit/{boren,corven,raden,vuken}.*`: added
  `equipment_text` and bonus fields only.
- site docs: `Browse/kit/{boren,corven,raden,vuken}.md` (plate filled, signature card, 5 feature cards), `Browse/kit/index.md`
  (4 tiles: equipment, bonuses, signature ability card in place of Aspect Benefits).
- `classification.json`, `scc-to-path.json`: identical. `api/v1/{index,scc}.json`: `generated` only.
- Fury class page and all other pages: identical.

## Render check (headless Brave against the built new site)
- Top-level cards equal the plate's box: x=266 w=908 (1440px), x=16 w=358 (390px), all four kits.
- No raw markdown, `scc:` or `{data-` text on the kit pages; 0 page errors; in-content links on the 4 kit pages, Panther and
  the kit index all return 200.
- TOC and search list the signature ability and 5 features (heading entries have empty text; card bodies are search-excluded).

## Concerns
1. Doubled titles. "Aspect Benefits" (H2) sits above a card titled "Aspect Benefits", and so on for all 5. The Fury class page
   does this for 71 of 71 embedded cards, and the live Vuken page already did for Aspect Benefits, so I did not treat a v2 change
   as needed (R7). If the owner wants them hidden, that is v2 CSS in `steel-kit.css` and the work stops at land-ready.
2. Martial Artist and Pugilist: `.sc-kit__equip` href resolves to `/Browse/kit/rule/combat/strike/` (404, also on the live site);
   their tiles print `[strikes](../rule/combat/strike.md)`. Fix: drop the two `len(kitFeatureMarkers(body)) > 0` guards
   (kit_page.go, cards.go). It changes `martial-artist.md`, `pugilist.md` and two lines of `index.md`, which R6 forbids.

## Drive-by fixes
None.

## Follow-ups
- Concern 2.
- No kit page with a signature ability carries the `sc-src` export template: the last card splice swallows it (old and new, all
  kits). Fixing it moves the other 21 kits.
- Fury class page prints a literal `> Where's My Maneuver? > >` callout inside the Ferocity card (seen in the screenshot;
  page is unchanged by this diff).
- Kit index tiles break long ability titles mid-word ("UNBALANCIN / G ATTACK").
- `gofmt -l internal` lists 9 files; `kit_page_test.go` among them was already unformatted at 01c7be5.

## Environment note
`devbox run -c W` fails ("jq@latest cannot be fetched from binary cache store"), so gates ran with the Go 1.26.1 / Python / Node
already installed in the main workspace's `.devbox/nix/profile/default/bin` (read only). mkdocs ran from the main workspace's
`v2/.venv` with `-d` into scratch and bytecode writing off. The mkdocs call overran the tool's foreground limit and was moved to
the background by the harness; it exited 0.

## Evidence
- Screenshots: `LEDGER/shots/sc761-{before-vuken-dark-live,vuken-dark,vuken-light,boren-dark,vuken-tile-dark,panther-dark,pugilist-tile-dark-unchanged,fury-class-embed-convention-dark}.png`
- Old/new copies, diff lists, gate and build logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc761-impl-r1/`
  (`old/`, `new/`, `diff-{data,docs,api}.txt`, `build.log`, `vet.log`, `test.log`, `red.log`, `gen-*.log`, `site-*.log`, `shots.log`)
- Worktree state: steel-etl, v2 and steelCompendium.github.io clean; superproject shows only the unbumped `steel-etl` pointer.
  Generated `W/data/data-unified` removed; the 12 untracked `feature.conduit.level-4` resolve files gen wrote into the org site
  were removed.

## Fix round 1

### Change
- Both `len(kitFeatureMarkers(body)) > 0` guards dropped (`kit_page.go`, `cards.go`); comments reworded. Every kit now gets
  the rebased equipment href and plain tile text.
- Tests first: `TestBuildKitPage_EquipmentLinkResolvesFromPageURL`, `TestKitCardEquipmentLinkIsPlainText` (kit without feature
  markers). Both failed before the change (`red-fix1.log`).
- CHANGELOG bullet: one sentence added for Martial Artist and Pugilist.

### Rebases
Main moved several times: `9d8e18d` (SC-759), `1101c28` (SC-760), `f1db0fd` (SC-755, scripts and docs only). CHANGELOG.md
conflicted on the SC-759 and SC-760 landings; every main bullet is kept, ours is at the top of `## Unreleased`.
Final: steel-etl origin/main `f1db0fd6f9aba8b4593e7138092038844c209b95`, workspace origin/main
`8445a3d7fde800db6d3a1e62180bb4d94c88dff6`. Both branches 0 behind. The `steel-etl` pointer is left as main has it.

| Commit | sha |
|---|---|
| fix(kit) | `469ae931b7ce3583db88c1d96cd6f5d561e987cd` |
| fix(site) round 1 | `7ad6b1ad32629d8690b6b67941018373f771dcd9` |
| fix(site) fix round | `69375d922dfd1143c617943a9df41bb448806797` |
| docs round 1 | `d5a28b40ae1eacb4c001c6f697ded9dee70a4cb5` |
| docs fix round | `19932a39be47c6474294a7aa96fc762c6698fff3` |

### Gates and output
- Final HEAD: `go build`, `go vet` exit 0; `go test -count=1 ./...` exit 0, 8 packages ok.
- Output diff: old = `1101c28` binary and source, new = the branch on `1101c28` (not regenerated after the `f1db0fd` rebase,
  which touches no Go code or book source). gen and site 0 WARN both sides.
  - data: 48 files, 12 per kit (6 formats x unified and books/heroes). Same count as round 1. Only `equipment_text` and
    bonus fields are added.
  - site: `Browse/kit/{boren,corven,raden,vuken,martial-artist,pugilist}.md`, `Browse/kit/index.md`. Martial Artist and
    Pugilist change only the equipment href (`../rule/...` to `../../rule/...`) and their two tile lines.
  - `classification.json`, `scc-to-path.json` identical; `api/v1/{index,scc}.json` differ only in `generated`.
- SC-760 and the kit sections: in the Stormwight Kits section it repointed 3 "animal form" links; bonus and equipment lines
  are unchanged. The four kits' new values match the table above and the book.
- mkdocs build of the new output exit 0. Equipment href on all 6 linked kit pages (Martial Artist, Pugilist, 4 stormwight)
  is `/Browse/rule/combat/strike/`, 200. All in-content links on those pages and the kit index return 200; no raw markdown.

### Evidence
- `LEDGER/shots/sc761-{pugilist-dark,pugilist-tile-dark,before-pugilist-tile-dark}.png` (the last was renamed from
  `pugilist-tile-dark-unchanged`). The other shots are from round 1, on base `01c7be5`.
- Scratch `sc761-impl-r1/`: `old3/`, `new3/` (the valid comparison), `diff3-{data,docs,api}.txt`, `gates4.out`, `test4.log`,
  `shots4.log`, `mkdocs3.log`. `old/`, `new/` (base 01c7be5) and `old2/`, `new2/` (base 9d8e18d) are superseded.
- Worktree: steel-etl, v2 and the org site clean; superproject shows only the unbumped `steel-etl` pointer.

### Follow-ups
Unchanged from round 1, minus concern 2, which is done.

## Fix round 2 (tests only)

### Change
`kit_test.go`: the body check now looks for "+9 per echelon"; `stormwightDoc` gained a kit "Geared" with its own Equipment under
"Plain Kits" and a feature "Loose Rules" with an Equipment child under "Loose Kits". No product code change.

### Mutations (scratch copy `mut2/`, `go test -count=1 ./internal/content`; unmutated exit 0)
| Mutation in kit.go | Failing test |
|---|---|
| `body = bonusSource` | `TestKitParser_AnnotatedKitBonuses` (body includes the Kit Bonuses lines) |
| `shared.Type() == "kit"` skip removed | `TestKitParser_NoSharedEquipmentStaysEmpty` (Bare gets "You wear heavy armor.") |
| `group.Type() == "feature-group"` removed | `TestKitParser_NoSharedEquipmentStaysEmpty` (Loose gets "Not a kit's equipment.") |

### Rebase and gates
- steel-etl origin/main `f1db0fd6f9aba8b4593e7138092038844c209b95` (not moved, so no regeneration); workspace origin/main
  `64eb73ce091f08bd97f389b3ee0efe221166e614`. No conflicts. Both branches 0 behind.
- Commits: `469ae931b7ce3583db88c1d96cd6f5d561e987cd`, `7ad6b1ad32629d8690b6b67941018373f771dcd9`,
  `69375d922dfd1143c617943a9df41bb448806797`, `8235c7b4520db55ebd60bbc8ada680c4fdf9a6ff` (test);
  superproject `36c4674f77eae18f56d09e1ca2790d894d653af9`, `b1ab2277a8b2bb5eb8409952653483599d977609`.
- `go build`, `go vet` exit 0; `go test -count=1 ./...` exit 0, 8 packages ok (`build5.log`, `vet5.log`, `test5.log`).

### For landing
The workspace main bumped `draw-steel-elements` to `480d0381bb0376e87832864d6bb2e9981a7c0a83`; this worktree's checkout is still
`76b5d63a370c7f87efb9572a1d0c21b31bc2bc2a`, with no local changes. So `git status` shows `draw-steel-elements` and `steel-etl`
as modified. Neither is staged or committed here. A landing step that stages submodule pointers must not take the old
`draw-steel-elements` one (I did not move it).
