# gh246 r2: independent review (reviewer)

Read `gh246-brief-common.md` first, then the ledger, then `gh246-r1-brief.md` and `gh246-r1-report.md`. You did not write this code. Change nothing on the branch; make your own scratch clone for probes (`git clone` into an absolute path in your private scratch folder, never re-point or reset an existing checkout).

Review `git diff origin/develop...gh246`. Execute and probe, do not just read. The ledger's D1 to D6 are the spec; say so if one of them is itself wrong.

Probe at least:
1. The save round trip: for hand-typed `rounds` / `current_round` pairs of your own choice (not r1's grid), every control on the card, then re-read the written block. The card must be the same before and after the re-read, and Reopen must always give a live round.
2. Data in the user's note: an untouched typed value comes back exactly as typed; keys not in the note are not added; a normal montage writes the same bytes as develop (compare both builds over the shipped fixtures and examples).
3. Anything else that reads or writes a montage's rounds: the log window's Round field, the "Set limits" window, the block edit form, the folded one-line summary, the setup/authoring path, the sidebar card. Does any still see the raw value?
4. Logged actions in a round past `rounds`: unchanged from develop? Nothing lost?
5. Do the new tests fail on `29829577`'s source, and do they fail when each rule (floor, lower bound, upper bound, non-finite, write-back) is broken once?
6. The CHANGELOG bullet and docs rows: true, plain, and matching the behaviour you measured.
7. One run in real Obsidian (the filtered montage e2e specs, or your own scenario) of Reopen on `current_round: 99`, checking the redraw from disk.

Do not run the full e2e, lifecycle, shots or parity; they run once on the reviewed head.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh246/gh246-r2-review.md`. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict: LAND or FIX.
