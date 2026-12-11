# SC-653 r2 — implementer brief

You are the implementer for SC-653. Your final text goes to the ticket-owner, not a human.

## 1. Context loading (read first)

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/decisions.md`
  (current state; D1-D8 and the standing safety rule S1 are binding).
- Survey: `.../sc653-existing-folder-trash/sc653-r1-survey-report.md` (made at old base `7b9e82cf`; line numbers
  have moved — SC-646, SC-441, SC-706, SC-694 landed since. Re-locate everything).
- Marker notes from SC-441 (tests that encode this bug and that you flip):
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc441-e2e-sync-migration-modals/decisions.md`
  (O9, O13, and the "Whoever fixes ..." lines ~245) and `sc441-r1-implementer-report.md` (K01/K02/E09 notes).
- SC-706's changed-Destination routing (D1(b), O4):
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc706-destination-change-overwrites/decisions.md`.
- Repo guidance: `draw-steel-elements/AGENTS.md` (or CLAUDE.md) in your worktree.
- **Workers never call the tracker** — not to read history, not to post.

Worktree: `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash` — branch
`sc653-existing-folder-trash` in every submodule. dse is at `1c7e9c73` (current `origin/develop`), superproject at
`3e77ecd2`. First: `git -C <wt>/draw-steel-elements fetch origin` and confirm `origin/develop` is still `1c7e9c73`;
if it moved, rebase onto it and say so. Verify `pwd`/paths before every write. Use `git -C <absolute path>` for
every git command, never `cd X; git ...` (footgun 10).

The workspace-level files (`CHANGELOG.md`, docs) live in YOUR worktree's superproject at
`/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash/` — never under
`/home/scott/code/steelCompendium/workspace/` (that is the shared main checkout: do not write there, except your
report file in the ledger dir). The main checkout's dse dirt (`demo-vault/Welcome.md`, untracked
`compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault — expected, not yours, do not touch or report it.

**Safety (S1, verbatim from the ledger):** "Never run a real Sync, move or trash against any vault but a throwaway
test vault, and never click the trash button in a real vault." Tests use mocks / the lifecycle or e2e scratch vaults.

## 2. The task

Fix the "Existing compendium folder found" window (`LegacyCompendiumModal`, opened from `main.ts`
`syncCompendium`) so it never offers to trash a folder of the user's own notes and never deletes permanently.
The ticket's spec (verbatim): "**Expected:** the window only offers to trash a folder that really looks like an old
compendium, or it asks again before trashing. It never deletes notes permanently."

Decisions to implement — quoted from the ledger; read the ledger for the full text:

- **D1** "The trash button is offered only for a folder that looks like a compendium: it holds at least 20 compendium
  files (`detect().legacyPaths + newLayoutPaths`, the same 20 used by the SC-125 migration check), optionally also
  counting files whose frontmatter `file_dpath`/`file_basename` names their own path. The window wording stops saying
  \"downloaded by an older version\"". Owner adds: DO include the frontmatter term (via `metadataCache`, synchronous;
  path-only undercounts a data-unified tree by about 1035 files, which makes the "other files" count wrong). If the
  cache has no frontmatter for a file, fall back to path-only for it (errs toward fewer hits → no trash). Reuse
  `LEGACY_DETECTION_THRESHOLD`; don't add a new magic number.
- **D2** "The folder trash never deletes permanently: `vault.trash(folder, false)` (the vault's own `.trash` folder;
  plain rename, never overwrites, measured in 1.14.4) instead of `fileManager.trashFile`, with a justified
  `eslint-disable` for `obsidianmd/prefer-file-manager-trash-file`. The Notice says where it went."
- **D3** "No second confirmation by default; the compendium window states the folder's file count and how many are not
  compendium files."
