Plugin CI gains the shots and freeze checks, and lifecycle becomes runnable by anyone on a pinned public Obsidian. Landed on `develop` at `5eca7d82`. Part of #323; the lifecycle CI jobs are tracked in #333.

## What changes for a contributor

- New check on every pull request: `shots-freeze`.
- Local commands: `npm run obsidian-lifecycle`, `npm run shots`, `npm run freeze`. Linux only; `CONTRIBUTING.md` lists what each needs.
- Lifecycle is not a CI job yet: run it locally and say in the PR what it printed.
- An open pull request only needs a rebase onto `develop`.

## What is in here

- **Lifecycle** runs on a pinned public Obsidian (1.15.1, app and installer), downloaded through obsidian-launcher. The pin is `visual-harness/obsidian-lifecycle.pin.mjs`. `--obsidian=installed` keeps the old behaviour.
- **Seven parts** live in `visual-harness/lifecycle-parts.mjs`. Every run checks that each scenario is in exactly one part; a scenario in no part fails `test` (a jest test) and every lifecycle run before Obsidian starts.
- **Two lifecycle harness fixes for current Chromium** (Chrome 150): `G-S52` compared a whole-number scroll position with rounded heights and now compares the real growth within one pixel; the evaluate helper could lose its promise (`G-S62`) and now holds it. No product change.
- **Shots** draw text with fonts from the repo (`visual-harness/fonts/`, plus Noto Color Emoji fetched by pinned hash) and a fixed browser locale, so the PNG bytes are the same on any Linux machine.
- **Freeze** is `npm run freeze`, with its baseline in `visual-harness/freeze/baseline.sha256`. The 280 existing lines are unchanged; 40 lines were added for print shots that had none.
- **Strict shots** (`DSE_SHOTS_STRICT=1`, set in CI) fails the run when any in-run check is skipped or degraded.

## Why the lifecycle CI jobs are held

They were built and proven on this branch, then removed by one workflow-only commit (`26f9e1fa`): on GitHub's runners `lifecycle` was red in 6 of 28 runs on four flaky scenarios (#331, #254, #237, #332), and CI has no retries. #333 adds them back by reverting that commit.

No product code and no stylesheet changes.
