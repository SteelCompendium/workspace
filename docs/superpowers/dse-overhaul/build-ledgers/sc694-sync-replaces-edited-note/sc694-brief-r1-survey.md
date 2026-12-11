# SC-694 r1 — design survey (read-only, scoped)

You are a survey worker for ticket SC-694. Your report goes to the ticket-owner, who will write a
decision ask for Scott from it. **You change no code and commit nothing.**

## Context loading

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/decisions.md`
  (read it first — it quotes the ticket, which is the spec).
- Worktree (read here, never in the main checkout):
  `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note/draw-steel-elements`
  on branch `sc694-sync-replaces-edited-note` at `17187e4c` (dse develop). No rebase needed.
- Prior efforts in the same code (read their decisions.md only, bodies only if needed):
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc706-destination-change-overwrites/decisions.md`
  and `.../sc441-e2e-sync-migration-modals/decisions.md` (search it for "SC-694" / "BUG-1").
- **Workers never call the tracker** (Linear) — not to read, not to post.
- Use `git -C <absolute path>` for every git command. Never `cd X; git …`.

## The task — answer these questions with file:line evidence

Scott must choose how Sync treats a compendium note the user edited when the release also changed
it. The ticket's two options: (A) keep the edited note and report it as kept; (B) write the new
version and put the user's version in a backup folder, "as the migration already does". There may
be a hybrid (e.g. B but only when the user edited; or A plus a way to get the new version).

1. **Today's per-file decision table** in `src/data/CompendiumSyncService.ts` `applySync` (post
   SC-706): for a managed file at the same root, list each case — {user edited? yes/no} ×
   {upstream changed / unchanged / removed} — and what Sync does (write / skip / keep / delete),
   what it records in the manifest, and how each is counted/reported to the user (Notice text,
   any report note). Include the SC-706 `skippedConflicts` path: how are skipped files reported?
2. **The migration's backup** (`src/data/CompendiumMigration.ts` or wherever): folder name and
   location, how files are named inside it, when it is created, whether a report note is written
   and what it says, what the migration window tells the user about modified files ("the next
   sync replaces them"). Quote the user-visible strings.
3. **Option A consequences:** if Sync keeps the edited note, what does the manifest record, and
   does the note then stay frozen forever (every later sync skips it)? How would a user get the
   release version back (delete the note and sync?) — check the code path actually re-installs a
   deleted managed file.
4. **Option B consequences:** where would a backup go so it is not inside the Destination (or is it
   fine inside?), would Obsidian index the backup copy and duplicate search hits / wikilink targets
   (the compendium notes have SCC-based names/aliases?), and does a backup folder already exist that
   Sync could reuse. Note any naming collisions on repeated syncs (second edit → second backup).
5. **User-facing text that must change** for either option: the "1 updated" Notice, the settings
   help line "your own notes in that folder are never touched" (quote it with file:line), the
   migration window/report "the next sync replaces them" line, the plugin CHANGELOG / docs.
6. **Tests that pin today's behaviour**: the "F1 pin" test in `test/unit/data/compendiumSync.test.ts`,
   the `[BUG-1]` `test.failing` in `test/dom/framework/syncCompendiumBugs.test.ts`, any e2e
   `knownBug('SC-694')` in `e2e/specs/sync/` — give names and file:line.
7. **Your recommendation** (A, B, or a hybrid) with a short reason, weighing consistency with the
   removed-upstream case and with the migration, and what a user would expect. Scott's standing
   rule: recommend the correct/consistent option, not the cheapest.

Keep it bounded: this is a read-and-trace survey. Do not run the e2e or lifecycle batteries. You may
run a single focused jest file if it settles a factual question (devbox:
`devbox run -c /home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note/draw-steel-elements -- npx jest <file>`,
output redirected to a file under your private scratch dir).

## Footguns

- Private scratch dir: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r1-survey/`
  — uniquely named files only, no `rm` with variables or globs.
- The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked
  `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault — ignore it, never touch it.
- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents.
- Redirect long-running output to a file rather than streaming it.
- You cannot `SendMessage` me. If you need input, end with STATUS: NEEDS_CONTEXT and the question.
  If you ever send a message anyway, its first word must be `SC-694:`.

## Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/sc694-r1-survey-report.md`.
It must open with a ≤10-line executive summary (the decision table in one line per case, the
recommendation, the strings that must change). Then the detail with file:line.

## Return contract

Your final text goes to the ticket-owner, not a human: raw facts, no prose — verdict
(recommendation), the ≤10-line summary, and the report path.
