# SC-419 R2 brief — page rewrites, four parallel lanes (A1, A2, B, C)

You are ONE lane implementer for SC-419 ("DSE 7.0.0 documentation"). Your lane letter is in
the message that launched you. Your final text goes to the SC-419 ticket-owner, not a human.
These docs are on the critical path for the 7.0.0 release.

## 0. Context loading (do this first)

1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
   — Scott's requirements and his 2026-12-10 ruling, verbatim. Binding. Re-read it before you
   write.
2. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r1-design.md`
   — read §2 (IA + nav), §3 (element page template), §4 (style guide — binding), §5 (mkdocs
   features available), §6 (media use map + gap list), and the §1b row of every page in your
   lane.
3. The **exemplar**: `docs/initiative-tracker.md` in your lane worktree. Scott approved its
   shape for every element page ("lets go with your recommendations", 2026-12-10). Match its
   structure, tone, heading style, YAML tip box, annotation style (`# (1)!`), field-table
   format, and its closing "What works and what doesn't yet" section. Copy its YAML tip box
   verbatim onto every element page you write.
4. `draw-steel-elements/AGENTS.md` (in your lane worktree).

**Workers never call the tracker** (Linear) — not to read, not to post.

## 1. Where you work

- Your lane worktree is `/home/scott/code/steelCompendium/worktrees/sc419-lane-<lane>` (a
  git worktree of the dse repo, branch `sc419-lane-<lane>`, cut at `15afbf93` = SC-419 branch
  rebased on dse develop `545a4804`). It is a plain dse checkout: `docs/`, `src/`, `mkdocs.yml`
  are at its top level.
- **Verify the path before every write. Edit ONLY files your lane owns (§3).** Never write
  under `/home/scott/code/steelCompendium/workspace/` except your report in the ledger dir.
  Never edit the other lane worktrees or `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs`.
- Three other lanes run at the same time on other pages. Disjoint file ownership is what keeps
  the merge clean — do not "helpfully" fix a file outside your lane; list it under Follow-ups.

## 2. Rules for every page (Scott's ruling, quoted from the ledger)

> sc-419: lets go with your recommendations

which the ledger expands as:

