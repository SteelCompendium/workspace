# SC-785 round 2: rebase report

## Summary
- DONE. Rebased onto steel-etl `cb77815` and superproject `efd981cf` (both unchanged at start and end). New tips: steel-etl `4731c3a`, superproject `1b183ff3`. Not pushed. All trees clean.
- Both review findings fixed in the same commits: the CHANGELOG bullet is the given text, and no commit subject or code comment says the card breaks.
- cb77815 vs tip: the same 10 distances in the 2 list pages, plus the API `generated` timestamps. Data identical (37,348 files).
- Split-entity search of the generated docs (7,313 text files): 10 hits at cb77815, 0 at the tip.
- Gates pass on `4731c3a`: build, vet, 8/8 test packages, `validate --scc-stable`. `gofmt -l` lists the same 2 untouched files.

## Rebase
- steel-etl rebased without conflicts.
- Superproject had the two expected conflicts. CHANGELOG: both bullets kept, SC-785 above SC-783. `steel-etl` pointer: set to `4731c3a`.
- v2 `origin/main` is now `b890d08a2a` (one commit, "replace inactive notice with AI disclosure banner", only under `docs/`), and `steelCompendium.github.io` `origin/main` is `6d15241e`. I did not move either; the superproject's pins for them did not change.

## Gates on 4731c3a
| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l internal/site` | `class_page_test.go`, `kit_page_test.go` (not touched) |
| `go test -count=1 ./...` | 8/8 packages ok |
| `validate --scc-stable` | passed (Heroes source, 2,980 sections, 0 unknown types) |

## Generated output, cb77815 vs 4731c3a
The base binary was built from `git archive cb77815`; the two trees differ only in `feature_index.go` and its test. Both runs started from the same clean v2 and API files and an empty `data/`.

| Tree | Files | Differences |
|---|---|---|
| `data-unified` | 37,348 | none |
| `api` | 3,114 | `v1/index.json`, `v1/scc.json`: `generated` only |
| `v2/docs` | 7,336 | Summoner `level-1/index.md` (8 distances) and `level-3/index.md` (2), rest of each line identical |

Entity search pattern: an `&` entity with a tag or `*`/`**` inside it, before the `;`. At cb77815 it finds `&#<b>39</b>;` 8 times on Level 1 and twice on Level 3; at the tip nothing. Double-escaped entities (`&amp;#39;` and the like): 0 in both.

No `mkdocs build` and no screenshots, per the brief.

## range-diff, steel-etl (`222024e..1ab4c7e` vs `cb77815..4731c3a`)
```
1:  1ab4c7e ! 1:  4731c3a fix(site): show "Summoner's Range" on ability list cards without breaking the card (SC-785)
    @@ Metadata
     Author: Scott Tomaszewski <scottTomaszewski@gmail.com>
     
      ## Commit message ##
    -    fix(site): show "Summoner's Range" on ability list cards without breaking the card (SC-785)
    +    fix(site): show "Summoner's Range" on ability list cards, not its HTML code (SC-785)
     
         boldNums escaped the distance and then bolded every digit, including the 39 in the apostrophe's &#39;. It now finds the numbers first and escapes the text around them.
     
    @@ internal/site/feature_index.go: func costPrevHTML(cost string) string {
     +// boldNums escapes text and wraps its integers in <b> — matching the JS md()
      // helper's treatment of "Ranged **10**" without needing the markers in data.
     +// It finds the numbers before escaping: an escaped apostrophe (&#39;) holds
    -+// digits, and bolding those breaks the entity and the card around it (SC-785).
    ++// digits, and bolding those breaks the entity (SC-785).
      func boldNums(s string) string {
     -	return prevDigitRe.ReplaceAllString(html.EscapeString(s), "<b>$0</b>")
     +	var b strings.Builder
```

