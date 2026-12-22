# gh254 r1b — the recorder fix, the probe patch, the local controls (implementer)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-brief-common.md` first and
follow it. Your scratch folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1b-impl/`.

You edit ONE file in the worktree, inside the G-S61 scenario only:
`/home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements/visual-harness/obsidian-lifecycle.mjs`.
First: `git -C /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements fetch origin` and confirm
the branch `gh254-gs61` sits on `origin/develop` (`5eca7d82` at dispatch; if develop moved, rebase onto it and
say so). Commit after every coherent step (plain messages ending `(#254)`, no attribution trailers). Do NOT push.

A parallel worker (r1a, a reviewer) is measuring the mechanism from its own scratch copy; it does not touch the
worktree. Do not wait for it.

## The task

Quoted from the ledger (`gh254-decisions.md`, "Owner decisions"); implement exactly this:

> Fix design chosen by the owner (refines the r10 prescription; keeps every existing failure):
>   1. While recording, the recorder wraps `app.vault.adapter.fsPromises.writeFile` (pass-through; returns the original promise; restored at `recStop`) and keeps, for the recorded note only, `inFlight` (writes issued and not settled) and `last` (the `current_value` list of the most recently issued write's data).
>   2. Per frame the disk is read exactly as today. A WHOLE read is the reference exactly as today. A TORN read with a write of the note in flight whose value count equals the document's is EXPLAINED: the frame is judged against `last` with the unchanged rule (cu / dd / x), so the stale-card check runs in that frame instead of being blind. A torn read with NO write in flight stays today's torn frame: it adds to `tornRun`, and 3 in a row still fail the phase with today's message. An explained frame neither adds to nor resets `tornRun`.
>   3. Instrument honesty: (a) a whole read with no write in flight that differs from `last` (once a write was captured) is a MISSED WRITE and fails the phase; (b) at `recStop`, with no write in flight, one final disk read must equal `last` if a write was captured, and if the note's values changed between the first and the final whole read while 0 writes were captured the phase fails ("the recorder saw no write"); (c) `readErr` unchanged.
>   4. No threshold, cap, sleep or retry changes. `CATCH_UP_CAP_MS`, the run-of-3 rule and the torn-run-of-3 rule keep their values.
>   5. The outcome line reports the new counters (writes seen, torn frames explained by a write in flight, longest run of torn frames of any kind = what the old rule judged, longest write duration), so a green runner log shows where the old recorder would have gone red.

Details that are yours to get right (verify each against the real Obsidian, do not assume):

- **Is the wrapper honoured?** Read `FileSystemAdapter.write` in the pinned 1.15.1 asar (the #323 r10 report quotes
  `this.fsPromises.writeFile(r, e, "utf8")`). Confirm the property is looked up at call time and that every
  write of a note by the plugin and by the editor goes through it, on the pinned 1.15.1 AND on the machine's
  installed Obsidian (`--obsidian=installed`). The path compared must be the one the adapter passes
  (`app.vault.adapter.getFullPath(...)`; confirm they are equal strings in a real run).
- **The wrapper must not change the observed system.** It runs synchronously at the call, never throws into the
  product (try/catch around its own bookkeeping), returns the ORIGINAL promise object, and tracks settlement on a
  side chain that handles both outcomes (`p.then(done, done)`), so a rejected write is not turned into an
  unhandled rejection and not swallowed. It is restored in `recStop` (which the scenario also calls from a
  `finally`), only if the installed function is still the recorder's own (do not clobber someone else's wrapper),
  and a second `recStart` without a `recStop` must not stack wrappers.
- **`since`** (the mtime age used for `cuSinceMax`) and the sample strings stay as they are. In an explained frame
  the sample / `odd` strings should say that the reference came from the write in flight (for example
  `/write6` in place of `/disk6`), so a failure message is not misleading.
- **Messages.** Add two failure texts to `wrongCards` in the same plain style as the existing ones: the missed
  write (3a and the final read of 3b) and "saw no write". Keep the existing texts and their order of precedence;
  put the new ones after `readErr` and before the torn-run text. Update the recorder's block comment (the
  paragraph that starts "A disk read can land inside Obsidian's write") and the scenario's header comment so they
  describe the new rule in plain words, with `#254` named. No other scenario's code or comment changes.
- **The recorded note is `leaf.view.file`** as today. Cell (i) has two panes on the same note; the recorder runs
  on pane A only, unchanged.
- Do not change `wrongCards`' thresholds, `CATCH_UP_CAP_MS`, any sleep, `settle`, the click helpers or `judge`.

## The probe patch (not committed to the plugin repo)

