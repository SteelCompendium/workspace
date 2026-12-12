# SC-11 r1 — survey: dse CHANGELOG audit, 7.0.0 release notes, release mechanics

Worker: survey/drafting r1, 2026-12-12. Read-only. Base: dse `origin/develop` 294372be (unchanged since the brief), `origin/main` e38d4de4.

## Executive summary

1. **CHANGELOG gap is large: 80 user-facing bullets are missing** from the dse `## 7.0.0` section (79 exist only in the workspace `CHANGELOG.md` `## Unreleased`, plus SC-417, which is in neither). A ready-to-paste block, in four placement groups, is in `sc11-changelog-missing-bullets.md`. 31 more workspace-only bullets are left out on purpose (21 experimental-only, 10 site/data/internal). The list is in §1c.
2. **Three factual errors in the existing 7.0.0 text** (line 1083 "pins pre-1.13 clients to 6.0.1", line 1331 "6.0.1 and earlier", line 1306 a command "Search compendium" that does not exist). After the reorder, the 6.0.1 entry's "the major release below" must also become "above" (line 17).
3. **Reorder: yes.** Move 7.0.0 above 6.0.2. Heading: bare `## 7.0.0`, the same convention as `## 6.0.2` (no date, no suffix). Proposed top-of-file text is in §1e.
4. **Release notes draft** written (`sc11-release-notes-draft.md`). It has no SC keys and no wind-down line. Known issues: SC-538, SC-711, list-item save, canvas read-only, summoner minions, field suggestions. rc.3's other two known issues are fixed (SC-687, SC-688) and are dropped.
5. **BLOCKER-class finding: Plugin CI is red on develop**, and has failed on every push since SC-653 (bcaf10bc, a6dc9321, 5561e4c3, 294372be). The `test` job fails on two SC-699 known-bug markers in `test/dom/framework/syncCompendiumBugs.test.ts`. The e2e job is green. Pushing the cut sha to `main` would show a red Plugin CI on `main`.
6. **Docs finding: gh-pages lost the SC-164 mike layout on 2026-09-11.** A parentless `mkdocs gh-deploy --force` ran from old `main` at f860156. `/latest/` returns 404 today, and the root serves a stale pre-mike build. The main push will create `7.0.0` + `latest`, but nothing re-runs `mike set-default`, so the root keeps the stale page until Scott runs it once.
7. **Mechanics:** no workflow triggers on tags or releases. A `main` push runs both the mike docs deploy (`7.0.0`, alias `latest`) and Plugin CI (tests + e2e). The default branch is `main`, so `gh release create 7.0.0` without `--target` would tag **e38d4de4 (the 6.0.2 code)** if main has not moved yet. Always pass `--target <full sha>`. A non-prerelease becomes Latest automatically; pass `--latest` anyway, to be explicit.
8. **Order recommendation (a judgment call for owner/Scott):** publish the release first, then push `main`. The store reads `manifest.json` at `main` HEAD and then downloads the release with the matching tag. The ledger's order (push main, then release) leaves a window where 1.13+ users are offered 7.0.0 and there are no assets to download.
9. `versions.json` on develop is correct: `{"6.0.2":"0.15.0","7.0.0":"1.13.0"}`. `origin/main` has no versions.json today. Dropping 6.0.1 does not matter.

---

## 1. dse CHANGELOG audit

### 1a. Method

- dse `CHANGELOG.md` at 294372be: `## 7.0.0 (unreleased; previously numbered 6.0.0)` is lines 20–1626. It has 194 top-level bullets and 145 distinct SC keys. It has no sub-headings and runs roughly newest-first.
- Workspace `CHANGELOG.md` `## Unreleased` (lines 9–1727, main checkout): 217 bullets. There is no dated section after 2026-10-18, so everything since rc.1 is in Unreleased. It holds 125 SC keys that are not in the dse 7.0.0 section. Each was classified by reading the bullet. A pickaxe check (`git log -S"(SC-379"` etc. on dse `CHANGELOG.md`) confirms that these keys never entered the dse file and were not pruned by SC-407. They were simply never written there.
- dse git log `e38d4de4..origin/develop`: 2205 non-merge commits, 960 of them `fix:`/`feat:`. Their SC keys absent from both changelogs: 30. Of those, only **SC-417** is user-facing (minion pool overkill/heal limits; commits ae69587b, 91cf89fe, d7ba6beb, be4f0029, docs 0e0d2664). The rest are harness, CI, test-id or lint work (SC-110/136/205/349/408/435–443/450/497/500/501/531/546/551/593/616), sidebar or pencil work (SC-145/158/282/288, all experimental), SC-407 docs guard, SC-424 GIF wording, and SC-11 (July lint/sentence-case cleanups, `fix(ui)`/`fix(utils)`; not bullet-worthy).
- rc notes cross-check. rc.2 listed SC-671/672/675/679/641/644: only SC-679 is in dse, and the other five are in Block A. rc.3 listed SC-683, which is in dse, and SC-442, which is tests only.

