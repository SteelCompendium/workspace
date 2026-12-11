# SC-419 R3 integration report

**Executive summary**

1. Four lanes merged (zero conflicts), lane worktrees and branches removed, then rebased onto dse develop `1c7e9c73` (SC-694) with `--rebase-merges`. One conflict (`docs/compendium-sync.md`, lane C's rewrite vs SC-694's new bullet): kept lane C's structure, carried the SC-694 facts into it. Head `d5901ce8`, 67 commits above develop, nothing pushed.
2. Nav is the full design section 2 tree (35 pages in 10 groups). New pages: `known-limitations.md` (every element's "doesn't work yet" items, each linked to its page section), `troubleshooting.md` (task-shaped). Index cards for both.
3. Exemplar fixed: no more "No autocomplete" in `initiative-tracker.md`; the Stamina bar page had the same wrong claim and is fixed too (only the initiative tracker, Stamina bar and Skills have field suggestions, verified in `src/`). All R2 FOLD rulings done (list below).
4. New test `test/unit/docs/docsExamples.test.ts` (26 tests incl. extractor self-tests): 32 complete `ds-*` examples in 20 pages, all parse through `prepareModel`. No docs example failed, so no docs were changed because of it.
5. mkdocs: develop `545a4804` 8 WARNINGs, branch **0**; `--strict` passes; no "not in nav" INFO lines.
6. Media: all 16 `SC419-MEDIA` markers handled (15 images; the Rolling settings shot was dropped, see Media), full `npm run docs-shots` green (52 images). Two camera changes (Live Preview mode, browser stack/collapse), one harness fix (a `width` above 760 never took effect, so the side-by-side statblock was single-column), one stale GIF script fixed. Every new or changed image eyeballed.
7. Gates after the rebase: tsc and lint clean; jest 15142 passed / 2 skipped (= 15116 + 26 new); lifecycle 63/64 (only G-S112, the known SC-719 one); **e2e did not finish: the host was saturated by other agents' e2e runs, see the last section. `src/`, `main.ts`, `e2e/`, `styles-source.css` and package files are byte-identical to develop `1c7e9c73`, so the built plugin is the same as develop's.**

## Merge and rebase

- `merge --no-ff` of `sc419-lane-a1`, `a2`, `b`, `c`: no conflicts. `git worktree remove` for the four lane worktrees and `git branch -d` for the four branches done (lane worktrees were clean).
- Rebase onto `origin/develop` `1c7e9c73`: `git rebase --rebase-merges origin/develop`. Single conflict at the lane C commit `docs(SC-419): compendium-sync is sync only…`: resolved by keeping lane C's page and adding "A note you edited is kept" under "Sync, and check for updates" in plain style (facts from `git show 1c7e9c73 -- docs`, checked against `src/data/CompendiumSyncService.ts` by the SC-694 commit text). `migrating-to-7.md` took SC-694's rewrite of the "replaces its contents" paragraph cleanly. CHANGELOG: both entries present. I also added the SC-694 fact to the sync page's Works / Doesn't-work lists and to `known-limitations.md`.
- Rebased head: `443010ab3c92782e0557982511a288c86e621666`.

## Nav

`mkdocs.yml` `nav:` = design section 2 verbatim, plus the lane pages: Home; Start here (Getting started, YAML in 5 minutes, Writing and editing blocks, The element menu and collapsing, Words used in these docs); Guides (Run an encounter, Customize a monster, Track your hero, Canvas, Style your statblocks, Roll dice on ability cards); Running the game (4); Monsters and abilities (Statblock, Ability card, Featureblock, Compendium reference, Horizontal rule); Character sheet pieces (4); Compendium (Sync, Links, Reference or copy?); Settings (2); Help (What works and what doesn't yet, Something isn't working); Upgrading (2). `yaml-basics.md` had no placeholder marking left.

## R2 follow-up rulings: what I did

| Ruling | Result |
|---|---|
| initiative `/ds` writes `ds-it` | the "Putting it together" fence is `ds-it` with "uses the short block name"; same for negotiation (`ds-nt`), Stamina bar (`ds-stam`), statblock (`ds-sb`), feature (`ds-ft`), featureblock (`ds-fb`) (they said "`/ds` writes the short name" next to the long name). Skills/montage/others already correct (first alias is the only alias) |
| autocomplete only for initiative, Stamina bar, Skills | verified in `src/` (`def.schema` or `authoring.suggestSchema`). Eight pages already said "No autocomplete"; fixed the wrong claim on the Stamina bar page and the initiative page; `advanced-usage.md` no longer makes the claim (lane C removed it). Horizontal rule and compendium reference have no fields, so "no field suggestions" would be meaningless there: not added |
| settings.md links | already retargeted by lane C (verified) |
| Full Heal row | "…and removes all temporary Stamina" (verified `StaminaEditModal.ts:577-584`) |
| index cards | two cards added |
| stamina modal images | regenerated: `stamina-bar-modal.png` now a bar with Recoveries (Spend Recovery), `initiative-tracker-stamina-modal.png` shows Heal Recovery Value; both eyeballed |
| compendium-reference command writes | `referenceAliasForType` returns `ds-sb`, `ds-featureblock`, `ds-feature` for the three families, `ds-scc` otherwise. `writing-blocks.md` said `ds-statblock`: now `ds-sb`. `statblock.md`, `compendium-reference.md` already right |
| statblock-side-by-side | was still single-column after a plain regeneration (see Media) |
| compendium-sync links | `common-element-fields`, `migrating-to-7`, `README` retargeted to `compendium-reference.md` / `#what-gets-drawn` |
| snapshot keeps trimmed `metadata:` | fixed in `writing-blocks.md` (matches `reference-vs-snapshot.md`); its per-block overrides section was already a link to `advanced-usage.md` |
| fact-carry check | every `ds-scc` and rolling fact lane C removed is on `compendium-reference.md` / `rolling.md` |

## Docs-examples test

`test/unit/docs/docsExamples.test.ts`: reads `docs/*.md` (not `superpowers/`, not `compendium-migration-map.md`), extracts every complete `ds-*` fence (plain, 4-backtick wrapped, or indented in a tab/admonition), looks the alias up in the real registry (`registerFrameworkElementDefinitions`), fails on an unregistered or deferred alias, and runs the body through `prepareModel` (YAML read, `prefs:`/collapse keys popped, schema validation, `def.parse`; a stub reference service "finds" every statblock; `ds-scc`'s refusal is a returned `kind: 'invalid'`). `<!-- docs-example: expect-error -->` before a fence (before the wrapper for a nested one) flips it to "must fail"; no docs page needs the marker today, so that path is covered by four extractor self-tests on a synthetic sample.

Examples checked per page (32): characteristics-element 1, common-element-fields 2, compendium-reference 2, counter 1, featureblock 2, Features 4, gm-trackers 1, hero-suite 3, horizontal-rule 1, initiative-tracker 1, negotiation-tracker 1, reference-vs-snapshot 2, rolling 1, running-an-encounter 1, skills-element 1, stamina-bar 2, statblock 2, values-row-element 1, writing-blocks 1, yaml-basics 2. Failing examples: none. (YAML fragments and the deliberately broken fragments in yaml-basics are `yaml` fences, not whole blocks, so they are not covered.)

## mkdocs asset cleanup

- Removed `extra_css: stylesheets/extra.css`, `extra_javascript: javascripts/mathjax.js`, `javascripts/tablesort.js` (the three local files never existed), the MathJax CDN and the tablesort CDN entry, and `pymdownx.arithmatex`: no page has math (`$…$`, `$$`, `\(`) and no page uses sortable tables.
- Removed the unpinned mermaid unpkg URL: no page has a mermaid fence. The `superfences` mermaid custom fence stays (Material's own recipe, harmless).
- `.github/workflows/ci.yml`: `pip install mkdocs-material==9.8.2` (the venv's version). Nothing else in CI changed.
- The polyfill.io removal (R1 drive-by) went away with the whole `extra_javascript` block.

## Media

| Marker | Manifest entry | File | Eyeballed |
|---|---|---|---|
| yaml-error-missing-space | obsidian `note`, Stamina bar `max_stamina:20`, `unthemed` | `yaml-error-missing-space.png` | OK (schema card, `type: must be object` x3) |
| yaml-error-wrong-type | same, `max_stamina: twenty` | `yaml-error-wrong-type.png` | OK |
| yaml-error-missing-field | same, `current_stamina: 5` | `yaml-error-missing-field.png` | OK |
| yaml-error-parse | same, crooked indentation | `yaml-error-parse.png` | OK (parse card) |
| getting-started-live-preview | obsidian `note`, `mode: 'live'`, `frame: 'leaf'` (new camera option) | `getting-started-live-preview.png` | OK (editor view, statblock drawn, code button) |
| common-fields-collapsed | browser `stack` of statblock/stamina-bar/montage/skills + `collapse: true` (new passthrough) | `common-fields-collapsed.png` | OK (four one-line bars; the last chevron has a keyboard focus ring from the click) |
| hero-session-note | obsidian `note`, `frame: 'leaf'` | `hero-session-note.png` | OK (blank space under the note: leaf framing) |
| montage-correct-and-back | obsidian gif, round 3 body | `.gif`, 5 frames | OK (Correct window for Bram round 2, Success, Save, Back to round 2) |
| skills-style-chips / -list | obsidian `note` bodies | `skills-style-chips.png`, `skills-style-list.png` | OK (list image is tall, 3 872 px at 2x) |
| negotiation-over | browser gif, viewport 1000x1600 | `.gif`, 4 frames | OK (Final offer at Patience 0, banner gone at 3, Negotiation over at Interest 5) |
| stamina-bar-modal (marker said regenerate) | existing entry now takes a body with Recoveries | `stamina-bar-modal.png` | OK (Spend Recovery); marker deleted, image already referenced |
| scc-not-installed | obsidian `note` with an unknown code | `scc-not-installed.png` | OK |
| rolling-settings | `settings`, page `Rolling` | none: captured, then dropped | The Rolling page's own description of Enable rolling says "The ds-roll element always rolls", a deferred element name. Publishing it breaks SC-407 / Q2, so I removed the image, its manifest entry (a comment says why) and the reference. The three settings are already in a table on `rolling.md`. Needs a product copy fix first (Follow-ups) |
| rolling-result-card | obsidian `modal` kind used as "click, then clip the element" (`pref: rollingEnabled`) | `rolling-result-card.png` | OK. The camera does not seed dice here, so the numbers differ per run; alt text never quotes them |
| rolling-modifiers-open | same, `pre:` roll then open Modifiers | `rolling-modifiers-open.png` | OK |

No ⚙ route was skipped (the only omitted image is the Rolling settings shot above). Camera/harness changes (all in `visual-harness/`, none in `src/`): `obsidian-camera.mjs` `mode: 'live'`, `unthemed`, and a leaf reset after a Live Preview capture (the editor's hidden widget copy was found first by every later `elSel` wait and failed the next entries); `docs-shots.mjs` + `docs-deferred-guard.cjs` `stack`/`collapse` (the guard checks every stack id; one new test in `docsDeferredGuard.test.ts`); `entry.ts` lifts `#mount`'s 760 px cap only when `width > 760` (no existing shot passes one); README documents both.

Stale images: `statblock-side-by-side.png` was still single-column after the plain regeneration (`vars.css` caps `#mount` at 760 px; the two columns need about 72rem). Now `width: 1380`, eyeballed two-column. `initiative-tracker-stamina-modal.png` regenerated and eyeballed.

The full `npm run docs-shots` ran green: `all 52 docs image(s) written`. `tutorial-source-mode.png` came out changed (README: raster noise, SC-424) and was restored with `git checkout`, as the README says. `sample.png` is over the byte budget (1.3 MB); it was before.

Every image referenced in docs/README exists; no orphans (`favicon.ico` is referenced by `mkdocs.yml`).

## mkdocs

- develop `545a4804`: 8 WARNING lines (7 roamlinks `[[…]]` + the `../CHANGELOG.md` link).
- branch: **0**. The two surviving roamlinks warnings (`[[MonsterName]]` in `initiative-tracker.md`, `[[wikilink]]` in `migrating-to-7.md`) were written with `&#91;` entities. `mkdocs build --strict`: passes. No "not in nav" or anchor INFO lines.
- Logs: `…/sc419-r3-9k2x/mkdocs-dev.log`, `mkdocs-final.log`, `mkdocs-final-strict.log`.

## Greps

- deferred terms (`sidebar|ds-roll|…|reading mode only`) over `docs/*.md` and `README.md`: no hits.
- colour words: two hits, both justified: `initiative-tracker.md:233` (the swatch labels Red, Amber, Green, Blue, Purple) and `:631` (`color: teal`, a value the reader types).

## Battery (dse-verify, after the rebase onto `1c7e9c73`)

| Gate | Result |
|---|---|
| tsc (`npm run tsc`, incl. `tsc -p e2e`) | clean, exit 0 |
| lint (`npm run lint`) | clean, exit 0 |
| jest | `Tests: 2 skipped, 15142 passed, 15144 total`; 325 suites passed, 1 skipped. Expected 15116 + my 26 (25 in `docsExamples.test.ts`, 1 in `docsDeferredGuard.test.ts`) = 15142. Run before the last docs-only commit (`d5901ce8`: drop one image and its reference) |
| lifecycle (7 `--only` parts) | 21/21, 16/16, 9/9, 4/4, 7/7, 3/4, 2/3 = **63/64**. Failures: G-S112 (the known SC-719 one, as the owner said) and G-S97, see below; G-S97 passes (1/1) with the generated, git-ignored `demo-vault/DS Compendium` and `Harness` folders moved away, and on a fresh develop worktree. Counting G-S97 as a pass: 63/64 with only G-S112 failing |
| e2e | **not completed**. Four full attempts on a host with other agents' e2e runs (load 15-29 on 12 cores, 18-26 Obsidian renderers from other worktrees): each worker's first session failed with `Failed to download and setup Obsidian … waitUntil timed out after 60000ms` / `UND_ERR_HEADERS_TIMEOUT`, and later specs timed out on session teardown. Attempt 1 (4 shards) got to 42 spec files passed, 7 failed with those infrastructure errors, then I stopped it so the failures did not cascade; I did not count it. No assertion failure was seen. Logs: `gate-e2e-attempt{1..4}-loaded.log`. Needs a rerun on a quiet host: `npm run e2e` expects `OBSIDIAN-E2E done: 951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs` |
| shots / freeze / parity | not required: no CSS or `src/` change. `visual-harness/entry.ts` gained a `width > 760` branch used by no shot in the sweep |

Why e2e and lifecycle on this branch equal develop's: `git diff origin/develop HEAD -- src main.ts e2e styles-source.css manifest.json package.json package-lock.json esbuild.config.mjs` is empty. The only non-docs differences are `visual-harness/*`, `test/unit/*`, `mkdocs.yml`, `.github/workflows/ci.yml`, `README.md`, `CHANGELOG.md`.

### G-S97 (lifecycle), cause found

G-S97 failed ("the pick did not land in the edited note", five expectations) on this worktree, three times, and passed on a clean develop worktree and again on this worktree once `demo-vault/DS Compendium/` and `demo-vault/Harness/` (both git-ignored, regenerated by `notes-gen.mjs` / `docs-shots`) were moved aside. So it is state a `docs-shots` run leaves in the vault, not the branch. I did not find which file does it. I put both folders back afterwards. Anyone who runs `docs-shots` and then the lifecycle gate in the same worktree can hit it.

## Drive-by fixes

- `visual-harness/docs-manifest.mjs`: `initiative-tracker-conditions.gif` clicked **Done** twice, but one click already closes the modal, so the second step matched nothing and the full `docs-shots` failed. Removed the second step (frames checked: combobox open with Bleeding listed, then the modal closed with the icon on Frodo's row).
- `visual-harness/docs-manifest.mjs` + `entry.ts`: `statblock-side-by-side.png` (see Media).
- `docs/writing-blocks.md`: `ds-statblock` -> `ds-sb` for the reference command.
- `docs/initiative-tracker.md`, `docs/migrating-to-7.md`: two `[[…]]` examples written with entities (last two roamlinks warnings).

## Follow-ups

- **Rolling settings page copy** (product): "Add a dice roller to rendered ability cards… The ds-roll element always rolls; authoring one is its own opt-in." names a deferred element in a user-facing setting. Drop that sentence; then `rolling-settings.png` can be added back (the manifest comment says how).
- **`docs-shots` then lifecycle G-S97** artefact above (and `docs-shots` leaves `demo-vault/.obsidian/appearance.json` with `"showRibbon": true`, which I reverted with `git checkout`).
- `visual-harness/README.md` already says `tutorial-source-mode.png` churns after a full docs-shots; I restored it. Still true.
- `sample.png` is 1.3 MB (over the 900 kB docs budget); statblock-side-by-side is 0.8 MB at 1x.
- The e2e rerun on a quiet host (above).
- `rolling-result-card.png` / `rolling-modifiers-open.png` show random dice; the camera has no seed for PNG entries. A seed option would make them reproducible.
- `common-fields-collapsed.png` shows a keyboard focus ring on the last chevron (the collapse click leaves focus there); a blur after `collapse` in `entry.ts` would remove it.
- Facts still unverified from R2 (R4 review): "`+2` == `2`" for characteristics, companion card shows level 1 abilities.
- Not added: "no field suggestions" on the horizontal rule and compendium reference pages (neither has fields).

## Paths

- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r3-report.md`
- Page shots: `…/sc419-dse-7-docs/sc419-r3-{index,yaml-basics,getting-started,gm-trackers,statblock,hero-suite,troubleshooting}-top.png` (1440x1000) and `sc419-r3-yaml-basics-full.png`. Taken from the site before the last two commits (SC-694 text, dropped rolling image); neither touches those pages.
- Logs (scratch `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r3-9k2x/`): `gate-tsc.log`, `gate-lint.log`, `gate-jest.log`, `lc-part1..7.log`, `gate-lc97*.log`, `gate-dev97.log`, `ds-full-a5.log` (the green full docs-shots), `mkdocs-dev.log`, `mkdocs-final.log`, `mkdocs-final-strict.log`, `mkdocs-final2.log`, `gate-e2e-attempt1..4-loaded.log`.
