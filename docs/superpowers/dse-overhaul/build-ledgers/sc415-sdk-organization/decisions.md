# SC-415 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc415-sdk-organization (branch sc415-sdk-organization)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 058e8fc (= origin/v3 on 2026-12-24).

## Ticket ask (verbatim, SC-415 description, no comments on the ticket)
"extend the reader's organization set to every organization the schema/data emits (Companion, Retainer, plus whatever else the unified data contains), add a round-trip test per organization, and confirm the writer output for existing statblocks is unchanged."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy, never npm publish.

## Facts measured by owner (2026-12-24)
Organizations in data/data-unified/en/unified/json, 527 statblock records: '' 8, Champion 4, Companion 14,
Elite 101, Horde 76, Leader 30, Minion 182, Platoon 68, Retainer 22, Solo 22.
Missing from the reader's set: Champion, Companion, Retainer. Retainer always has a role; Champion/Companion never do.

## Owner rulings (2026-12-24)
- Add Champion as well as Companion and Retainer (ticket: "whatever else the unified data contains").
- The multiple-role warning stays for genuinely unknown tokens.
- Schema untouched: `organization` is a free string whose description says "e.g."; it is not wrong, and an edit
  would need both hand-synced copies (sdk + steel-etl).
- Changelog bullet goes under `## Unreleased` in data-sdk-npm/CHANGELOG.md. No version bump: release/publish is Scott's.
- MarkdownStatblockWriter.ts is not to be modified.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Round 1 (2026-12-24)
- Implementer (Sonnet) committed 940f281. 16/16 suites, 448 tests (baseline 428). Corpus mismatches 40 -> 0. Writer hashes identical.
- Owner read the full diff: in scope, no trailer.
- Reviewer (Opus, different identity) dispatched.
- Follow-up `|` in stamina breaks the sc-md table (46 records) and `ev: ""` is lost (85): OUT OF SCOPE here,
  pre-existing, needs its own writer change. Owner files a Backlog ticket once the reviewer has verified the numbers.

## Review (2026-12-24): LAND, no blocking findings
Reviewer re-ran build, 448 tests, corpus (40 -> 0), writer output identical, per-value mutations. Report returned inline.
Follow-up rulings:
- Pipe in stamina, empty ev, published md header split -> filed SC-746 (Backlog).
- Statblock model drops cost/flavor -> filed SC-747 (Backlog).
- DSE StatblockConfig.ts copy of the six-value set -> filed GitHub draw-steel-elements#352.
- Low 1 (tests cannot notice a tenth organization; comment in steel-etl) -> DROPPED: reader comment states the rule; not worth a second repo.
- Low 2 (schema "e.g." description) -> DROPPED, ruled above.
LAND-READY at data-sdk-npm 940f281 (base v3 058e8fc). Superproject pointer bump left for landing.
