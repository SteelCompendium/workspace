# SC-791 round 1: implementer report

**Summary**
- DONE. Fix is in `sc-search-core.js` plus tests, saved as `sc791-v2.patch`; nothing committed or pushed; W and W/v2 are clean.
- Gates: `node --check` 0; `node --test tests/*.test.js` 128/128; 9 of the new or changed tests fail on the old core.
- Full compare, 32,846 queries, 831,685 results: no invariant violations; no snippet or title difference left unexplained.
- `lt`: 300 pages (300 docs with a broken code) to 30 pages (0 broken). `M<2`: 0 to 300 pages.
- R4: a control run (new core, code words put back) equals the old core in order and score on every query without `<` or `>`.
- Bench identical old and new (#1 98.4%, gate PASS). e2e 3/3. Four screenshots looked at.
- Patch passes `git apply --check` on 86f1b88990 and b890d08a2a.

## Change
- New `plainText()` (strip tags, then decode `&lt; &gt; &amp;` in one pass) feeds the index, matching and title tiers. New `escapeHtml()`.
- `highlight()` matches plain text and escapes the pieces (`split` on the mark regex). `snippet()` cuts plain text, so 320/64 count visible characters.
- `<` and `>` are word separators. `tokenize`, `normalize` and `titleTier` now take plain text; the query is never stripped or decoded.
- `suggestFor` converts the result title (HTML) back with `plainText`. The score-0 page doc's title is escaped.
- Export added: `plainText`. No name removed.
- One existing test changed: "tokenize inserts a separator where a tag is stripped" is now a `plainText` test, because `tokenize` no longer strips tags.

## Tests
- 31 tests in the file, 128 in all. On the old core 22 pass and 9 fail.
- Of the 9, the tag-separator test fails only because `plainText` does not exist there.
- The engine's escaping assertions on `<script>` and `<img onerror>` also pass on the old code (it returned the index's own escaped HTML). That test fails on old only on `Core.highlight("<b>&")`. The assertions are guards against the decoded text reaching the page.

## Listed queries (pages in list / docs / matching docs / docs with a broken code)

| query | old | new |
|---|---|---|
| `lt` | 300 / 325 / 311 / 300 | 30 / 56 / 34 / 0 |
| `gt` | 1 / 2 / 1 / 1 | 0 / 0 / 0 / 0 |
| `am` | 300 / 502 / 433 / 7 | 300 / 497 / 430 / 0 |
| `amp` | 19 / 30 / 23 / 8 | 14 / 19 / 15 / 0 |
| `M < WEAK` | 300 / 357 / 343 / 0 | 300 / 315 / 303 / 0 |
| `M<2` | 0 / 0 / 0 / 0 | 300 / 316 / 303 / 0 |
| `Gods & Religion` | 17 / 24 / 22 / 0 | 17 / 24 / 22 / 0 |

The list is capped at 300 pages. For old `M < WEAK`, no doc matched all the typed terms (it fell back to OR and showed "Missing: m <").

Top 5, old then new (full paths in `sc791-r1-compare.log`):
- `lt` old: rule/character/potency, monster/xorannox-the-tyract, monster/hobgoblin, displacing-replacement-bracer, snakerattle-bangle. New: xorannox-the-tyract, hobgoblin, rival/2nd-echelon, rival/1st-echelon, lizardfolk.
- `gt` old: the home page only. New: none.
- `am` old and new, same: rule/role/ambusher, complication/amnesia, rival-shadow, Read/bestiary/monster-basics, retainer/role-advancement/ambusher.
- `amp` old: Browse/feature, Browse/religion, table-reference, the-beastheart-and-the-faeries, remote-amplification. New: remote-amplification, kinetic-amplifier, voiceless-talker-invader, 5th-level-tradition-features, feature/talent/level-5.
- `M < WEAK` old: condition/weakened, damage-weakness, chorogaunt, im-no-threat (feature), im-no-threat (ability). New: warrior-priest-weakening-brand, rule/character/potency, angulotl-hopper-advancement-features, censor 11-wrath-ability, blood-for-blood.
- `M<2` old: none. New: monster/animal, beastheart 2nd-level-wild-nature-ability, fury 2nd-level-aspect-ability, melee-weapon-free-strike, ranged-weapon-free-strike.
- `Gods & Religion`: same five pages; Browse/religion and Read/heroes/gods-and-religion swap, so the exact title is now #1.

