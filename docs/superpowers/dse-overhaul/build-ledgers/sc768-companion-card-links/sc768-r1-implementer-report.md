# SC-768 round 1: implementer report

**Status: DONE (round 2).** Not pushed, landed or deployed.
Commits: steel-etl `478caf4` on 52926cb, superproject `997f585b` on cae85d5b (CHANGELOG only; pointer not bumped).
Gates on the rebased commit: build, vet, test (8 packages ok) exit 0; `gofmt` lists none of my files; `gen` 0 WARN.
Builds: data identical (37,336 files); v2/docs differs in the companion index only, 14 lines, 15 anchors, no text lost.
Scan: 704 `.sb-prev` cards; inner anchors 15 before, 0 after. SC-766's four Summoner folder cards are on the Rivals page.
Browser (round 1, not repeated): a mouse click hits `.sb-prev__link`, so the ledger's reading of the CSS is right.
Round 1 sections below give the old shas and bases; "Round 2" at the end supersedes them.

## Bases
steel-etl `origin/main` = ec86f60 and workspace `origin/main` = 2bb00c85 after fetch; no rebase needed.
The v2 and org-site worktree branches are behind their `origin/main` by 1 and 2 hand-authored home-page commits (AI disclosure banner). Not rebased; before and after builds used the same base.

## Change
`internal/site/statblock_preview.go`: `sbTermLinkRe` strips the `richSb` anchor, keeping its text, from the joined head, defenses, meta and characteristics HTML in `renderStatblockPreviewCard`. The full card is untouched. Function comment extended; the other comments about stripped links are now true as written.
`internal/site/statblock_preview_test.go`: `TestRenderStatblockPreviewCard_NoInnerLinks` (preview has one anchor and keeps the text; full card keeps both links).
`docs/site-builder.md`, `CHANGELOG.md`: as briefed.

## Test on the old code
Failed: "preview card has 3 anchors, want only .sb-prev__link", and both plain-text assertions missed.

## Builds and checks
- gen and site exit 0 before and after.
- The 14 changed lines each equal the old line with `<a class="sb-term" ...>X</a>` replaced by `X`. Anchors on that page: 43 to 28.
- Companions' own pages: 42 `sb-term` links, 0 missing targets (the 15 in question are among them).
- `mkdocs build`: exit 0, 331 s, 0 WARNING and 0 ERROR lines.

## Browser (Chrome, 1400x1100, light scheme `default`)
Server on 127.0.0.1:8768, PID 2197936, confirmed by marker file and byte comparison; stopped by PID (the exit 143 notice is that kill).
14 cards, 14 anchors, all `.sb-prev__link`. "Secondary" chip on.
Old Sneak anchor put back in the gummy-ball card: `elementFromPoint` at its center returns `.sb-prev__link`, not the anchor; a real mouse click opened `.../beastheart/gummy-ball/`. The old address `/skill/intrigue/sneak/` returns 404 on the local server.

## Cleanup
The briefed restore commands left 12 untracked files from my `gen` in the org site (`docs/api/v1/resolve/mcdm.heroes.v1/feature.conduit.level-4/*.json`). That repo was clean at the start, so I ran `git -C W/steelCompendium.github.io clean -fdq docs/api/v1/`, which is outside the briefed list.
All repos are clean except ` M steel-etl` in the superproject (the pointer, not bumped as briefed).
`W/data/data-unified` (ignored, generated) remains; `W/data` was empty at the start.

## Artifacts
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc768-companion-card-links/sc768-docs.diff`
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc768-companion-card-links/sc768-after.png`
- `/tmp/claude-1000/s/281410877227/scratchpad/sc768-r1-impl/` : `before/` and `after/` (docs, data, binary, logs), `site/`, `scan.py`, `check_diff.py`, `shot.js`, `shot.log`, `gate-*.log`, `test-old.log`, `mkdocs.log`

## Drive-by fixes
None.

## Follow-ups
- `gofmt -l internal cmd` lists 9 files that were already unformatted (in `internal/cli`, `internal/output`, `internal/pipeline`, `internal/site`).

## Round 2: rebase, doc sentence, re-verify

**Bases:** steel-etl `origin/main` 52926cb and workspace `origin/main` cae85d5b, the tips named; neither had moved further, checked again at the end.
**New shas:** steel-etl `478caf409840bcaa57205c231577932d02405901`, superproject `997f585b4d9a90ae68ff90238fc590d8562a3ea3`.

**Conflicts:** steel-etl rebased cleanly. The superproject had one, in `CHANGELOG.md`: both bullets kept, SC-768 first, then SC-766. SC-766's changes to `bestiary_cards.go`, its test and `site-builder.md` are unchanged.

**Nit:** the sentence in `docs/site-builder.md` now reads "the feature lines and the meta values keep their text and lose their link, and the other zones never render one." Amended into the steel-etl commit; code unchanged.

**Builds** (before = 52926cb detached, after = 478caf4; each from restored generated trees and an empty `data/`):
- build, gen and site exit 0 in both; 0 WARN lines in gen and site.
- data identical, 37,336 files each.
- v2/docs, 7,334 files each: only `Browse/monster/companion/beastheart/index.md` differs; 14 lines, 15 anchors removed, each line otherwise equal. `sc768-docs.diff` overwritten.
- Scan: 704 cards in 89 files; inner anchors 15 before, 0 after. Companions' own pages: 42 term links, 0 missing.
- Rivals page: a Summoner folder card in each of the four echelon sections, each href resolving to an existing `summoner/index.md`.
- No `mkdocs build` or screenshot, as instructed.

**Gates:** `go build`, `go vet`, `go test -count=1` exit 0, 8 packages ok; `gofmt -l internal cmd` lists the same 9 untouched files.

**Commit messages:** no co-author trailer or AI attribution in either.

**Trees:** `git status --short` is ` M steel-etl` for W (the unbumped pointer) and empty for steel-etl, v2 and the org site (org site `docs/api/v1/` cleaned). `W/data` is empty again.

**Copies:** `/tmp/claude-1000/s/281410877227/scratchpad/sc768-r1-impl/r2/` (before/, after/, scripts, gate logs).
