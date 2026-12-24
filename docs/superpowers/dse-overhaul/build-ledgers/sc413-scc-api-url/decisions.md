# SC-413 decisions ledger

Ticket: the SCC API `url` field points at pages that do not exist, for 685 of 3,097 entries.
Worktree: /home/scott/code/steelCompendium/worktrees/sc413-scc-api-url (branch sc413-scc-api-url in every submodule)
Base: steel-etl origin/main cb2f05cf61e872cff9d042eb45ea29e6aa25e3ce

## Scott's rulings (verbatim)

- Ticket ask (SC-413 description): "make the API `url` match the site's actual Browse path (the same
  flatten rules the site builder applies, e.g. the `statblock/` segment drop and advancement-features
  flatten), with a test that every emitted `url` resolves to a built page."
- 2026-12-24, session note relayed by the dispatcher (not a direct quote): Scott is at work and can answer
  few design questions; the owner makes the call wherever the ticket and project conventions allow.

## Owner calls (not Scott's)

- 2026-12-24 Reproduced from the committed API JSON against the committed v2/docs: 685 misses =
  527 statblock, 51 monster group, 48 featureblock, 29 chapter, 25 kit ability, 5 skill-group.
- 2026-12-24 O1: ONE exported path-mapping function in internal/site, called by buildSection,
  rewriteSectionLinks and the API writer. No third copy of the rules in internal/output.
- 2026-12-24 O2: the kit check (`applyGroups` stats `kit/<x>.md` on disk) becomes a caller-supplied
  predicate. The API writer answers it from the codes it is emitting, not from the disk, so its URLs do not
  depend on what an earlier run left in data/.
- 2026-12-24 O3: a site config that fails to load is currently swallowed and yields wrong URLs for every
  entry; it must be reported.
- 2026-12-24 O4: generated API JSON is not committed from this branch (workspace rule 3); `just deploy`
  regenerates it. The live fix therefore needs a deploy, which is Scott's.

## Follow-up rulings

(none yet)

- 2026-12-24 R1 implemented: steel-etl a4e8409e, superproject f5217d47 (implementer-reported: 0 of 3,097 bad
  urls, exactly the 685 changed, site output byte-identical, 1213 tests pass). Not yet independently reviewed.
- R1 concern: the real-corpus test adds ~3.5 min to `just test` (-race). Ruling held for the review, to batch fixes.
- R1 concern: two unreachable differences in rewriteSectionLinks (group landing checked before group_by_book, so it now
  agrees with buildSection; kit check asks any source dir). Accepted unless the review finds a reachable case.
- R1 follow-up: a code no section builds gets a dead url with no warning. Small and same area: fold into the fix
  round as a WARN, shape to be settled after the review.
- 2026-12-24 Dispatcher: SC-412 landed, steel-etl main cb2f05c..cf6b486 (also workspace CHANGELOG.md, docs/scc-log.md).
  Rebase onto steel-etl cf6b486 before land-ready. Done in the fix round, AFTER the running review, because the
  reviewer is probing this worktree at a4e8409e. Gates are re-run on the rebased sha.
- 2026-12-24 Dispatcher: SC-394 landed, steel-etl main cf6b486..bf10776 (edits internal/site/build.go; also workspace
  CHANGELOG.md, DESIGN.md). Rebase target is now steel-etl bf10776, superseding ~~cf6b486~~. Same timing: in the fix
  round, after the running review.
- 2026-12-24 R1 review (independent): APPROVE WITH FIXES, 0 critical, 0 high, 1 medium, 4 low. Confirmed by the
  reviewer's own script from empty data: 3,097/3,097 urls correct, 685 changed, site output identical.

## Follow-up rulings (R1 review)

- M1 silent dead urls when the config loads but does not cover a code: FOLD (summary WARN). gen still exits 0, also on a
  config that fails to load: a steel-etl checkout without the sibling v2 repo must still be able to run gen.
- L1 same-book kit check untested: FOLD. L2 checker accepts /index/ urls: FOLD.
- L3 real-corpus test slow under -race: FOLD (skip that one test under race; no concurrency in this code).
- L4 rebase: FOLD, target steel-etl bf10776 (later than the review's cf6b486).
- monster_malice.go assumes malice pages are never relocated: FOLD as a one-line comment.
- Same-path pages colliding across books or levels: DROP, existing site behaviour with 0 cases today.
- The two rewriteSectionLinks differences: ACCEPTED, the reviewer found no reachable case.
- 2026-12-24 R2: rebased onto steel-etl bf10776, fixes applied. steel-etl bbbaeb44, superproject b1582c2b (on dee0dbcc).
  Implementer-reported: 1218 pass, 0 of 3,097 bad urls, 685 changed, site output identical. Scoped re-review running.
- 2026-12-24 R2 re-review: APPROVE, no findings that need work. Nit (no test pins the `g.Site != nil` guard on the WARN):
  DROP, worst case is an extra log line. LAND-READY: steel-etl bbbaeb44 on bf107768, superproject b1582c2b on dee0dbcc.
