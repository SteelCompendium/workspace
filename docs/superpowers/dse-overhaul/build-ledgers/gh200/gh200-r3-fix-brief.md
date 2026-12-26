# GH200 r3 brief: fix round after the review (implementer)

Context, worktree, commit rules, gate commands and footguns: exactly as in `gh200-r1-brief.md` (same folder; sections 1, 3 and 5 apply). Rulings: `decisions.md`, the r2 entries. Head to work on: `94292c43`. If you replace an earlier worker, read `gh200-r1-report.md` too.

## Findings to fix (reviewer's text, verbatim)

> **MEDIUM-1: switching one pane between Reading view and Live Preview shows a different creature.** `src/elements/initiative/view.ts:374-376` (`ownSelections`), `:381-385`, `:2116-2117`
> - Cause: Obsidian keeps both modes' trackers alive in one tab. A note opened in Reading view already has a hidden Live Preview tracker. Each view reads the session once, at its first draw. On the base, the click's write redrew the hidden one; now nothing does.
> - Repro, pinned 1.14.4, note `tracker.md`, using Obsidian's own `markdown:toggle-preview`: open in Reading view, click Ogre #2, toggle: base Ogre #2, head Ogre #1 with no cell pressed. Click Ogre #3 there, toggle back: base Ogre #3, head Ogre #2. Malice +: base Ogre #3, head Ogre #2; the session's #3 is overwritten with #2, so the other mode then shows #2 too.
> - Starting in Live Preview also fails, from the second pick on.
> - Fix: on a click, find the other live `InitiativeView`s with the same `blockKey()` in the same workspace leaf. Drop their `selections` so they re-read the session, then redraw them.
> - Keep it to the same leaf. Syncing across panes would show Ogre #2 in pane B at once, and `G-S342`'s two-pane trial needs `before` to be Ogre #1.
> - Tests to add: e2e for Reading → pick → toggle → same creature, then pick another → toggle back → Malice +; and the same starting in Live Preview.

Owner notes on it:
- The hidden tracker must not lose anything else it holds: its half-typed Malice quick-add, its collapse state. It must not write, must not take focus, and must not show a Notice.
- A Reset encounter in one mode must also leave the other mode without the old pick.
- The leaf may be in a popout window. A tracker drawn where there is no leaf must not throw.
- Reach the other views through what exists (`viewRegistry`, `liveEntries()`), not a new global. If the registry is not reachable from a view through `cx`, tell me the smallest seam you used.
- Two different blocks never share a selection because of this.
- jest cases for the sync itself (same leaf and key: redrawn and equal; other leaf: untouched; other block: untouched; the view unloaded meanwhile: no throw), plus the two e2e scenarios with free `INIT-S` ids, driven by the real mode-toggle command. Show both e2e scenarios red with the sync removed.

> **LOW-4: two untested rules. Both mutants survived 663 tests:** dropping the creature ordinal (`view.ts:409`; a shipped shape: `two-squads.md` has two "Flow of the River" squads in one group); replacing instead of merging on save (`view.ts:384`). Fix: one jest row each.

> **LOW-5: stale comments** still say the cell click's selection write lands: `e2e/specs/minion-pool/pool-open.e2e.ts:25, 36, 143, 227` and `e2e/specs/initiative/statblock-link.e2e.ts:60, 71`. POOL-E01 (line 25) therefore no longer tests a write landing under the pool window. Fix the comments, and give E01 a real pending save (`init.group.turn` first, as INIT-STAM-E20 does).

Out of scope, ruled: LOW-1, LOW-2, LOW-3, LOW-6 and the two-pane behaviour. Do not change them.

## Gates
tsc, lint, `lint:review`, full jest, build (both sha256). e2e under the host lock: elements `initiative`, `minion-pool`, `_census`. Lifecycle under the lock: `--only=G-S1,G-S2,G-S342`. Not the full e2e, lifecycle, shots, freeze or parity.

One or two commits citing (#200), no attribution line, no push. Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh200/gh200-r3-report.md`, executive summary of at most 10 lines first; inline if blocked. Final text: raw facts.
