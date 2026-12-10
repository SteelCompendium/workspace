**Moved to Backlog as an Obsidian limit, with no code change.** You ruled on 2026-12-10: "sc-711: obsiain limit, put in backlog to deal with later".

Live Preview does not draw any fenced block inside a plain quote, so a block inserted under `> - item` stays raw text there until Obsidian changes or the plugin gets its own Live Preview drawing. Reading view draws it correctly. The plugin docs already say so (`docs/writing-blocks.md` line 128).

+++ Agent notes

* Whoever picks this up: the r1 survey (30 shapes, real Obsidian 1.14.4) and its screenshots are preserved with the SC-711 ledger under `docs/superpowers/dse-overhaul/build-ledgers/sc711-lp-quote-list-insert/`. Re-run the ` ```js ` in a plain quote control on the newer Obsidian first: if Obsidian's own block draws there, the plugin's blocks will too, with no insert change.
* Shapes Live Preview does draw today: plain list (no `>`), callout (`> [!note]`), or a fence at the left margin after the quote. Each changes the user's text or moves the block.

+++
