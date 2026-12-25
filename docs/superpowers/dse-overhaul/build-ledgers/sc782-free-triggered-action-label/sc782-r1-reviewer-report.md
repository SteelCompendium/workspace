# SC-782 round 1: reviewer report

**Verdict: FIX FIRST, one small source and CHANGELOG edit. The Go code and the v2 patch need no change.**
- Reviewed: steel-etl `251848c` on 88c43e9, superproject `e6e7d8b3` on 100b0db4, `sc782-v2.patch` on v2 86f1b88990.
- All 621 ability pages, 623 list cards, 621 JSON items and 567 table rows agree on the action type at the tip. At the base, 18 cards and 18 JSON items disagreed with the page, and 4 pages disagreed with the book.
- F1 (medium, older than this change): one more free triggered action, This One's Yours, still says "Triggered Action". The source annotation is wrong, so the CHANGELOG's "the 18" is wrong too.
- F2 (medium, older): the same ability says "Main Action" on 3 other pages. Separate ticket.
- F3, F4 (low): CHANGELOG is silent on Search & Filter; no test pins the glyph.
- Gates: build, vet, 8 packages, validate pass; node 123/123 with the patch.

## Findings

### F1, medium, older than this change: a 19th free triggered action still loses "free"

- Where: `steel-etl/input/beastheart/Draw Steel Beastheart.md:1534`, `@action: Triggered Action` on This One's Yours (Beastheart level 2, Punisher).
- The book calls it free twice: line 1532, "you or your companion can use the following free triggered action", and line 1543, "each use this free triggered action".
- It is the only one of the 621 abilities with no keyword and action table. Its action type comes only from the annotation, so comparing pages with cards cannot find it.
- Result, same at base and tip: the ability page, its list card, the class ability table and the Search & Filter item all say "Triggered Action". That is the fault the ticket describes.
- `CHANGELOG.md:11` says "the 18 free triggered actions"; there are 19.
- Fix: change the annotation to `@action: Free Triggered Action`, as For the Pack! has at line 2371. In the CHANGELOG, say 19 and add that this one was wrong on its own page as well.
- Tried in a scratch build: gen, site, `validate --scc-stable` and all Go tests pass. The label changes on 4 site pages (the Beastheart ability table, the level 2 list, the ability page, the Features JSON). 16 data files change, all of them this ability or its parent feature. So "data unchanged" would no longer hold for this ticket.
- If you prefer to keep the ticket to site code, file this and drop "the 18" from the CHANGELOG.

### F2, medium, older than this change: the same ability says "Main Action" when nested

- Where it shows, at base and tip: `Browse/class/beastheart.md:1350`, `Browse/feature/beastheart/level-2/this-ones-yours.md:23`, `Read/beastheart/the-beastheart-class.md:1340`. Its feature list card also reads "Grants the This One's Yours ability", with no action type.
- Cause: a nested ability is drawn from made-up frontmatter (`internal/site/trait_cards.go:546`, `synthAbilityFM`) that has no action type. With no table either, `actionInfo` falls to its default, "Main Action" (`internal/site/ability_cards.go:113`). F1's fix does not reach these cards.
- Fix: have `internal/content/render_subtree.go:71` write the `@action` annotation as a `data-action-type` attribute, as it does for `data-subclass`, and read it in `synthAbilityFM` and `singleGrantPhrase`. It touches the generated Markdown, so I would give it its own ticket.

### F3, low: the CHANGELOG does not say that Search & Filter keeps the old labels

- `CHANGELOG.md:11`. Nothing in the bullet is false about it: it speaks of "the ability lists under Browse". But Search & Filter is also under Browse, on the Features page, and shows the old label on all 22 cards until the v2 patch is applied.
- Fix: add "The Search & Filter cards on the Features page do not show this yet", and remove it when the patch lands.

### F4, low: the tests do not pin the glyph that R1 says must not move

