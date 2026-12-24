# SC-757 implementer report, round 1

## Summary
- DONE (after folds R5, R6 and the review r1 fix round). steel-etl `40094bc`, `d677241` on `8235c7b`; superproject `ad507507` on `2f5e46de`. Not pushed.
- 78 cards change against a fresh base at `8235c7b` (61 nested, 9 later own paragraph, 8 none). Plus 18 data files and 4 site pages for the `<u>` fix.
- build, vet, 8 packages ok, 0 WARN; trees clean.
- The last two sections, "Review r1 fix round" and "Last test case", are current. Earlier sections are history.

## Commits and rebase
- steel-etl `c9416407344c105fe43189537b0e6ef37c387b3f` `fix(site): trait and feature cards show the feature's own opening text (SC-757)`: feature_index.go, feature_index_test.go, docs/site-builder.md.
- superproject `1d6a0172e85a0bbf1916718279ddb6c089a06b0d` `docs: changelog for feature card text (SC-757)`: CHANGELOG.md only; bullet on top of `## Unreleased`, main's bullets kept.
- Rebased after commit, on your instruction. No conflicts.
  - steel-etl `git range-diff 1101c28..b3ba0bb origin/main..HEAD`: `1:  b3ba0bb = 1:  c941640`
  - superproject `git range-diff fc66c4d2..74f7b336 origin/main..HEAD`: `1:  74f7b336 = 1:  1d6a0172`
- Final state: steel-etl, v2, org clean. Superproject shows only ` M steel-etl` (expected). All three on branch `sc757-domain-feature-card-text`.

## Gates (rebased tree)
- `go build ./...` exit 0; `go vet ./...` exit 0; `go test ./... -count=1` exit 0, 8 packages ok (cmd/steel-etl has no test files).
- `gofmt -l` on touched files lists feature_index.go only. It was unformatted at base (browseItem struct); 32 gofmt diff lines at base and now. Test file is clean.
- New test `TestExtractPreviewItem_TraitCardText` (9 cases). Against the base feature_index.go (`go test -overlay`) 6 fail: nested lead-in (a), nested flavor (b), later own lead-in (c), callout/table/list before the paragraph, `<u>` tags, uncarded markdown page (f). Cases (d) and (e) and "uncarded page with no text above its first heading" pass on both.
- gen 0 WARN, site 0 WARN (before and final).

## Output diff (BEFORE at 1101c28, final at c941640)
- `data/`: 0 differences. BEFORE was not redone after the rebase (SC-755 touches scripts and docs only).
- `docs/api`: only the `generated` stamp in index.json and scc.json.
- `v2/docs`: same 7334 files; 56 differ, all `index.md` (55 listing pages plus Browse/feature/index.md). With flavor divs and the data island removed, they are identical. In the island (1605 items, 78 changed) only `flavor` changed, and it matches the listing cards.

## Counts
- 78 = 61 + 9 + 8, against an expected 61 + 10 + 8.
- The same rule run read-only on the main checkout's v2 pages (cb2f05c) also gives 61 + 9 + 8, with the same nested and later-paragraph paths. So the missing one is not a difference between builds.
- My inference for the tenth: `beastheart/level-1/companion-rules`. It shows a later list item of its own text, has no paragraph outside its list, and is unchanged.
- Trait/feature cards: 984 now, 972 on the main checkout (972 minus 6 without an own paragraph = your 966; my inference).

## Rows read
- Empty: none of the 78.
- Not the opening paragraph: none of the 78.
- Judgment calls, all correct under R1/R3:
  - `elementalist/level-8/summon-source-of-earth`: "You have the following ability." (was empty).
  - `trait/dragon-knight/remember-your-oath`: was the oath verse, now "As a maneuver, you can recite the following oath. ..."
  - `summoner/level-8/portfolio-champion`: ends "with the following exceptions:" (was empty).
  - `troubadour/level-5/auteur-features`, `duelist-features`: "Choose one of the following features."
- Check of all 984 cards against source: besides `kit` (differs only by the stripped `<u>` tags), two differ, both unchanged by this work:
  - `beastheart/level-1/beasthearts-and-magic-treasure`: no own text, shows nested text (R2).
  - `beastheart/level-1/companion-rules`: own text is only a list; shows "Companion Actions. ..." from a later item.