### 1b. The missing bullets — file and placement

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-changelog-missing-bullets.md`. It holds 80 bullets in the dse style `- [TAG] **Head** (SC-N).` with 2-space continuation lines. The four blocks are anchored to dse line numbers at 294372be. Paste bottom-up.

| Block | Anchor | Content | Count |
|---|---|---|---|
| A | above line 102 (SC-679 bullet) | rc.2-era: SC-672, 671, 675(+462), 641, 644 | 5 |
| B | above line 115 (SC-563), right after SC-569 | Nov 10–15: sync/settings (643, 646, 651), negotiation (656, 649, 648, 642, 640, 639, 638, 637), montage (650, 631, 629, 628, 627, 626, 625, 610, 606), saving (652, 621, 619, 612), conditions (613, 586, 585, 583, 581, 580, 592), initiative (600), hover/search (601, 598, 597) | 35 |
| C | directly after Block B | Oct 17–Nov 6: stamina (431, 432, 433, 465, 466, 498, 495, 492, 526, **417**), write fidelity (482, 485), scrolling, Live Preview and identical blocks (470, 478, 479, 522, 472, 545, 547, 544, 540, 537, 481, 536, 533, 520, 502, 505), chips and links (356, 366) | 30 |
| D | above line 510 (first SC-377 bullet) | Aug 25–Oct 9 Steel era: SC-379 negotiation redesign [FEATURE], SC-232 ×2 card heads, SC-120 display families, SC-203 buttons, SC-204 corners, SC-317 link arrow, SC-338 chip focus ring, SC-277 condition icons [FEATURE], SC-197 taunted | 10 |

Edits made while converting, so that nothing claims an experimental-only surface:
- Removed "and the sidebar" / "pinned sidebar" clauses (SC-671, 637, 656, 650; SC-650's paragraph about pinned-sidebar Montage windows).
- Removed "form Save" / "Edit form" / "Edit pencil" clauses (SC-612, 619, 621, 652, 544, 540, 537, 481, 522, 492, 498).
- Removed "Pin to sidebar" (SC-502, 505, 520).
- Removed project/party/encounter/tokens/surges/hero-sheet mentions (SC-482, 495, 498, 540, 232, 204).
- Rewrote SC-644 without "Show edit button on rendered blocks". That setting exists only with `experimental: true`, although rc.2's notes listed it.
- Removed internal-only sentences from SC-120, SC-203 and SC-204.

### 1c. Workspace-only bullets deliberately NOT carried over (31)

- **Experimental-only (switch off in the release), 21:** SC-662/550, 511, 487, 184, 153 (sidebar); 453 (sidebar CRLF; its mixed-line-ending half is already the dse CRLF bullet); 595, 552/549, 525, 518, 510, 519, 509, 494, 493, 489, 488, 483 (block edit form / pencil); 127 (print preview); 107 (hero sheet); 134 (encounter builder). Source: `src/framework/experimental.ts`, `src/prefs/catalog.ts` `EXPERIMENTAL_PREF_KEYS = ['authoringControls','printPreview']`, audit doc §1/§11a.
- **Site, data or internal, 10:** the site wind-down notice (L20), SC-325 (v2 Cinzel), SC-315 (site display outline), SC-90 (site condition filter), SC-129 (site crests), SC-137 and SC-138 (data), SC-4 (audit), the visual-harness coverage bullet, and SC-105 (font tokens).
- **Already covered by content in older dse bullets (no SC key match):** the workspace "Added (pending plugin 7.0.0 release)" block (SC-10 Steel look, plans 20/21/22, SC-104 modals, SC-105 Source Serif, SC-100 kit card, SC-112 Typography, the data-unified source switch, D6 reference family). Its D7 hero suite and D8 GM subsystems are deferred and were pulled on purpose by SC-407.

### 1d. Corrections to existing dse 7.0.0 text

- line 1083 (`[BREAKING] Obsidian 1.13.0`): "`versions.json` pins pre-1.13 clients to 6.0.1" should read 6.0.2.
- line 1331 (`New: the Steel look`): "looked in 6.0.1 and earlier" should read "6.0.2 and earlier".
- line 1306 (`New: compendium search + insert`): "a fuzzy search command ("Search compendium")". No such command exists. The real ones are `Insert Draw Steel: compendium reference` and `Insert Draw Steel: compendium block (snapshot)` (`src/authoring/compendiumInsert.ts` lines 407/423).
- line 17 (6.0.1 entry): "the major release below ships as 7.0.0" should read "above" once 7.0.0 moves to the top.
- Optional: 28 lines in existing 7.0.0 bullets mention the sidebar, the edit form or the pencil, which do not ship (for example SC-360 "sidebar lost its encounter", SC-556/584 edit-form saves, and "pinned sidebar tracker" in SC-614/589/603). Leaving them is harmless but inaccurate. Cleaning them is a judgment call for the owner. File lines: 128 144 151 165 176 182 186 194 196 212 233 235 280 354 361 366 371 374 376 377 378 394 395 396 400 404 405 437.

### 1e. Ordering and heading

- Yes, move the 7.0.0 section above 6.0.2. The file is otherwise newest-first (6.0.2, 6.0.1, then 5.1.1 … 1.x). 7.0.0 is both the highest version and the newest release, and the section sits third only because it was "unreleased".
- Heading convention in the file: bare version, no date (`## 6.0.2`, `## 6.0.1`, `## 5.1.1` …). Proposed final heading line: **`## 7.0.0`**
- Proposed top of file after the move:

