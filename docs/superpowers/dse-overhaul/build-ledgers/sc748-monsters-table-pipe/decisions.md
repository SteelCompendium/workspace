# SC-748 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc748-monsters-table-pipe (branch sc748-monsters-table-pipe in every submodule)
Repos touched: steel-etl (code, source, docs), superproject (CHANGELOG.md + pointer). No v2 change expected.
Base: steel-etl bbbaeb4 (= origin/main 2026-12-24).

## Ticket ask (verbatim, SC-748 description, no comments on the ticket)
"Two ability tables in `steel-etl/input/monsters/Draw Steel Monsters.md` have a row with a missing outer `|`, and both
abilities come out broken in the published data (`data-unified` 9638b880c)."
"* **Line 11203, Iron Jaws (Gnoll Malice):** the closing `|` is missing after `**🎯 Special**`. The ability splits in two:
"Iron Jaws" with no effects, and a second feature named `📏 1 cube within 3**   | **🎯 Special` that holds the real effect and test."
"* **Line 14784, Net Trap (Lizardfolk Malice):** the opening `|` is missing before `**Area, Ranged, Weapon**`. The whole
table ends up as effect text, so the ability has no keywords, usage, distance or target."
"Fix: add the two pipes. A scan of every book source for table rows missing an outer pipe found only these two."
"Worth considering: have the parser accept such a row, or warn about it, so the next typo doesn't publish silently."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy. Any push to v2 main auto-deploys: flag it.

## Facts measured by owner (2026-12-24, all four book sources)
- A third row exists that the ticket's scan missed: line 6973, the separator row of "Absence of All Light"
  (`|----------------|---------------:`), no closing pipe. It parses today, so no visible damage.
- No table row anywhere has a cell count different from its separator row (0 of ~2,630 tables), so a cell-count check
  adds no false positives.
- steel-etl has no CI and no just recipe runs `validate`; `gen` does run at deploy and already prints `WARN:` lines.

## Owner rulings (2026-12-24)
- Fix all three rows in the source.
- WARN, do not accept: ~10 separate places test for a leading `|`, and an accepted bad row would still ship as a broken
  table in the md formats. Follow the SC-199 lint pattern (internal/content/ability_quote_lint.go): scan function +
  `validate` warning + a corpus-is-clean test. ALSO print it as a `WARN:` line in `gen`, because that is what a deploy runs.
- The lint covers a missing outer pipe AND a cell count that differs from the separator row.
- No attribution trailers in commits (Scott's global CLAUDE.md).
- Changelog bullet under `## Unreleased` in the WORKTREE superproject.

## Round 1
- Implementer (Sonnet) done: steel-etl 4100447 (source) + 7854560 (lint, wiring, tests, docs); superproject 3f624e7
  (CHANGELOG). Reported: tests ok (8 packages), lint 0 findings on 4 books, 54 output files changed, all tied to the three rows.
- Reviewer (Opus, different identity) dispatched.
- Owner read the full non-test diff and both abilities' after-JSON: in scope, one ability each, no attribution trailers.
- Follow-up "committed generated output lags bbbaeb4 (47 v2 files, 688 org-site api files)" -> DROPPED: normal, undeployed
  work from SC-394/SC-412/SC-413 and others; the next deploy regenerates it.
- Follow-up "validate with no argument checks only Heroes" -> DROPPED: it takes a path, and gen --all warns for every book.

## Review r1 (2026-12-24, inline return): LAND, no critical/high/medium
Reviewer reproduced the 54-file output diff, gates and the WARN in gen; own scan of 2,706 tables found 0 bad rows.
Owner rulings:
- L1 (a table whose separator row is missing or malformed is never reported; the damage is the same as SC-748) -> FOLD into r2.
- L2 (docs give the wrong cause for the Iron Jaws split) -> FOLD.
- L3 (two untested lint behaviours) -> FOLD.
- L4 (false positives on shapes the books do not contain) -> DROPPED: warnings only, no such shape in the sources.
- Follow-up: stray `|  |` at the end of the Ashen Hoarder "Claw and Blade" effect, Monsters line 2937, published in all
  formats -> FOLD: same file, same kind of typo, one-line edit.
- Fix round r2 goes to the r1 implementer; scoped re-review to the r1 reviewer.
- Fix round r2: steel-etl bd122b4 (line 2937) + c29e442 (lint, tests, docs); superproject ffe3e17e. Scoped re-review sent.
- Re-review r2 (2026-12-24): LAND, no critical/high/medium. 443 unreported separator typos -> 0; both L3 mutants caught.
- N1 (two untested details of the new branch) -> DROPPED: code is right, worst case is a warning one line off.
- N2 (a table row that loses its `>` prefix is not reported) -> DROPPED: different typo, none in the books.
LAND-READY at steel-etl c29e442 (4100447, 7854560, bd122b4, c29e442; base main bbbaeb4, fast-forward) and superproject
ffe3e17e (3f624e7, ffe3e17e: CHANGELOG only). steel-etl pointer bump left for landing. No v2 commit.