- Trait/feature cards with no text (4, before and after): `fury/boren/kit-bonuses`, `fury/corven/kit-bonuses`, `fury/raden/kit-bonuses`, `fury/vuken/kit-bonuses` (own text is only a list).

## Screenshot
Skipped. The only route is `just local-deploy` (a long-running `mkdocs serve` over the whole site, which needs a background job; the brief forbids that).

## Note on restore
gen also left 12 untracked `docs/api/v1/resolve/...conduit.level-4/*.json` files in the org worktree (clean before my run). The brief's `checkout` does not remove them, so I also ran `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`.

## Drive-by fixes
- None. The round 1 `<u>` strip in code was replaced by the source fix (see "Fold").

## Follow-ups
- None open. `companion-rules` and the four Fury kit-bonuses cards were dropped by the owner; literal `<u>Kits</u>` is fixed.
- v2: no change committed. The new card text reaches the site only at the next deploy.

## Evidence
- /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc757-domain-feature-card-text/sc757-cards-before-after.md
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/before/ (v2-docs, data, api)
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/final/ (same, rebased commit)
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/after/ (superseded: before the `<u>` strip)
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/ : gates-run.log, gate-test.log, test-old.log, final-gen.log, final-site.log, v2-diff-files-final.txt, sc757-analyze.py, sc757-verify.py, sc757-main.py

## Fold (R5, then R6)

