# SC-11 r3: independent review of `sc11-release-7-0-0` (tip cc14c530, base 3a6b97e5)

## Executive summary
1. **Verdict: LAND-READY.** 0 BLOCKER, 0 HIGH, 0 MEDIUM, 2 LOW (both wording in the release-notes file, not in the branch), 6 INFO.
2. CHANGELOG: I compared the lines as a multiset. The new 7.0.0 section is the old one minus exactly 7 lines (the heading + the 4 stated fixes), plus exactly the 80 bullets from `sc11-changelog-missing-bullets.md` (verbatim, 0 duplicates, 0 strays), plus 8 replacement lines. 6.0.2/6.0.1 are unchanged except "below"→"above". 5.1.1→EOF is byte-identical. The `sed` extraction prints the 7.0.0 section only (2214 lines, 1 heading).
3. SC-699 test: the change only waits for a write. It does not weaken any assertion. Flipping the `test.failing` to `test` still fails with `Received ["This folder already has files in it"]`, so the bug is still pinned. Stress runs: tip **30/30** (6 parallel on 2 cores) + **30/30** (6 parallel on 1 core). Base 3a6b97e5 control: **29/30** (it reproduced the flake). With a forced 60 ms delay on the a.md write: tip passes and base fails.
4. ci.yml: only the main step changed (+1 command, +4 comment lines), and the YAML parses. I reproduced it against a scratch bare remote seeded with the **live gh-pages tree** (1557f311, mike 2.2.0, versions.json = [dev]). Deploy, then set-default: both pushes fast-forward. Root `index.html` → `latest/` → `../7.0.0/`. A re-run is a no-op (exit 0, no new commit). A later `mike deploy --push dev` leaves the root redirect alone.
5. Build: tip and 3a6b97e5 are byte-identical (node 24.12.0). main.js 1468956 B `4604d97c…12ce`, styles.css 454052 B `cd9f2a2b…49d1`. manifest/versions/package are correct.
6. Release notes: no false claims. Two imprecise sentences in line 8 (LOW-1, LOW-2). Every command name, setting path, number (ten pages, 30–120 %, 17 %) and docs URL checks out at the tip.
7. Tree hygiene: the worktree and the workspace `git status` are identical before and after my run. I ran nothing in the worktree.

---

## Findings

### BLOCKER / HIGH / MEDIUM
None.

### LOW-1: release notes, line 8: "statblock layout options" is two short of true
- File: `.superpowers/sdd/sc11-release-7-0-0/sc11-release-notes-7.0.0.md:8`, sentence: *"Seven more of the website's statblock layout options are available, with presets."*
- At the tip, two of the seven (Feature style, Stat line) are on the **Featureblock display** page, not on a statblock page (CHANGELOG.md:1795-1811, SC-123). The presets (Steel card / Sourcebook / Index card) are statblock-only (docs/settings.md:76-88).
- What goes wrong: a user hunts for seven new options under Statblock display and finds five.
- Fix (suggested text): *"Seven more of the website's display options for statblocks and featureblocks are available, and statblocks have three presets."*

### LOW-2: release notes, line 8: the preview "stays at the bottom of the page"
- Same line, sentence: *"A preview of the card you are changing stays at the bottom of the page."*
- At the tip the preview exists on **5 of the 10** pages (Appearance, Typography, Statblock/Featureblock/Feature display; docs/settings.md:10-14). It sits in the normal page flow at the end and does not dock or stay in view (src/views/settingsDeclarative.ts:253, "In-flow at the end of the page"; docs/settings.md:13 "it never scrolls on its own").
- Fix (suggested text): *"Five of the pages end with a live preview of the card you are changing."*

### INFO-1: SC-699 `until` and a future fix
- test/dom/framework/syncCompendiumBugs.test.ts:300. A fix might roll back a.md when the sync fails. Then this `until` times out after 8 s. The plain "current behaviour" test fails, which is the right "flip me" signal. The `test.failing` stays green because its inner test fails on the timeout, so it is green for a different reason. The pair as a whole still signals. No action.

