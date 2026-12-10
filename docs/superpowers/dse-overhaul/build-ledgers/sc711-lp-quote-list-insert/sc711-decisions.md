# SC-711 decisions ledger — a block inserted under a list item inside a quote is not drawn in Live Preview

Effort: `sc711-lp-quote-list-insert`. Worktree `/home/scott/code/steelCompendium/worktrees/sc711-lp-quote-list-insert`,
plugin branch `sc711-lp-quote-list-insert` cut from dse `develop` @ `e38f7838`. Superproject base `5c6dcc61`
(main checkout now `53edceaa`, handoff-only). Owner session `e255a3cd-5cdb-4dc4-83be-b58e80eb1057` (owner on Opus 5.5 at
Scott's request this session). Filed by the SC-692 owner from the SC-692 r2 review (Follow-ups, probe ZZR-08); SC-692
ledger preserved at `docs/superpowers/dse-overhaul/build-ledgers/sc692-insert-several-cursors/` (screenshots
`evidence/rv2-single-quote-list-{lp,rv}.png`).

## Scott's rulings (verbatim, dated)

- **2026-12-10** (Scott, in the dispatcher session; relayed verbatim by the dispatcher, not posted on the ticket):
  "sc-711: obsiain limit, put in backlog to deal with later"
  → supersedes the owner's "close as Canceled" ask in comment 1: ~~close SC-711 as Canceled (Obsidian limit)~~
  superseded by: Obsidian limit, ticket goes to Backlog, no code change now.

Ticket filed by an agent (SC-692 owner); no comments at dispatch (2026-11-27). Ticket text (agent-written,
quoted for the spec):

> Put the cursor at the end of a list item inside a plain quote (`> - item`) and run an insert command, for example
> "Insert Draw Steel: Counter". The block is written under the list item, but Live Preview shows the fence as plain text
> instead of drawing the counter. Reading view draws it.
>
> Expected: the inserted block is drawn in Live Preview too. If Obsidian cannot draw a fence inside a list inside a quote
> in Live Preview, the insert should write a shape it can draw, or this should be closed as an Obsidian limit.
>
> Agent notes: The layout comes from `src/authoring/blockInsert.ts` `blockContextOf` / `planBlockInsert` (SC-675). First
> check whether Obsidian's Live Preview draws any hand-written fenced block in that position.

## Owner calls (ticket-owner, 2026-11-27 — not Scott rulings; Scott may overturn)

- **O1 — Probe first, change nothing yet.** r1 is a real-Obsidian survey of which hand-written shapes Live Preview draws
  in and around `> - item`. The fix (or "Obsidian limit") is decided from its table.
- **O2 — What counts as a fix the owner may call alone:** a written shape that (a) Live Preview draws, (b) Reading view
  still draws, and (c) keeps the block inside the list item (Reading view shows it nested under the item). If the only
  drawable shapes take the block out of the list item (quote level, or after the quote), that changes where the block
  lives — it goes to Scott as a choice, with screenshots.

## Round log

- r1 survey (reviewer) — dispatched 2026-11-27.
- r1 survey (reviewer) — DONE. Verdict: **Obsidian limit.** Obsidian 1.14.4 Live Preview parses no block structure
  inside a plain quote — no list, no fence, including Obsidian's own ` ```js ` (S8-js). Today's insert writes S2
  (`>   ```ds-ct`, `blockInsert.ts:75-78`); Reading view draws it nested in the li. No shape meets O2 (a)+(b)+(c).
  (a)+(b) only: S6 (drop the `>`), S7/S15 (make the quote a callout), S16/S17 (fence at column 0 after the quote — out
  of quote and item). DSE has no CM6 block drawer (`LivePreviewBlockHost.ts` stub; LP out of scope per ADR 2024-08-18).
  Already documented: `docs/writing-blocks.md:128`. Plugin `e38f7838`, worktree clean, nothing committed.
  Report `sc711-r1-survey-report.md`. Owner eyeballed `evidence/sc711-r1-s8-js-lp.png` (Obsidian's own js fence in a
  plain quote shown as raw text in LP) and `evidence/sc711-r1-s1-insert-lp.png` (today's insert, `- item` and the fence
  raw text in LP): both show what they claim.

## Owner rulings on r1 (2026-11-27)

- Recommend to Scott: close SC-711 as an Obsidian limit, no code change. The alternative shapes all change the user's
  text or move the block out of the quote and item (O2 → Scott). Asked on the ticket (In Progress + Needs Review).
- Side note `writing-blocks.md:120` ("A list inside a callout … in Reading view") while S7/S15 draw in LP: dropped — the
  line may describe save support, which r1 did not check; a doc wording nit, not a ticket.
- Comment 1 posted 2026-11-27 (close-as-Obsidian-limit ask, 2 images); SC-711 -> In Progress + Needs Review. Parked on Scott.
- 2026-12-10: Scott's ruling relayed (above). SC-711 -> Backlog, Needs Review removed, comment 2 posted. Effort closed;
  worktree clean, nothing to land.