```
# Changelog

## 7.0.0

Previously numbered 6.0.0; that number is retired (see 6.0.1 below).

Upgrading from 5.x or 6.0.x? See the [migration guide](docs/migrating-to-7.md)
for what needs action.

- [FIX] **"Move old compendium to trash" …   (existing bullets, then the pasted blocks)
…
## 6.0.2
…
## 6.0.1
… The 6.0.0 version number is retired — the major release above ships as 7.0.0.
```

- Workspace side (not dse): at deploy, the workspace convention promotes `## Unreleased` DSE bullets to a dated header (AGENTS.md "Keeping docs in sync"). That is the owner's call.

---

## 2. Release notes draft

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-release-notes-draft.md`. This is exactly the `--notes-file` text, about 1,000 words.

- Sources: dse CHANGELOG 7.0.0, `docs/migrating-to-7.md`, `docs/known-limitations.md`, `docs/settings.md` (ten pages), the rc.1–rc.3 notes, and README. No SC keys, matching the rc notes' style. No "no longer actively developed" line (Scott, 2026-12-12).
- Known issues, each verified:
  - **SC-538**: ledger `.superpowers/sdd/sc538-embed-stale-tracker/decisions.md`, 2026-12-10, "release 7.0.0 without resolving"; Backlog, not rare; the click is refused and the file is never written; reopening clears it.
  - **SC-711**: handoff, Backlog, "obsidian limit"; also in known-limitations as "Live Preview doesn't draw a block inside a plain quote".
  - **list-item save**: rc.3 notes and known-limitations.
  - **canvas read-only, summoner minions** (SC-733 still open), **field suggestions on three elements only**: known-limitations.
  - Dropped from rc.3: "insert inside an existing block breaks it" (fixed by SC-687; now refused with a notice) and "mid-word suggestion doubles the word" (fixed by SC-688).
- Considered and left out: SC-560 (embedded Reading card shows 0/30 after Reset encounter, Backlog). I could not confirm it still reproduces, and SC-576 later changed the Reset repaint. SC-719 is test-only. SC-694's follow-up is a design question, already covered by "Sync keeps a note you edit".
- Links use `https://steelcompendium.io/draw-steel-elements/latest/…` (migration guide, known limitations, docs). **`/latest/` only exists after the main-push docs deploy succeeds** (§3c). If the release is published before the main push, those links return 404 for the few minutes until CI finishes. The changelog link uses `blob/7.0.0/CHANGELOG.md`, which works as soon as the tag exists. A fallback that works in any order is `https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.0/docs/migrating-to-7.md`.
- The BRAT paragraph repeats the rc notes' wording ("Obsidian's own updater does not move a release candidate to 7.0.0"), as recorded in `docs/working-preferences.md`.

---

