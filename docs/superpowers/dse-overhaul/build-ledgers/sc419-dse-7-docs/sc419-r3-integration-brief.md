# SC-419 R3 brief — integration: merge the four lanes, help pages, media, cleanup, full battery

You are the R3 integration implementer for SC-419 ("DSE 7.0.0 documentation"). Your final text
goes to the SC-419 ticket-owner, not a human. These docs are on the 7.0.0 release's critical
path.

## 0. Context loading

1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
   (Scott's rulings verbatim + owner rulings + round log — binding; note the 2026-12-10
   CORRECTION about SC-707).
2. `.../sc419-r1-design.md` §§2–6 (IA/nav, template, style guide — binding, mkdocs features,
   media gap list with manifest routes).
3. The four lane reports: `.../sc419-r2-a1-report.md`, `sc419-r2-a2-report.md`,
   `sc419-r2-b-report.md`, `sc419-r2-c-report.md` (executive summaries, then their MEDIA
   marker lists, nav lines, cross-lane links, follow-ups).
4. Owner's rulings on lane follow-ups: the section `## R2 follow-up rulings` in decisions.md
   (if present). Do ONLY what those rulings fold in; do not expand scope.
5. `draw-steel-elements/AGENTS.md`; `visual-harness/README.md` (docs-shots section);
   `visual-harness/docs-manifest.mjs`; the `dse-verify` skill at
   `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (battery
   order, command shapes, CURRENT numbers).

**Workers never call the tracker.**

## 1. Where you work

- Integration worktree (dse submodule):
  `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`, branch
  `sc419-dse-7-docs`, head `15afbf93` (on dse develop `545a4804`). First:
  `git -C <that path> fetch origin` and check `origin/develop`; if it moved past `545a4804`,
  rebase onto it after the merges and report the new base.
- Lane branches live in the SAME repo (they are git worktrees of it): `sc419-lane-a1`,
  `sc419-lane-a2`, `sc419-lane-b`, `sc419-lane-c`, at
  `/home/scott/code/steelCompendium/worktrees/sc419-lane-{a1,a2,b,c}`.
- Workspace-level files (if any) live in YOUR worktree's superproject
  `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/` — never under
  `/home/scott/code/steelCompendium/workspace/` (except your report in the ledger dir). The
  main checkout's dse dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json` /
  `demo-vault/*.md`) is Scott's live vault — expected, leave it.

## 2. Tasks, in order — commit after each step (`docs(SC-419): …`; no co-author/AI trailers; do not push)

1. **Merge** the four lane branches into `sc419-dse-7-docs` (`git -C … merge --no-ff sc419-lane-a1`,
   then a2, b, c). File ownership was disjoint, so conflicts should be zero; if one appears,
   stop and report it (`STATUS: NEEDS_CONTEXT`) rather than guessing.
   Then remove the lane worktrees: `git -C <integration path> worktree remove /home/scott/code/steelCompendium/worktrees/sc419-lane-a1`
   (and a2, b, c — literal paths; they must be clean) and delete the merged lane branches
   with `git branch -d`.
2. **Nav**: make `mkdocs.yml`'s `nav:` the full design §2 tree, with every page the lanes created
   (their reported nav lines) plus `known-limitations.md` and `troubleshooting.md`. Remove the
   "placeholder" marking from `yaml-basics.md` if lane A1 left any.
