# SC-745 round 1 report: developer docs brought up to the current code

## Executive summary

- DONE_WITH_CONCERNS. One commit, `aa742516f0c4e665805b21637baea2473a7b3db6`, on develop `480d0381` (rebased from `76b5d63a`, no conflict; #266's text kept). Not pushed.
- 11 `.md` files changed (+382 / -416): ten in `.repo-docs/` plus `AGENTS.md`. `README.md`, `CONTRIBUTING.md` and the ADR bodies are untouched.
- Gates at the commit: tsc rc 0; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15886 passed / 2 skipped / 0 failed; build rc 0.
- `main.js` sha256 `40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9` equals develop's recorded value; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` unchanged.
- Doc checks: 143 relative links, 0 broken; every unresolved path is deliberate; all 41 registered aliases listed, no false alias.
- Concerns: one imprecise sentence I wrote is still in the commit, and one ADR status is a judgement call (both under "Known inaccuracies and judgement calls").
- Not run, per the brief: lifecycle, e2e, shots, freeze, parity.

## Base

Cut from `76b5d63a`. develop moved to `480d0381` (#266) during the work; I committed, then rebased onto it. #266 added 7 lines to `.repo-docs/integration.md` (sidebar refusal); they are kept, and the sidebar statements still match the new `src/framework/sidebar/registration.ts`.

## What changed, per page, with the proof

### `index.md`
| Was | Now | Proof |
|---|---|---|
| Vue 3 in `tech`, `updated: 2026-04-06` | TypeScript, esbuild, Obsidian API, AJV, Jest; 2026-12-24 | `package.json` has no Vue dependency |
| Tree with `drawSteelAdmonition/` processors, `drawSteelComponents/`, `ComponentProcessor.ts`, `CompendiumDownloader.ts`, one workflow | Rebuilt tree, both workflows | `git ls-files` |
| Data lives in `data-md-dse`; website in `steelCompendium.github.io` | `data-unified`; `v2` | `COMPENDIUM_SOURCE` in `src/data/CompendiumSyncService.ts`; the org repo README describes the root landing page, `visual-harness/parity/urls.json` points at `/v2/` |
| Docs site `https://steelcompendium.io` | `.../draw-steel-elements/` | `origin/gh-pages:versions.json`; the URL returns 200 |
| "v5.1.1", "No Live Preview mode support" | Pointers to `CHANGELOG.md` and `docs/known-limitations.md` | `manifest.json` 7.0.7 |

### `project.md`
- Processor and ComponentWrapper rows, compendium wording, SCC format (`source/type/item`): `src/framework/registry.ts`, `src/model/ComponentWrapper.ts`, `src/services/typeAdapters.ts`, workspace SCC reference.
- Feature inventory: added montage, `ds-scc`, sync, rolling, authoring, settings and missing aliases; removed Vue and the downloader; added a "Held back" list (`deferred: true` in the definitions, `src/framework/experimental.ts`).
- Known limitations replaced from `docs/known-limitations.md`; rolling exists (`src/framework/roll/`), `ds-party` exists but is held back.
- SDK "v2.1.5" now says the version is pinned in `package.json` (3.1.0 today). "No test suite" replaced: `test/`, `e2e/`.

### `architecture.md`
- Overview, diagram, Plugin Entry, the legacy registration and processor sections, coexistence model: rewritten. `registerElements()` has an empty body (`src/utils/RegisterElements.ts`); `src/drawSteelAdmonition/` holds `EncounterData.ts` and five negotiation sub-views.
- What is left over: `parseEncounterData` has no caller in `src/`; `ReferenceResolver` is constructed only there; only `StaminaBar.parseYaml` / `Skills.parseYaml` call `JsonSchemaValidator`, and nothing in `src/` calls those.
- Framework table: `kit/componentWrapper.ts` does not exist (row replaced by `kit/`, `chrome/`); `HeroPanel` lives in `kit/HeroPanel.ts`; `ReadingModeBlockHost` serves Live Preview (`registerFrameworkElements.ts`, `mode = 'reading'`); `LivePreviewBlockHost` is an unused stub; `SidebarBlockHost` row added; `SccRefProvider` supersedes the `scc` placeholder (`main.ts`).
- Element table: now all 22 registered elements, from the `definition.ts` files and `main.ts`.
- Every display layout has a `steel` composition (`src/elements/display/layouts.ts`, `prose.ts`, `displayFamily.ts`). The `.dse-sb > .dse-hr` selector carries `[data-dse-role]` (`styles-source.css`). Villain banding is built (`sbVillain`, default `banded`).
- Preferences: `settingsVersion` 3 (`src/model/Settings.ts`); declarative settings pages (`src/views/settingsDeclarative.ts`); conditional-DOM defaults are `two`/`off`/`banded` (`src/prefs/catalog.ts`); only `sbChars` and `cardStyle` remain unbuilt.
- Models, utilities, data flow (legacy path removed, compendium sync replaces download-and-wipe, from `CompendiumSyncService.applySync`), design decisions, test count, extension points.

### `conventions.md`
Vue files, Vue section, `vue-tsc` and `@drawSteelComponents/*` removed (`tsconfig.json`); names and CSS examples replaced (`dse-` classes in `styles-source.css`); lint:review is a CI gate (`plugin-ci.yml`); Conventional Commits (298 of the last 300 non-merge subjects).

### `development.md`
New element steps derived from `src/elements/counter/`, `main.ts`, `visual-harness/{aliases.json,entry.ts,notes-gen.mjs}` and the tests that pin them; `build-no-check` is not used by the release recipe (`justfile`); `npm run tsc` also checks `e2e/` (`package.json`); `.error-message` replaced by `.dse-error-card` (`src/framework/errorCard.ts`).

### `integration.md`
SDK is 3.1.0 from the registry, not `file:` 3.2.0 (`package.json`, lockfile); `ds-hr`, `ds-surge`, `ds-hero-tokens` were never aliases of the resource, surge and token elements, and `ds-r`, `ds-power-roll` were missing (definitions); held-back marks; schema locations; `ReferenceService` and which elements take references; there is no "Search compendium" command (`src/authoring/compendiumInsert.ts`); sidebar held back and second, not third, concrete host; `ConditionsModal`; integration tests exist.

### `ci-cd.md`, `troubleshooting.md`, `font-sizes.md`
- `ci-cd.md`: release recipe runs `npm run build` (`justfile`); no GitHub token support (`CompendiumSyncService.ts`); commit conventions; docs URL.
- `troubleshooting.md`: Live Preview works; sync never wipes the folder; schema registration place (`src/framework/dependencySchemas.ts`); `repo.zip` and "failed to load the [Component Name]" messages do not exist (current texts from `CompendiumSyncService.ts`, `errorCard.ts`).
- `font-sizes.md`: `--dse-fs-control` is `0.85em` (`styles-source.css`); round-by-round allowlist counts put in the past tense.

### `decisions/README.md` and `AGENTS.md`
- All five older index links were dead, not only the Vue one; dates and file names now match the files.
- `AGENTS.md`: legacy-processor bullet removed; Framework v2 and Models bullets corrected. Nothing else changed.

## Gates

| Gate | Result | Log (in `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-impl/`) |
|---|---|---|
| `npm run tsc` | rc 0 | `sc745-r1-tsc.log` |
| `npm run lint` | rc 0, 0 errors / 1 warning | `sc745-r1-lint.log` |
| `npm run lint:review` | rc 0, 0 errors / 42 warnings | `sc745-r1-lintreview.log` |
| `npm run build` | rc 0 | `sc745-r1-build-head.log` |
| `npm test` | rc 0; suites 346 passed + 1 skipped; tests 15886 passed, 2 skipped | `sc745-r1-jest.log` (summary `sc745-r1-gates-jest.log`) |

Static summary and hashes: `sc745-r1-gates-static.log`.

| Build | `main.js` | `styles.css` |
|---|---|---|
| `76b5d63a`, before any edit (`sc745-r1-baseline.log`) | `21001a2791c9b8acdbc4affb1af9320d9c07575f1acb18f8d5c1654a3de8427e` | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |
| `aa742516` | `40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9` | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |

The `main.js` difference is #266; it equals develop's recorded `480d0381` hash, so no clean `480d0381` build was needed.

## Doc checks

`sc745-r1-doccheck.py`, re-run at `aa742516`; output `sc745-r1-doccheck.log`.

- Links: 143 relative links and anchors in 20 pages, 0 broken.
- Backtick paths in changed pages: 514 checked, 25 not tracked files, all deliberate: build output (`main.js`, `main.css`, `styles.css`, `shots/`, `visual-harness/shots/`, `visual-harness/dist/...`), runtime or vault files (`data.json`, `compendium-manifest.json`, `app.css`, `kit/panther.md`, `.obsidian/plugins/...`), workspace-repo documents (`DESIGN.md`, `D3-token-map.md`, `docs/superpowers/dse-overhaul/*`, `D7-hero-suite-spec.md`, `.superpowers/sdd/sc185/...`), bare extensions (`.js`, `.md`), the ADR file-name template, and `src/utils/CodeBlocks.ts` (named as deleted).
- Aliases: all 41 registered aliases appear in `integration.md`, `architecture.md` and `project.md`. The one token that is not an alias, `ds-malice`, is existing text saying there is no such element.
- `git diff --stat 480d0381`: `.md` files only; tree clean.

## Known inaccuracies and judgement calls

1. Still imprecise, in text I wrote (not fixed: the reviewer is reading `aa742516`). `architecture.md`, "Models", "Pattern": "`parse(data)` builds the object from parsed YAML" is not true of every model. `NegotiationData` is built with `new` (`src/elements/negotiation/model.ts`), and `FeatureConfig`, `FeatureblockConfig` and `StatblockConfig` use a constructor on an SDK object or `readYaml(text)`. Suggested text: "Most have a static `parse(data)`; `NegotiationData` uses its constructor, and the feature, featureblock and statblock configs wrap SDK objects (`readYaml`)."
2. Incomplete, not false: `integration.md`, "Reference syntax", does not say the initiative tracker's `statblock:` also takes a bare vault path (`resolveBarePath`).
3. `decisions/README.md` marks the reading-mode-only decision `superseded`, while its own file says `accepted` and no ADR replaces it. A note under the table says so. Revert the cell if the index should only mirror the files.
4. `architecture.md` and `integration.md` keep many long history-style passages (SC-numbered mechanics). I did not re-prove each sentence in them. I checked the files and symbols they name, and corrected the statements found to be false.

## Process notes

- The harness moved the static-gate and jest runs to the background after 180 s. I waited for the process to end and did not start a second copy.
- Several early read-only commands used `cd <worktree>; git ...` instead of `git -C`, against the brief. No write came from them.

## Drive-by fixes:

None outside the pages the brief put in scope. These corrections are inside those pages but the brief did not name them (the commit message does not list each one): the docs site URL, the website repo name, the `--dse-fs-control` default, the statblock divider selector, the villain-banding and preference-default paragraphs, commit conventions, the release recipe's build command, lint:review as a CI gate, the CSS class prefix, the missing and invented aliases, and the four other dead ADR links.

## Follow-ups:

Code comments and dead code (out of scope):
- `main.ts`: comments still describe the legacy path as owning unmigrated elements (the import block, the `initializeElementFrameworkV2` doc, the `onload` comments).
- `src/framework/registerFrameworkElements.ts` header: "Both paths coexist". `src/framework/seams/refs.ts` header: `ReferenceResolver.ts` "stays live for legacy elements".
- `src/elements/horizontal-rule/view.ts` header: says `horizontalRuleProcessor.ts` is intentionally not deleted; it is deleted.
- Dead at runtime: `src/utils/RegisterElements.ts`, `parseEncounterData` with the `ReferenceResolver` class, the `JsonSchemaValidator` registry and the static `parseYaml` methods, `src/framework/host/LivePreviewBlockHost.ts`.

Docs and tooling:
- `.editorconfig` says CRLF; tracked files are LF (`.gitattributes` text normalisation). `conventions.md` repeats CRLF.
- `justfile` `release` does not update `versions.json`, and its commit message differs from the recent `chore(release): prepare <version>` subjects. `ci-cd.md` "Manual release" also omits `versions.json`.
- The font-size allowlist in `test/unit/build/fontSizeContract.test.ts` has 28 entries, against 26 recorded after SC-185 round 3, although `font-sizes.md` says it only shrinks.
- `index.md` "Reading Guide by Role" still has a "Codebase migration" row; there is no migration in progress.