- `internal/site/ability_cards_test.go:555`: the test compares key and label only. I changed the Free Maneuver glyph to "Z" and every site test still passed. The generated output is right today.
- Fix (optional): add the glyph to the test's comparison.

## Answers to the brief

1. **Card against page against book.** Yes, apart from F1. At the tip there are 0 mismatches for cards, JSON and table rows against the page, and 0 for page against the book's table cell. I read the book tables with my own parser, not `actionInfo`. All 2,501 full ability cards on the site also match the book, apart from F2.
2. **Other changes.** None unexplained.
   - Data: 0 files differ. SCC API: 2 files, `generated` timestamp only.
   - Site: 32 Markdown files. 39 card chips gain "Free " (21 Free Maneuver, 18 Free Triggered Action), and Time Bomb's grant phrase changes in one card and one `data-grant` attribute.
   - Features JSON: 23 of 1,605 items. 22 gain `action_label`; the Time Bomb feature's `grants` changes. No `action` key, accent or glyph moved.
3. **Script and JSON, four combinations**, each run over all 1,605 items:

   | Script | JSON | Cards that differ from old/old |
   |---|---|---|
   | old | new | 1 (Time Bomb grant phrase) |
   | new | old | 0 |
   | new | new | 23 |

   No "undefined" appears. The Action filter counts are the same with old and new JSON (57 triggered, 171 maneuver). The label is escaped: a hostile `action_label` came out as text.
4. **Other places.** Only F1 and F2.
   - Stat blocks, featureblocks and dynamic terrain print the book's text with "Free" kept; I checked the site text for the Monsters and Summoner rows.
   - Class pages, Books chapters and trait grant phrases are right. Stop Right There, on the treasure-imbuing pages, is right.
   - Kit pages: all kit abilities are main actions.
   - Site search has no action label of its own; it shows page text.
5. **Tests.** Both new Go tests fail without the fix, and also with only the `ability_cards.go` change removed. `TestExtractPreviewItem_ActionLabel` also fails if the label is always written to the JSON or never printed. Two of the 3 node tests fail without the script change; the third covers the fallback and passes at the base by design. The escape test fails when `esc` is removed. Go's `html.EscapeString(label)` is not tested, which does not matter: the label is always one of our constants.
6. **CHANGELOG and comments.** See F1 and F3; the other claims in the bullet are true. Comments are right, and I found no doc that the change makes wrong.
7. **Screenshots.** The chip stays on one line and inside the card at 1440 and 390 px. At 1440 it narrows the title column, as you already know. There is no 390 px screenshot of a Search & Filter card, and I did not run a browser, so that case rests on the author's measurement.

Commit messages have no co-author or AI lines.

## What I ran

- Own clones of steel-etl, v2 and the API repo for base and tip: `gen --all` and `site`, all exit 0.
- Gates on 251848c: `go build` 0, `go vet` 0, `go test -count=1 ./...` 0 (8 packages ok), `validate --scc-stable` 0.
- `node --test tests/*.test.js` in a full v2 clone with the patch: 123 pass, 0 fail. The patch also passes `git apply --check` on W/v2.
- 6 Go mutations and 2 script mutations, results above.
- I did not run `mkdocs build`; no finding depends on built HTML.
- W was never edited: `git status --porcelain` is empty in W, steel-etl, v2 and steelCompendium.github.io.

## Artifacts

All in `/tmp/claude-1000/s/281410877227/scratchpad/sc782-r1-review/`:
- `base/`, `tip/`, `trial/` (tip plus F1's annotation fix): full builds.
- `cmp.py`, `cmp-base.txt`, `cmp-tip.txt`: card, page and book comparison.
- `worddiff.py`, `docsdiff.txt`: build diff.
- `combo.js`, `node.sh`: the four combinations and the mutations. `node-full.log`: node run.
- `gates.log`, `g-test.log`, `g-val.log`, `mut-*.log`.
