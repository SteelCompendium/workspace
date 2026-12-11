# SC-694 r2 — implementer: Sync keeps a compendium note the user edited

## 1. Context loading

- Ledger (read FIRST; it is the spec): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/decisions.md`
  — owner rulings D1–D6 are what you build.
- Survey (file:line map of everything you touch; read §1, §3, §5, §6, §7):
  `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/sc694-r1-survey-report.md`
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note`
  dse at `.../draw-steel-elements`, branch `sc694-sync-replaces-edited-note` at `17187e4c`
  (= origin/develop). Run `git -C <dse path> fetch origin` and confirm origin/develop is still
  `17187e4c`; if it moved, rebase onto it and report the new base. **Verify `pwd`/paths before every
  write — the main checkout `/home/scott/code/steelCompendium/workspace` is never written.**
- The worktree has **no `node_modules`**: run `npm ci` first (devbox, see §3).
- Workspace-level files (`CHANGELOG.md` at the workspace root) live in YOUR worktree's superproject:
  `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note/CHANGELOG.md` — never
  under `/home/scott/code/steelCompendium/workspace/`.
- **Workers never call the tracker** (Linear) — not to read, not to post.
- Use `git -C <absolute path>` for every git command, never `cd X; git …`.
- Commit after every coherent step.

## 2. The task

Build owner rulings D1–D4 and D6 from the ledger, quoted here:

> **D1. Option A, variant A1.** Same-root managed file whose current hash ≠ the hash the old manifest
> recorded (the user edited it): Sync never writes it. The manifest keeps the RECORDED hash
> (`oldManifest.files[rel]`), so the note stays managed: edits keep being detected, a later upstream
> removal goes to `keptModified` as today, and if the user reverts to the installed bytes updates
> resume. Unedited files update exactly as today.
>
> **D2. Both edited rows.** (i) edited + release changed (incoming ≠ recorded): keep, new report
> bucket `keptEdited`, reported to the user. (ii) edited + release unchanged (incoming = recorded):
> no write, counted unchanged, not reported (nothing withheld).
>
> **D3. Reporting.** Summary Notice gains ", N kept (you edited them)" only when N > 0. A separate
> Notice for `keptEdited` names the notes (basename without `.md`, up to 5, then "and N more") and
> gives the way out: delete the note and Sync again to get the release version. The full list also
> goes to the console payload under its own key. No report note in the vault. The existing "skipped
> to protect your changes" Notice stays for the other three skip reasons only.
>
> **D4. Migration unchanged.** Migration adopts at current bytes; its "the next sync replaces them"
> text stays true. Reword `docs/migrating-to-7.md:156-158` so it no longer calls replacement "the same
> rule that has always applied".
>
> **D6. Markers.** Flip F1 pin (`compendiumSync.test.ts:284`), matrix row `:73` (+ per-cell recorded
> hash at `:103`), `[BUG-1]` (`syncCompendiumBugs.test.ts`: delete the plain current-behaviour test at
> `:47`, drop `.failing` at `:54`), e2e `knownBug('SC-694')` [SYNC-K03] → plain test. No other
> ticket's marker moves.

Code: `src/data/CompendiumSyncService.ts` `applySync` (same-root update arm, survey §1 `:222-230`),
`SyncReport` (add `keptEdited`), `showSummary` (`:463-484`). Keep the SC-706 changed-root logic
(`:223`, `:231-233`) exactly as it is. A Notice wording suggestion (adjust only for grammar):
`Draw Steel Elements: kept 2 compendium notes you edited (Panther, Goblin Warrior). The new release
changed them. To get the new version, delete the note and Sync again.` — singular form for 1.

Tests (jest, through the real service like the existing suites):
- each matrix cell's recorded hash after the sync (D1);
- edited + changed: bytes untouched, `keptEdited`, manifest keeps the install hash, Notice text;
- edited + unchanged: no write, counted unchanged, no kept Notice;
- edited, kept, then removed upstream on a later Sync → `keptModified` as today;
- user reverts to installed bytes → next Sync updates it;
- user deletes the kept note → next Sync re-creates it at the release text;
- two edited notes + one unedited in the same sync: only the unedited one is written; >5 kept →
  "and N more".
e2e: flip [SYNC-K03] to a plain test, and add one e2e (next free id in `e2e/specs/sync/`,
following the folder's conventions) for: edit a synced note, Sync against a changed release, the
note is kept and the kept Notice names it; delete it, Sync again, it comes back at the release text.

Docs/changelog: plugin `CHANGELOG.md` (dse) and the workspace `CHANGELOG.md` (`## Unreleased`, next
to SC-706's entry) — one [FIX] bullet in plain user words, e.g. "Sync no longer replaces a
compendium note you edited. It keeps your version and tells you which notes it kept; delete a note
and Sync again to get the new text." Plus the `docs/migrating-to-7.md:156-158` reword (D4). Re-read
`docs/compendium-sync.md:55-57`, `SettingsTab.ts:582`, `docs/getting-started.md:52-53` and confirm
they are now true; change them only if not.

**Out of scope (other tickets in the same code — do not fix, do not move their markers):** SC-695,
SC-698, SC-702, SC-357, SC-653, SC-696..SC-701, SC-703, SC-708, SC-709, and the migration's own
behaviour. Report anything else as `Follow-ups:`; obviously-correct local fixes in files you touch
go under `Drive-by fixes:`.

## 3. Gates — the `dse-verify` skill

Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` for command
shapes. Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note/draw-steel-elements -- <cmd>`.
Record exit codes from a script FILE run through devbox (`... -- bash <script>`), never `; echo rc=$?`
inside `bash -c` (always 0). Run each gate as one blocking foreground call, output redirected to a
log; no background jobs, no Monitor.

Baselines at 17187e4c → expected:
- tsc clean, lint clean.
- jest: 15018 passed / 2 skipped fresh → 15018 + your new tests, 0 failed (BUG-1 plain test deleted,
  failing test becomes plain: state the arithmetic).
- e2e full: 936/956 ok, 0 failed, 20 known-bug, coverage 540/540 → 0 failed, 19 known-bug,
  ok = 937 + your new e2e, coverage Y/Y (state it). Sync element alone: 91/102 ok, 11 known-bug →
  10 known-bug. If a settings file-picker test (SET-X03/X04) times out, re-run that element alone and
  then the full run; report both.
- lifecycle: 64/64 ok (run once, as the skill's 7 `--only` parts, report the union).
- styles.css: must stay byte-identical (sha 50436d6b…37e98); if it is, shots/freeze/parity carry —
  say so. If it is not, stop and report.

## 4. Footguns

- Private scratch dir: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r2-impl/`
  — uniquely named scripts and logs; no `rm` with variables or globs; never `rm -rf` any shared
  `/tmp` glob or the shared `.superpowers/` dir.
- Never `pkill`/`killall` by pattern. Kill only a PID whose command line or `/proc/<pid>/cwd` is in
  your worktree.
- The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked
  `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault — ignore it.
- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents.
- Redirect long-running output to a file rather than streaming it.
- You cannot `SendMessage` me. If you need input, end with STATUS: NEEDS_CONTEXT and the question.
  If you ever send a message anyway, its first word must be `SC-694:`.

## 5. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/sc694-r2-implementer-report.md`,
opening with a ≤10-line executive summary (shas, gate numbers, changed existing tests).

## 6. Return contract

Final text goes to the ticket-owner, not a human: raw facts — STATUS, dse head sha + commit list,
superproject sha, each gate's measured numbers, changed existing tests, `Drive-by fixes:`,
`Follow-ups:`, and the path of every artifact (report, gate logs).