## 3. Release mechanics (facts; nothing written)

### 3a. Workflows (`.github/workflows/` at 294372be)

- `ci.yml`: `on: push: branches: [main, develop]`. A main push runs `mike deploy --push --update-aliases --alias-type=redirect <manifest.version> latest`, so it deploys `7.0.0` with alias `latest`. A develop push runs `mike deploy --push dev`.
- `plugin-ci.yml`: `on: push: branches: [main, develop]` plus `pull_request`. Jobs: `test` (tsc, lint, jest, build-no-check, Playwright parity) and `e2e` (full real-Obsidian run, 4 shards).
- **Nothing triggers on tags or releases.** There is no `release:` event and no `tags:` filter, and a `branches:` filter does not match tag pushes. `gh release create` (tag creation plus publish) runs no workflow.
- So yes, a main push runs Plugin CI as well as the docs deploy.
- `origin/main` today still carries the OLD `ci.yml` (`mkdocs gh-deploy --force` on main). It is replaced by the push itself, and the push runs the new file.

### 3b. Plugin CI is red at the cut candidate (finding)

- Plugin CI on develop: 294372be **failure**, 5561e4c3 failure, a6dc9321 failure, bcaf10bc (SC-653) failure, c4e67a05 success. 48b4c2c5 also failed; that run was not inspected.
- Run 48822400125 (294372be): job `test` failed at step Test; `e2e` succeeded. `Test Suites: 1 failed`, in `test/dom/framework/syncCompendiumBugs.test.ts`:
  - `SC-699 … current behaviour: … the next Sync asks the "already has files" question`: expected `["This folder already has files in it"]`, received `[]` (line 306).
  - `SC-699 … correct behaviour …` (`test.failing`): "Failing test passed even though it was supposed to fail."
- So in CI's environment the SC-699 bug no longer reproduces after SC-653, while the handoff records local jest passing (15413/2). The marker pair is wrong for at least one environment. The owner must decide: flip or fix the marker before the cut, or accept a red Plugin CI on `main`.

### 3c. Docs site state (finding)

- gh-pages history today is rooted at **61b30c7** (2026-09-11, parentless, "Deployed f860156 with MkDocs version: 1.6.1"). f860156 is the PR #81 merge on `main`, the 6.0.2 line, run under main's old `gh-deploy --force` ci.yml. That replaced the whole branch. SC-164's migration (e2afc2c `6.0.1`, de0d1d4 set-default to `latest`, 0b3752f deep-link stubs) is no longer an ancestor ("No common ancestor").
- Live now: `/draw-steel-elements/` returns 200 with a stale pre-mike build; `/latest/` returns **404**; `versions.json` = `[{"version":"dev"}]` only; `/dev/…` returns 200.
- After the 7.0.0 main push, `/7.0.0/` and `/latest/` will exist and the version selector will list `7.0.0` and `dev`. **The root will not redirect**, because CI never runs `mike set-default`. Scott needs a one-time `mike set-default --push latest` (mike installed, gh-pages fetched) after the deploy. Optionally he can also re-apply the 14 old-slug redirect stubs (same content as orphaned commit 0b3752f, still fetchable by sha). Both write to gh-pages, so both are Scott's actions.

### 3d. versions.json

- develop: `{"6.0.2":"0.15.0","7.0.0":"1.13.0"}`. manifest 7.0.0 / minAppVersion 1.13.0. package.json version 7.0.0.
- `origin/main`: no versions.json at all. Its manifest is 6.0.2 / 0.15.0.
- Obsidian reads `manifest.json` and `versions.json` from the default branch HEAD (`docs/working-preferences.md`: "The store reads `manifest.json` at the HEAD of the default branch (`main`) … then downloads the release whose tag matches"). For an app older than 1.13.0 it picks the highest version whose minAppVersion is not above the app's version, which is 6.0.2. Dropping 6.0.1 and 5.x is harmless: 6.0.2 supersedes them with the same minAppVersion. **Correct as is.**

### 3e. Asset build (rc procedure, confirmed)

