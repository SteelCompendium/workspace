# SC-419 R4-Y scoped re-review: delta d5901ce8..cabac792 (R4-Y findings only)

**Executive summary**

1. Verdict: **APPROVED**. H1, M1-M8, L1-L8, L10, L11 and L12 are each fixed as prescribed, and the changed lines check out against src. The changed lines introduce no error.
2. H1 re-probe: the initiative tracker parsed at `cabac792` with a stub reference service (it resolves only an `scc:`/`scc.vN:`-prefixed code and fails a bare path, as the real chain does: `SccRefProvider.ts:6,20-21` and `resolveRefs.ts`). `statblock: scc.v1:<goblin-runner>` resolves (name Goblin Runner, max 4, via `refs.resolve`). `statblock: scc:<code>` (what the Ctrl/Cmd pick copies) resolves the same way. The bare code still errors (`Failed to resolve creature statblock reference …`, via `resolveBarePath`). The docs now say exactly this.
3. `mkdocs build --strict` on `cabac792` passes with 0 warnings and 0 anchor INFO lines. That covers the new `compendium-reference.md#when-you-see-a-message-instead-of-a-card` link and the README → `compendium-links.md` link.
4. `docsExamples.test.ts`: 26/26 pass (25 + README.md). The README change is correct: README is read from the repo root, no page is skipped, and README's `ds-hr`/`ds-scc` blocks parse. The `hero-suite.md` fences, now `ds-char`/`ds-stam`/`ds-ct`, still parse because they are registered first aliases.
5. One optional LOW nit (not blocking): the `mkdocs.yml:17-18` comment now reads "CI pins mkdocs-material 9.8.2, so the CI `pip install` list … is unchanged". The pin did change that line. Suggest: "(no new pip package; CI pins mkdocs-material 9.8.2)".
6. Read-only: the worktree was clean before and after, and HEAD is still `cabac792`. The scratch probe worktree is removed. I ran no lifecycle, e2e or shots, and did not touch demo-vault.

## Per finding

| Finding | Status | Check |
|---|---|---|
| H1 | fixed | `running-an-encounter.md:48-53`: copy the line, delete the block, paste after `statblock: scc.v1:`; the Ctrl/Cmd pick copies with `scc:`. `troubleshooting.md:63` says a code must start with `scc.v1:` (or `scc:`) and gives the Ctrl/Cmd route. The re-probe confirms both prefixes work and the bare code fails. Grep finds no "copy the code out" left. |
| M1 | fixed | `README.md:139-142`: the list-item limit applies in both views (`ReadingModeBlockHost.ts` `notifyUnsavableWrite`). |
| M2 | fixed | `yaml-basics.md:180-185` (both parse messages match the R4 probe output verbatim) and `troubleshooting.md:58,61` (parse wording; "in a one-line block"). |
| M3 | fixed | Skills exception at `yaml-basics.md:261-262` and `troubleshooting.md:74-75`. |
| M4 | fixed | `getting-started.md:37-48`: Source mode / Reading view / Live Preview, each with its own sentence. The code button matches the image alt text. |
| M5 | fixed | `getting-started.md:95-96`: "An ability card, for example, looks like this:". |
| M6 | fixed | `hero-suite.md`: fences `ds-char`/`ds-stam`/`ds-ct` (= `aliases[0]` in each definition.ts); each step says "Replace the lines **between** the two backtick lines". |
| M7 | fixed | `common-element-fields.md:86-90`: Field / What it is / Needed? / Example. Defaults are correct (`collapsibleDefault` true, collapsed false). |
| M8 | fixed | `compendium-sync.md:76`: "**Sync** is also in the command palette …, next to the migration command". It matches `main.ts:605-623`. |
| L1 | fixed | `yaml-basics.md:154-157`: "Most error cards…", plus the `ds-scc` plain-message exception, with a working anchor. |
| L2 | fixed | `running-an-encounter.md:133-135` matches `EncounterData.ts:628-677` (round undefined → 1, `malice.value = 0`, log cleared, `round_gain` kept, actions cleared, confirm modal). |
| L3 | fixed | `rolling.md:100-103,156-158`: the fixed order Might → Presence and the `Agility or Might` → Might example match `parse.ts`. |
| L4 | fixed | `settings.md:158-159`. |
| L5 | fixed | `README.md:144` → `./docs/compendium-links.md`. |
| L6 | fixed | Table now reads "KIT: Panther", matching the prose and the `RefUnwrapView` summary; the "before this feature existed" sentence is reworded. |
| L7 | fixed | `common-element-fields.md:99`: `# …the rest of the statblock…` (a YAML comment, so it no longer ends the document). |
| L8 | fixed, nit | See summary item 5. |
| L10 | fixed | `writing-blocks.md:90`: "on a line inside a callout" (`schemaSuggest.ts:37-38`). |
| L11 | fixed | README added to `docsExamples.test.ts:120-129`. |
| L12 | fixed | Full command names in `customizing-a-monster.md:12-15`, `reference-vs-snapshot.md:6` and `writing-blocks.md:132`. Grep finds no "Insert compendium" short form left in docs or README. |

Optional, outside the delta and not a regression: `troubleshooting.md:63`'s row label reads "Failed to resolve **hero** statblock reference …". A creature's error says "creature statblock reference" (`resolveRefs.ts`). Writing "Failed to resolve hero (or creature) statblock reference …" would match both.

## Artifacts
- H1 re-probe output: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r4-y-m3p8/reprobe-out.txt`
- Logs: `…/sc419-r4-y-m3p8/mkdocs2.log` (strict build), `…/docsExamples-f.log` (26/26), `…/reprobe3.log`