3. **Fix the exemplar**: `docs/initiative-tracker.md` lines ~673–674 say "No autocomplete
   inside this block" — WRONG since SC-707 (landed in 545a4804): the initiative tracker now
   suggests its fields, including those inside each hero and creature. Remove that limit and,
   in "Set up an encounter", say once that typing suggests fields (link
   `writing-blocks.md`'s autocomplete section). Also link the new pages the lanes created where
   the exemplar mentions their topic (glossary, reference-vs-snapshot, compendium-reference).
4. **`known-limitations.md`** ("What works and what doesn't yet"): collect every element page's
   "What works and what doesn't yet" section into one page, grouped by element, each item
   linking back to its page section. Plain language. Per Scott's ruling (ledger Q2) it does NOT
   mention deferred features.
5. **`troubleshooting.md`** ("Something isn't working"): grey code instead of a card (wrong
   view, missing plugin, typo in block name), error cards (bad indentation, unknown reference,
   missing field — verify each error text against `src/`), YAML mistakes (link `yaml-basics.md`),
   compendium not synced, Canvas is read-only. Task-shaped headings ("My block shows as plain
   code").
6. **Docs-examples test** (new, permanent): `test/unit/docs/docsExamples.test.ts` that reads
   every `docs/*.md` (excluding `docs/superpowers/` and `compendium-migration-map.md`), extracts
   every complete fenced block whose info string is a registered `ds-*` alias (including those
   nested inside a 4-backtick ```` ```` ```` wrapper), and runs it through that element's real
   parse path (registry lookup by alias → the definition's `parse`/schema validation), asserting
   no error. Deliberate-error examples (yaml-basics, troubleshooting) opt out with an HTML
   comment immediately before the fence: `<!-- docs-example: expect-error -->` — and for those,
   assert that it DOES error. Look at how existing tests import the registry/definitions
   (`test/dom/visual-harness/fixtures.test.ts` validity-gates `example.yaml` bodies — reuse its
   approach). Every failing example is a docs bug: fix the docs, not the test. Report the count of
   examples checked per page.
7. **mkdocs asset cleanup** (owner-folded follow-ups): remove the dead `extra_css`
   `stylesheets/extra.css` and `extra_javascript` `javascripts/mathjax.js`,
   `javascripts/tablesort.js` entries — but FIRST check whether the MathJax / tablesort CDN
   scripts are used by any page (`arithmatex` math, sortable tables); if nothing uses them,
   remove those CDN entries and the `pymdownx.arithmatex` extension too; if something does,
   keep them and add the missing local file. Pin the mermaid unpkg URL to an exact version (one
   that's at least two weeks old, e.g. `mermaid@10.9.1`) or remove it if no page has a mermaid
   fence. In `.github/workflows/ci.yml` pin `mkdocs-material` to the version in the venv
   (`pip show mkdocs-material` in the venv below; R1 saw 9.8.2) — change nothing else in CI.
8. **Media**: for every `<!-- SC419-MEDIA: … -->` marker in docs (grep them), add a
   `visual-harness/docs-manifest.mjs` entry using the route in the marker / design §6, replace
   the marker with the image (alt text describes what it shows, no colour words), and capture.
   Routes marked ⚙ in design §6 need a camera change — if one costs more than a small,
   contained change to `docs-manifest.mjs`/`obsidian-camera.mjs`/`docs-gif.mjs`, skip it: leave
   the marker OUT, keep the prose working without the image, and list it in Follow-ups.
   Then run the FULL `npm run docs-shots` (regenerates every docs image, incl. the stale
   `initiative-tracker-stamina-modal.png`). `docs-deferred-guard.cjs` refuses deferred
   elements — never work around it. Every image referenced in docs must exist; every
   `docs/Media` file must be referenced (report orphans).
   Then EYEBALL every new or changed image yourself (Read the PNG; for GIFs, check the frame
   count and view a mid frame if your tooling can) — wrong content, a blank frame, a modal
   missing, an error card where a card should be → fix before reporting.
9. **CHANGELOG**: add one bullet near the top of the `## 7.0.0 (unreleased…)` list in
   `CHANGELOG.md`, in the file's existing style (bold one-line claim + 1–2 plain lines), tag
   `[FEATURE]`: the docs site is rewritten for people who have never written YAML — a YAML in 5
   minutes page, a glossary, a page per element that shows how to use it at the table first and
   then how to set it up, troubleshooting and a known-limitations page. `(SC-419)`.
10. **Whole-site checks**:
    - `mkdocs build` with the venv
      `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r1-k7q2/venv/bin/mkdocs`
      (`-f <integration>/mkdocs.yml -d <your scratch>/site`, never into the repo). Develop's
      baseline was 8 WARNINGs at 44bab481 — measure develop `545a4804` yourself first (a
      `git worktree add` of `origin/develop` into your scratch, removed after with
      `git worktree remove`). **Target: 0 new warnings; list any remaining warning and why.**
    - Also run `mkdocs build --strict` and report whether it passes (informational).
    - Every internal link resolves (mkdocs reports them); no page outside `nav:` except
      `superpowers/` (excluded) — report any "not included in nav" INFO lines.
    - `grep -rn -i -E "sidebar|ds-roll|ds-encounter|ds-party|ds-project|ds-conditions|ds-resource|ds-surges|ds-tokens|encounter builder|reading mode only" docs/*.md README.md`
      → every hit justified or fixed.
    - Colour words: `grep -rn -i -E "\b(red|green|blue|purple|teal|orange|yellow|amber)\b" docs/*.md README.md`
      → every hit justified (a swatch's own label is fine).
11. **Page shots for the owner**: serve your built site (`python3 -m http.server` on a free port
    from `<scratch>/site`, background is fine — you start and stop it by PID) and capture with
    `visual-harness/shoot-url.mjs` (through `devbox run -c <integration path> -- node …`), 1440
    wide, top-of-page (1000 tall) PNGs of: `index`, `yaml-basics`, `getting-started`,
    `gm-trackers` (montage), `statblock`, `hero-suite`, `troubleshooting`; plus one full-length
    PNG of `yaml-basics`. Names `sc419-r3-<page>-top.png`. Stop the server by PID.
12. **Battery** (dse-verify; the branch now changes a test and the harness manifest, so the
    full battery applies). Run each as ONE blocking foreground call, output to a file:
    tsc (incl. `tsc -p e2e`), lint, jest, lifecycle (`npm run obsidian-lifecycle`), e2e
    (`npm run e2e`). Shots/freeze/parity: no CSS or `src/` change → not required; state that.
    Expected (dispatcher's baselines at develop 545a4804): **jest 15101 passed / 2 skipped**
    (+ your new docs-examples tests), **lifecycle 64/64**, **e2e
    `OBSIDIAN-E2E done: 949/969 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs`**.
    If `node_modules` is missing or `package.json` changed since it was installed, `npm ci`
    first. Read the exact command shapes and the 10-minute-timeout splitting from dse-verify.

## 3. Footguns (each has cost real time)

- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r3-<random suffix>/`;
  unique names for every script and log. Never a generic name in the shared scratchpad.
- `git -C <absolute path>` for every git command; never `cd X; git …`.
- Devbox: `devbox run -c <abs dir> -- <cmd>`; never `cd` inside a compound command. Devbox eats
  `$?`: record exit codes from a script FILE run via `devbox run -c <dir> -- bash <script>`, and
  read each gate's own summary line. Never pipe a gate into `tail`.
- Run each gate as ONE blocking foreground call (split lifecycle / e2e / docs-shots into
  separate calls to stay under the 10-minute tool timeout; if one can't fit, run it in the
  background and POLL its own log / exit-code file yourself — never wait for a notification,
  it never comes). No Monitor.
- Never `pkill`/`killall` by pattern. Kill only a PID you started, after checking
  `readlink /proc/<pid>/cwd` is inside your worktree or scratch.
- No `rm` with a shell-variable path, no glob `rm`; never `rm -rf` under `.superpowers/` or a
  shared `/tmp` glob (e.g. `/tmp/dse-obsidian-lifecycle-*`). Delete only literal paths you
  created.
- Use the Write/Edit tools for files, not heredocs.
- Never key a wait on a scratch filename/contents someone else could have written.
- `docs-shots` starts its own Xvfb; it does not need Scott's display.
- If the report-file write is blocked, return the report inline.
- You cannot `SendMessage` me (a depth-2 agent can't reach its parent; `to: 'main'` reaches the
  dispatcher). If you need input, end with `STATUS: NEEDS_CONTEXT` and the question. If you
  ever message anyway, the first word must be `SC-419:`.

## 4. Report and return contract

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r3-report.md`,
opening with a ≤10-line executive summary. Then: merge result; nav; docs-examples test (count
per page, which examples you fixed and how); asset cleanup decisions; media table (marker →
manifest entry → file → eyeballed OK / skipped + why); orphans; mkdocs warnings (develop vs
branch, every remaining line); deferred/colour grep results; battery numbers vs expected.

Final text (raw facts, no prose): `STATUS: DONE | NEEDS_CONTEXT | BLOCKED`; branch head sha +
commit list; mkdocs warnings develop vs branch, `--strict` pass/fail; each gate's summary line;
absolute paths of the report, every PNG you made for the owner, and every gate log;
`Drive-by fixes:` and `Follow-ups:`.
