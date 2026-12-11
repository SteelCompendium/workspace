# SC-710 r7 — scoped re-review of r6 (orchestration:reviewer, resume of acc93f3a9c577dd91)

Final text goes to the ticket-owner. **Workers never call the tracker.**

Read: ledger `decisions.md` (O8-O12) and `sc710-r6-implementer-report.md` in
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/`.

Target: dse branch `sc710-edited-note-trash-second-sync` @ 294372be on develop 5561e4c3 (SC-393 landed:
initiative tracker + visual harness); superproject f158cf3e on origin/main 303e341f (96a9fcaf + docs-only).

Scope — delta only:
1. O9: R3 now runs over both controls; re-run your mutant N5 (and N3) against it — must be killed.
2. O10: X2r replaces X2; confirm its injected failure fires (`failed > 0`) and it kills M1/M2/M4.
3. No product change in the tests commit: `git diff 90921f28 294372be -- src main.ts`
   empty (use the range-diff to locate it).
4. Range-diff `a6dc9321..8947a18e` vs `5561e4c3..294372be` (dse) and the superproject equivalent; read
   every `!`.
5. Gates: tsc/lint 0, jest (expect 15385/1 base + branch tests; state exact), targeted e2e
   `--only=SYNC-R07,SYNC-M32,SYNC-M33,SYNC-R05` (single-test runs need no lock). Full e2e / lifecycle
   only if the r6 report or the delta gives a reason (r6 ran them at the final base); if you run them,
   `flock -w 500 /tmp/dse-full-gate.lock`.
6. Hygiene: no trailers; superproject CHANGELOG only, pointer unstaged.

Report `sc710-r7-rereview-report.md` (≤10-line executive summary first: LAND-READY / FIX REQUIRED,
counts, gates). Final text: raw facts + absolute artifact paths. Footguns as in
`sc710-brief-r3-reviewer.md` incl. ADDENDUM; private scratch `.../scratchpad/sc710-r7-rereview/`.
