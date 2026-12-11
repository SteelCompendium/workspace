# SC-419 R4 brief — independent adversarial review (two reviewers in parallel: R4-X and R4-Y)

You are an independent reviewer for SC-419 ("DSE 7.0.0 documentation"). You did not write any
of this. Your half is named in the message that launched you. Your final text goes to the
SC-419 ticket-owner, not a human. **Read-only: do not edit, commit, or push anything in the
worktree.** Probes go in your private scratch folder.

## 0. Context

- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
  — Scott's requirements and rulings, verbatim. This is what the docs must satisfy. In short
  (quoted): "Assume our audience is not super technical. Things like yaml are foreign to them
  and I want the docs to really help them. The goal is for the docs to be comprehensive, but
  not overwhelming." and "sc-419: lets go with your recommendations" (expanded in the ledger:
  Live Preview supported; deferred features unmentioned; the initiative-tracker page shape for
  every element; Reset turns clears Triggered; hero-suite is a tutorial).
- `.../sc419-r1-design.md` §3 (template) and §4 (style guide) — the bar the pages are held to.
- `.../sc419-r3-report.md` executive summary (what integration did).
- **Workers never call the tracker.**
- Worktree (dse): `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`,
  branch `sc419-dse-7-docs` (head sha: see the R3 report). Diff base: `origin/develop`.
  The main checkout's dse dirt (Scott's demo vault) is expected; ignore it.

## 1. What to do — EXECUTE AND PROBE, don't just read

**Facts.** For every page in your half: check each behaviour claim, field, default, alias,
button/menu label and keyboard shortcut against `src/` (read the code; run it where cheap). A
claim the code doesn't support is a finding. Also find facts the old page had (`git show
origin/develop:docs/<page>`) that the new docs dropped with no destination — a finding.

**Examples.** Every complete `ds-*` example and every "Inside the block" fragment must work.
The branch adds `test/unit/docs/docsExamples.test.ts`; run it
(`devbox run -c <worktree> -- npx jest test/unit/docs > <scratch>/x.log 2>&1`) and PROBE that
it is not vacuous: copy the worktree's docs into scratch is not possible for the test — instead
make a throwaway `git worktree add <scratch>/probe-wt sc419-dse-7-docs` (absolute path), break
one example there (wrong key indentation, a misspelled required field), run the test there
(it needs `node_modules`: symlink the main worktree's `node_modules` into the probe worktree
by absolute path), and confirm it FAILS; then `git worktree remove` it. Check fragments the
test can't see (fragments are not complete blocks) by hand against the parser/schema.

**The reader.** Read each page as someone who uses Obsidian but has never written code or YAML.
Findings: jargon with no explanation or glossary link; a wall of text where steps, a table, an
example or an image would serve; a "Set it up" section that assumes YAML knowledge without the
tip box or yaml-basics link; colour used as the only identifier (Scott is colorblind); headings
that aren't tasks or nouns a reader would search for; pages that fight the exemplar's shape
without reason.

**Policy.** Nothing about deferred features (sidebar, "send to sidebar", encounter builder,
project/party trackers, conditions/resource/surges/tokens hero blocks, `ds-roll`) anywhere in
docs or README. No ticket IDs or internal names in user docs.

**Rendered site.** Build it with
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r1-k7q2/venv/bin/mkdocs build -f <worktree>/mkdocs.yml -d <scratch>/site`
(never into the repo); check the warnings; serve it (`python3 -m http.server`, stop by PID)
and screenshot 2–3 of your pages with `visual-harness/shoot-url.mjs` (through
`devbox run -c <worktree> -- node …`) to check that annotations, tabs, admonitions, keys and
images actually render. View the images referenced by your pages (Read the PNGs in
`docs/Media`): does each show what its caption/alt text says? Stale UI text? Error cards?

## 2. The two halves

- **R4-X** (element pages): `initiative-tracker.md`, `negotiation-tracker.md`,
  `gm-trackers.md` (montage), `stamina-bar.md`, `statblock.md`, `Features.md`,
  `featureblock.md`, `horizontal-rule.md`, `compendium-reference.md`,
  `characteristics-element.md`, `skills-element.md`, `values-row-element.md`, `counter.md`.
  Plus: the docs-examples test probe above.
- **R4-Y** (everything else): `index.md`, `README.md`, `getting-started.md`, `yaml-basics.md`,
  `glossary.md`, `writing-blocks.md`, `common-element-fields.md`, `running-an-encounter.md`,
  `hero-suite.md`, `customizing-a-monster.md`, `rolling.md`, `canvas-character-sheet.md`,
  `styling-statblocks.md`, `compendium-sync.md`, `compendium-links.md`,
  `reference-vs-snapshot.md`, `settings.md`, `advanced-usage.md`, `known-limitations.md`,
  `troubleshooting.md`, `migrating-to-7.md`. Plus: `mkdocs.yml` (nav covers every page;
  removed assets really unused), the `.github/workflows/ci.yml` pin, the `CHANGELOG.md` entry,
  new `visual-harness/docs-manifest.mjs` entries (obey `docs-deferred-guard.cjs`; no deferred
  element), orphan/missing images. **Also review the non-docs code diff**
  (`git diff origin/develop..HEAD -- visual-harness test`): `entry.ts` (#mount max-width lift
  for width > 760 — could it move any frozen shot or parity capture? a separate gate worker is
  running shots/freeze/parity, so reason about it, don't run them), `obsidian-camera.mjs`
  (Live Preview note mode, unthemed option), `docs-shots.mjs`, `docs-deferred-guard.cjs` +
  its test (did the guard get weaker anywhere?), and `test/unit/docs/docsExamples.test.ts`
  (correct alias discovery, parse path = the plugin's real one, no silent skips). And try the **Getting started** page as a literal
  walkthrough: can a non-coder get from nothing to a working block following only it?

## 3. Footguns

- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r4-<x|y>-<random>/`,
  unique names. `git -C <abs path>` for every git command. `devbox run -c <abs dir> -- …`,
  never `cd` in a compound command; devbox eats `$?` — read each tool's own summary line.
- Blocking foreground calls only; redirect long output to a file; no background waits, no
  Monitor. Kill only PIDs you started; never `pkill` by pattern. No `rm` with a variable path,
  no glob `rm`; never `rm -rf` under `.superpowers/` or shared `/tmp` globs.
- If the report-file write is blocked, return the report inline.
- You cannot `SendMessage` me; if you need input, end with `STATUS: NEEDS_CONTEXT`. If you
  ever message anyway, the first word must be `SC-419:`.

## 4. Report and return contract

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r4-<x|y>-review.md`,
opening with a ≤10-line executive summary (verdict: LAND-READY / FIX-REQUIRED; counts by
severity). Findings by severity — **HIGH** (wrong fact a user would act on, broken example,
deferred-feature leak, broken page/build), **MEDIUM** (dropped fact, confusing for a non-coder,
missing image where the page leans on one, colour-only identifier), **LOW** (wording, minor
style) — each with `file:line`, what's wrong, the evidence (src file:line or probe output),
and the exact prescribed fix (replacement text where it's prose).

Final text (raw facts): verdict; finding counts; the HIGH and MEDIUM findings one line each
with file:line; report path; absolute paths of every screenshot/log you produced.
