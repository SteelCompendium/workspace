# SC-412 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc412-emdash-none (branch sc412-emdash-none)
Bases: steel-etl cb2f05c (origin/main), superproject cbb6d421, v2 86f1b889, data-sdk-npm 058e8fcc.

## Ticket ask (verbatim, SC-412 description; no comments on the ticket)
> Ask: apply the placeholder → omitted-field rule to every statblock and stop the json emitter writing `null` for absent list fields (`features[].keywords`, `weaknesses`, `immunities`), so every statblock json validates against its schema. Confirm the site renders identically (the renderer already treats empty as "none"), and note it in `docs/scc-log.md`.

## Session note from Scott, relayed by dispatcher (2026-12-24)
At work today, can answer few design questions: owner makes the call wherever the ticket and conventions allow. Never deploy.

## Owner findings (2026-12-24)
- The null half is ALREADY DONE: steel-etl#21 (6970c07, 2026-12-12) omits empty keywords/immunities/weaknesses. Owner scan of 6,191 generated json files: 0 nulls.
- Left: `movement: "—"` on 31 statblocks (all summoner book; 31 in books/, the same 31 in unified/). `Movement`/`Size`/`Stamina`/`With Captain` only drop the ASCII "-".

## Owner rulings (2026-12-24)
- R1 IN: Stamina, Size, Movement, With Captain and Free Strike Damage Type all use isDashPlaceholder; the companion-only movement clean-up in monster.go becomes redundant and goes.
- R2 OUT: `ev: "-"` (29 statblocks). The book prints "EV -", the site shows it as "EV -" (dropping it would change the render, which the ticket forbids), bestiary_search.go documents "-" as a legal value, and the schema requires `ev`.
- R3 OUT: `features[].usage/distance/target: "-"`. The DSE plugin recognises villain actions by `usage: "-"` (renderFeature.ts:156). Feature cells, not stat fields.
- R4 OUT: dynamic-terrain dashes. Not statblocks.

## Round 1 result (2026-12-24): steel-etl 8a4df30, superproject 30328d75
Implementer: 31 statblocks x 6 formats x 2 trees = 372 files, movement lines only; registry 3,097 same; Ajv 1054/1054 (also before); site 31 frontmatter lines only.
Follow-up rulings:
- F1 plugin shows "-" rather than an em-dash for these 31 after its next data re-sync: DROP (same as Immunity/Weakness there; no information lost). Mention on the ticket.
- F2 header `cost` and `joinOrDash` do not test the en-dash: DROP, no source data has one.
- F3 gofmt on 10 untouched files: DROP, unrelated.

## Review (2026-12-24): LAND, 0 blocker / 0 major / 1 minor / 1 note
- Minor 1 (ev note names the wrong book, CHANGELOG + scc-log): FOLD into fix round.
- Note 1 (word "optional" in statblock_parse.go comment + statblocks.md): FOLD.
- Wording only, so no second review; owner reads the delta.

## LAND-READY (2026-12-24): steel-etl cf6b486, superproject b587d557
Superproject origin/main moved to b262609f (other files only); wt-finish merges.