- Handoff (2026-11-23 rc.2/rc.3 entries): assets were built from a clean detached checkout with `npm ci` + `npm run build` on node 24. The uploaded files were `main.js`, `manifest.json` and `styles.css`.
- For 7.0.0 the repo `manifest.json` is uploaded **as is** (already 7.0.0 / 1.13.0). There is no `jq` version edit as there was for the rcs.
- `npm run build` = `tsc --noEmit && node esbuild.config.mjs production`. It writes `main.js`, and `styles.css` is copied from `main.css`. Both are gitignored and never committed.
- Node: dse `devbox.json` pins `nodejs@24` (lock 24.12.0). The workspace devbox `nodejs@latest` is locked at 24.4.1. Both satisfy `engines >=22.15`. Use the dse one: `devbox run -c <clean-checkout-dir> -- bash -c 'cd <clean-checkout-dir> && node --version && npm ci && npm run build'`. devbox.json and devbox.lock are tracked, so a clean checkout has them, and `.devbox/` ignores itself. `-c` exists (`devbox 0.17.5 run --help`).
- Clean checkout, for example: `git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements worktree add --detach <dir> <release-sha>` (remove it afterwards), or `git clone` + `git -C <dir> checkout --detach <sha>`.
- **Do not use** dse `just release` / `devbox run release`. It rewrites manifest and package, runs `git add .`, commits, pushes, and runs `gh release create` with empty notes on the default branch.

### 3f. `gh release create` behaviour (gh 2.106.1)

- Default branch: `main` (`gh repo view --json defaultBranchRef`). gh help: "If a matching git tag does not yet exist, one will automatically get created from the latest state of the default branch". So **without `--target`, the tag `7.0.0` lands on whatever `main` is at that moment**. Before the main push that is e38d4de4, the 6.0.2 code. **Always pass `--target <full 40-char release sha>`.** The sha must already be on origin, which it is via develop.
- Latest: the GitHub API's `make_latest` defaults to true for a published non-prerelease, and gh's `--latest` default is "automatic based on date and version". 7.0.0 becomes Latest over 6.0.2 either way. Passing `--latest` is explicit and harmless.
- With assets attached, gh creates a draft, uploads, then publishes. These are separate requests, not atomic. Immutable releases are disabled (`{"enabled":false}`), and `main` has no branch protection.
- Suggested command for the owner to stage (not run):

```
gh release create 7.0.0 -R SteelCompendium/draw-steel-elements \
  --target <FULL_RELEASE_SHA> --title "7.0.0" --latest \
  --notes-file /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-release-notes-draft.md \
  <clean-dir>/main.js <clean-dir>/manifest.json <clean-dir>/styles.css
```

- Post-checks: `gh api repos/SteelCompendium/draw-steel-elements/releases/latest --jq .tag_name` returns `7.0.0`; `git ls-remote --tags origin 7.0.0` returns the release sha; the release lists three assets; the uploaded manifest's `version` is 7.0.0.

### 3g. Order of the last two steps (judgment call)

- Ledger/standing order: push `<sha>:refs/heads/main`, then publish. Between those two steps, `main`'s manifest says 7.0.0 but release `7.0.0` does not exist, so the store offers an update that cannot download.
- Reverse order (release with `--target`, then push main): in the gap, Latest = 7.0.0 while main's manifest still says 6.0.2, so the store offers nothing. That is harmless. The docs `/latest/` links in the notes are 404 until the push's CI finishes.
- Recommendation: release first, then push main. Either way `--target` is required.

---

## Open questions for Scott (via owner)

1. Order: release-then-push-main (recommended) or the ledger's push-main-then-release?
2. Plugin CI red on develop (SC-699 marker pair): fix before the cut, or ship with red Plugin CI on main?
3. Docs root: will he run `mike set-default --push latest` once after the deploy (and re-add the old-slug stubs)?
4. Clean up the 28 existing dse 7.0.0 lines that describe the sidebar or edit form, or leave them?

## Observations (not mine, not touched)

- The main checkout's `draw-steel-elements` submodule is dirty: `demo-vault/.obsidian/appearance.json`, `demo-vault/Welcome.md` modified; `compendium-manifest.json` and `demo-vault/montage 1.md` untracked. The superproject therefore shows ` M draw-steel-elements`, which trips any dirty-tree check (deploy recipes, wt-finish). It looks like demo-vault use.
- The worktree dse clone is clean. My only git action there was `git fetch origin --tags`, which updates refs only.

## Scratch

`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-r1-survey/`:
- `ws-missing-full.txt`: every workspace bullet whose keys are absent from dse.
- `log-only-ctx.txt`: fix/feat keys in neither changelog.
- `plugin-ci-fail.log`: run 48822400125, failed-job log.
- `ghpages-log.txt`: gh-pages history.
- `transform.py`, `blocks.json`: the conversion.