### INFO-2: no `concurrency:` group on ci.yml (existing gap, slightly wider now)
- .github/workflows/ci.yml:90-91. If a develop docs deploy pushes gh-pages between the main step's two pushes, `set-default --push` is rejected as a non-fast-forward. The job then goes red after the deploy has already landed, and the root is not redirected. At release this is unlikely: develop == the release sha, so no develop push happens. `mike deploy` already had the same exposure. No action for 7.0.0. Optional backlog item: a workflow-level `concurrency: { group: gh-pages, cancel-in-progress: false }`.

### INFO-3: stale pre-mike pages stay at the gh-pages root
- `set-default` replaces only the root `index.html`. The live tree also holds the 2026-09-11 `gh-deploy` output at the root: `Features/`, `counter/`, `statblock/`, …, `404.html`, `sitemap.xml`. In the simulation they are still there after both commands. So old deep links (e.g. `/draw-steel-elements/counter/`) keep serving the stale pre-7 page instead of 404 or a redirect, and GitHub Pages serves the stale root `404.html` for every 404. This matches the ledger's ruling that dropped the old-slug stubs. If Scott ever wants the root cleaned, that is a one-time gh-pages commit that removes those paths.

### INFO-4: docs URLs in the release notes 404 for a few minutes
- Order is release first, then main push. `…/latest/migrating-to-7/` and `…/latest/known-limitations/` return 404 until the main push's docs job finishes. The r1 survey §3g already covers this. Both pages are present in the simulated 7.0.0 deploy (and under `latest/` as redirects). The known-limitations page title is exactly "What works and what doesn't yet".

### INFO-5: "ten pages" depends on the experimental switch
- 7 pref pages + Compendium, Links, Initiative tracker = 10 (GROUP_ORDER src/prefs/catalog.ts:132; the Authoring group is omitted while experimental is off, catalog.ts:665ff). With the undocumented switch on there are 11. The default is off, so the claim is true for users.

### INFO-6: workspace main checkout shows ` M draw-steel-elements`
- It was the same before and after my run (dse at 3a6b97e5, no `+`), so I did not cause it. It is probably another session's activity. The gitStatus snapshot at session start said clean.

---

## Evidence

### 1. CHANGELOG integrity (script `r3-clcheck.py`)
- Old 7.0.0 = old lines 20-1626 (1607 lines). New 7.0.0 = lines 3-2216 (2214 lines). File: 1814 → 2421 lines (+630/−23).
- Removed from the section (multiset): exactly 7 lines. They are the old heading, `pins pre-1.13 clients to 6.0.1`, the 4-line "Search compendium" bullet, and `looked in 6.0.1 and`.
- Added: 614 lines. All of them are covered by the bullets file's line multiset except 8: `## 7.0.0`, `Previously numbered 6.0.0.`, the 6.0.2 fixes (lines 1673, 1921), and the 4-line rewritten compendium bullet (1895-1898). Top-level bullets added: 81 = 80 + the rewritten one. All 80 bullet-file bullets are present, and the new section has 0 duplicated top-level bullets. No stray non-bullet lines were pasted.
- 6.0.x sections: the only diff is `-below ships as 7.0.0.` / `+above ships as 7.0.0.`. The tail from `## 5.1.1` to EOF is identical.
- "Search compendium" replacement: both names are registered and are not gated by the experimental switch. They are `src/authoring/compendiumInsert.ts:407` `'Insert Draw Steel: compendium reference'` and `:423` `'Insert Draw Steel: compendium block (snapshot)'`, registered unconditionally at main.ts:604. The block command's filter is limited to the three snapshot-able families (:432), which matches the bullet's "statblock, feature or featureblock".
- Wind-down: `git grep -i -E 'no longer (actively )?(developed|maintained)|wind[- ]?down|maintenance mode' cc14c530` → 0 hits. It is also absent from the release notes.
- Extraction: `sed -n '/^## 7.0.0$/,/^## 6.0.2$/p' CHANGELOG.md | head -n -1` → 2214 lines. It starts at `## 7.0.0` and ends with the last 7.0.0 bullet plus a blank line, with 1 `## ` heading (saved as `r3-notes-extract.md`).
- No experimental-surface terms in the 80 bullets (sidebar/pencil/edit form/form editor/experimental/edit button): 0 hits in bullet text.
- Spot-check of 10 bullets (source vs dse text, plus a code probe for some). All are accurate, user-facing, and in a sensible place:
  SC-643 (empty Destination; matches ws:234), SC-651 (ws:127), SC-629 (ws:172; "Total Failure" in OutcomeBandView.ts:13), SC-433 (ws:860), SC-533 ("about 40 % faster", ws:670), SC-379 (ws:998), SC-120 ("other ten", ws:1145), SC-277 (ws:1142, swatch sentence kept), SC-197 (ws:1222, trimmed to the one user-visible effect, sorting; `taunted` in src/utils/Conditions.ts:28), SC-417 (not in ws; checked against commits 91cf89fe/ae69587b/d7ba6beb/be4f0029/c49773d9: survivor-clamped kill count, pool 0 kills all, a heal never kills and is capped with the reason on Apply, a detail-row edit rebuilds the whole squad, "6.0.2 had all of these" matches the c49773d9 "against the 6.0.2 bug").
