**Can I close this as an Obsidian limit, with no code change?** Live Preview does not draw any fenced block inside a plain quote, not even Obsidian's own code blocks, so there is nothing the insert can write there that draws.

What was measured in real Obsidian 1.14.4:

- Inside a plain quote (`> …`), Live Preview treats every line as plain quote text. It does not draw the list bullet (`- item` shows as literal text) and it does not draw any fence. This is true for an Obsidian ` ```js ` block too, and with no list at all.
- Reading view draws today's inserted counter correctly, nested under the list item.
- The plugin's user docs already say this: `docs/writing-blocks.md` line 128, "Live Preview doesn't draw Draw Steel blocks inside a plain quote ... Use a callout, or switch to Reading view."

Obsidian's own `js` block in a plain quote, Live Preview — shown as raw text, no code-block styling:

{{IMG:sc711-r1-s8-js-lp.png}}

Today's insert under `> - item`, Live Preview — the bullet and the counter fence are both raw text:

{{IMG:sc711-r1-s1-insert-lp.png}}

Shapes Live Preview does draw. Each one changes your text or moves the block, so I would not make the insert do any of them:

- Drop the `>` so it is a plain list: the block draws, nested in the item.
- Make the quote a callout (`> [!note]` first line): the block draws, nested in the item.
- Put the fence after the quote at the left margin: the block draws, but it is outside the quote and the list item.

If you say yes, I close it as Canceled (Obsidian limit). If you want one of the three shapes instead, name it and I will scope that change.

+++ Agent notes

* Survey report: `.superpowers/sdd/sc711-lp-quote-list-insert/sc711-r1-survey-report.md` (main checkout, machine-local). 30 shapes probed with a temporary e2e spec (deleted), plugin `develop` `e38f7838`, nothing committed.
* Today's insert at `> - item|` writes the fence at the item's content column (`>   ```ds-ct`), from the list branch of `blockContextOf` (`src/authoring/blockInsert.ts:75-78`).
* Live Preview drawing is only Obsidian's own `registerMarkdownCodeBlockProcessor` widget (`src/framework/registerFrameworkElements.ts:120`). DSE has no editor extension that draws blocks; `src/framework/host/LivePreviewBlockHost.ts` is a stub (Live Preview out of scope per ADR 2024-08-18). Drawing quoted fences ourselves would be a new effort, not an insert change.

+++
