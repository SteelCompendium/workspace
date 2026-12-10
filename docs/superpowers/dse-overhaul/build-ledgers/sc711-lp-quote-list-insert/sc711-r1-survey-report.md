# SC-711 r1 survey — fenced blocks under `> - item` in real Obsidian 1.14.4

**Executive summary**
- **Verdict: Obsidian limit. No shape meets O2 (a)+(b)+(c).** Live Preview in Obsidian 1.14.4 parses no block structure inside a plain (non-callout) quote: no list (`> - item` is shown as the text "- item", the line has only `HyperMD-quote`) and no fenced code. That holds for Obsidian's own ` ```js ` too (S8-js: `> ```js` is quote text, no `HyperMD-codeblock` class), and for a plain quote with no list at all (S8).
- So the ticket is not about lists: **no fence inside a plain quote is drawn in Live Preview**, list or not. This is already documented: `draw-steel-elements/docs/writing-blocks.md:128` ("Live Preview doesn't draw Draw Steel blocks inside a plain quote"), `e2e/README.md:154`, `e2e/specs/callout/callout-writes.e2e.ts:9`.
- Today's insert at `> - item|` writes S2 (`>   ```ds-ct` at the item's content column, `blockContextOf` list branch, `blockInsert.ts:75-78`). Reading view draws it nested in the `<li>`. Every in-quote variant (S2, S3, S4 a-d, S9, S10, S12, S13, S14) does the same: Reading view draws and nests; Live Preview draws none.
- Shapes Live Preview draws (a)+(b): S6 plain list without a quote (nested in li), S7 / S15 callout (nested in li inside the callout), S16 / S17 a column-0 fence after the quote (not in the quote, not in the li). Each needs the user's existing text changed (drop `>`, add `[!note]`) or moves the block out of the quote and item. That is the O2 "goes to Scott" case.
- DSE has no CM6 path that draws blocks: Live Preview drawing is Obsidian's own processor widget (`registerMarkdownCodeBlockProcessor`, `src/framework/registerFrameworkElements.ts:120`). DSE's 4 editor extensions (`:76`, `:98`, `:100`, `:102`) draw nothing. `src/framework/host/LivePreviewBlockHost.ts:1-24` is a stub that throws, with "Live Preview is out of scope" per ADR 2024-08-18. A plugin-side drawer for quoted fences would be a new effort, not a `planBlockInsert` change.
- Plugin `e38f7838`, worktree clean (probe spec deleted; only ignored build output, `node_modules`, `e2e/.out`, `.devbox` remain).

## Method

A temporary probe spec `e2e/specs/authoring/zz-sc711-r1-probe.e2e.ts` ran through the harness's own `--only=` filter (runs z1: ZZS-01; z3: ZZS-D00..D20 + ZZS-J00..J08, 30/30 ok; z4: ZZS-D21, D22, J07 rerun with a screenshot). A first combined run (z2) timed out at mocha's 45 s per-test limit and was split into one test per shape (only its partial JSON was used, then overwritten). The spec was deleted after the runs. A copy is in evidence.

Each shape is seeded as `top\n\n<shape>\n\nend\n` and opened in Live Preview with the cursor on line 0, so no block holds the cursor. The probe then waits up to 3.5 s for a `[data-dse-element]` root inside `.cm-content`. It records the code-block widgets (`.cm-preview-code-block` / `.cm-callout`) and every `.cm-line`'s text and classes. It then switches to Reading view and records the DSE roots and `<pre>` blocks, whether each is in an `<li>`, a `<blockquote>` or a `.callout`, and a tag skeleton. The body B is exactly what "Insert Draw Steel: Counter" writes on an empty line: ` ```ds-ct / name: Health / current_value: 10 / max_value: 20 / min_value: 0 / ``` `. The ` ```js ` shapes use the same B with the info string swapped. "LP code" for js means the fence lines carry `HyperMD-codeblock` (Obsidian's own Live Preview code block).

## Step 1 — bytes the insert writes today (ZZS-01)