- **Q1 Live Preview:** docs SAY Live Preview works ("drawn when the cursor is outside the
  block"); keep teaching Reading view as "the view where it always draws"; list the few Live
  Preview gaps. Replace every "Reading mode only" claim on your pages.
- **Q2 Deferred features:** keep them UNMENTIONED (no sidebar / "Send block to sidebar" /
  sidebar leaf, no encounter builder, project tracker, party tracker, hero trackers
  (conditions/resource/surges/tokens blocks), no `ds-roll` block). Apply the
  what-doesn't-work-yet rule to limits of SHIPPED features: every element page ends with
  "What works and what doesn't yet".
- **Q3 Template:** the exemplar is THE shape. Content tabs only for true either/or
  alternatives.
- **Q4:** "Reset turns" clears Triggered too (plugin behaviour stands; docs follow it).
- **Q5:** `hero-suite.md` becomes a real short tutorial (lane A2).

Plus:

- **Never document what the code doesn't do.** Every behaviour, field, default, alias and
  button label you write must be checked against `src/` (read-only). If you can't verify a
  fact, leave it out and list it in your report. Ticket IDs and internal names stay out of
  user docs.
- **Do not drop facts.** Everything true on a page you rewrite must survive — on that page or
  on its named destination page (§3 says where). In your report, list every fact you moved
  (to which page) or cut (why).
- **Every complete `ds-*` example must parse and render as written.** Check it against the
  element's parser/schema in `src/elements/<id>/`. Fragments labelled `title="Inside the block"`
  must be valid YAML that would work once placed in the block.
- **Colour never carries meaning** (Scott is colorblind): name controls by label, icon shape,
  position. Never "the red/green/blue X".
- **Images: existing `docs/Media` files only.** Do not run `docs-shots` and do not edit
  `visual-harness/docs-manifest.mjs`. Where a page needs a new image or GIF, put a marker at
  the exact spot:
  `<!-- SC419-MEDIA: <proposed-file-name> | <what it shows, no colour words> | <route from design §6: kind/source/body> -->`
  The integration round captures them all. Do not reference a Media file that doesn't exist.
- **Links:** link to pages by their file name (e.g. `[YAML in 5 minutes](yaml-basics.md)`).
  You MAY link to a page another lane is creating (§3 lists them); that link warns in your
  build and resolves after the merge. List those links in your report.
- **Do not edit `mkdocs.yml`, `docs-manifest.mjs`, `CHANGELOG.md`, `docs/initiative-tracker.md`,
  `docs/yaml-basics.md` (except lane A1), or `src/`.** If your new page needs a nav entry, give
  the exact nav line in your report.
- Avoid `[[...]]` in prose/code (roamlinks warns); use HTML entities inside `<code>` as the
  exemplar does.
- Keyboard keys via `++ctrl+e++` (`pymdownx.keys`).

## 3. Lanes — file ownership and task

Pages created by a lane (others may link to them): A1 → `glossary.md`, `yaml-basics.md` (real);
B → `compendium-reference.md`, `rolling.md`; C → `compendium-links.md`,
`reference-vs-snapshot.md`. Integration round (later) → `known-limitations.md`,
`troubleshooting.md`.

### Lane A1 — Foundations
Owns: `docs/yaml-basics.md` (replace the placeholder with the real page), `docs/glossary.md`
(new), `docs/getting-started.md`, `docs/writing-blocks.md`, `docs/index.md`,
`docs/common-element-fields.md`, `docs/migrating-to-7.md`, `README.md`.
- `yaml-basics.md`: "YAML in 5 minutes" for someone who has never seen YAML — key: value,
  lists, indentation, quotes and when you need them, multi-line text if any element uses it,
  the common mistakes and what the plugin shows for each (verify the real error card text in
  `src/`; MEDIA markers for the error-card PNGs). Use real DSE examples.
- `glossary.md`: block, fence/codeblock, alias (block name), Reading view, Live Preview,
  Editing/Source view, compendium, compendium code (SCC), vault, Director, etc. One or two
  plain sentences each.
- `getting-started.md`: Live Preview per Q1; fix "click the circle" (heroes use the portrait)
  and Malice "arrows" (it's − / +). Verify against src.
- `writing-blocks.md`: **keep SC-707's new content** (develop commits b8eb0aaa/545a4804 edited
  it — read `git -C <lane> log -3 -p -- docs/writing-blocks.md`); remove the deferred
  "Send block to sidebar" text; be the one home for `/ds`, Insert commands, autocomplete,
  callouts/lists. Note: the initiative tracker has no field suggestions (SC-707 is Backlog;
  say it plainly as a limit, no ticket id).
- `index.md`: landing page — "what do you want to do?" cards (Material grid cards via
  `md_in_html` if enabled in §5, else a plain list) + element catalog with aliases
  (`ds-negotiation-tracker`, `ds-value-row` were undocumented — verify every alias against
  each `src/elements/*/definition.ts`).
- `README.md`: sync the catalog and the Live Preview claim; keep it short, point at the site.
- `common-element-fields.md`: the element menu and collapsing; MEDIA markers for collapsed
  one-line PNGs replacing any ASCII art.
- `migrating-to-7.md`: fix the broken `../CHANGELOG.md` link (point at the GitHub file URL
  instead) and any "Reading mode only" claim; otherwise light touch.

### Lane A2 — Running the game
Owns: `docs/negotiation-tracker.md`, `docs/gm-trackers.md` (Montage Test tracker — full
rewrite to the template with field tables), `docs/stamina-bar.md`,
`docs/running-an-encounter.md`, `docs/hero-suite.md`.
- `running-an-encounter.md`: fix "Triggered clears per round, the rest per turn" (wrong: Reset
  turns and Advance round both clear all four turn marks — verify `clearTurnState` in src);
  "click the circle" → portrait for heroes; Malice − / +. Link to `initiative-tracker.md` for
  detail rather than repeating it.
- `stamina-bar.md`: remove "sidebar leaf" text.
- `negotiation-tracker.md`: remove "at sidebar width" text; document the `ds-negotiation-tracker`
  alias if src confirms it.
- `hero-suite.md`: real short tutorial "Track your hero" — build a hero session note step by
  step with a Stamina bar, a Counter and Characteristics (link their element pages; lane C
  owns those pages, just link). Title it "Track your hero".
- The initiative-tracker GIF/PNG gaps in design §6 belong to the integration round, not you.

### Lane B — Monsters and abilities
Owns: `docs/statblock.md`, `docs/Features.md`, `docs/featureblock.md`,
`docs/horizontal-rule.md`, `docs/customizing-a-monster.md`, `docs/compendium-reference.md`
(new), `docs/rolling.md` (new).
- `statblock.md`, `Features.md`, `featureblock.md`: their YAML examples are golden inputs for
  `test/unit/model/sdk-boundary.test.ts` (by comment). Keep the existing complete examples
  semantically identical; you may add new fragment examples around them.
- `compendium-reference.md`: the `ds-scc` element page, built from the `ds-scc` content in
  `docs/compendium-sync.md` (lane C owns that file and will remove the content and link to
  yours — copy, don't edit compendium-sync). Include the not-installed card and prose cards
  (SC-391 landed: skill, skill group, monster-group lore, saint, god, chapter, project,
  movement, negotiation entries render as prose cards).
- `rolling.md`: "Roll dice on ability cards" guide — the one home for rolling, built from the
  rolling content in `Features.md`, `settings.md` and `advanced-usage.md` (lane C owns the
  last two and will replace their rolling text with a link to yours — copy from them, don't
  edit them). Must NOT mention the deferred `ds-roll` block.

### Lane C — Character sheet, compendium, settings
Owns: `docs/characteristics-element.md`, `docs/skills-element.md`, `docs/values-row-element.md`,
`docs/counter.md`, `docs/canvas-character-sheet.md`, `docs/compendium-sync.md`,
`docs/compendium-links.md` (new), `docs/reference-vs-snapshot.md` (new), `docs/settings.md`,
`docs/styling-statblocks.md`, `docs/advanced-usage.md`.
- `compendium-sync.md`: sync + snapshot only. Move inline `scc.v1:` links to
  `compendium-links.md`; replace the `ds-scc` section with a short pointer to
  `compendium-reference.md` (lane B writes that page). **Keep SC-707's develop edits** to this
  file (`git -C <lane> log -3 -p -- docs/compendium-sync.md`).
- `reference-vs-snapshot.md`: the ONE home for "reference or copy?" (today explained on 4
  pages — find them: `grep -il snapshot docs/*.md`); your pages link to it. Pages in other
  lanes that also explain it: list them in your report; don't edit them.
- `advanced-usage.md`: the ONE home for per-block `prefs:`; print and narrow panes. Replace its
  rolling text with a link to `rolling.md`.
- `settings.md`: replace rolling detail with a link to `rolling.md`.
- `skills-element.md`: remove "sidebar leaf" text.
- `values-row-element.md`: document `ds-value-row` alias if src confirms it.
- `counter.md`: keep SC-672's facts (empty block = counter at 0, first + fills it, key: value
  lines, name not required).
- Note `docs/compendium-migration-map.md` is generated/tested — do not touch it.

## 4. Gates for your lane

- **mkdocs build**: reuse the existing venv (read-only use):
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r1-k7q2/venv/bin/mkdocs build -f <lane>/mkdocs.yml -d <your scratch>/site > <your scratch>/mkdocs.log 2>&1`
  (never build into the repo). First build BEFORE your edits to record your lane's starting
  WARNING count; then after. Every new WARNING must be either (a) a link to a page another lane
  creates (§3) or (b) "page not in nav" for a new page you created. Report both counts and list
  every new warning line.
- **Deferred-word check**: `grep -n -i -E "sidebar|ds-roll|ds-encounter|ds-party|ds-project|ds-conditions|ds-resource|ds-surges|ds-tokens|encounter builder" <your owned files>` — must be empty
  (unless the word is something unrelated that shipped; justify each hit).
- **Colour-word check**: `grep -n -i -E "\b(red|green|blue|purple|teal|orange|yellow|amber)\b" <your owned files>` — every hit justified (a swatch's own label is fine).
- No jest needed in your lane (no src/test change); the integration round runs the full battery.
- **Commit** on your lane branch after each page (`docs(SC-419): <page> ...`). No co-author
  trailers, no AI attribution. Do not push. Do not merge or rebase onto other lanes.

## 5. Footguns

- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r2-<lane>-<random suffix>/`;
  unique names for everything. Never a generic name in the shared scratchpad.
- `git -C <absolute path>` for every git command; never `cd X; git …`.
- Use the Write/Edit tools for files, not heredocs. No `rm` with a shell-variable path, no glob
  `rm`, never `rm -rf` under `.superpowers/` or `/tmp` anything you didn't create.
- Never `pkill`/`killall` by pattern.
- Run commands as blocking foreground calls; redirect long output to a file. No
  `run_in_background`, no Monitor.
- If the report-file write is blocked, return the report inline.
- You cannot `SendMessage` me (a depth-2 agent can't reach its parent; `to: 'main'` reaches the
  dispatcher). If you need input, end with `STATUS: NEEDS_CONTEXT` and the question. If you
  ever message anyway, the first word must be `SC-419:`.

## 6. Report and return contract

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r2-<lane>-report.md`,
opening with a ≤10-line executive summary. Then: pages done; facts moved/cut (with
destination); facts you could not verify (left out); every SC419-MEDIA marker (file:line +
the marker text); nav lines for new pages; links to other lanes' pages; mkdocs warning counts
before/after + new warning lines; deferred-word and colour-word check results.

Final text (raw facts, no prose): `STATUS: DONE | NEEDS_CONTEXT | BLOCKED`; lane branch head
sha and commit list; mkdocs warnings before/after; report path; `Drive-by fixes:` (made, in
your own files only) and `Follow-ups:` (not made — anything in another lane's file or outside
docs).