- Commit messages on the 4 commits: no Co-Authored-By or AI-attribution lines.

### 2. SC-699 test (`f5888bda`)
- The diff is +4 lines: 3 comment lines and `await until(() => h.vault.text(\`${ROOT}/class/a.md\`) === 'A1', …)` between the failed sync and `failWrites.clear()`. No assertion is changed or removed. The failWrites guard is still active while it waits, so the wait cannot let b.md succeed.
- Stress runs (each a full `npx jest --ci` of the file under `taskset`, 6 in parallel, 5 waves; exit codes appended from the script):

| run set | sha | pinning | pass / runs | failed tests |
|---|---|---|---|---|
| tip | cc14c530 | cores 0,1 | **30/30** | 0 |
| tip1core | cc14c530 | core 0 | **30/30** | 0 |
| base (control) | 3a6b97e5 | cores 0,1 | 29/30 | 1: SC-699 "current behaviour" (the CI flake signature) |

- Deterministic probes in a separate clone (dse-r3-probe). The harness change was a 60 ms delay on `class/a.md` create/createBinary, behind the env var `R3_DELAY`:
  - A, tip test + delay: exit 0 (2 SC-699 tests pass).
  - B, base test + delay: exit 1 (the plain test fails). This shows the delay hits the race and the tip's `until` removes it.
  - C/D, tip with `test.failing`→`test`, with and without the delay: exit 1 with `expect(windowTitles()).toEqual([])`, `Received ["This folder already has files in it"]` (line 314). The known bug still reproduces, and the `test.failing` fails for the right reason.

### 3. ci.yml (`cc14c530`)
- Diff: only inside `Deploy released docs (main → latest)`: 4 comment lines between `if:` and `run:`, plus `mike set-default --push latest` after the deploy line. The develop step is untouched. YAML parsed with PyYAML: the `run` block contains both commands.
- Runner prerequisites already exist for the step: `pip install mike` (:34; unpinned, mike 2.2.0 resolved, same as the live gh-pages commit), the git identity step (:40-43), and the explicit gh-pages fetch refspec (:66). After the deploy line, the local `gh-pages` branch already holds the deploy commit, so set-default builds on it.
- Simulation (`mike-sim/`, venv mkdocs-material 9.8.2 + roamlinks + rss + mike 2.2.0, all local):
  1. A bare `fake-remote.git` with `main`=cc14c530 and `gh-pages` = a parentless commit of the live gh-pages tree (fetched read-only from GitHub; tip 1557f311 "Deployed 3a6b97e to dev …"; root = stale pre-mike site; versions.json `[dev]`).
  2. Emulated checkout: `git clone --depth 1 --branch main`, the bot identity, and the explicit gh-pages fetch.
  3. The step's exact `run` lines → exit 0. The deploy commit 7d90a885 (parent = old tip) was pushed, then set-default commit bd9bf351 (parent 7d90a885) was pushed. Both pushes are fast-forwards (`merge-base --is-ancestor` confirmed). `latest` exists as an alias of 7.0.0 when set-default runs (versions.json after: dev, 7.0.0 [latest]).
  4. Root `index.html` = the mike redirect to `latest/`. `latest/index.html` redirects to `../7.0.0/`. The set-default commit touches only `index.html`.
  5. Re-run from a fresh emulated runner: exit 0, no new commits (both commands are no-ops).
  6. A later `mike deploy --push dev` leaves `index.html` and `versions.json` unchanged.
  7. `superpowers/` is not in the deployed 7.0.0 tree.

