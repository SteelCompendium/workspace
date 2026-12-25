# gh251 r1 — implement

Read `gh251-brief-common.md` first, then `gh251-decisions.md` (same dir). The decisions D1-D7 there are the spec; do not reinterpret them.

## Read
`src/framework/sidebar/SidebarPanel.ts` (`handleExternalChange`), `src/framework/pipeline.ts` (`run`, `carriedCollapsedFor`, `mountPipelineChrome`, `mountChromeFor`), `src/framework/prefOverrides.ts` (`applyPrefOverrides`), `src/framework/chrome/collapsedKey.ts`, `src/framework/chrome/mountChrome.ts`, `src/framework/view.ts` (`update`, `refreshFromOutside`, `registerAfterRender`), `src/framework/seams/prefs.ts` (`reflect`, `subscribe`), `src/framework/printMedia.ts`.

## Step 0 — measure the in-note block (D4)
In a real Obsidian (a throwaway e2e spec with `--only`, or a scratch lifecycle scenario), Reading view, a `ds-counter` in a plain fence. Record for each: is the card folded after the redraw?
 a. never toggled; outside edit adds `collapsed: true`; then removes it.
 b. reader clicks Collapse then Expand by hand; outside edit adds `collapsed: true`.
 c. reader clicks Collapse by hand; outside edit changes only `current_value`.
 d. reader clicks Collapse by hand; outside edit adds `collapsed: false`.
If (b)/(d) show the note's line winning over the reader's toggle, STOP: end with STATUS: NEEDS_CONTEXT and the results.

## Step 1 — red tests first
jest, in a new file `test/dom/framework/sidebarReservedKeys.test.ts`, on the real stack as `sidebarPendingSave.test.ts` builds it (its helpers may be moved to a shared `_` helper file or copied; do not change its tests). Cover at least:
 1. an override added / changed / removed by an outside edit; `prefs:` map deleted whole; a rejected or malformed map (falls back to global, warns, no throw).
 2. after removal, a change of the GLOBAL preference reaches the card; while an override is present it does not; after an override was CHANGED twice, only the newest value is pinned (no stale pin from an earlier read re-stamping an old value on a global change).
 3. `collapsed: true` added / removed / `false` -> `true`; `collapsible: false` added (control gone, card expanded, never stuck) and removed; `collapse_default:` on `ds-stamina` (that element's model owns the key).
 4. an outside edit to another line only: a card the reader folded stays folded; a card folded by the note stays as it is; "Start collapsed" flipped on before the edit does not fold an open card (D3).
 5. reader toggled first (D4, as measured).
 6. same root node after the refresh (in place, not remounted); exactly one chrome panel and one summary bar.
 7. a press waiting out its 400 ms debounce when the `prefs:` / `collapsed:` edit lands: same outcome as today (SC-662, dropped-write Notice, outside edit kept), and the NEXT write keeps the new lines (SC-652).
 8. two pinned blocks in one note: editing one's keys leaves the other's look and fold alone.
Use at least a statblock (attribute overrides such as `sbDensity`, `sbStats`, `kwUsage`) and a persisted element (counter or stamina bar). Check whether a whole-block reference (`RefUnwrapView`) card needs its own case.
Show they are red on the base source and record the output.

## Step 2 — implement
Suggested shape (yours to improve, keep it small): the pipeline owns the reserved-key state of a mounted view. `run()` keeps the current `collapseKeys` and the pins' owner in its closure and registers, per view, one function that takes a fresh `PreparedModel`'s reserved keys and (i) replaces the pref pins and re-stamps, (ii) swaps `collapseKeys` and, only if an authored value changed, makes the NEXT chrome rebuild resolve instead of carry, (iii) sets the serializer (so `withReservedKeys` for a mounted view is built in one place, not also in SidebarPanel). `SidebarPanel.handleExternalChange` calls it exactly where `nextSerializer?.()` runs today: after the pending save settled, before `view.refreshFromOutside(model)`.
Watch: subscription ORDER (an override pin must stay after `reflect()`'s stamp; `applyPrefOverrides`' doc says why); the old pins must really be unsubscribed; `data-dse-print` may be pinned per block and is also written by `watchPrintMedia`; one refresh can run the afterRender hook more than once; the session slot is cleared when the control disappears (SC-644 O1).
No change to Reading view behaviour, to CSS, or to `registration.ts` / `anchor.ts`.

## Step 3 — e2e and docs
- e2e in `e2e/specs/sidebar/`, ids continuing after `SIDE-OE12` (check they are free): prefs override changed from outside shows on the pinned card; `collapsed: true` added and removed; the reader-toggled case; and one parity test comparing the pinned card with the in-note card (same `data-dse-*` attributes and fold state) after the same outside edit. Look at one screenshot of the statblock case before and after yourself; save both PNGs and give paths.
- `.repo-docs/integration.md`, "Sidebar host (D8)": one bullet on what a refresh re-applies, naming the test file and e2e ids. Fix comments your change makes untrue. No CHANGELOG, no user docs.

## Step 4 — gates (all, on the final commit)
tsc, lint, `lint:review`, jest, build, lifecycle (seven parts), e2e full, shots, freeze, parity. Report exact summary lines.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh251-sidebar-prefs-outside-edit/gh251-r1-implement.md` (exec summary of at most 10 lines first; Step 0 results table; red and green evidence; `Drive-by fixes:`; `Follow-ups:`; not verified).
