# SC-369 round 1: reviewer report

**Verdict: LAND.** Reviewed steel-etl `df253f3` on 7142049 and superproject `aab08498` on 23ce40b1. Both bases were still `origin/main` after a fetch.

- No finding against this change at any severity.
- Site, base against tip: 22 lines differ (Monster 9, Treasure 6, Negotiation 7), only the label on rule tiles, in three files.
- No single rule carries a plural group label in the generated site. Page titles, folder cards and nav titles are still plural.
- With the fix removed, the new test and the updated test both fail.
- Gates pass: build, vet, gofmt, 8/8 test packages.
- One older, related fault outside this ticket (F1): the ability Dragon's Fire is labelled "Treasures".

## 1. Site diff

I built my own binaries from 7142049 and `df253f3`, ran one `gen --all` with the tip binary, then `site` with each.

- My base tree is identical to the author's `docs-base-r2`, and my tip tree to `docs-after-r2` (`diff -rq`, 0 differences each). So the author's base copy is a true base.
- Base against tip: only `Browse/rule/{monster,negotiation,treasure}/index.md` differ, 22 lines out and 22 in. Putting the singular into the base lines by script gives exactly the tip lines, so nothing else on those lines changed.

## 2. Plurals left, and plurals lost

- Tiles: the 16 group labels under `Browse/rule` are Character, Combat, Damage, Dice, Downtime, General, Health, Keyword, Monster, Negotiation, Organization, Resource, Role, Test, Treasure, World. No `sc-card__type` anywhere on the site reads Monsters, Treasures or Negotiations.
- A rule's own page: unchanged by this commit, and it has no group label. The plural appears there only as the group page's title in the breadcrumb, sidebar and "Previous" link, which ruling R1 keeps.
- Search & Filter (`Browse/feature/index.md`): 1605 entries, none of them a rule. In the site search index, the only rule-group plurals in titles are the three group pages; other hits are rules or headings whose own name has the word ("Leveled Treasures").
- Books: `docs/Read` is identical at base and tip.
- Still plural at the tip: the H1 and `.nav.yml` title of the three group pages, and the three folder cards on `Browse/rule/index.md`.

The breadcrumb, sidebar and search-index checks used the author's round 1 HTML (`site-after`). I did not run `mkdocs build`. SC-803, the only change since, touched no rule page.

## 3. Test without the fix

In a copy of the tip with `ruleCard` back on `dirToTitle`, `go test ./internal/site/` exits 1. `TestRuleCardGroupLabelIsSingular` fails for monster, treasure and negotiation, and `TestBuildCardsContent_RuleGroupNameCollision` fails.

## 4. Text

- CHANGELOG bullet: true (22 rules, three groups, label above the name, plurals kept) and clear.
- Comment at `internal/site/cards.go:687`: true. `fileToTitle` does not look in `typeTitles`; `dirToTitle` does.
- `docs/site-builder.md:120`: true.
- Both commit messages are free of trailers and AI attribution.

## 5. Gates

`go build ./...` exit 0; `go vet ./...` exit 0; `gofmt -l` on the two Go files lists nothing; `go test -count=1 ./...` exit 0, 8 packages ok (`cmd/steel-etl` has no test files).

## Findings

### F1. Minor, older than this change, not for this ticket

`internal/site/feature_index.go:296`: `klassFromDir` calls `dirToTitle` on the directory after `ability/`, so an ability under `feature/ability/treasure/` gets the class label "Treasures". One entry is affected, Dragon's Fire: in the Search & Filter data (`Browse/feature/index.md`) and on its preview card (`Browse/feature/ability/treasure/index.md`). It is the same at the base.

Suggested fix, as a follow-up: use `fileToTitle` there. I have not built or tested it. It is an ability, not a rule, so R1 does not cover it.

## State

W is clean, superproject and all eight submodules, with HEADs unchanged. Generated files in `v2` and `steelCompendium.github.io` are restored.

## Artifacts

In `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-review/`: `docs-base/`, `docs-tip/`, `docs.diff`, `build.out`, `gen.log`, `site-base.log`, `site-tip.log`, `mut.out`, `mut-test.out`, `g-build.out`, `g-vet.out`, `g-test.out`.