- **D4** "Sync's per-file removals (`CompendiumSyncService.ts:245`) keep using `trashFile` ...; their false comments
  (`:74` \"recoverable\", `:245` \"never vault.delete\") are corrected." (Comment-only change in that file: SC-710 is
  editing the same file in parallel. Keep your diff there minimal.)
- **D5** "A Destination folder that does NOT look like a compendium and holds at least one file gets a window with NO
  trash button: title \"This folder already has files in it\", text naming the folder and its file count and saying
  Sync adds the compendium beside them and never changes or removes their files; buttons **Cancel** (default,
  focused) and **Sync into \"<folder>\"**." Cancel does nothing (no sync, no Notice beyond what's natural — say what
  you chose). "Sync into" runs the same sync "Keep everything" runs today.
- **D6** both entry paths: the first-sync path (no manifest) AND the SC-706 changed-Destination path (manifest root
  differs). "The parent-folder case must get the no-trash window" (`Notes/DS Compendium` → `Notes`).
- **D7** "A folder with zero files (only empty subfolders) counts as empty: Sync runs with no window". This is SC-701 —
  flip its markers.
- **D8** out of scope, do not fix: SC-695, SC-708, SC-698, SC-699, SC-700, SC-702, SC-719. Their markers stay as they
  are unless your change makes one report "appears fixed" — then stop and report it (don't flip it).

Draft the user-facing strings yourself (both windows' titles, body text, buttons, the trash Notice), in plain
sentences, and put every final string verbatim in your report — the owner reviews the copy. Keep the compendium
window's existing button behaviour/roles otherwise (Keep everything = default, accent, focused; trash = danger).

Whether the two windows are one class with two variants or two classes is your call. Note
`visual-harness/shoot.mjs` (~:3802) declares this window unreachable and a NEW Modal class needs a registry/census
entry there and possibly in the e2e/modal censuses — handle whatever the censuses demand and report it.

### Tests (TDD: write the failing tests first)

- Jest: rewrite the tests that encode the bug (survey: `legacy-compendium-modal.test.ts`,
  `syncCompendiumBusy.test.ts` (`homebrew.md` expected trashed), `syncCompendiumDestination.test.ts`); flip SC-653's
  and SC-701's `test.failing` twins in `test/dom/framework/syncCompendiumBugs.test.ts` to plain tests.
- e2e (`e2e/specs/sync/`): flip `knownBug('SC-653')` (K01, K02) and `knownBug('SC-701')` to plain tests; update
  E09 (expected to go red under this change per the SC-441 notes). Add plain e2e scenarios (real Obsidian) for:
  notes-only folder → D5 window, no trash button; "Sync into" → compendium added, every user note byte-identical;
  Cancel → nothing written; compendium-like folder → trash lands in `.trash/` with "Deleted files" set to
  "Permanently delete"; the changed-Destination parent-folder case → D5 window. New ids continue the existing
  `SYNC-*` groups (check develop for the highest used id; a duplicate id makes the runner exit 2; never a bracketed
  ticket id in a test title).
- **Integrity probes** (required, anything that writes user files): content outside the compendium paths survives a
  "Sync into"; a user note at a non-compendium path inside the Destination survives a later re-sync; the detector
  does not count a user note that merely shares a basename; a compendium folder with a few user notes shows the right
  "other files" count. Report each probe's result.

### Docs

Update the stale docs the survey lists (re-locate lines): `docs/compendium-sync.md`, `docs/migrating-to-7.md`, the
plugin `CHANGELOG.md` (unreleased section), the ADR the survey names, the code comments in `LegacyCompendiumModal.ts`
and `main.ts`. Add one user-facing bullet under `## Unreleased` in the WORKTREE superproject's `CHANGELOG.md`.

Commit after every coherent step (dse branch; superproject commit for CHANGELOG only — leave the dse pointer bump
unstaged; landing does it).

## 3. Gates — the `dse-verify` skill

Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (large — read the battery table
and the sections you need) and run the full battery in order: tsc, lint, jest, lifecycle, e2e, shots, freeze, parity.
Expected at `1c7e9c73` (your numbers should match, plus your added tests):

- jest 15116 passed / 2 skipped on a fresh worktree (one more passed after shots caches its CSS — see the skill).
- lifecycle 63/64: G-S112 fails in all 7 cells on a clean base (SC-719, not ours). Any other failure is yours.
- e2e `951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs` → after your change: `0 failed`, known-bug count
  down by the markers you flipped (SC-653 ×2, SC-701), ok up by those plus your new tests, coverage Y/Y.
- shots 636 (+ any new shot your registry entry demands — report it), freeze 280/280 (no frozen bytes should move;
  if any do, STOP and report — never touch the baseline), parity 0/0/24.

## 4. Footguns

- Devbox: `devbox run -c <abs dse path> -- bash <script-file>`; never `cd` inside a compound command; record exit codes
  from a script file (devbox eats `$?`); never pipe a gate into `tail`. `npm ci` if `package.json` changed.
- Run each gate as one blocking foreground call (split lifecycle into its parts as the skill says, each under the
  10-minute tool limit); redirect long output to a file — the 600 s stream watchdog kills silent agents. No
  `run_in_background`, no Monitor waits.
- Scratch: use a private folder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r2-impl/`
  with uniquely named scripts and logs. Use the Write tool for scratch files. Never key a wait-loop on a scratch
  filename or its contents — the scratch dir is pre-populated across sessions; read the process's own output.
- Never `pkill`/`killall` by pattern; kill only a PID you verified is yours (`readlink /proc/<pid>/cwd` inside your
  worktree). Never `rm -rf` a shared glob (`/tmp/dse-obsidian-lifecycle-*` etc.) or the shared `.superpowers/` dir; no
  `rm` with a shell-variable path.
- A doc-reading test failing on a stale superproject copy: compare the two copies before believing it (footgun 4).

## 5. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r2-implementer-report.md`.
It must open with a ≤10-line executive summary. If the report-file write is blocked by your harness, return the
report inline.

## 6. Return contract

Final text: raw facts, no prose — verdict (DONE / NEEDS_CONTEXT / BLOCKED), dse head sha and commit list,
superproject sha, each gate's measured summary line, every user-facing string verbatim, integrity probe results,
`Drive-by fixes:` and `Follow-ups:` lists, and the absolute path of every evidence artifact (report, logs).

You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'` reaches the dispatcher,
not me. If you need input mid-task, commit your coherent work and end your turn with `STATUS: NEEDS_CONTEXT` and the
question. If you ever send a message anyway, its first word must be `SC-653:`.
