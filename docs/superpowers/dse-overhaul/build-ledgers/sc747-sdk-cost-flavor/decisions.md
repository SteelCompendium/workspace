# SC-747 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc747-sdk-cost-flavor (branch sc747-sdk-cost-flavor)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 940f281 (= origin/v3 on 2026-12-24).

## Ticket ask (verbatim, SC-747 description, no comments on the ticket)
"`statblock.schema.json` declares `cost` and `flavor`, but `src/model/Statblock.ts` and `src/dto/StatblockDTO.ts` have neither. `Statblock.fromDTO(...).toDTO()` therefore drops them, in every format."
"Ask: add both as optional fields to the model and DTO, omitted when empty, with a parity test in `src/__tests__/io/dto-field-parity.test.ts`. The same kind of gap for `ability` on Feature is noted in the 3.1.1 changelog."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy, never npm publish.

## Facts measured by owner (2026-12-24)
data/data-unified/en/unified/json: 527 statblock records; 67 with `cost`, 53 with `flavor` (all 53 also have cost).
All are single-line non-empty strings. Both are already declared `string` in statblock.schema.json.

## Owner rulings (2026-12-24)
- Both fields are `string`, optional, camel/snake identical, so no rename in fromDTO.
- "Omitted when empty": undefined or "" is not written by partialFromModel.
- Schema untouched (already declares both).
- The sc-md markdown reader/writer are NOT touched: the ticket asks for model + DTO; sc-md has no place for either
  value, so carrying them is a format/layout addition, and SC-746 is editing the same files right now.
- `ability` on Feature is OUT OF SCOPE (the ticket only mentions it as a similar gap).
- Changelog bullet under `## Unreleased`. No version bump: release/publish is Scott's.
- No attribution trailers in commits (Scott's global CLAUDE.md overrides any harness default).

## Course correction (dispatcher, 2026-12-24)
"A landing moved data-sdk-npm v3: 940f281..efeecb5 (SC-746, sc-md statblock reader/writer table cells and empty EV; also README and
changelog). Workspace main is now past 35198bf3. Rebase onto efeecb5 before reporting land-ready; no baselines were emitted by the landing."
- Base is now efeecb5 (~~940f281~~ superseded). The 448-test baseline is stale: measure the new one at efeecb5.

## Round 1 (2026-12-24)
- Implementer (Sonnet) committed 4eb6517 on efeecb5. 16/16 suites, 466 tests (efeecb5: 461). Corpus lost cost 67 -> 0, flavor 53 -> 0; no other key moved.
- No XML reader/writer exists in the SDK: tests and changelog cover JSON and YAML. Accepted; the ticket never named XML.
- Reviewer (Opus, different identity) dispatched.
- Follow-up rulings: Feature `ability` -> already recorded in the 3.1.1 changelog, not refiled. Unused `fast-xml-parser` dependency -> DROPPED: harmless, not this ticket.
- sc-md writer/reader have no slot for cost/flavor (67 statblocks) -> FILED SC-750 (Backlog, Bug; related SC-747, SC-749). Out of scope here.

## Review (2026-12-24): LAND, no findings
Reviewer (Opus) rebuilt base and head: 461 -> 466 tests, 16/16 suites. Own corpus script: 67/67 cost and 53/53 flavor kept in JSON and YAML,
nothing else changed; 7/7 mutations caught; 527/527 schema-valid; sc-md writer output identical.
LAND-READY at data-sdk-npm 4eb6517 (base v3 efeecb5). Superproject pointer bump left for landing.
