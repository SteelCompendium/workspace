**Landed on `develop` as option B: every pull request now runs the shots and freeze checks (`shots-freeze`) next to `test` and `e2e`, and anyone can run lifecycle locally with `npm run obsidian-lifecycle` on the same pinned Obsidian. The two lifecycle CI jobs are held back until four flaky scenarios are fixed; #333 tracks adding them.**

Closing this issue. The remaining step lives in #333.

## What is on `develop`

- draw-steel-elements `develop` at `5eca7d82` (PR #326, 35 commits). Workspace `main` at `8173aa27` with the pointer bump and the docs.
- Plugin CI on `develop` for that commit is green (run 50644771148): `test` 6m21s, `e2e` 8m17s, `shots-freeze` 13m30s.
- No repository setting was changed, and no tag or release was made.

## Checks to make required (your step)

- Now: `test` and `shots-freeze`.
- `e2e`: your call. Green in every run during this work, but 8 of 57 red the week before (#325).
- `lifecycle`: when #333 lands. Require the aggregate `lifecycle` only, never the `lifecycle-part (N)` cells.

## Why the lifecycle jobs are held

On GitHub's runners the jobs went red in 6 of 28 runs, for reasons unrelated to the change, and CI has no retries.

| Scenario | Part | Times | Issue |
|---|---|---|---|
| `G-S7a`: "no Increase button on counter #1" a few seconds after start | 1 | 2 | #331 |
| `G-S61`: the recorder's disk read is torn several frames in a row | 4 | 2 | #254 |
| `G-S115` cell (g): a + in a hover preview is refused | 7 | 1 | #237 |
| `G-S83` `form lp`: the pointer never hits the hover Edit button | 5 | 1 | #332 |

The jobs were removed by one commit that touches only `plugin-ci.yml` (`26f9e1fa`, "ci: hold the lifecycle jobs until the flaky scenarios are fixed"). Reverting it adds them back; everything they need is already on `develop`. The drift guard still runs in CI's `test` job.

`shots-freeze` was red in 0 of 29 unplanted runs before landing.

## What a contributor does now

Runs the eight commands in `CONTRIBUTING.md`. CI repeats seven of them; `npm run obsidian-lifecycle` is the one CI does not run yet, so the PR says that it was run and what it printed (or that it could not be run, on macOS or Windows).

Open PRs only need a rebase onto `develop`. Each of the twelve that were open was tried on top of this work and passed `shots-freeze`.

## Three things that changed for you

1. `npm run obsidian-lifecycle` runs the public Obsidian 1.15.1, downloaded automatically (365 MB). Your installed 1.16.1 is an Insiders build that CI and contributors cannot download. `-- --obsidian=installed` gives the old behaviour.
2. The freeze baseline is in the repo: `visual-harness/freeze/baseline.sha256`, checked by `npm run freeze`. The 280 existing lines are unchanged; 40 were added. A sanctioned rebaseline is now a commit to that file, still only after your explicit sanction. The files in `.superpowers/sdd/` are retired.
3. `G-S52` cell (d) allows a difference of under one pixel between the scroll change and the embed's growth. On Chrome 150 the exact comparison failed every time (growth 109.55 px, scroll 110). It still fails with the product's scroll hold disabled.

<details>
<summary>Measured at the landed commit, and what is left</summary>

- Before landing, at `5eca7d82`: PR run 50640783146 green; locally tsc clean, jest 15682 passed / 1 skipped, lifecycle 64/64 on the pinned 1.15.1 (179 / 301 / 376 / 289 / 372 / 290 / 200 s).
- One rebase earlier, at `5e15472c`: strict shots exit 0 with 656 PNGs, every hash identical to the bytes from before this work; freeze 320/320; parity 0 gaps.
- Not verified: shots on macOS and Windows (the docs' statements come from reading the code). The time zone still passes through to the shots browser; no current shot depends on it.
- Open follow-ups: #333 (add the lifecycle jobs), #331, #254, #237, #332 (the four flaky scenarios), #324 (the lifecycle FAIL screenshot is taken after cleanup), #325 (e2e flake record), #330 (a local freeze can pass on a stale PNG).
- #199 is resolved by the lifecycle pin (1.15.1; e2e keeps 1.14.4).
- Ledger with every report: workspace `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/`.

</details>
