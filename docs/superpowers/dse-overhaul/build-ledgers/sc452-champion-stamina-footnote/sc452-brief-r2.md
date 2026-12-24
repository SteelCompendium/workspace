# SC-452 implementer brief, round 2: rebase onto SC-751, plus review fixes

W, LEDGER, context, commit rules, gates and footguns: exactly as in LEDGER/sc452-brief-r1.md. Read decisions.md again first; it has grown.
Scratch folder this round: /tmp/claude-1000/s/281410877227/scratchpad/sc452-impl-r2/.

1. Rebase. `git -C W/steel-etl fetch origin`, then rebase the branch onto origin/main, expected 0a3984f (it carries SC-418: Heroes-book links and 12 new Conduit codes, registry 3,109; and SC-751: a bold dice line is read as a
   statblock ability's roll). SC-751 touches the same three files: docs/statblocks.md, internal/content/statblock_parse.go,
   internal/site/statblock_page.go. Keep both sides in full; never drop an SC-751 line. If main is past 0a3984f, use the newer sha and say so.
   Also rebase the W superproject onto its origin/main (77cd6d8f or later): only CHANGELOG.md is yours; keep every other bullet, yours on top.
   In the superproject use `git -C W rebase --autostash` only if the unbumped steel-etl pointer blocks it; never commit a pointer bump.
2. Review fixes: the message that sent you here lists them verbatim. "None" means none.
3. Gates again at the new head, with a fresh `go test ./...` baseline taken at 0a3984f (no emitted numbers exist; measure them yourself).
4. Output diff again: BEFORE = 0a3984f, AFTER = your new head. Expected: the same files as round 1 (24 books, 24 unified, 4 champion pages,
   4 index pages, 3 class/feature/Read pages), plus timestamps. Anything else is a finding. The old BEFORE folder is from fe61e56: do not use it.
5. No new screenshots unless a review fix changes the card.

Report to LEDGER/sc452-impl-r2-report.md, same return contract as round 1, with old and new shas of every commit.
