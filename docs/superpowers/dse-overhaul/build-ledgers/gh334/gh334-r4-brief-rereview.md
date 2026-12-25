# gh334 r4 — scoped re-review of the r3 delta

Read `gh334-brief-common.md`, `gh334-decisions.md`, then `gh334-r3-brief-fix-and-gates.md` (r2's findings and prescribed fixes). You did not write any of this code. Scope: only what r3 changed against r1 (`git -C <plugin dir> range-diff` / diff between `gh334-r1-tip` and `gh334`, ignoring what the rebase brought in from develop). Not a fresh full pass. Do not commit to `gh334`; leave the tree clean.

1. M1, M2, L1-L4 and the `:hover` default: each really fixed? Re-run r2's probes (`/tmp/claude-1000/s/281410877227/scratchpad/gh334-r2-opusrev/`, copy them to your own folder) against the new head: M1 initiative, M2 project with the delayed lookup, popout Reading view and popout hover preview.
2. New risks of the hit test after mount: something drawn over the panel at that moment (tooltip, modal, popover), a pointer outside the window, no recorded position, a stale recorded position, zoomed or scrolled editor, an error-card mount, a card without a panel, two quick writes, a plugin disabled mid-hold.
3. #332's moved cards: same behaviour as before except the popout fix.
4. Mutants of the new logic: which test catches each.
5. Changelog and comments true and plain.

Gates: tsc, full jest, G-S83 x3. Findings by severity with file:line, reproduced or not, prescribed fix. Verdict LAND or FIX FIRST.

Head under review: `af109ecb` (product `9431694e`) on `e612bbf1`; expected jest 15996 passed / 2 skipped. r3's report: `gh334-r3-fix.md`.
Look hard at: `settleChromeHold` in a `finally` in `pipeline.ts` (every mount path, Reading view and hover preview included: cost and side effects when there is no hold); the timer that replaced the `expires` stamp. In real Obsidian, r3 did NOT try: an error-card rebuild, a card without a panel, a modal or popover over the panel at mount, a zoomed editor, plugin disabled mid-hold. Try them.
Also: full jest now prints "A worker process has failed to exit gracefully" (r1's run did not, r2's run of r1's code did). Say whether the base `e612bbf1` prints it too, or whether this branch leaks a timer or listener.