| cursor | written (between `top\n\n` and `\n\nend\n`) | cursor after | branch |
|---|---|---|---|
| `> - item\|` | `> - item\n>   ```ds-ct\n>   name: Health\n>   current_value: 10\n>   max_value: 20\n>   min_value: 0\n>   ``` ` | 4:4 | `blockContextOf` list branch (`blockInsert.ts:75-78`): quote `> ` + `contentColumn` 2 → prefix `>   `; `hasTextBefore` → leading `\n` (`:100`); `withPrefix` → `addBlockPrefix` (`:86`) |
| `> - a\n>   - b\|` | `… >   - b\n>     ```ds-ct\n>     name: Health … >     ``` ` | 5:6 | same, `listItemOf("  - b")` contentColumn 4 → prefix `>     ` |
| `> 1. item\|` | `> 1. item\n>    ```ds-ct\n>    name: Health … >    ``` ` | 4:5 | same, contentColumn 3 → prefix `>    ` |

All three: Live Preview draws nothing (0 roots, 0 widgets, every line is only `HyperMD-quote HyperMD-quote-1`). Reading view draws the counter inside the `<li>` inside the `<blockquote>`: `blockquote(ul(li(span div[dse=counter])))`; nested shape `…ul(li(ul(li(div[dse=counter]))))`; numbered shape `blockquote(ol(li(div[dse=counter])))`.

## Step 2 — the shape table

`\n` = line break. "B@p" = every line of B behind prefix p. LP = Live Preview, RV = Reading view.

| shape | exact bytes | LP drawn | RV drawn | RV nested in li | ` ```js ` LP code block |
|---|---|---|---|---|---|
| S1 today's insert | `> - item\n` B@`>   ` (= S2) | no | yes | yes | no (= S2-js) |
| S2 list column | `> - item\n` B@`>   ` | no | yes | yes | no (RV `pre` in li) |
| S2b 1 col short | `> - item\n` B@`>  ` | no | yes | no (quote level) | — |
| S3 blank quote line | `> - item\n>\n` B@`>   ` | no | yes | yes (loose li) | no (RV in li) |
| S4a 4 sp | `> - item\n` B@`>     ` | no | yes | yes | no (RV in li) |
| S4b 3 sp | `> - item\n` B@`>    ` | no | yes | yes | — |
| S4c `>⇥` | `> - item\n` B@`>\t` | no | yes | yes | — |
| S4d `> ⇥` | `> - item\n` B@`> \t` | no | yes | yes | — |
| S5 quote level, blank | `> - item\n>\n` B@`> ` | no | yes | no (in quote) | no (RV in quote, not li) |
| S5b quote level, no blank | `> - item\n` B@`> ` | no | yes | no (in quote) | no |
| S6 plain list (control) | `- item\n` B@`  ` | **yes** (`cm-preview-code-block`) | yes | yes | **yes** (5/6 lines `HyperMD-codeblock`) |
| S6b plain list, tab | `- item\n` B@`\t` | **yes** | yes | yes | — |
| S7 callout + list (control) | `> [!note]\n> - item\n` B@`>   ` | **yes** (inside `cm-callout` widget) | yes | yes (in `.callout`) | **yes** (callout widget holds the `pre`) |
| S15 callout + list + blank | `> [!note]\n> - item\n>\n` B@`>   ` | **yes** | yes | yes | — |
| S8 plain quote, no list (control) | B@`> ` | **no** | yes | no (in quote) | **no** (`> ```js` is quote text) |
| S8b quote text then fence | `> quote\n` B@`> ` | no | yes | no | — |
| S9 nested item | `> - a\n>   - b\n` B@`>     ` | no | yes | yes | — |
| S10 numbered item | `> 1. item\n` B@`>    ` | no | yes | yes | — |
| S11 quote inside list | `- item\n` B@`  > ` | no | yes | yes (li > blockquote) | no |
| S12 nested quote | `> > - item\n` B@`> >   ` | no | yes | yes | — |
| S13 continuation text first | `> - item\n>   more\n` B@`>   ` | no | yes | yes | — |
| S14 `*` bullet | `> * item\n` B@`>   ` | no | yes | yes | — |
| S16 after the quote, blank | `> - item\n\n` B | **yes** | yes | no (outside quote) | — |
| S17 after the quote, no blank | `> - item\n` B | **yes** | yes | no (fence ends the quote) | — |

RV error cards: 0 in every shape. In every plain-quote shape, LP gives each line of the quote only `HyperMD-quote HyperMD-quote-1`. Even `> - item` gets no `HyperMD-list-line`, and the screenshot shows the literal "- item" (`sc711-r1-s1-insert-lp.png`).

