**The lifecycle gate passes 64/64 again on the fix branch, and the investigation found one real bug behind it: on Obsidian 1.16, + / - in a heading's hover preview did nothing in a note with mixed line endings. That bug is fixed on the branch. Nothing is landed yet.**

Two separate things were wrong.

**1. The test's assumption (why G-S112 was red).** Obsidian 1.16.1 changed where the text of a heading's hover preview starts. In a note with Windows line endings, 1.15.1 started it one character too early, which left a stray line break at the front. The plugin's SC-619 fix works around that stray break, and G-S112 checked that the stray break was there. 1.16.1 no longer produces it, so the check failed while every write the scenario makes was still correct.

**2. A real bug that G-S112 did not cover.** On Obsidian 1.16, in a note where the heading line ends Windows-style (CRLF) and the empty line under it ends Unix-style (LF), pressing + or - in the heading's hover preview wrote nothing and showed "changed on disk first". The SC-619 workaround was removing a line break that, on 1.16, is a real empty line. Nothing was ever written to the wrong place: the failure was a refused save. Notes with only one kind of line ending were not affected.

**What changed**

- The plugin no longer assumes which Obsidian it runs on. It first reads the preview text as it is, and only drops the leading line break if the text does not line up with the note. There is no version check in the plugin. Obsidian 1.13 to 1.15 keep working as before.
- G-S112 now checks the exact preview text for the Obsidian version that is running (1.15.1 shape below 1.16.0, 1.16.1 shape from 1.16.0), and fails on anything else. It has a new eighth case for the mixed-ending note.
- The lifecycle harness can be pinned to an installed Obsidian version: `DSE_LIFECYCLE_ASAR=1.15.1`. Without it, it runs the newest one installed, as before.
- One side effect, checked by the reviewer: a Windows-ending note converted to Unix endings while its heading preview is open now saves instead of showing the notice. The save goes into the fresh file text and keeps the conversion and any other outside edit.

**Results on the final commit (`230514d0`, branch `sc719-gs112-crlf-hover`, on develop `060eff11`)**

- Lifecycle on Obsidian 1.16.1: 64/64, all seven parts.
- Lifecycle part 7 pinned to Obsidian 1.15.1: 3/3.
- e2e: `1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs`.
- jest: 15587 passed, 2 skipped. tsc clean, lint 0 errors.
- Independent review: 52 hover and embed cases on each of Obsidian 1.15.1 and 1.16.1, with and without the fix. No write landed in the wrong counter, and every byte outside the written counter was unchanged.

**Bears on putting lifecycle into CI (not done here)**

- Lifecycle runs the newest Obsidian installed on the machine (1.16.1 here). e2e and Plugin CI pin 1.14.4. They test different Obsidians today.
- On Obsidian 1.16 and later, G-S112 cannot tell whether the SC-619 workaround for 1.13 to 1.15 still works. Only the jest suite (which now models both versions) and a part-7 run pinned to 1.15.1 cover it.
- Lifecycle needs Xvfb, an installed Obsidian, and at least one downloaded Obsidian app package on the machine. It uses no network. The seven parts take about 35 minutes in total.

<details>
<summary>Agent notes</summary>

- Obsidian's change, from its `app.js`: `d=e.current.position.end.offset+1` (1.15.1) became `d=e.current.position.end.offset,d+=o.startsWith("\r\n",d)?2:1` (1.16.1).
- Product change: `cardLinkLine` in `src/framework/host/ReadingModeBlockHost.ts`. Tests: `test/dom/framework/reading-mode-host-crlf-hover.test.ts` (both slice models). Scenario and pin: `visual-harness/obsidian-lifecycle.mjs`, documented in `visual-harness/README.md`.
- Commits on the branch: `cf83c2c5`, `84fd8428`, `118b835b`, `b53ea027`, `230514d0`.
- Ledger with the investigation, review and evidence: workspace `docs/superpowers/dse-overhaul/build-ledgers/sc719-gs112-crlf-hover/`.
- Only 1.15.1 and 1.16.1 were measured. The 1.16.0 boundary is assumed.
- Seen and left alone: a second + inside the notice rate-limit window is refused with no notice. It predates this change.

</details>
