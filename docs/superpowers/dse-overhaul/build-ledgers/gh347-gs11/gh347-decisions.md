# gh347-gs11 — decisions ledger (GitHub issue SteelCompendium/draw-steel-elements #347)

Worktree `/home/scott/code/steelCompendium/worktrees/gh347-gs11`, plugin clone `.../draw-steel-elements`, branch `gh347-gs11`, cut at develop
`63ec9cfb` (superproject main `8b2f86fb`). The tracker is GitHub; only the owner comments there, no AI attribution.

## Rulings (verbatim, dated)

### 2026-12-23, task from the dispatcher

> The cause is a hypothesis from code and a screenshot, not reproduced: prove or disprove it before fixing. Decide honestly whether it is
> harness-only or a product bug (the three previous flakes split both ways; #332 turned out to be a real plugin bug that a "make the test wait" fix
> would have hidden).

> - No repository settings changes, no tags, no releases.
> - No loosened assertions, added sleeps or retries as the fix. Also make a G-S11 failure not cascade into G-S12/G-S33/G-S40 (clean up in
>   `finally`), if that is indeed the mechanism.
> - Evidence standard (as for #331/#254/#332): force the failure on demand on the old harness (red N of N) and show the fix green under the same
>   forcing; then a GitHub-runner sample of part 2 on a probe branch (matrix, e.g. 40 copies), reported with what the sample can and cannot rule
>   out. Delete probe branches after. Independent Opus review before landing.
> - Gates per dse-verify before landing; docs are part of done [...]. If the plugin CHANGELOG has gained a `## 7.0.5` section by the time you land and
>   you have a user-facing entry, put it under a fresh `## Unreleased`.

Workers: Opus/Sonnet/Haiku only, never Fable. Usage is limited. Landing (`just wt-finish`), the outcome comment and closing #347 are this owner's.

## Known at the start (owner, from code and the run's artifacts)

- `bindBlockToSidebar` (`src/framework/sidebar/registration.ts`): `await vault.process` (stamp on disk) -> `await openSidebarView`
  (`getRightLeaf` + `setViewState`, then `revealLeaf`) -> `view.addPanel`. So the disk shows the anchor BEFORE a leaf exists. Two shapes of the
  same race: no leaf yet (TypeError, the one seen), and leaf without a panel yet (`the panel holds []`).
- The harness polls the disk every 100 ms, so a read is early only if a poll lands inside the short stamp-to-panel window. With a window of W ms
  the chance per read is about (W - one round trip)/100. 1 red in 120 such reads (G-S10 40, G-S11 80) predicts an effective window near 1 ms: to be measured.
- Screenshot `G-S11-FAIL.png` of run 51180180602 (owner eyeballed): sidebar open, `Counter callout` panel with value 10, note stamped. Nothing is broken on screen.
- Cascade: G-S12/G-S33/G-S40 read the FIRST counter / panel of a sidebar that still holds the callout panel (three `d5b05a` = callout, straycr-twins, zwsp; every pin uses the
  same pinned Math.random).
- `ev` evaluates without waiting; `waitFor` rethrows a page error at once, so `[0].view` inside a `waitFor` has the same race.

## Owner design (2026-12-23)

- Fix shape: a small harness helper that waits, with the existing `waitFor` and `?.`, until the sidebar leaf holds a panel; called right after the stamp is on disk
  in every scenario that pins and then reads `[0].view` (G-S10, G-S11, G-S12 twice). The assertions `held.length === 1 && held[0] === id` stay as they are.
- Cascade: cleanup in the RUNNER's failure path, after the FAIL screenshot (detach `dse-sidebar` leaves, best effort), not a `finally` per scenario. Reasons: a
  scenario's `finally` runs before the screenshot, and this screenshot (sidebar open) was the evidence for #347 (#332 lost its evidence that way); it covers every
  scenario, G-S33 included, without re-indenting them. Only on failure, so a scenario that passes and forgets to close still shows.
- Product question to settle by probe, not by argument: two pins in quick succession before the sidebar is open (two leaves? a lost panel?).

## Round log

- r1 (implementer adf1c8d6059922956, Sonnet) DONE: fix `d883730a` on develop `c764bc5b` (7.0.5 release commit); probe branch `gh347-probe-1` @ `d59100ea`, run 51343713861 (70 cells). Report `gh347-r1-report.md`.
  CAUSE PROVEN: old harness, lever 500 ms: 10/10, 5/5, 5/5 red with the issue's TypeError; and WITHOUT any delay, only the disk poll at 1 ms instead of 100 ms, 1 of 10 runner cells red with the same TypeError
  (`old-L0` c10; 0/10 locally). Cascade reproduced 5/5 with the issue's four FAIL lines. New harness green under all levers; a forced G-S11 failure stays alone 5/5 (old 2/2 four reds). 40 part-2 runner cells: 640/640 scenarios.
- OWNER RULING (2026-12-23): HARNESS ONLY for #347's failure. The plugin stamps the note, then opens the sidebar 4 to 12 ms later (runner); a user sees nothing wrong, and no pin was lost in any run.
- OWNER RULING: the probe's other finding (two pins in the same few ms, before the sidebar exists, make two sidebar leaves) is a separate, real, minor plugin bug: not #347's cause (G-S11 pins once). Not folded in; filed as #351.
- 2026-12-23: filed #351 (two sidebar tabs). Fix rebased by the owner onto develop `7f683f1c` (#343, #344 landed after 7.0.5): `2ce63982`. Superproject ff to main `c5f30bc3`.
- r2 review (Opus, brief `gh347-r2-brief-review.md`) and r3 docs (Sonnet, brief `gh347-r3-brief-docs.md`) running in parallel; gates after the review verdict.
- No CHANGELOG entry (either one): nothing a user of the plugin can see changed.
- r3 docs DONE: dse `00aad5dc`, superproject `1794b3c1`. Owner: the edit to the 7.0.5 CHANGELOG section is reverted (a released record); #333 HANDOFF headings corrected.
- r2 review of `d883730a` (Opus, aacfa746f24176bfb): **LAND**, 0 high, 0 medium, 4 low. Mutants: `addPanel` never called, wrong anchor, two panels (real then bogus), no leaf: all still red. Numbers recounted from raw logs: equal. Rulings:
  - L1 (a pin still in flight when the runner cleans up, i.e. a sidebar that takes longer than the 15 s wait to open, still reaches the next scenario): FOLD, wording of the comment and the docs. No code: closing that hole needs a wait that has no end condition.
  - L2 (the timeout message does not say which of four causes): DROP, the FAIL screenshot shows the sidebar's state.
  - L3 (30 s extra per failed scenario when the page hangs): DROP, every eval of that run already costs 30 s then, and it stays red.
  - L4 (a sidebar that opens up to 15 s late is green now): ACCEPT, same allowance as every other sidebar scenario; say it in the outcome comment.
  - I1: pre-existing, same on the old harness; DROP. I2 (null leaf: stamped, no Notice): already #127. I4: wording "no injected delay" FOLD.
- r4 (Sonnet, a939e114d0c5865d0) DONE: rebased onto develop `ab65144c` (7.0.6): fix `c3bc3ead`, plugin docs `e7367bd2`. Gates on `e7367bd2`, all green: tsc, lint 0 errors, lint:review 0/42, jest 15806/2 skipped, check-parts 7/64,
  lifecycle 64/64, e2e 1027/1034 0 failed 7 known-bug 564/564. Shots/freeze/parity carried from `ab65144c` (CI run 51354347205). Landing by this owner (authorised by the task).
- **LANDED 2026-12-23**: dse develop `e7367bd2` (fix `c3bc3ead`), workspace main `504f9957`. Plugin CI on develop run 51380638336: all jobs green, all seven lifecycle parts included. #347 commented and closed. Probe branch and worktree removed.