## Step 3 — where Live Preview drawing comes from

- The drawing is Obsidian's own: `plugin.registerMarkdownCodeBlockProcessor(alias, …)` per alias, `src/framework/registerFrameworkElements.ts:120`. Obsidian's Live Preview decides whether a fence becomes a `cm-preview-code-block` widget (or is drawn inside a `cm-callout` widget through the Reading renderer). S6 and S7 show both paths.
- DSE's editor extensions draw no blocks: `lpHold.extension()` scroll hold (`:76`), `livePreviewReconcileExtension` an `EditorView.updateListener` that redraws reused callout widgets (`:98`, `src/framework/host/livePreviewReconcile.ts:23-27`), focus carry (`:100`), and state carry (`:102`). `main.ts:507` `createSccLinkCm6Extension` is for SCC links only.
- `src/framework/host/LivePreviewBlockHost.ts:1-24` is a stub whose constructor throws: "Live Preview is out of F1 scope … Do not implement against this file until the LP effort formally supersedes ADR 2024-08-18".
- So no existing plugin-side CM6 path can be taught this position. Drawing a fence inside a plain quote in Live Preview would mean writing a new CM6 block-widget decorator, with its own host, write path, adoption and focus handling, for a structure Obsidian's own parser does not see. That is a new effort, not part of SC-711.

## Step 4 — conclusion

- **No shape meets O2 (a)+(b)+(c).** Inside a plain quote, Live Preview draws no fence at any indentation, with or without a list, a blank line, tabs or nesting, and that includes ` ```js `. The S8 / S8-js controls show it is Obsidian's parser, not DSE's processor. The js fence there gets no code-block styling at all, so Obsidian never sees a fence and never calls a processor.
- **(a)+(b) only:**
  - S6: remove the quote. The block stays nested in the li, but the user's `> ` lines must be rewritten.
  - S7 / S15: turn the quote into a callout. The block stays nested in the li inside the callout, but a `[!note]` line has to be added to the user's quote.
  - S16 / S17: put the block after the quote at column 0. It leaves both the quote and the item. S17 written at the cursor splits the quote if more quoted lines follow.
- Each of these changes the user's text or where the block lives, so per O2 it goes to Scott as a choice. Any `planBlockInsert` variant would also need more than the cursor line. For example, telling a plain quote from a callout needs a scan up to the quote's first line for `[!type]`, which `blockContextOf(before)` does not have today.
- **Prior state:** the limit is already documented for users (`docs/writing-blocks.md:128`, which says use a callout or Reading view). Today's insert is the correct CommonMark shape and Reading view nests it correctly. The ticket's "list inside quote" framing is narrower than the real limit: a plain quote with no list behaves the same.
- **Info (not in scope):** `docs/writing-blocks.md:120` lists "A list inside a callout … in Reading view" as working. S7 / S15 also draw in Live Preview (measured). Whether that shape can SAVE in Live Preview was not probed.

## Evidence

All under `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc711-lp-quote-list-insert/evidence/`:
- `sc711-r1-s1-insert-lp.png`, `sc711-r1-s1-insert-rv.png`: today's insert. In LP the fence is quote text and "- item" is literal; RV draws the counter nested.
- `sc711-r1-s8-js-lp.png`: ` ```js ` in a plain quote, no list. LP shows it as quote text, so Obsidian itself does not draw the fence.
- `sc711-r1-s6-js-lp.png`: control, ` ```js ` in a plain list. LP draws a code block.
- `sc711-r1-s7-lp.png`: control, callout + list. LP draws the counter.
- `sc711-r1-s16-lp.png`: column-0 fence after the quote. LP draws the counter.
- `sc711-r1-probe-01.json` (step 1), `sc711-r1-probe-ds.json` (ds-ct shapes), `sc711-r1-probe-js.json` (js shapes): full LP line classes, widgets and RV skeletons.
- `sc711-r1-e2e-z1.log`, `sc711-r1-e2e-z3.log`, `sc711-r1-e2e-z4.log`: harness runs (`--only=`), all ok.
- `sc711-r1-zz-probe.e2e.ts.txt`: the probe spec (deleted from the worktree).
