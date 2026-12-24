# SC-755 round 3: rebase and two small changes (implementer)

Same worktree W, footguns, scratch rules and return contract as LEDGER/sc755-brief-r1.md. The re-review of 921cb97 said LAND.

1. `git -C W/steel-etl fetch origin`, rebase onto origin/main (9d8e18d or later).
2. scripts/link_audit.py: remove the `chapter` exemption (UNNAMED_TYPES and its comment, and the test line that relies on it).
   SC-759 has landed: every book's chapter now has its own file in the unified data. Confirm on fresh data that
   mcdm.heroes.v1/chapter/perks, mcdm.heroes.v1/chapter/rewards and mcdm.beastheart.v1/chapter/rewards are harvested.
3. Reviewer finding N1, to fix: "the data check does not cover a terms book other than the audited one. It looks only at links
   in the audited book. Heroes has no links into Monsters, so nothing is checked there. `--book heroes --terms-from monsters`
   with a cut-down `monster/` folder exits 0 with 114 of 662 codes and 46 occurrences. Full data gives 425. Fix: for each terms
   book, also check that book's own source links against the names. I measured this check: fresh data 0 missing in all four
   books; stale data 11 missing for Heroes; cut-down Monsters data 45 missing."
   The message names the book whose data is incomplete. Add a test.
4. Nothing else. Reviewer finding N2 (closed stdout) is dropped.

Checks: fresh data from gen in a scratch copy at the rebased HEAD (0 WARN). All 20 combinations of --book and --terms-from (each
book, plus all) exit 0 on it; the N1 reproduction exits 1; the four default counts beside 3406 / 2586 / 741 / 806, with any
change explained; unittest; `go build ./...`, `go vet ./...`, `go test ./...` run in W/steel-etl itself, so no corpus test is
skipped for a missing v2/site.yaml (say so if any test is skipped).

Report: LEDGER/sc755-impl-r3-report.md, summary of at most 10 lines first. Foreground only. No AI attribution in commits. Do not
push, do not touch the superproject pointer.
