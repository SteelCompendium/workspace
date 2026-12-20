**Decision needed: how should lifecycle land? Shots and freeze are ready and stable; lifecycle works but went red on 6 of 28 GitHub runs for reasons unrelated to the change.** Reply A, B or C.

- **A — land everything now.** `lifecycle` runs on every PR but is not made required. Expect it red on about 1 run in 5 until four flaky scenarios are fixed. A contributor from a fork cannot re-run a failed job, so the re-runs fall to you.
- **B — land everything except the two lifecycle CI jobs (my recommendation).** `shots-freeze` goes into CI now. The lifecycle work still lands (the pinned Obsidian, the seven parts, the harness fixes, the local commands and docs). The CI jobs are added once the flaky scenarios are fixed and a 40 to 60 run sample is clean. This needs one small workflow commit on the PR.
- **C — hold the whole PR** until lifecycle is stable.

Why I recommend B: a check that is red one time in five for unrelated reasons teaches everyone to ignore it, and CI has no retries by policy.

Everything is on draft PR #326 (`gh323-ci-gates` @ `90442d73`). Nothing is landed and no repository setting was touched.

## The numbers behind the ask

Unplanted results on GitHub's `ubuntu-24.04` runners, all heads of the branch:

| Check | Runs | Red | Typical minutes |
|---|---|---|---|
| `shots-freeze` | 29 | 0 | 9.5 to 13.5 |
| `lifecycle` (aggregate of 7 cells) | 28 | 6 | slowest cell about 7 |
| `test` | 17 | 0 | 4 to 7 |
| `e2e` (unchanged) | 17 | 0 | 7.5 to 11 |

The six lifecycle reds, about 202 cell-runs in total:

| Scenario | Part | Times | Issue |
|---|---|---|---|
| `G-S7a`: "no Increase button on counter #1" a few seconds after start | 1 | 2 | #331 (new) |
| `G-S61`: the recorder's disk read is torn several frames in a row | 4 | 2 | #254 |
| `G-S115` cell (g): a + in a hover preview is refused | 7 | 1 | #237 |
| `G-S83` `form lp`: the pointer never hits the hover Edit button | 5 | 1 | #332 (new) |

- None is caused by this branch: the scenario code involved is the same as on `develop`. This is the first time these scenarios run on GitHub.
- The runners were not slower in the red runs (measured: frame counts, part totals and `npm ci` times match the green runs). All six reds fell between 01:00 and 02:30 UTC; I have no explanation for the clustering.
- Two have a root cause and a prescribed fix (#254: the harness reads the note file while Obsidian is half-way through writing it; #331: a click helper does not wait for its own button). Neither fix is proven, because neither red reproduces locally. A 40 to 60 copy matrix of one part on a throwaway branch is the way to prove them.

## Checks to make required (your step; I changed no settings)

- Now: `test`, `shots-freeze`.
- `lifecycle`: after the four issues above are fixed. Require the aggregate `lifecycle` only, never the `lifecycle-part (N)` cells (their names change if the number of parts changes).
- `e2e`: your call. It was green in all 17 runs here, but failed 8 of its 57 runs the week before, each on different tests (#325).

## Three things that change for you — say so if you object

1. **`npm run obsidian-lifecycle` now runs the public Obsidian 1.15.1**, downloaded automatically (365 MB, same cache folder as e2e), instead of your installed Obsidian. Your machine has 1.16.1, which is an Insiders build: CI and contributors cannot download it. `npm run obsidian-lifecycle -- --obsidian=installed` gives the old behaviour. Consequence: nothing in CI covers the 1.16 hover path of `G-S112`; only jest's model and your `--obsidian=installed` runs do.
2. **The freeze baseline moved into the plugin repo** (`visual-harness/freeze/baseline.sha256`, checked by `npm run freeze`). The 280 existing lines are unchanged, byte for byte; 40 lines were added for print shots that had no line. A sanctioned rebaseline is now a commit to that file on the branch that moves the bytes; your explicit sanction is still required first. The files in `.superpowers/sdd/` are retired, not deleted.
3. **One lifecycle assertion was relaxed.** `G-S52` cell (d) required the scroll position to change by exactly the embed's growth, using rounded heights. On Chrome 150 the real growth is 109.55 px and the scroll moves 110, so it failed every time. It now allows a difference of under one pixel. It still fails when the product's scroll hold is disabled (checked by two workers).

## Findings worth knowing

- **Your lifecycle history was measured on Chrome 106.** `/usr/bin/obsidian` on your machine is installer 1.1.16 (Electron 21). e2e's pinned installer and the new lifecycle pin are Chrome 150. On Chrome 150, two scenarios were red on clean `develop` (`G-S52` every time, `G-S62` most times); both were harness problems and are fixed in the PR.
- **Why screenshot bytes differed between machines:** Chromium in the shots harness read the host's font configuration. GitHub's runner turns subpixel text on and your machine does not, and the installed fonts differ. The harness now uses its own font files and settings, and a fixed browser locale. Result: all 656 PNGs are byte-identical on your machine and on two different runner VMs, and identical to what your machine produced before the change.
- **Open contributor PRs:** all twelve (#313 to #322, #327 to #329) were tried on top of the branch on GitHub. All apply cleanly and all pass `shots-freeze`. Ten pass lifecycle first time; #315 and #327 each hit one of the flakes above, which are not their fault. Separately, #314, #318 and #321 are red today on e2e flakes (#325).
- `G-S91` already re-runs an inconclusive timing trial up to twice inside the scenario. That predates this work; it is the one place a retry exists in a CI gate.

## What a contributor needs (Linux)

Node 22.15+, Xvfb (the repo's devbox or the distro package), Playwright's Chromium (`npx playwright install --with-deps chromium`). First-run downloads, all automatic and cached: Obsidian 1.14.4 for e2e (about 1 GB), Obsidian 1.15.1 for lifecycle (365 MB), Obsidian's `app.css` (8.8 MB) and the emoji font (10.6 MB) for shots. On macOS or Windows they run tsc, lint, jest and say which checks they could not run; CI runs all of them. `CONTRIBUTING.md` on the PR has the table.

<details>
<summary>Not verified, and follow-ups</summary>

- Shots on macOS and Windows: the docs' statements come from reading the code, not from a run on those systems.
- The time zone still passes through to the shots browser. No current shot depends on it.
- The emoji font and `app.css` come from GitHub on a cold cache; an outage there would turn `shots-freeze` red until the cache is warm.
- The docs on the branch still carry an early stability table (3 of 3 green). They will be corrected in the round that follows your answer.
- Filed during this work: #324 (the lifecycle FAIL screenshot is taken after cleanup, so the CI artifact never shows the failing state), #325 (e2e flake record), #330 (a local freeze can pass on a stale PNG), #331, #332. Commented with runner data: #254, #237.
- #199 (lifecycle runs whatever Obsidian is installed) is resolved by the pin, at 1.15.1 rather than e2e's 1.14.4. The two pins stay separate; moving e2e to 1.15.1 needs its own full run.
- Ledger with every report: workspace `.superpowers/sdd/gh323-ci-gates/` (a copy is committed on the workspace branch `gh323-ci-gates`).

</details>
