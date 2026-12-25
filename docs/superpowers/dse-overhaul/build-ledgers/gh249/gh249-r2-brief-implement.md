# gh249 r2: implement

Read first: `gh249-brief-common.md`, `gh249-decisions.md` (D1 to D4 bind you), `gh249-r1-probe.md`, all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh249/`. You are not the r1 worker; its temporary spec is a useful model: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r1-probe-k7m2/gh249-r1-probe.e2e.ts`.

## Task (from the ledger, verbatim)
> **D1 (final):** the options menu closes when its card is unloaded, EXCEPT when the redraw is the card's own save (Live Preview): there the menu stays open and both items work today (r1, 3/3), so closing would be a regression.
> **D2 (final):** the Notice "Negotiation reset to initial state" is shown only when the write reports success (`await this.persist()` is true). Text unchanged. When the write is dropped, the existing "was not saved" Notice is the only one.
> **D3:** pinned sidebar refreshed in place: the menu stays open and works on the new model (r1). Leave it.

## Shape
- `src/elements/negotiation/view.ts`: keep the open `Menu` in a field (cleared through `onHide`, and only if the field still holds that menu); at unload hide it unless the card's own write is what is redrawing it. The existing unload callback has early returns: the hide must not sit behind them.
- The signal: r1 measured an unconsumed claim ticket on the host's registry entry at unload (present on every own save, absent on every outside edit). Expose it as ONE small, documented read-only method (e.g. an optional member of `BlockHost`, implemented by `ReadingModeBlockHost`); no reaching into privates with a cast. Hosts without it count as "not my own save".
- Trap to check: `ElementView`'s constructor registers `flushPersist()` on unload. If that runs before your callback, an edit still in its debounce when an OUTSIDE change unloads the card creates a ticket right then and the signal wrongly says "own save". Establish the real callback order in Obsidian's `Component.unload` (and in the jest mock), make the reading safe whichever it is, and test exactly this case: seal click, menu opened, outside edit inside 400 ms.
- Nothing else changes: no other element, no refactor, no text change.

## Tests (write them first; show each red on `b16117e2`, or say why it is a guard that is green there)
- jsdom, in the negotiation suites: outside unload closes the menu; own-save unload does not; pending edit + outside unload closes it; Notice only after a true write; no reset Notice on a false or rejected write; a Reset on an already-initial negotiation still shows the Notice; a menu closed by the user leaves nothing behind; note closed with the menu open closes it.
- e2e (`e2e/specs/negotiation/`, ids continue the NEGO-R / NEGO-O / NEGO-L series; follow `e2e/README.md` for the census and manifest):
  1. Reading view: keyboard-opened menu, outside edit of the block: the menu goes, no reset Notice, the outside edit survives and Patience is untouched, focus is on the redrawn card's options button, and Enter there then Reset resets.
  2. The same in Live Preview.
  3. Live Preview: seal click, menu opened before the save lands: the menu survives the redraw, Reset resets the note, one Notice. (Guard; green on the base.)
  4. Pinned sidebar, in-place refresh with the menu open: Reset resets the new model. (Guard.)
  5. If it can be driven without a contrived harness: pinned sidebar with the block's anchor gone: no reset Notice.
  Run each new e2e test 3 times.
- Comments in code: brief, plain, in the style of the file, citing GH #249.
- `CHANGELOG.md` in the PLUGIN repo (`draw-steel-elements/CHANGELOG.md`): one `[FIX]` bullet at the top of `## Unreleased`, same Before / Now format as its neighbours, plain words a Director understands. Check `docs/negotiation-tracker.md` around line 181 is still true; change it only if it is not.

## Gates this round
tsc (incl. `tsc -p e2e`), lint, `lint:review`, full jest, build, the whole negotiation e2e folder. The full e2e, lifecycle, shots, freeze and parity run later, on the final commit: do not run them. Baselines are in the common brief; report your new totals and the exact jest and e2e deltas.

Commit(s) on branch `gh249`, subject style `fix(negotiation): ... (#249)`. Leave the tree clean. Report: `gh249-r2-implement.md` in the ledger dir.
