# gh237 r3 — independent review of the G-S115 wait fix (reviewer; execute and probe, commit nothing)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-brief-common.md`, then all of `gh237-decisions.md`, then the
first 10 lines of `gh237-r1b-runner-baseline.md` and `gh237-r2-fix-and-probe.md` beside it. Scratch:
`/tmp/claude-1000/s/064837149387/scratchpad/gh237-r3/`. Work in your own private clone there or in the worktree read-only.
You are reviewing branch `gh237-gs115g` in `/home/scott/code/steelCompendium/worktrees/gh237-gs115g/draw-steel-elements` against `origin/develop`
(one commit: `gs115Cell` in `visual-harness/obsidian-lifecycle.mjs` + comments).

Try to break it. Questions, each answered by execution where a run can answer it:
1. **Is the diagnosis right?** Read Obsidian 1.15.1's own code (the asar is unpacked in part under `scratchpad/gh237-r1a/asar`; or unpack it again):
   where `getFileCache` returns null between saving the new hash and storing the parse, and when 'changed' fires relative to the store. Does
   'changed' fire for EVERY write the scenario makes, including when the new text's hash is already cached (same content seen before in the vault)? If
   not, can any G-S115 cell hit that (it would fail as "not clicked", never pass wrongly)?
2. **Does the wait still make the old card the thing that is clicked?** Can the wait let the preview redraw first in any cell, so that the cell stops
   testing the OLD card? Compare the click times before and after.
3. **Mutation check with the FINAL code.** `DSE_LIFECYCLE_BUNDLE=<dir>` selects a built bundle (see `gh237-r1a/run-gs115.sh`; ready bundles
   `gh237-r1a/bundle-m1` = SC-621's rule off, `bundle-m2` = the SC-607 drawn-from check off, `bundle-base`; same source as develop `5eca7d82`): G-S115 must be
   red on m1 and m2 and name the refused cells, green on base. Also make (g)'s save impossible in a scratch bundle (e.g. `cardLinkLine` returning null
   whenever the note's text differs from the drawn text) and check (g) goes red with the save assertion, not with a wait error.
4. **Is anything weakened?** Assertions, coverage, the failure mode on timeout (must be red, must name itself), listener cleanup, state left behind for G-S56.
5. **Harness or product: challenge decisions D2 and D3 in the ledger.** Is there a realistic user path (Sync pulling many notes, a large note, a slow
   phone) in which the null-cache window is wide enough that a legitimate + is refused more than once or for a noticeable time, or in which something is
   written wrongly or lost? One measurement that would matter: the width of the null window (`saveFileCache` to 'changed') for a 1 MB note, and for this note while
   200 other notes are being written, unthrottled. Give numbers and say whether D3 stands.
Budget: about 60 minutes. Findings by severity with file:line, failure scenario, prescribed fix. Verdict: LAND / FIX FIRST.
Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-r3-review.md`, summary of at most 10 lines first. If the write is
blocked, return it inline.
