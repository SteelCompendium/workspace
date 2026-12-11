# SC-693 r2 independent review brief

You are the independent r2 reviewer for SC-693. You did not write this code. Your final text goes to the
ticket-owner, not a human.

## 1. Context loading

- Read in full: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-decisions.md`
  (R1 ticket text; R2 Scott's choice — check whether it is still PENDING; O1-O6 owner calls) and the r1 report
  `sc693-r1-impl-report.md` in the same dir.
- MEDIUM-1 / MEDIUM-2 of the review that found this bug:
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc682-ds-list-picked-row/sc682-r2-review-report.md`.
  Its probe shapes are your starting battery.
- **Workers never call the tracker.**
- Worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token`, plugin branch
  `sc693-ds-list-enter-stale-token` at `7a466514` (superproject `0b3446ee`) on base `e783b068`. Do not commit to the branch. For base
  comparisons use a scratch `git worktree add` of `e783b068` at an absolute path in your private scratch folder,
  and remove + prune it when done. `git -C <absolute path>` for every git command.
- The main checkout `/home/scott/code/steelCompendium/workspace` is shared: never edit there; its dse dirt is
  Scott's live vault — ignore it.

## 2. The task: execute and probe, do not just read

1. **Vacuity.** Run the branch's new/changed e2e and jsdom tests against the `e783b068` src: every test that
   claims to pin SC-693 must be red there.
2. **O1 policy in real Obsidian, Live Preview and Source.** Drive both R1 repro forms with no gap (0, 20, 40 ms)
   and with 50 ms+; a highlighted row moved with ArrowDown then a burst; a fresh query that matches nothing;
   tokens with text before/after, under `- `, `1. `, in a callout, first/last line; held Enter (auto-repeat).
   Assert exact note text, no stray letters, no list on screen (sample every few ms for ~1.5 s, any list incl. the
   field-name list), no Notice except a refusal's one, no page error / `console.error`.
3. **O2 external edits.** Token shifted up/down by page-side `replaceRange`, `app.vault.process`, a second pane on
   the same note; token deleted from elsewhere; the doc shortened below `end`. Then Enter at once: no user
   character lost, no `RangeError`, list not left up.
4. **O3 regressions.** SC-687 refusals (one Notice, token as typed, list closed); SC-682 close-after-pick (next
   Enter is a new line); the settled pick; click picks; undo after a pick; scaffold bytes identical to base for all
   13 elements on the unchanged-token path.
5. **O4.** Check the implementer's measurement of the in-block key list; if they changed `schemaSuggest.ts`,
   probe it the same way (SC-679 behaviours must hold).
6. **The leftover-trigger suppression** (`markPicked` / `isPickLeftover`, added beyond the brief: it suppresses a
   trigger on a note+cursor exactly as a stale pick left them, so the key list does not open ~52 ms after a stale
   pick). Probe it hard: can it suppress a list the user legitimately asks for (types right after a stale pick,
   undo then retype, a second pane, another note at the same cursor, a later pick)? When does the mark expire? Does
   it leak across notes/editors or survive plugin unload? Is SC-679's pinned `onTrigger` behaviour intact?
7. Re-run the gates yourself: tsc (+ `tsc -p e2e`), lint, jest, full e2e; lifecycle if `src/` changed beyond the
   two suggest files' logic; confirm the styles.css carry claim by hashing both builds.

Findings by severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, a failure scenario, and a prescribed fix.

## 3. Gates (CURRENT at dispatch, dse `develop` @ `e783b068`, from the `dse-verify` skill)

tsc/lint clean · jest **14991 passed / 1 skipped** with shots cache (+ new tests) · lifecycle **64/64** ·
e2e **`929/950 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs`** + new tests · shots 636 / freeze 280/280 /
parity 0/0/24 carry only with byte-identical `styles.css`.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-r2-review-report.md`,
opening with a ≤10-line executive summary (verdict, counts by severity, measured gate numbers). If the write is
blocked, return the report inline.

## 5. Return contract

Raw facts: verdict (LAND-READY / FIX-NEEDED), counts, measured numbers, and the path of every evidence artifact.

## Footguns

- `devbox run -c <abs plugin path> -- bash <script-file>`; no `cd` in compound commands; exit codes from script
  files; read each gate's own summary line.
- Each gate as one blocking foreground call, output to a uniquely named log; no `run_in_background`, no `Monitor`.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r2-review/`;
  files via the Write tool; never key a wait-loop on a scratch filename or contents.
- No `rm` with a variable target, no glob `rm`, never `rm -rf` a shared dir (`.superpowers/`, `/tmp/dse-*`).
- Never `pkill`/`killall` by pattern; kill only PIDs whose cwd/command line is inside a path you own.
- You cannot `SendMessage` me; end with `STATUS: NEEDS_CONTEXT` if you need input. Any message you send starts
  `SC-693:`.
- ⛔ No tags/releases on `draw-steel-elements`. Never push.
