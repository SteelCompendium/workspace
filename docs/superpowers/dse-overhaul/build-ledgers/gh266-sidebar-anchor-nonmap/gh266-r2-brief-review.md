# gh266 r2: independent review

Read `gh266-brief-common.md`, `gh266-decisions.md`, `gh266-r1-brief-implement.md`, then the summary of `gh266-r1-implement.md`. You did not write this code. Execute and probe, do not only read.

- Diff: `git -C /home/scott/code/steelCompendium/worktrees/gh266-sidebar-anchor-nonmap/draw-steel-elements diff origin/develop...HEAD`
- Do not commit to the branch and leave its tree clean. For mutations or a base build, make your own checkout: `git -C <that repo> worktree add --detach <your private scratch folder>/<name> <sha>`; remove only that one when done.

## Probe
1. No pin that worked before is refused now, and no pin that broke the block before still writes. Generate many bodies (scalars, lists, flow maps, indented maps, `---` / `...`, block scalars at the end, trailing blanks, tabs, tags `!!set` / `!!map`, anchors and aliases, comments, collapse keys above every kind, `prefs:`, `~`, `null`, CRLF, callout prefixes) for EVERY registered alias; run base and head; list every body where head refuses and base produced a block that still renders, and every body where head writes and the block rendered before but not after.
2. Integrity in a real Obsidian: text above and below the block, a second block of the same type, a refused press repeated, refuse then fix the text then pin. The note must be byte-identical on refusal (mtime too: does `vault.process` returning the same text still write?).
3. All entry points: palette command, "Send initiative tracker to sidebar", the card's Pin item (keyboard press as well: is focus left in a sane place when nothing is written?), the encounter's "Open in sidebar". One Notice each, exact D7 text.
4. SC-360, SC-487, SC-158, SC-505 behaviour unchanged.
5. Tests: mutate the product code (drop the check; check only the first read; only check "is a map"; return bound; write before refusing) and confirm each mutant is killed.
6. Is the Notice true and understandable for each refused shape? Does the `.repo-docs` text match the code?

Gates: tsc, lint, lint:review, jest on the head; the new e2e ids alone. No full e2e, no lifecycle (the owner runs them).

Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict: LAND or DO NOT LAND. Report: `gh266-r2-review.md` in this folder, at most 10 lines of summary first.
