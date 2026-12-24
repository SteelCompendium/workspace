# SC-753 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc753-call-forth-cost-name (branch sc753-call-forth-cost-name in every submodule)
Repos touched: steel-etl (code, tests), superproject (CHANGELOG.md). NO v2 change.
Base: steel-etl c29e442 (= origin/main 2026-12-24).

## Ticket ask (verbatim, SC-753 description, no comments on the ticket)
"Two published JSON records contain an ability with `name: \"Call Forth (1+ Essence)\"`; the cost belongs in `cost`:
* `feature/ability/summoner/level-1/call-forth.json`
* `feature/summoner/level-1/call-forth.json`"
"The source heading is `#### Call Forth (1+ Essence)` in `steel-etl/input/summoner/Draw Steel Summoner.md`, line 553. In a survey of every feature in the unified data, this was the only ability whose name still ended in a `(…)`."
"The cause is not investigated."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy. Any push to v2 main auto-deploys: flag it.
Another steel-etl effort runs concurrently (sc705-linker-midword).

## Facts measured by owner (2026-12-24)
- Cause 1: `costSuffixRe` (internal/content/helpers.go:14) is `\s*\((\d+\s+\w+)\)\s*$`: digits only, so `1+` does not match.
  `traitCostSuffixRe` (internal/site/trait_cards.go:599) is a copy with the same gap.
- Cause 2: AbilityParser (internal/content/ability.go:36) takes cost ONLY from a `@cost` annotation, never from the heading.
  FeatureParser (feature.go:134-138) already has the heading fallback. Fixing only the regex would drop Call Forth's cost.
- Cause 2 hits 19 more abilities, all in the Summoner book: heading has a cost, no `@cost`, so the cost is stripped from the name
  and published NOWHERE (JSON `cost` absent). not-yet, essence-transfer, explosive-parade, distraction-tactics, rallying-cry,
  shields-of-essence, summoners-sword, blitz-tactics, cavalry-call, essence-funnel, lead-by-example, a-champions-cry, armys-idol,
  the-champion-slams-the-earth, their-pall-shrouds-all, 10000-minions, bodyguard-tactics, i-abjure-thee, the-champions-wrath.
- No heading in any book has a cost suffix that disagrees with its `@cost`. `(N+ Word)` occurs in exactly one heading (Call Forth);
  `(Level 1+ Malice Features)` headings do not match the pattern.
- `N+ X` is already a published cost value (`1+ Malice` on 21 monster abilities).

## Owner rulings (2026-12-24)
- Fix both causes in code; do not add 20 `@cost` annotations to the source. A non-empty `@cost` still wins over the heading.
- The 19 other abilities are IN SCOPE: same root cause, and the ticket's own fix does not work without it.
- One definition of the cost-suffix pattern, shared by content and site.
- Published value is the heading text verbatim: `1+ Essence`.
- OUT OF SCOPE: v2 `steel-feature-browser.js:100-101` will print `1 + Essence` on the browser card (its regex splits `1` from `+`).
  Cosmetic, one card; a v2 push deploys the site. Own ticket.
- No attribution trailers in commits (Scott's global CLAUDE.md overrides any harness default).
- Changelog bullet under `## Unreleased` in the WORKTREE superproject.

## Round 1 (2026-12-24)
- Filed SC-754 (Backlog, Bug, related SC-753): v2 browser card prints `1 + Essence`.
- Implementer (Sonnet) dispatched. Review brief ready: sc753-brief-review.md.

## Scope addition (2026-12-24, relayed by the dispatcher from the SC-752 owner; owner ruling: ACCEPTED)
Relay (verbatim): "The summoner ability Minion Bridge publishes an effect with `name: \"1 Essence\"` and no `cost`, in two records:
`feature/ability/summoner/level-1/minion-bridge.json` and `feature/summoner/level-1/minion-bridge.json` (data-unified 9638b880c). It should
probably be `cost: \"1 Essence\"`. The source is line 585 of `steel-etl/input/summoner/Draw Steel Summoner.md`: `**1 Essence:** An adjacent ally can…`."
- Cause (owner, traced): extractOrderedEffects (internal/content/ability.go) treats a label as a cost only if it starts with "Spend ".
  The site card has the same rule (internal/site/ability_cards.go, `strings.HasPrefix(strings.ToLower(label), "spend")`).
  Statblocks/featureblocks use fbCostLabelRe (internal/content/featureparse.go:120), which accepts "1 Essence".
- Measured: Minion Bridge is the ONLY effect in the unified JSON named by a bare cost.
- Ruling: ability effects use the statblock rule (fbCostLabelRe, tested on the link-stripped label) in both places; one shared definition.
  Published value `cost: "1 Essence"`, no `name`. Expected output set grows by Minion Bridge only (21 abilities in total).
- r1 done: steel-etl ab886fb (heading cost) + fb6b8dd (bare cost label); superproject 5f8c65e7 (CHANGELOG). Reported: 8 packages ok,
  1241 -> 1249 tests, 303 output files changed, 21 Summoner abilities. Not yet independently verified.
- `cost_amount: "1+"` in md-dse -> DROPPED: implementer found no consumer; reviewer asked to confirm.
- sbCostLabelRe folded into content.IsCostLabel -> ACCEPTED (the "one shared definition" ruling).
- Reviewer (Opus, different identity) dispatched.

## Review r1 (2026-12-24, returned inline): LAND, no critical/high/medium
Reviewer rebuilt base and head: 8 packages ok, 1241 -> 1249 tests; 303 output files + a timestamp; exactly the 21 expected abilities;
classification.json identical; 11,158 effects compared, only Minion Bridge moved; 46/46 changed records schema-valid; 0 warnings.
sbCostLabelRe -> content.IsCostLabel: same result on all 1,443 label checks. Nothing in the workspace reads `cost_amount`.
Owner rulings:
- LOW-1 (changelog: "published no cost at all" is false; the class page and Read page already showed the 19 costs) -> FOLD into r2.
  ~~"published NOWHERE" in "Facts measured by owner"~~ superseded by this finding: missing from the data records, the abilities' own
  pages, the index previews/tables and the feature browser; present on the class and Read pages.
- LOW-2 (link-strip test case cannot fail) -> FOLD. LOW-3 (empty `@cost` untested) -> FOLD. INFO-2 (stale comment ability.go:291) -> FOLD.
- INFO-1 (DSE plugin will title the Minion Bridge effect `(1 Essence)`) -> DROPPED: same as every bare Malice cost there today.
- INFO-3 (two "Call Forth" entries swap order in the feature browser JSON) -> DROPPED: stable, harmless.
- Fix round r2 to the r1 implementer; scoped re-review to the r1 reviewer.
- Fix round r2: steel-etl 8402de0 (tests, comment), superproject 3bfba2e7 (CHANGELOG). Scoped re-review sent to the r1 reviewer.
- Re-review r2 (2026-12-24): LAND, no new findings. Both former surviving mutants now fail a test. 8 packages ok, 1249 passing at 8402de0.
LAND-READY at steel-etl 8402de0 (ab886fb, fb6b8dd, 8402de0; base main c29e442, fast-forward) and superproject 3bfba2e7
(5f8c65e7, 3bfba2e7: CHANGELOG only). steel-etl pointer bump left for landing. No v2 commit.
