# SC-803 decisions ledger

Ticket: on the Sailor career's Inciting Incident table, all six incidents show in the "d6" column with no die numbers, and the "Inciting Incident" column is empty. Found in the review of SC-342.

Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc803-sailor-inciting-incident-table`, branch `sc803-sailor-inciting-incident-table` in the superproject and every submodule. Bases: workspace c92cc433, steel-etl 02fc1e6.

## Scott

- 2026-12-25 (dispatcher's launch message, not a ticket comment): "Scott is unavailable this session (unattended): make sensible calls yourself, record them in the ledger and ticket, and flag anything he may want to veto. Never deploy, tag, release, or push the v2 submodule (save v2 changes as a patch in the ledger dir)."
- No comments on the ticket as of 2026-12-25.
- SC-369 is in flight in steel-etl at the same time, so the base may move.

## Facts (owner checked)

- `W/steel-etl/input/heroes/Draw Steel Heroes.md`, lines 4098 to 4103: the six rows are bare text, with no `|` at the start, middle or end. They came in that way with the first commit of the file (95eb680).
- The other 17 careers' Inciting Incident tables all have rows numbered 1 to 6, in alphabetical order. Sailor's rows are already in alphabetical order (Alone, Deserter, Forgotten, Jealousy, Marooned, Water Fear), so they become 1 to 6 as they stand.
- A scan of all book sources for table rows whose cell count differs from their header found no other broken table. (Four Summoner fixture tables, such as The Boil, have a header and no rows; that is the fixture stat line and is intended.)
- Data fields: the career parser (`internal/content/career.go`) makes no field from this table. `inciting_incidents` is only an allowed name in the schema test. So the published change is in the `content` text only.

## Owner rulings

- R1: source-only edit, as the ticket says. Each row becomes `| N  | **Name:** … |`, padded to the table's width (455 characters). No wording changes.
- R2: no new `inciting_incidents` data field. The ticket asked to check, not to add, and no career has one.
- R3: no new test for table shape. The scan shows this was the only case, and the generated-output comparison covers the fix.

## Progress

- 2026-12-25: ticket to Awaiting, worktree created, round 1 brief written.
- 2026-12-25: round 1 dispatched to an implementer. Reviewer brief ready (sc803-r1-reviewer-brief.md).
- 2026-12-25: round 1 done. steel-etl 7142049, workspace f306bc18. Implementer reports all gates pass and only `content` changed in the Sailor data. Independent review dispatched.
- 2026-12-25: independent review PASS, no findings at any severity, no follow-ups (reviewer returned the report inline). It rebuilt base and tip: 19 generated files differ, only the six rows plus the two API timestamps; only `content` changes in the Sailor data; both site pages show six rows of two cells, 1 to 6. Build, vet, tests (8 packages) and SCC stability all exit 0.
- Owner looked at both screenshots and read the diff: good.
- LAND-READY: steel-etl 7142049, superproject f306bc18 (pointer and CHANGELOG), on 02fc1e6 and c92cc433. No v2 change, no patch. Ticket comment: sc803-comment-1.md. Ticket left on Awaiting for the landing. Nothing for Scott to veto.