## range-diff, superproject (`9b52f071..6a7bedf8` vs `efd981cf..1b183ff3`, `--creation-factor=200`)
```
1:  6a7bedf8 ! 1:  1b183ff3 bump steel-etl to 1ab4c7e: show "Summoner's Range" on ability list cards without breaking them (SC-785)
    @@ Metadata
     Author: Scott Tomaszewski <scottTomaszewski@gmail.com>
     
      ## Commit message ##
    -    bump steel-etl to 1ab4c7e: show "Summoner's Range" on ability list cards without breaking them (SC-785)
    +    bump steel-etl to 4731c3a: show "Summoner's Range" on ability list cards, not its HTML code (SC-785)
     
      ## CHANGELOG.md ##
     @@ CHANGELOG.md: go under an *Internal* sub-heading.
      
      ## Unreleased
      
    -+- **Site: the Summoner's Level 1 and Level 3 ability lists show their cards properly again.** On Browse > Features > Abilities > Summoner, Level 3 had empty boxes, a card one letter wide and code shown as text, and on Level 1 the Call Forth card was split in two, with the other cards all in the right column. Both pages now show ordinary cards in two columns, and the ten distances that showed `Summoner&#39;s Range` now read "Summoner's Range" (SC-785)
    ++- **Site: the Summoner's ability lists now read "Summoner's Range".** On Browse > Features > Abilities > Summoner, ten cards on the Level 1 and Level 3 pages, such as Call Forth and Cavalry Call, showed the distance as `Summoner&#39;s Range` (SC-785)
    + - **Site: the book title on four class abilities is now in italics, without asterisks.** Edict of Perfect Order (Censor), Muse of Fire (Elementalist), Counterstrategy (Tactician) and Doubt (Talent) send the reader to `*Draw Steel: Monsters*`, and the asterisks showed as text. The title is now in italics on the four ability cards: on the abilities' own pages, on the four class pages, on one class feature page for each, and in the Classes chapter under Books (SC-783)
      - **Site and data: free triggered actions and free maneuvers are now labelled as free.** On the ability lists under Browse, the cards of the 19 free triggered actions, such as For the Pack!, said "Triggered Action"; they now say "Free Triggered Action". This One's Yours (Beastheart, Level 2) also said "Triggered Action" on its own page and in the data files, which is fixed too. The four free maneuvers (Distraction Tactics, Blitz Tactics, Time Bomb and Make Peace With Your God!) said "Maneuver" on their cards and pages and now say "Free Maneuver". The cards in Search & Filter on the Features page keep the old labels for now (SC-782)
      - **Site: the flavor line on the Beastheart companion abilities is now in italics, without asterisks.** On the 14 companion pages, the Beastheart class page and the Beastheart class chapter under Books, the line that describes a companion's ability, on Petrify or Pounce for example, showed its Markdown asterisks. It is now in italics, and it stands under the ability's name, above the keywords, as in the book and on the class ability pages (SC-779)
    - - **Site: keyword tags on the leveled implement cards show words, not link code.** On Browse > Treasures > Leveled > Implement, the first tag on five cards (Abjurer's Bastion, Chaldorb, Ether-Fueled Vessel, Foesense Lenses and Words Become Wonders at Next Breath) read `[Implement](../../../rule/treasure/implement.md)`; it now reads "Implement" (SC-781)
     
      ## steel-etl ##
     @@
    --Subproject commit 222024ee9ac8b2b34454e6c821529ce83cfbac75
    -+Subproject commit 1ab4c7e7f9084f924e31db63f37881c29462d4ae
    +-Subproject commit cb77815f619b4da825bb6c82ba8eaf4668ef3ff6
    ++Subproject commit 4731c3a2c750c9258498562c303f0b10a70901f6
```

## Kept
`/tmp/claude-1000/s/281410877227/scratchpad/sc785-r2-impl/`: `base/` and `after/` (`data-unified/`, `api/`, `docs/`), `build.sh`, `diff.py`, `entity.py`, `log/`.

## Drive-by fixes
None.

## Follow-ups
None new.
