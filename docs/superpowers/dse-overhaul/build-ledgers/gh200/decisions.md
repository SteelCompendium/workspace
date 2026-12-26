# GH #200 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #200, "Clicking a creature in the initiative roster writes selectedInstanceKey into the note". Labels: bug, DS Initiative Tracker, Saving to note. Moved from Linear SC-503.
Worktree: /home/scott/code/steelCompendium/worktrees/gh200 (branch `gh200`). Base: dse origin/develop `e79bb5b1`.
0 comments on the issue (checked 2026-12-26). Scott is away. Never deploy, tag, release, publish or push. The dispatcher lands.

## Issue text (verbatim)
> **Repro:** a `ds-initiative` block. Click a creature in the roster to select it. The note now contains `selectedInstanceKey: …`, a key the user never wrote.
>
> **Decide:** is the selected creature meant to persist in the note (so it survives a reload), or is it view state that should stay in memory? If it is view state, stop writing it.

## What is on record about the question
- 2024-09-26, Scott's commit `cf652169` "Adds support for remembering the last selected creature instance in group" introduced the key. Until then every save redrew the tracker and lost the selection.
- `docs/superpowers/dse-overhaul/F1-element-framework-v2-spec.md` §4.1 lists "selected creature cell" as session UI state, and §4.2 says the key "is written into the YAML purely to survive the echo rebuild". OD-5: "keep writing it through the v2 migration; decide demotion afterward" (names the cost: "a behavior change for shared vaults where selection currently syncs").
- `D2-ui-ux-overhaul-spec.md` OD-7: "Negotiation active-tab and initiative selected-cell are written into the note today purely to survive the echo-rebuild [...] Recommendation: keep writing them through migration (compat), demote to `cx.session` in a follow-up."
- Scott 2026-07-05, `build-ledger-plans-01-12.md`: "we have time, just work through it", logged there as "proceed on ALL 8 OD recommendations", and in plan 08 as "Scott-confirmed 2026-07-05, all recommendations: ... OD-7 keep UI-state-in-note through migration, demote to `cx.session` later".
- The negotiation tab was demoted. The creature selection never was. 7.0.0 shipped the migration.