## Invariants (new core)
831,685 results: no tag but `<mark>`, no `&` outside the three codes, marks balanced, no `<>&` in a term, each title equals the page's plain title (plus book label), each text is a piece of the page's plain text.

## R4: old vs new order
2,151 of 32,846 queries differ (page order or order within a page). All are listed in `sc791-r1-diffs.tsv`.

Control: the new core on an index with each code rewritten to the word the old core read there. It matches the old core in order and score on all queries without `<` or `>` (0 differences). So the one cause of a ranking difference is that `lt`, `gt` and `amp` are no longer indexed: shorter fields and a lower average length in BM25.

| | reaches lt/gt/amp or has `<>&` | other queries |
|---|---|---|
| queries differing | 15 | 2,136 |
| page list differs | 14 | 2,133 |
| #1 differs | 12 | 10 |
| top 10 order / set differs | 12 / 11 | 251 / 33 |
| a page leaves the list (of which at the 300 cap) | 9 (6) | 98 (98) |
| a title tier changes | 2 | 0 |

For other queries the largest rank move per query has median 2, 90th percentile 5, maximum 14. 53 of 689,762 scores differ by over 1% (largest 11.22%). The 10 new #1 results are near-ties (best scores within 0.04), for `originating` and nine run-together words such as `wardendwarf`. No difference in the terms (missing-word) map on other queries.

Suggestions differ on 8 queries, all with `amp` or `<>`; `M < WEAK` now suggests "weakening" rather than "weakened".

## Snippets
30,460 result snippets differ, on 701 docs: exactly the docs with a code in their text, none without. The script rebuilds both windows: old = the window over the escaped text, new = the same window over the plain text, then escaped. All are from escaped-length counting or a cut inside a code. Another 16 differences are docs that match in only one version (queries reaching a code). No title differences and nothing unexplained.

## The remaining `lt` and `amp` hits
- All 34 matching `lt` docs contain a word starting `lt`: `lThe` (9), `lTail` (6), `lThunder` (3), `lTelekinetic`, `lToxic` and similar. The `l` is the statblock's icon-font glyph (`<span class="sb__feat-glyph">l</span>` before an ability name), which the indexer glues to the name.
- All 15 `amp` docs contain such a word (amplification, amplifier, amplify, ample, amphibious, Ampeth).
- `gt` has none.

## Browser
- `search.e2e.cjs` against the new script: 3/3 ok.
- 1440 px, Brave. `lt` before: "300 matching documents", literal `&lt;` with "lt" marked. After: 30, no literal code (the hits are the glyph words).
- `M < WEAK` before: weakness pages with "Missing: m <". After: potencies reading `M < WEAK` with WEAK marked, no "Missing" line.
- No page errors and no injected elements.

## Bench (`--gate`), `sc791-r1-bench.log`
Old and new: 500 pages, #1 98.4% (492, 8 at 2-3), feature/ability 103/103, all named and absent queries ok, PASS. Setup 1,098 ms old, 1,411 ms new (one run each).

## Running the compare again
```
node sc791-compare.cjs --index <search_index.json> --old <old core> --new <new core> \
  --minisearch <minisearch.min.js> --work <scratch dir> --diffs <out.tsv>
```
Every title and word, 10 processes, under a minute. No sampling.

## Notes
- The e2e and screenshot scripts are in `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r1-impl/`. The 360 MB site copy (`site/`) and `applycheck/` clone are still there. The web server is stopped.

## Drive-by fixes
None.

## Follow-ups
1. Statblock icon-font glyphs are indexed as letters (`lTelekinetic`), so searches and snippets carry a stray `l`. A steel-etl change (keep the glyph out of the index).
2. `tests/search/bench.cjs` queries with the raw index title, so "Gods &amp; Religion" would be searched with its code. It should decode first (`Core.plainText`).
3. Statblock text in the index is run together (`1MightA+1AgilityR+4`, "3rd EchelonRival ConduitRival ..."), visible in snippets and section titles.
4. `markRe` (unchanged) gives non-final terms no closing word boundary, so "hide" as an earlier term also marks the start of "Hidey".
