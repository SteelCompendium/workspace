# gh249 r3: independent review

Read `gh249-brief-common.md`, `gh249-decisions.md`, `gh249-r2-implement.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh249/`. You wrote none of this. Review `git -C <plugin dir> diff origin/develop...gh249`. Execute and probe; do not only read. Make no commits; leave the tree clean.

Decide whether D1 to D4 are met and nothing else moved. Probe at least, in real Obsidian through a temporary e2e spec:
1. Outside edit with the menu open, Reading view and Live Preview, mouse- and keyboard-opened: menu gone, no false Notice, outside edit intact, focus where SC-656 wants it.
2. The pending-edit case: seal click, menu open, outside edit inside 400 ms, both views. What the menu, the Notices and the note do. Is the own-save signal ever wrong here?
3. Live Preview own save with the menu open, including TWO quick seal clicks before opening it, and with identical twin blocks (Reset must hit the block whose menu was opened; also an own save of the TWIN while this block's menu is open).
4. Cards in a callout, an embed and a popout window, as far as the driver reaches: does the menu close / does Reset still work?
5. Note closed, file switched, pane switched to source mode, plugin disabled with the menu open: no orphan menu, no console error, no write.
6. The Notice: shown once after a write that landed; never on a dropped, rejected or read-only write; still shown when the negotiation is already in its initial state; what the user sees if the view unloads between the choice and the write (is a landed reset still announced?).
7. Two menus: open the menu again while one is open, or open block B's menu while A's is open; stale field handling.
8. Mutants: always hide at unload; never hide; signal inverted; Notice moved back before the write; the hide moved behind the early return. Each must turn a test red; name the ones that survive.
Also: is the new host method minimal and correct for every host (sidebar, canvas, embeds)? Are comments and the changelog bullet true and plain?

Run tsc (+ e2e project), lint, jest and the negotiation e2e folder; not the full battery.

Findings by severity (BLOCKER/HIGH/MEDIUM/LOW/INFO) with file:line, failure scenario and prescribed fix; mark what is pre-existing on `b16117e2` (measure it). Verdict LAND / FIX FIRST. Report: `gh249-r3-review.md` in the ledger dir.

9. The r2 follow-up, inferred by r2 from the code: pinned sidebar, Reset chosen, an outside edit of the block inside the 400 ms before the write. Measure it: is "reset" announced though the reset was lost? Say whether "announce only if `this.model` is still the model that was reset" fixes it, and check the same sequence in Reading view and Live Preview.
