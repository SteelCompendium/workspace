# SC-758 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc758-index-order-stable (branch sc758-index-order-stable)
Base: steel-etl 0a3984f, superproject 9374a0de.

## Rulings
- Scott, via dispatcher, 2026-12-24: he is at work and can answer few design questions; the owner makes the call wherever
  the ticket and conventions allow. No comment-level rulings from Scott on the ticket yet.
- Ticket text (the spec): "Sorting by name and then by SCC code fixes it."

## Owner findings
- F1 (measured, sc758-probe-runs.sh): the ticket title is not accurate. Three `gen --all` runs of the SAME source give
  byte-identical `_index` files. sort.Slice is deterministic for the same input. Ties are reshuffled when a type's ENTRY COUNT
  changes (the pivot shuffle depends on the length). Example: data-unified 437dcac35, feature.md total 878 -> 876, 266 lines changed.
- F2: same-named entries exist in 5 index files today: feature 67 names, statblock 22, trait 9, ability 7, chapter 2.

## Owner decisions
- D1: fix as the ticket says: name, then SCC code, in `AggregateGenerator.Finalize()`.
- D2: the next deploy has a one-time reorder of tied entries in those files. Accepted; say so on the ticket and in the changelog.
- D3: other sort.Slice sites (site builder, classify) read: they sort on unique keys (file paths, SCC codes, echelons), except
  internal/site/ability_table.go (level, name). Reviewer checks whether that one can tie. Not in scope for the implementer.
- D4: no v2 change expected.

## Log
- 2026-12-24: ticket -> Awaiting, worktree created, probe run, implementer dispatched on sc758-brief-r1.md.
- 2026-12-24: dispatcher: SC-452 landed, steel-etl main 0a3984f..8bfe430 (internal/content, workspace CHANGELOG.md). Rebase onto
  8bfe430 and current workspace main before land-ready. Supersedes the Base line at the top. Relayed to the implementer.
- 2026-12-24: round 1 done. steel-etl 941f3e9 (on 8bfe430), superproject 2bff95f2 (on 98762cba). Owner read the diff: matches D1.
  build/vet/test rc 0. Real output: same files and lines, order changes only in feature, statblock, ability, trait; chapter has none.
- F2 correction: feature.md has 79 tied names in current output; 67 was counted on the main checkout's older generated data.
- Follow-up rulings:
  - SCCToFilePath drops the book, so 5 chapter codes share 2 unified paths and 3 chapters are lost (owner verified against all 3,109
    codes; site reads books/, not affected) -> SC-759 (Backlog). Out of scope here.
  - aggregate.go not gofmt-clean before this change -> dropped: alignment only.
- Reviewer dispatched on sc758-brief-review.md.
- 2026-12-24: independent review PASS (HIGH 0, MEDIUM 0, LOW 0, INFO 3). Report returned inline (its harness blocks report files).
  Real gen with one added feature: _index diff is -3/+4 fixed, -136/+137 unfixed. 47,767 generated files compared: only 4 _index
  files change, order only. D3 answered: ability_table.go can tie in theory, 0 ties in 567 rows today -> dropped, no ticket.
  8 test packages ok (the implementer's report says 9).
- 2026-12-24: land-ready comment posted; reported to dispatcher.