The standing probe controls come from `sc557-r5-tool-probe-patch.py` (SC-557 ledger, see the common brief). It
patches a scratch copy of the harness by text anchors, so the recorder change WILL break its anchors.
Produce `gh254-tool-probe-patch.py` in the ledger dir
(`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/`): the same four knobs re-anchored for
the new recorder (`SC557_DOC_DELAY_MS`, `SC557_INJ`, `SC557_BADREAD=1`, `SC557_BADREAD=torn`), keeping their
semantics (faults go into the OBSERVED system or the recorder's READ, never into its judgement), plus:

- `GH254_WRITE_GAP_MS=D` — a slow non-atomic write in the observed system: a wrapper on
  `app.vault.adapter.fsPromises.writeFile`, installed at page setup (so the recorder's own wrapper sits OUTSIDE
  it and its in-flight window covers the gap), which for a note under `Lifecycle/` first empties the file
  (`fs.writeFileSync(path, '')`), waits D ms, then calls the original.
- `GH254_BYPASS=1` — a write the recorder cannot see: about 200 ms after the note's first `modify`, write the
  note's current text with ONE value changed straight through Node (`fs.writeFileSync`), not through the adapter.
  (Pick the mechanics so that it reliably lands inside the recording; say what you did.)

It must also be able to patch the UNCHANGED develop harness (`5eca7d82`) with `GH254_WRITE_GAP_MS` (for the
"old recorder goes red on demand" row): either one script with two anchor sets or a second small script
`gh254-tool-probe-patch-base.py`. Run every probe from a `git archive` copy in your scratch folder, as SC-557
proposal §3 describes; never write a probe file into the worktree.

## What to run and the verdicts expected

Bundle for every probe: a production build of the worktree head (the product is unchanged; record the sha256 of
`main.js` and `styles.css` and show they are byte-identical to a build of `5eca7d82`). All on the default pinned
Obsidian 1.15.1, `--only=G-S61`, one blocking call each, `uptime` recorded.

| id | env | harness | expected |
|---|---|---|---|
| green ×3 | none | new | PASS; report the new counters per cell |
| X1 | `SC557_DOC_DELAY_MS=600` | new | PASS (about 36 frames / 600 ms catching up, 0 counted) |
| X2 | `SC557_DOC_DELAY_MS=1500` | new | FAIL in all 9 recorded LP phases by the cap |
| X5 | `SC557_INJ=2:7:400` | new | FAIL in 8 LP phases (a)-(f), (i), (j1) by the counted-stale check |
| X6 | `SC557_BADREAD=1 SC557_INJ=2:7:400` | new | FAIL in the same 8 plus (j3) by "could not read the note from disk" |
| T | `SC557_BADREAD=torn SC557_INJ=2:7:400` | new | FAIL in all 9 by "the recorder's disk read was torn in N frames in a row" |
| W0 | `GH254_WRITE_GAP_MS=200` | OLD (`5eca7d82`) | FAIL by the torn-run rule (the on-demand red); record cells and N |
| W1 | `GH254_WRITE_GAP_MS=200` | new | PASS; every torn frame explained by a write in flight; old-rule longest run >= 3 shown in the counters |
| W1b | `GH254_WRITE_GAP_MS=1000` | new | report what happens (the product under a 1 s write: any wrong value, Notice or lost write is a FINDING, not something to tune away) |
| W2 | `GH254_WRITE_GAP_MS=200 SC557_INJ=2:7:400` | new | FAIL by the counted-stale check (the check runs inside the tear) |
| W3 | `GH254_BYPASS=1` | new | FAIL as a missed write |
| installed | none, `--obsidian=installed` | new | PASS (the wrapper is honoured on the machine's Obsidian too; writes seen > 0) |

If a documented SC-557 verdict (X1, X2, X5, X6, T) comes out differently — different phase set or a different
failing rule — STOP tuning and report it exactly; do not adjust the recorder to make a row match without saying
what moved and why. Phase-count differences that the SC-557 ledger itself attributes to later commits are for
you to check against a run of the same probe on the OLD harness at `5eca7d82` (run the old-harness X5 and T once
as the reference).

Gates on the final head (expected numbers from `dse-verify` at dispatch): `npx tsc --noEmit` clean; `npm run lint`
0 errors (1 warning); `npm run lint:review` 0 errors / 42 warnings; `node visual-harness/obsidian-lifecycle.mjs --check-parts`
ok (7 parts, 64 scenarios); `npm run obsidian-lifecycle -- --part=4/7` → `OBSIDIAN-LIFECYCLE done: 4/4 ok, 0 failed`
(about 290 s). Not this round: full jest, the other six parts, e2e, shots (the owner schedules them; the bundle
is byte-identical).

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-r1b-fix.md`, executive summary of
at most 10 lines first (head sha, the verdict table in one line per row, gates, anything that did not match).
Then: the diff stat, what you verified in the asar (quoted), the full table with cells/N per row and the log
path of each, the counters of the three green runs, load at each run, `Drive-by fixes:` / `Follow-ups:`.
Copy every probe log into the ledger dir as `gh254-r1b-<id>.log`. Do not push; do not touch GitHub.
