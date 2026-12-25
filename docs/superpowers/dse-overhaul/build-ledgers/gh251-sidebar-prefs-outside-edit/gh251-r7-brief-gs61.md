# gh251 r7 — is the G-S61 red ours?

Common rules: `gh251-brief-common.md`. Change no code on the branch. Work in your own scratch clone.

**Fact.** On `484c31e4` (base `cd331874`) lifecycle part 4 went red once, load about 0.6: G-S61 case (b), Live Preview, three callouts, quick clicks on +: `2 + click(s) were logged for 3`, blocks `[6,6,5]`. Rerun part 4 green, G-S61 alone green 6 of 6. Log: `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r3-fix-2018810-1798137942/gates-cd331874/lifecycle-part4.log`.

**Hypothesis (owner's, may be wrong).** `quickClick` in `visual-harness/obsidian-lifecycle.mjs` measures the button's position, then sends move, press and release with no hit test. If the third click lands about 400 ms after the first, the first block's save redraws the cards between the measurement and the release, and the press hits nothing or loses its `click` (#342 describes the second kind). Then plain develop has it as well.

**Do.**
1. Two plugin bundles, base `cd331874` and head `484c31e4`, selected with `DSE_LIFECYCLE_BUNDLE`. One scratch copy of the harness for both, reduced to G-S61 case (b) so that a run is short (keep `scripts/` beside it).
2. Log for each click: time measured, pressed, released; the node under the point at press and at release; whether that node was still connected; the time of the note's first write.
3. Forced: vary the gap so click 3 falls from about 300 to 500 ms after click 1, in steps of 10 to 20 ms, at least 10 trials per step and bundle, base and head interleaved. Report the lost-click rate per step for both.
4. Unforced: the scenario's own 120 ms gap, at least 60 trials per bundle, interleaved.
5. Verdict: **same on base** (rates match and the lost click has the same trace), **ours** (head loses clicks base does not: say through which line), or **undecided** (say what is missing). State the limits of the numbers.
6. If it is the harness, propose the smallest harness fix as a patch file, tried on both bundles. Do not commit it.

A trimmed single-case run needs no lock. Report `gh251-r7-gs61.md` in this dir (verdict in the first line), progress lines in `gh251-r7-progress.md`.