R5 moved the `<u>` fix to the source with a link to the Heroes Kits chapter. That link was a 404 on 4 site pages (chapter links stay in the source page's book), so `cd1fd4d` added a fallback to the site link rewriter. R6 dropped that commit and the link: the source line is plain "Kits".

### Commits (final)
- steel-etl `f08cdc40c93a660341f656fdd1c449191a173247` `fix(site): trait and feature cards show the feature's own opening text (SC-757)`: no tag code, test case or mention.
- steel-etl `b7d1c8551ed284073c2b480acf5782775ea51f94` `fix(beastheart): Kit feature no longer shows a literal <u> tag around "Kits" (SC-757)`: one source line, now "See the Kits chapter of Draw Steel: Heroes for more information."
- superproject `35a1162770ddbd22f01e8d91348e00b6ade47abb` `docs: changelog for feature card text (SC-757)`.
- `git range-diff f1db0fd..cd1fd4d origin/main..HEAD` (steel-etl): `1: f08cdc4 = 1: f08cdc4`, `2: e7ea862 ! 2: b7d1c85`, `3: cd1fd4d` dropped.
- Workspace main is still `64eb73ce`, steel-etl main still `f1db0fd`. In the last fold round I had rebased onto `64eb73ce` and fast-forwarded the worktree's `draw-steel-elements` branch to the new pin `480d0381`.

### Gates (at b7d1c85)
- build, vet, `go test ./... -count=1` exit 0, 8 packages ok; gen 0 WARN, site 0 WARN.
- gofmt: feature_index.go 32 diff lines as at base.
- `TestExtractPreviewItem_TraitCardText`: 8 cases; 5 fail on the base feature_index.go (a, b, c, callout/table/list, f).

### Measured diff against final/ (round 1 output)
- data: 18 files; v2/docs: 4 pages (Browse/class/beastheart.md, Browse/feature/beastheart/level-1/kit.md and wild-nature-triggered-action.md, Read/beastheart/the-beastheart-class.md). Same file lists as with the R5 link.
- All 22 are byte-equal to final/ once `<u>Kits</u>` (raw, `&lt;` and `\u003c` forms) is replaced by "Kits".
- api: `generated` stamps only.
- No `<u>` in any form in data, api or v2/docs. Site links into Read/ without a page: 0.
- sc757-cards-before-after.md regenerated byte-identical.
- Kit card: "You can use and gain the benefits of a kit. See the Kits chapter of Draw Steel: Heroes for more information."
- The round 1 follow-up about literal `<u>Kits</u>` is closed.

### Evidence
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/fold3/ (final output)
- same folder: fold3-data-diff-files.txt, fold3-v2-diff-files.txt, gates-run.log, gate-test.log, test-old.log, fold3-gen.log, fold3-site.log
- fold/ and fold2/ are superseded (R5 with and without the rewriter change).

## Review r1 fix round

### Done
- L1: CHANGELOG bullet ends "... no longer shows a literal `<u>` tag around "Kits", on the site and in the data files (SC-757)".
- L2: site-builder.md now says a feature with no such paragraph shows the first paragraph found anywhere in its card.
- L3 and L4: `traitFlavorFromHTML` is two passes (first `<p>` with asides and lists removed, then first `<p>` of the whole body). `<table>` part, nest cut, `reTraitFlavorP` and `reTraitLeadinP` deleted. All 8 test cases kept unchanged; none expected the italic-first order.
- L5: `openingProse` comment says "first prose line"; same wording in the site-builder.md sentence. No code change.

### Commits
- steel-etl `04a46a5d9e7b2e86ab3506ce680ce237245db3fe` `fix(site): trait and feature cards show the feature's own opening text (SC-757)`
- steel-etl `979d3d0f05395286e95390f3e1464c9e0efbbb76` `fix(beastheart): Kit feature no longer shows a literal <u> tag around "Kits" (SC-757)`
- superproject `ad507507dd4bdbe546aaa9fcad6c39a35de5803b` `docs: changelog for feature card text (SC-757)`
- Rebased onto steel-etl `8235c7b` (SC-761) without conflicts, and workspace `2f5e46de` with one CHANGELOG.md conflict (both added at the top of Unreleased): SC-757 bullet on top, every main bullet kept.
- `git range-diff f1db0fd..b7d1c85 8235c7b..HEAD` (steel-etl): `1: f08cdc4 ! 04a46a5` (L2, L3, L5), `2: b7d1c85 = 979d3d0`.
- `git range-diff 64eb73ce..35a11627 origin/main..HEAD`: `1: 35a11627 ! ad507507` (L1 and main's SC-761 bullet as context).

### Gates (at 979d3d0)
- build, vet, `go test ./... -count=1` exit 0, 8 packages ok; gen 0 WARN, site 0 WARN (base and head).
- gofmt: feature_index.go 32 diff lines as at base; test file clean.
- 5 of 8 card test cases fail on the 1101c28 feature_index.go (unchanged on main since).

### Measured diff, base-8235c7b -> head-8235c7b
- data: 18 files. v2/docs: 60 files = 56 listing `index.md` (flavor text only) + the 4 `<u>` pages. The 22 non-listing files equal base once the tag is removed. api: `generated` stamps only.
- 78 cards, the same rows as before; sc757-cards-before-after.md regenerated byte-identical. SC-761 changed no trait/feature card.
- Source check of 984 cards: 2 differ, both unchanged by this work (`beasthearts-and-magic-treasure`, `companion-rules`).
- The four Fury `kit-bonuses` cards still have no text.
- No `<u>` in any form in head data, api or v2/docs (base: 18 data files, 4 pages).
- `fold3/` -> head: 7 v2 files and 48 data files, the same file lists as `before/` -> base (SC-761's effect). All 1605 island flavor texts identical to fold3.

### Evidence
- /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/base-8235c7b/ and head-8235c7b/
- same folder: head-data-diff-files.txt, head-v2-diff-files.txt, gates-run.log, gate-test.log, test-old.log

## Last test case (re-review)
- Added the reviewer's "list only" case to `TestExtractPreviewItem_TraitCardText` (now 9 cases). No non-test change.
- Passes on the code; with the second pass (`, body`) removed (`go test -overlay`, worktree untouched) it fails: `list only: flavor = "", want "one"`.
- Folded into the first commit: steel-etl `40094bc04cf4034875ec1bb19249c5fb7f22374e`, with the source fix `d6772416ccb0d3e083a51cfb2f01df92a40b8bb4` on top. These replace `04a46a5` and `979d3d0`. Superproject `ad507507` unchanged.
- Neither origin/main moved (steel-etl `8235c7b`, workspace `2f5e46de`).
- gofmt clean on the test file; build, vet, `go test ./... -count=1` exit 0, 8 packages ok. No gen or site run (test-only change).
