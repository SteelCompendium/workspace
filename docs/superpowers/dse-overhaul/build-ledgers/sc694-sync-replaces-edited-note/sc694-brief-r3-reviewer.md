# SC-694 r3 — independent adversarial review

You are the independent reviewer for SC-694. You did not write this code. **Execute and probe, do
not just read.**

## 1. Context loading

- Ledger (the spec — owner rulings D1–D6): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/decisions.md`
- Survey: `.../sc694-r1-survey-report.md`; implementer report: `.../sc694-r2-implementer-report.md`
  (same dir). Read the summaries; dive in only where needed.
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note`, dse at
  `.../draw-steel-elements`, branch `sc694-sync-replaces-edited-note`. Review head: 50c183a3
  (base `17187e4c`). Diff: `git -C <dse path> diff 17187e4c..50c183a3`; also the superproject
  `CHANGELOG.md` delta (`git -C <worktree> log -p -1 -- CHANGELOG.md`).
- Prior sync effort in the same code (context for what NOT to break): `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc706-destination-change-overwrites/decisions.md`.
- **Workers never call the tracker.** Use `git -C <absolute path>` always. You change no branch
  code; probes go in throwaway test files you delete (literal paths) or a scratch clone. If you
  must commit nothing, say the tree is clean at the end.

## 2. What to check

1. **Correctness vs D1–D3**: every cell of the decision table (edited/unedited × changed/unchanged/
   removed/absent, same root), and the SC-706 changed-root arms untouched. Manifest after each cell
   (D1: edited keeps the RECORDED hash).
2. **Integrity probes (user files)**: content of an edited note survives byte-for-byte; two edited
   notes don't cross-talk; an unedited sibling in the same sync still updates; a kept note later
   removed upstream → kept (`keptModified`); revert-to-installed → updates; delete → re-created at
   release text; a second Sync after a kept-sync keeps it again and reports it again (or state what
   it does).
3. **Edge cases**: CRLF / trailing-newline-only differences (does a whitespace-only change by a
   third-party plugin count as "edited", and is that acceptable?); a manifest entry with no recorded
   hash or a root-less old manifest; migration → first sync path (`compendiumMigration.test.ts:308`
   "the next sync UPDATES the moved files" must still hold); the migration report text still true.
4. **Reporting**: Notice wording, singular/plural, >5 truncation, the summary Notice's kept count;
   the old "skipped to protect your changes" Notice no longer double-counts kept-edited notes.
5. **Tests are not vacuous**: mutate the fix (e.g. revert the hash check; record incoming instead
   of recorded hash; drop the Notice) and confirm a jest test AND, where reachable, the e2e catches
   each. Report each mutant caught/survived.
6. **Docs/changelog truth**: plugin CHANGELOG, workspace CHANGELOG `## Unreleased`,
   `docs/migrating-to-7.md`, `docs/compendium-sync.md`, `SettingsTab.ts` help line.
7. **Scope**: nothing from SC-695, SC-698, SC-702, SC-357, SC-653, SC-696..SC-701, SC-703, SC-708,
   SC-709 changed; no other ticket's marker moved.

## 3. Gates — re-run, `dse-verify` skill

Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` for shapes.
Devbox: `devbox run -c <dse path> -- <cmd>`; exit codes from a script FILE run through devbox, never
`; echo rc=$?` inside `bash -c`. Each gate one blocking foreground call, output to a log.
Re-measure: tsc, lint, jest (fresh), e2e full (and sync element alone), styles.css sha. Expected
numbers are in the implementer report; baselines at 17187e4c: jest 15018/2 fresh; e2e 936/956 ok,
0 failed, 20 known-bug, 540/540; sync 91/102 ok, 11 known-bug; styles.css 50436d6b…37e98.
Lifecycle need not be re-run unless the diff leaves `src/data/` + tests + docs.

## 4. Footguns

- Private scratch dir: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r3-review/`
  — unique names; no `rm` with variables or globs; never touch the shared `.superpowers/` dir or
  shared `/tmp` globs.
- Never `pkill`/`killall` by pattern; kill only PIDs in your worktree (`/proc/<pid>/cwd`).
- The main checkout's dse dirt is Scott's live vault — ignore it.
- If the report-file write is blocked, return the report inline.
- Never key a wait-loop on a scratch filename or its contents.
- Redirect long-running output to a file.
- You cannot `SendMessage` me; end with STATUS: NEEDS_CONTEXT if you need input. Any message you
  send anyway starts with `SC-694:`.

## 5. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc694-sync-replaces-edited-note/sc694-r3-review-report.md`
— ≤10-line executive summary first (verdict LAND-READY / FIX REQUIRED, counts by severity, measured
gates), then findings by severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, failure scenario,
and prescribed fix; then mutants table and probes.

## 6. Return contract

Final text to the ticket-owner, not a human: verdict, severity counts, one line per finding, measured
gate numbers, report path and any evidence/log paths.
