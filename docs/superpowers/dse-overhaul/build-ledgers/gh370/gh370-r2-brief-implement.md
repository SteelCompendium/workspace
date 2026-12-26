# gh370 r2 — final commits, tests, full battery

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-brief-common.md`, the ledger it names (D1 to D11), and `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-r1-probe.md` (all of it; section 6 is your test list).

Checkout: `/home/scott/code/steelCompendium/worktrees/gh370/draw-steel-elements`. It may be on `gh370-r1-proto`: switch to branch `gh370`, `git -C ... fetch origin`, rebase on `origin/develop` if it moved, and bring the prototype in as one commit (`git -C ... merge --squash gh370-r1-proto`, then commit). Leave the `gh370-r1-proto` branch in place.

## Task
1. **Source**: r1's diff as it is. Read it critically; fix a real fault if you find one and say so. Do not redesign, do not widen. No edit to `ReadingModeBlockHost.ts`, `viewRegistry.ts`, `pipeline.ts`, `registerFrameworkElements.ts`, `view.ts`, `remountReused.ts`, `stepper.ts` (#367 rewrites them).
2. **Jest**: everything in r1 section 6 "Jest". Each test must fail when the line it guards is removed: check that by mutating the source once per rule and list the result (mutation -> tests that went red). An existing test in `pressCarry.test.ts` ("never a button whose typed boxes the redraw has reset") pins the refusal when the boxes ARE reset: it must stay as it is and stay green.
3. **Lifecycle**: one new scenario `G-S370`, r1's points 1 to 7, `experimental` on, built like `G-S342`. Follow the harness's current rules (failures through `t.problems()` / `t.fail()`; see `visual-harness/README.md`). Real mouse presses and real typing for the filled boxes, not `.value =`. No fixed sleeps where a condition can be waited for. Show it red on `beae1017`'s source for points 1 to 5 (build the base bundle in a scratch worktree or by stashing the source files, restore after) and green 3 times in a row on the branch. Put it in the part with the least running time and keep the parts guard (`--check-parts`) green. Every place that states the count 66 becomes 67 (`grep -rn "66"` in `AGENTS.md`, `README`s, `CONTRIBUTING.md`, `e2e`, `visual-harness`, workflows, tests). #367 adds its own scenario to the same files: keep your lines compact.
4. **Docs**: one short entry for `draftBoxes.ts` where `.repo-docs/` lists the host helpers (look for `livePreviewStateCarry` or `pressCarry`). No CHANGELOG, README feature text or `docs/` entry (D5).
5. **Full battery** on the final head, all numbers against the common brief: tsc, `tsc -p e2e`, lint, `lint:review`, jest (no built `main.js` / `styles.css` at the root), build and both sha256, `--check-parts`, lifecycle full, e2e full, shots with `DSE_SHOTS_STRICT=1`, freeze, parity. `styles.css` must be identical to the base. Full lifecycle and e2e behind the lock. A failure is reported with its log, not retried away; one repeat is allowed to tell a flake, and you say so.

Commits: 1) fix with its jest tests, 2) lifecycle scenario and counts, 3) docs if not in 1. Subject style as in `git log`, ending `(#370)`.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-r2-implement.md`: summary (10 lines at most), head sha, base sha, gate table with numbers and log paths, mutation table, G-S370 red/green evidence, differences from r1's prototype with the reason for each.
