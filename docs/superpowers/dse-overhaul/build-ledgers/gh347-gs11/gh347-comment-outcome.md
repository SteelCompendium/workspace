Fixed. `G-S11` no longer fails because it looks at the sidebar too early, and if it ever fails for another reason, `G-S12`, `G-S33` and `G-S40` no longer go red with it.

It was a fault in the test harness, not in the plugin. Nothing changes for users.

**Cause (now proven)**

"Send block to sidebar" writes the anchor into the note first and opens the sidebar after that. On GitHub runners the sidebar panel is there 4 to 12 ms later. The harness checks the note every 100 ms, and when a check fell inside that gap it looked for a sidebar that did not exist yet.

**Fix**

- `G-S10`, `G-S11` and `G-S12` now wait until the sidebar holds a panel before they read it. No assertion changed.
- After a failed scenario the runner takes its screenshot and then closes the sidebar, so the next scenario starts clean.

**Proof**

| Test | Old harness | New harness |
|---|---|---|
| `G-S11`, sidebar opening held for 500 ms, local | 10 of 10 red | 10 of 10 green |
| `G-S10` and `G-S12`, same hold, local | 5 of 5 red each | 5 of 5 green each |
| `G-S11`, same hold, GitHub | 5 of 5 red | 5 of 5 green |
| `G-S11`, no injected delay, note checked every 1 ms, GitHub | 1 of 10 red | 10 of 10 green |
| `G-S11` made to fail, local | 2 of 2: all four scenarios red | 5 of 5: only `G-S11` red |

Every red in the first four rows is the message from this issue.

**GitHub sample:** part 2 ran 40 times on fresh runners with the fix (run 51343713861): 40 green, 640 of 640 scenarios.

What the sample does not show: none of its 200 pins happened to fall in the gap, so those 40 greens do not prove the fix. The forced runs above do. A different flake as frequent as 7% of runs could still hide behind 0 reds in 40 (95%).

**Limits**

- A sidebar that takes up to 15 s to open now passes. The other sidebar scenarios already allowed that. One that never opens, holds the wrong block or holds an extra panel still fails (checked by breaking the plugin on purpose).
- If the sidebar opens later than those 15 s, it can still be open for the next scenario.

**Also found:** #351. Two pins made before the sidebar has opened create two sidebar tabs. It needs a second pin within a few milliseconds, and it did not cause this issue.

**For the maintainer:** no lifecycle scenario is known to be flaky now, so `lifecycle` can be made a required check on `develop`. That is a repository setting and was not changed.

Landed on `develop`: c3bc3ead (harness), e7367bd2 (docs). Plugin CI on `develop`: run 51380638336, all jobs green.
