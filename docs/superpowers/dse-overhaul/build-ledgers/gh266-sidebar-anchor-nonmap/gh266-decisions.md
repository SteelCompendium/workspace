# gh266 — ledger (GitHub draw-steel-elements#266)

Worktree `/home/scott/code/steelCompendium/worktrees/gh266-sidebar-anchor-nonmap`, plugin dir `<worktree>/draw-steel-elements`, branch `gh266-sidebar-anchor-nonmap`, base develop `76b5d63a`.

## Issue, distilled
- "Send block to sidebar" on a block that is plain text (`hello` in `ds-counter` / `ds-montage`) appends `_dse_anchor: <id>`. The body then no longer parses ("Implicit keys need to be on a single line"), in the note and in the sidebar. The user has to delete the line by hand.
- The issue's question, verbatim: "should the command refuse a block whose text is readable YAML but is not a list of `key: value` lines, show a Notice, and write nothing? SC-360 deliberately lets the command stamp a block whose YAML does not parse at all; that can stay as it is."
- Sidebar is behind the `experimental` switch; no released user reaches it.

## Scott
- 2026-12-24 (via dispatcher, session note): he is at work and can answer few design questions; "make the call yourself wherever the ticket and project conventions allow, and put a question to him only when the decision is genuinely his". No ruling on this issue's question itself.

## Owner decisions (2026-12-24)
- D1: yes, refuse, show a Notice, write nothing.
- D2: the rule is the damage itself, not "is it a map": refuse when the block body can be read today but could not be read (as a map holding the anchor) once the line is added. Measured with the `yaml` package, these all read today and break with the line: `hello`, `42`, a `- a` list, `null`, `~`, `{a: 1}`, a map indented from the left edge, a map ending in `...`, `scc.v1:...`, `[[Goblin]]`. The issue's suggested test (parsed, not null, not a plain map) would miss `null`, `~`, `{a: 1}`, the indented map and `...`. Empty and comment-only bodies stay pinnable (the result is a valid map).
- D3: "can be read" means `readBlockBody(def, ...)` (`blockBody.ts`), the same reader the card uses, so an `@path` reference and `collapsed: true` above a reference count as readable. That stops the note damage of #215 (pin a reference-only feature). Making such a reference PINNABLE stays #215, out of scope.
- D4: a body that cannot be read today is stamped as before (SC-360); a body that mentions `_dse_anchor` unreadably keeps its own Notice.
- D5: covers every entry point through `bindBlockToSidebar`: the palette command, the initiative command, the card's Pin item, the encounter hand-off.
- D6: no user docs and no CHANGELOG entry: the sidebar has no user-doc footprint until #173 (SC-407). `.repo-docs/integration.md` is updated.
- D7: Notice text: "Draw Steel Elements: this block was not sent to the sidebar, and the note was not changed. The sidebar only works with a block written as `key: value` lines that start at the left edge."

## Round log
- r1 (implementer, Sonnet) dispatched 2026-12-24.
- r1 done 2026-12-24: `87b5ca36` fix, `3949339e` e2e, `f12a505c` e2e edit. jest 15884/2 skipped; full e2e 1031/1038, 0 failed, 7 known-bug, 564/564 (load 17-27). Red on unfixed: jest 34 of 42, SIDE-N01..N03. No lifecycle yet.
- r2 (reviewer, Opus) dispatched 2026-12-24.
- r2 verdict 2026-12-24 (on `f12a505c`): LAND, three LOW. (No report file; harness blocked it. Evidence `gh266-r2-*`.) 35,670 base/head cases: head differs from base only by refusing, no working map pin lost. Real Obsidian 1.14.4 and 1.16.2: refusal leaves bytes and mtime alone; callout, CRLF, initiative command, encounter hand-off, Pin item all refuse with one Notice.

## Owner rulings after r2
- LOW-1 (mutant "still reads" survives; `|` + `hello` untested): FOLD, one test row.
- LOW-2 (encounter says "opening it" and then the refusal, only when its own tracker block was hand-edited to end in `...`): DROP, nothing is written, needs an odd hand edit.
- LOW-3 (Notice does not name the cause for a map ending in `...`; "this block" from the initiative command with the cursor elsewhere): DROP, still true, both rare.
- Block scalars (`|` + text) count as text: refusing them is D2 as intended.
- r3 (implementer resumed): test row, then full lifecycle.
- r3 done 2026-12-24: `480d0381` (one jest row; no product change). tsc clean, lint 0/1, lint:review 0/42, jest 15886/2 skipped, build ok (`main.js` 40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9, `styles.css` unchanged), lifecycle 65/65 (21,16,9,4,7,4,4, no reruns). Full e2e carries from `f12a505c` (1031/1038, 0 failed). shots, freeze, parity not run: no stylesheet or fixture change.
- LAND-READY reported at `480d0381`. After landing: post `gh266-comment-266.md` and `gh266-comment-215.md` with the sha; close #266, keep #215 open.
