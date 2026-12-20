Plugin CI gains the three gates that only ran on the maintainer's machine: lifecycle, shots and the freeze check. Each can be run locally with one command. Part of #323.

**Draft, do not merge yet.** Shots and freeze are stable on GitHub's runners (29 runs, 0 red). Lifecycle is not: 6 of 28 runs went red on four flaky scenarios that this branch did not introduce (#254, #237, #331, #332). How to land lifecycle is an open question on #323.

## What changes for a contributor

- New checks on every pull request: `shots-freeze`, `lifecycle`, and the seven `lifecycle-part (N)` cells behind `lifecycle`.
- Local commands: `npm run obsidian-lifecycle`, `npm run shots`, `npm run freeze`. Linux only; on macOS or Windows, CI runs them for you. `CONTRIBUTING.md` lists what each needs.
- An open pull request only needs a rebase onto `develop`. All twelve open PRs were tried on top of this branch: every one applies cleanly and passes `shots-freeze`.

## What is in here

- **Lifecycle** runs on a pinned public Obsidian (1.15.1, app and installer), downloaded through obsidian-launcher the same way e2e gets its Obsidian. The pin is `visual-harness/obsidian-lifecycle.pin.mjs`. `--obsidian=installed` keeps the old behaviour (the Obsidian installed on the machine).
- **Seven parts** live in `visual-harness/lifecycle-parts.mjs`. Every run checks that each scenario is in exactly one part; a scenario in no part fails `test` (a jest test) and every lifecycle cell before Obsidian starts. CI runs `--part=N/7` as a matrix; `lifecycle` is the one aggregate check.
- **Two lifecycle harness fixes for current Chromium** (Obsidian's current installer is Chrome 150; the maintainer's machine ran Chrome 106): `G-S52` compared a whole-number scroll position with rounded heights and now compares the real growth within one pixel; the evaluate helper could lose its promise (`G-S62`) and now holds it. No product change.
- **Shots** draw text with fonts from the repo (`visual-harness/fonts/`, plus Noto Color Emoji fetched by pinned hash) and a fixed browser locale. Before this, the same commit produced different PNG bytes on different machines because Chromium read the host's font settings. Now all 656 PNGs are byte-identical on the maintainer's machine and on GitHub's runner.
- **Freeze** is `npm run freeze`, with its baseline in `visual-harness/freeze/baseline.sha256`. The 280 existing lines are unchanged; 40 lines were added for print shots that had none.
- **Strict shots** (`DSE_SHOTS_STRICT=1`, set in CI) fails the run when any in-run check is skipped or degraded.

No product code and no stylesheet changes: `main.js` and `styles.css` build byte-identical to `develop`.

## Measured on GitHub (ubuntu-24.04, 4 vCPU)

| Job | Minutes | Unplanted runs | Red |
|---|---|---|---|
| `test` | 4 to 7 | 17 | 0 |
| `e2e` (unchanged) | 7.5 to 11 | 17 | 0 |
| `shots-freeze` | 9.5 to 13.5 | 29 | 0 |
| `lifecycle-part (1..7)` | 3.5 / 5.5 / 7 / 5.5 / 7 / 5.5 / 4 (typical) | about 202 cell-runs | 6 |
| `lifecycle` (aggregate) | seconds | 28 | 6 |

Failure paths were proven with deliberate red runs: a failing scenario, a scenario in no part, a moved print byte, a corrupted font file.