### 4. Release mechanics
- manifest.json: version 7.0.0, minAppVersion 1.13.0. versions.json: `{"6.0.2":"0.15.0","7.0.0":"1.13.0"}`. package.json: 7.0.0.
- `npm ci && npm run build` (tsc + esbuild production) under the dse devbox (node v24.12.0), in two scratch clones: exit 0 for both.

| sha | main.js | styles.css |
|---|---|---|
| cc14c530 | 1468956 B, `4604d97cbd0bad6eb3e1d696cc3507a9dd4a9a5d7b1d918b8d822e2c092312ce` | 454052 B, `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1` |
| 3a6b97e5 | identical | identical |

- None of the 4 commits touches src/ or CSS (diff stat: ci.yml, CHANGELOG.md, 5 PNGs, 1 test file). The 5 PNGs are valid PNGs with unchanged dimensions, each referenced from docs/getting-started.md or docs/rolling.md.

### 5. Release notes: claims checked at the tip
All true unless listed under LOW-1/LOW-2:
- Ten settings pages (INFO-5). Obsidian settings search (docs/settings.md:6-8). Typography page with fonts, text sizes, card size 30–120 % (`CARD_SCALE` src/prefs/scale.ts:31).
- `ds-scc` and the example code `mcdm.heroes.v1/kit/panther` (docs/compendium-reference.md:103). The two Insert command names (above). The `scc.v1:` fallback setting "Fall back to steelcompendium.io links" (SettingsTab.ts:671). `ds-montage` (montage/definition.ts:29). `/ds` trigger (authoring/suggest.ts:16). `Insert Draw Steel: …` for every advertised element (authoring/insert.ts:36). Field suggestions for initiative tracker, Stamina bar and Skills only (docs/known-limitations.md:30-31).
- Rolling: off by default (catalog.ts:629), Rolling page.
- Settings → Draw Steel Elements → Compendium → Sync, and the **Sync compendium** command (main.ts:608). The release setting is cleared (docs/migrating-to-7.md:35).
- Migration window: title "Move your compendium to the 7.0.0 layout" (CompendiumMigrationModal.ts:85). Buttons Not now / Sync without moving / `Move N file(s)` (:161/:175/:186). Moved / modified / blocked / unmapped counts (:99-119). Backup folder `<name> backup (pre-7.0.0)` (CompendiumMigration.ts:225). Report note (CompendiumMigration.ts:182-197). **Migrate compendium from the pre-7.0.0 layout** (main.ts:625).
- 17 %: the migration map says the final release has 2036 of 2443 paths mapped (83.3 %), so 16.7 % are unmapped (docs/compendium-migration-map.md:11; docs/migrating-to-7.md:121).
- `roles:`→`role:`+`organization:`, `ancestry:`→`keywords:`, with a console.warn and "removed in 8.0.0" (src/model/StatblockConfig.ts:46-49).
- Legacy alias removed (main.ts:616-618 comment; migrating-to-7.md:42). Stamina Bar header gone and `collapsible: false` honoured (migrating-to-7.md:256-259).
- Docs URLs `/draw-steel-elements/latest/`, `…/latest/migrating-to-7/`, `…/latest/known-limitations/`: all three are present in the simulated deploy.

## Artifacts (scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-r3-review/`)
- `r3-clcheck.py`, `cl-old.md`, `cl-new.md`, `r3-notes-extract.md`, `r3-bullets-index.txt`: CHANGELOG checks
- `r3-build.sh`, `r3-build-out.txt`, `r3-build-dse-r3-*.log`: builds and hashes
- `r3-stress.sh`, `r3-stress-1core.sh`, `r3-probe.sh`, `stress/` (`tip-exits.txt`, `tip1core-exits.txt`, `base-exits.txt`, per-run `.json`/`.log`, `probe-*.log`): SC-699
- `mike-sim/` (`fake-remote.git`, `runner`, `runner2`, `step.sh`, `step1.log`, `step2.log`, `step3-dev.log`): ci.yml simulation
- Clones: `dse-r3-review` (tip), `dse-r3-base` (3a6b97e5), `dse-r3-probe` (tip + harness delay + flipped/base test copies; scratch-only edits)