## Owner calls (2026-12-26)
- **D1 (main veto point): it is view state. Stop writing it.** This is the OD-7 follow-up Scott accepted. Cost: the selection is forgotten when Obsidian restarts, and does not follow the note to another device.
- **D2:** the selection lives in the plugin's session store, like collapse and the negotiation tab: it survives every redraw and closing and reopening the note, until Obsidian restarts or the plugin reloads.
- **D3:** a `selectedInstanceKey` already in a note is still read, as the creature shown first, until the user clicks another one in this session. A save leaves it exactly as it is. Reset encounter still removes it. Nothing in existing notes is rewritten or deleted because of this change.
- **D4:** Reset encounter also forgets the session selection.
- **D5:** the pinned sidebar keeps its own selection (its block key differs: #124, open). Two panes of one note agree again at the next redraw. Not addressed here.
- **D6:** a session entry is per block and per enemy group, addressed by the group's name plus its ordinal among groups of that name, so adding or moving another group does not hand a selection to the wrong group.
- **D7:** no CSS, no visual fixture, no freeze change.

## Overlap
- PR 329 (#238, outside, open) edits `view.ts`, `model.ts`, `EncounterData.ts`, `captain-selection.e2e.ts`, `initiative-matrix.test.ts`, `docs/initiative-tracker.md`, and adds tests that expect a cell click to WRITE `selectedInstanceKey: "2-1"`. After this lands those assertions need changing. Unavoidable: name it in the report.
- gh367 edits `obsidian-lifecycle.mjs` (other hunks), `CHANGELOG.md`, framework host files. gh370: `obsidian-lifecycle.mjs`, `pressCarry.test.ts`. gh181: hero and stamina modal. We touch none of their hunks except the top of `CHANGELOG.md`.

## Authorship
- r1: implementer A.
- r2: reviewer B (review + battery).

## Log
- r1 dispatched on `e79bb5b1`, brief `gh200-r1-brief.md`.
- r1 done (A): head `94292c43` on `e79bb5b1`, 3 commits (`3cd02eb2` view, `cfdcbf36` e2e + lifecycle, `94292c43` docs). jest 16578 / 2 (+20; 11 red on the base). e2e partial 502 ok + 3 known-bug, 0 failed; G-S1, G-S2, G-S342 3/3. `main.js` `2708090b…`, `styles.css` unchanged.
- A's additions accepted: a pick names the creature by name + ordinal + instance id; saving re-stores it under the current block key (`persist()` override); the e2e driver empties the session store when it opens an `Initiative/` note.
- r1 follow-ups: PR 329 tests -> named in the report to the dispatcher. Session entry keyed by the block's line (stale entry under an old line; lost when an outside edit moves AND redraws the block) -> DROP, same as collapse state; r2 checks no wrong-creature ACTION can come of it. Two panes -> D5.
- Owner read the whole src, docs, CHANGELOG, driver and lifecycle diff at `94292c43`: no change asked. r2 (reviewer B) dispatched on `94292c43`, brief `gh200-r2-review-brief.md`. Expected: jest 16578 / 2 (16579 / 1 with the shots cache), e2e 1059/1065, 6 known-bug, 564/564.
- r2 (B) on `94292c43`: FIX, 0 HIGH / 1 MEDIUM / 6 LOW. Report was returned inline (harness blocks report files); findings are copied verbatim into `gh200-r3-fix-brief.md`. tsc, lint 0/1, lint:review 0/42, jest 16578/2, builds as r1, initiative e2e 135/135. Full lifecycle, full e2e, shots, freeze, parity NOT run.
- Rulings:
  - MEDIUM-1 (Reading view / Live Preview of one pane drift apart) -> FIX in r3, same workspace leaf only. Two panes stay as D5.
  - LOW-1 (line typed above within 400 ms of a save, Live Preview) -> DROP: needs typing above the block within 0.4 s of pressing a tracker button; one click restores it; collapse state has the same key.
  - LOW-2 (embed of PART of a note keeps its own pick) -> accepted, added to D5.
  - LOW-3 (renaming a group or creature by hand forgets the pick) -> accepted, follows from D6.
  - LOW-4 (two untested rules) -> FIX in r3. LOW-5 (stale comments, POOL-E01 lost its pending write) -> FIX in r3.
  - LOW-6 (docs: turning the plugin off also forgets) -> DROP: same words as `docs/common-element-fields.md` uses for collapse.
  - INFO two panes agree on the saver's pick -> D5.
- r3 dispatched to A on `94292c43`, brief `gh200-r3-fix-brief.md`.
- r3 done (A): head `a2cf547d` on `e79bb5b1`, 5 commits (`6e6c61ec` sync, `a2cf547d` tests). jest 16595 / 2 (+37 on the base). `main.js` `3e955430…`, `styles.css` unchanged. e2e initiative 138/138, minion-pool 44/44, _census 20/20; G-S1, G-S2, G-S342 3/3.
- Owner ACCEPTS A's departure from the r3 brief: the other view is matched by the block's place among the note's fences, their count and its body, not by `blockKey()` (a hidden mode can hold an older line number; INIT-S08 is red with a `blockKey()` match). Picks are handed over, not re-read.
- r3 limits (off-screen Live Preview callout tracker; hover popover; hidden tracker with an older body; off-screen tracker never seen in a leaf) -> DROP: view state, one click restores it, no write involved. r4 checks none can act on the wrong creature.
- Owner read the r3 src and e2e diff: no change asked. r4 = scoped re-review of `94292c43..a2cf547d` + the full battery, by B (did not write any of it). Expected: jest 16595/2 (16596/1 with the shots cache), e2e 1062/1068, 0 failed, 6 known-bug, 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24.
- 2026-12-26 dispatcher: #367 landed, develop `fae3f94f`. Its numbers: jest 16635 / 1, lifecycle 67/67 (new `G-S367`, part 7), e2e 1055/1061, 0 failed, 6 known-bug, 564/564, shots 656, freeze 320/320, parity 0/0/24; `styles.css` unchanged. dse-verify CURRENT is now `fae3f94f`: the paste is written against that.
- Files both sides touch: `CHANGELOG.md`, `visual-harness/obsidian-lifecycle.mjs`. No shared src file, but #367 rewrote parts of the host, registry and `listFences` that our `syncSameLeaf` / `blockIdentity` read. B told to rebase FIRST, re-review on the rebased head (plus a pick during a held save, both modes, twins), then run the battery there. Expected now: jest 16672 / 1 with the shots cache, lifecycle 67/67, e2e 1062/1068, rest as before. Supersedes the r4 numbers above.
- r4 (B): rebased onto `fae3f94f` -> head `ebc24649` (5 commits; only conflict CHANGELOG.md, both bullets kept; range-diff `=` except that context). Verdict LAND, 0 high, 0 medium, 2 low. Full battery on `ebc24649`, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16672/1 (shots cache); lifecycle 67/67; e2e 1062/1068, 0 failed, 6 known-bug, 564/564; shots 656 strict OK; freeze 320/320; parity 0/0/24. `main.js` `942b56ca…`, `styles.css` unchanged. Owner read every summary line in the `b5-*.log` files and re-hashed both built files. Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh200-r2-review/`.
- r4 LOW-1 (two byte-identical trackers: a mode toggle can lose the lower one's pick after a save in the upper) -> accepted, named on the issue. No write, no action on a creature that is not shown.
- r4 LOW-2 (resetting `groupRepaints` on mount has no test) -> DROP: without it only detached nodes are repainted.
- LAND-READY: `ebc24649` on develop `fae3f94f`. Paste `gh200-dse-verify-paste.md` (4 sections, each old text found once). Land-ready comment `gh200-comment.md` posted. After the landing: `gh200-closing-comment.md` (check the sha), close #200, remove `in progress`.
- LANDED: develop `ebc24649` (workspace merge `950cd36d`). Paste applied. Closing comment posted, #200 closed, `in progress` removed. Plugin CI run 51986969566 was still in progress when last checked.
