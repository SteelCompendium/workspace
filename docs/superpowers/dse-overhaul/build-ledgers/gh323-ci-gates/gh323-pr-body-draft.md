Plugin CI now runs the three gates that only ran on the maintainer's machine: lifecycle, shots and the freeze check. Each can be run locally with one command. Closes #323.

Draft while the stability runs and the review are in progress. Do not merge.

## What changes for a contributor

- Three new checks on every pull request: `lifecycle`, `shots-freeze`, and the seven `lifecycle-part (N)` cells behind `lifecycle`.
- Local commands: `npm run obsidian-lifecycle`, `npm run shots`, `npm run freeze`. Linux only; on macOS or Windows, CI runs them for you.
- An open pull request only needs a rebase onto `develop` to pick the new jobs up.

## What is in here

- **Lifecycle** runs on a pinned public Obsidian (1.15.1, app and installer), downloaded through obsidian-launcher the same way e2e gets its Obsidian. The pin is `visual-harness/obsidian-lifecycle.pin.mjs`. `--obsidian=installed` keeps the old behaviour (the Obsidian installed on the machine).
- **Seven parts** live in `visual-harness/lifecycle-parts.mjs`. Every run checks that each scenario is in exactly one part; a scenario in no part fails the run before Obsidian starts. CI runs `--part=N/7` as a matrix.
- **Two lifecycle scenarios were fixed for current Chromium** (Obsidian's current installer is Chrome 150; the maintainer's machine ran Chrome 106): `G-S52` compared a whole-number scroll position with rounded heights, and the harness's evaluate helper could lose its promise (`G-S62`). No product change.
- **Shots** use fonts from the repo (`visual-harness/fonts/`) instead of the machine's. Before this, the same commit produced different PNG bytes on different machines because Chromium read the host's font settings.
- **Freeze** is now `npm run freeze`, with its baseline in `visual-harness/freeze/baseline.sha256`. The 280 existing lines are unchanged; 40 lines were added for print shots that had none.

No product code and no stylesheet changes: `main.js` and `styles.css` build the same as on `develop`.
