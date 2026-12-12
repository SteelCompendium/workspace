# SC-11 — Cut the DSE 7.0.0 release — decisions ledger

Owner: Fable ticket-owner. Worktree: `/home/scott/code/steelCompendium/worktrees/sc11-release-7-0-0`
(every submodule on branch `sc11-release-7-0-0`; dse cut from develop `294372be`).

## Standing orders (verbatim)

- 2026-07-31, Scott (docs/working-preferences.md): *"Do not make any tags (even rc tags... that's how we got into the mess)."*
  No tags. No GitHub releases. Not even an RC or pre-release tag. Tagging is Scott's action alone.
- Pushing to dse `main` is part of the release (it fires the docs deploy), so it is Scott's to run too.
- 2026-08-16 (SC-11 amendment): "before cutting, add one step at the top of the staged sequence — **regenerate the docs screenshots at the cut sha**: `npm run docs-shots` ... eyeball the changed images under `docs/Media/` ... commit them ... Scott's requirement from SC-142: the release ships with a fresh screenshot set. ... as always, re-run the full battery at the final cut sha."
- 2026-08-16 (SC-11 amendment #2, SC-163): "`git push origin <release-sha>:refs/heads/main` — That fast-forwards `main` to the release point AND fires the docs deploy ... Then tag/publish as already staged — your action alone."

## Rulings (verbatim, dated)

- 2026-12-12, Scott (relayed by dispatcher), to "Release prep: shall I start an owner on SC-11? It would finalize the 7.0.0 CHANGELOG heading and write the release notes. It would also stage the exact commands for you: build the files, `gh release create 7.0.0`, and move dse main up to develop, which also publishes the docs. It would prepare everything and run nothing, since tagging and releasing stay with you.": **"Sure thats fine"**
- 2026-12-12, Scott, to "should the 'no longer actively developed' line go into the plugin's README, docs or 7.0.0 release notes?": **"skip for now. I will likely make a few hotfix releases in the coming weeks/months. Also others has asked to make PRs and I said I would merge"**
  → NO "no longer actively developed" line anywhere in the plugin README, docs, CHANGELOG or release notes.

## Owner decisions

- 2026-12-12: Release sha = dse `develop` tip at the moment prep finishes (after the parallel test-only e2e-id fix CTR-U01/CTR-W01/CTR-W02 lands, if it lands first). Our branch rebases onto it before the final battery.
- 2026-12-12: Agents do the prep commits on our branch (CHANGELOG finalize + docs-shots refresh), so Scott's sequence after landing is only: build from clean checkout → push main → gh release create.

## Worker roster (author-independence)

- r1 survey + release-notes draft + mechanics: orchestration:reviewer (Opus) — read-only, authors notes draft.
- r1 docs-shots refresh: orchestration:implementer (Sonnet) — authors the docs(media) commit.
- Planned r2: implementer (same as docs-shots, resume) applies CHANGELOG edits from the r1 survey + runs the full battery on the final tip; reviewer (r1 survey identity is OK — it authored no commits) does a scoped review of the CHANGELOG diff.

## Footguns carried into briefs

- 2026-12-12 (dispatcher, SC-725): once `npm run docs-shots` has run in a worktree, lifecycle G-S97 fails there. Before ANY lifecycle run in sc11-release-7-0-0, move `demo-vault/DS Compendium` and `demo-vault/Harness` aside (mv to a literal scratch path), and put them back after. dse-verify CURRENT notes it. → must be in the r2 battery brief.

## Round results

- 2026-12-12 r1 docs-shots (implementer): commit `eb7b4c5c` on base 294372be — 5 PNGs changed, all capture noise (dice rolls differ; two frames lost hover chrome = cleaner; one transparency edge fix). 46 others byte-identical. Owner eyeballed the contact sheet: confirmed, nothing broken.
  - Follow-up "seed the dice in the two rolling screenshots": DROPPED — cosmetic diff noise on a rarely-run script, no user impact.
  - Follow-up "docs-shots writes `showRibbon: true` into tracked demo-vault/.obsidian/appearance.json": DROPPED — worker restored it; one-line `git checkout --` at worst; not worth a ticket in wind-down.
- 2026-12-12 (dispatcher): SC-734 landed. NEW BASE dse develop `3a6b97e5` (comment-only commit in e2e/specs/counter/counter-bugs.e2e.ts; main.js + styles.css byte-identical to 294372be, so docs-shots stay valid). Workspace origin/main `cb5f035f`. No other landings queued ahead. Baselines at 3a6b97e5: e2e 1006/1022 ok, 0 failed, 16 known-bug, coverage 558/558; jest 15413/2; lifecycle 63/64 (G-S112 = SC-719); shots 656; freeze 280/280; parity 0/0/24. r2 rebases eb7b4c5c onto 3a6b97e5.
- 2026-12-12 r1 survey (reviewer): 80 user-facing bullets missing from dse 7.0.0 section (79 in workspace Unreleased only + SC-417 in neither); 4 factual errors (dse CHANGELOG line 17 "below"→"above" after the move; 1083 + 1331 "6.0.1"→"6.0.2"; 1306 nonexistent command "Search compendium"); reorder 7.0.0 to top as bare `## 7.0.0` with a "Previously numbered 6.0.0." sentence. Release notes draft owner-read: good; one tweak (BRAT line). Plugin CI red on develop since SC-653 (SC-699 known-bug pair in test/dom/framework/syncCompendiumBugs.test.ts inverts in CI). Docs gh-pages lost mike layout 2026-09-11; root needs `mike set-default --push latest` after the main push.

## Owner rulings on r1 findings (2026-12-12)

- Apply the 80 bullets + the 4 factual fixes + the reorder. FOLD into r2.
- The 28 existing dse CHANGELOG lines describing sidebar/edit-form (experimental-switch-only) surfaces: LEAVE — the 1600-line CHANGELOG is the developer record; the release notes (what users read) already exclude them. Not worth the churn/risk at release.
- Step order: publish the GitHub release FIRST (`--target <full release sha>`, `--latest`), THEN push main. Reason: Obsidian's updater reads manifest.json at the default branch (main) HEAD and downloads assets from the release whose tag equals that version; main-first offers 7.0.0 to ~all users with no files to download. This supersedes only the ORDER in the 2026-08-16 amendment #2 ("Then tag/publish"); the push itself is unchanged and still Scott's. Explain in the comment.
- `mike set-default --push latest`: a gh-pages push = deploy → staged as a command for Scott, not run.
- SC-699 CI-red pair: diagnose now (reviewer, read-only). If the fix is test-only and small, fold into this branch before the final battery; otherwise file a ticket and tell Scott main's Plugin CI will be red.
- Release notes BRAT line: replace "Obsidian's own updater does not move a release candidate to 7.0.0" (unverified claim) with a neutral instruction.
- 2026-12-12 (owner, supersedes "mike set-default staged as a command for Scott" above): ~~staged as a command for Scott~~ superseded → FOLD into this branch: add `mike set-default --push latest` after the `mike deploy ... latest` line in dse `.github/workflows/ci.yml` (main-only step). Idempotent; the release's own main push then fixes the docs root redirect with no extra Scott step. Covered by the round-3 review.
- Old-slug redirect stubs (orphaned gh-pages commit 0b3752f): DROPPED — those old 6.x deep links have 404'd since 2026-09-11 with no reports; not worth a gh-pages write at release.
- Release notes final text: `sc11-release-notes-7.0.0.md` (draft + BRAT tweak). Full text also goes in the SC-11 comment so the ask is self-contained.
- 2026-12-12 r2 (implementer): rebased onto 3a6b97e5. Branch commits: `c354a291` docs(media) (was eb7b4c5c), `fd4b8ef7` docs(changelog) finalize 7.0.0 (moved to top, bare heading + "Previously numbered 6.0.0.", 80 bullets added, 4 factual fixes; "Search compendium" → the two real Insert commands). Battery not yet run. Report: sc11-r2-changelog-report.md.
- 2026-12-12 r1b CI diagnosis (reviewer #2, aaae5bdd): jest red = race in the SC-699 test itself (Promise.all write of a.md can land after the failed sync rejects; exposed by SC-653). SC-699 is NOT fixed — keep the known-bug pair. Prescribed 4-line test-only `await until(...)` in test/dom/framework/syncCompendiumBugs.test.ts (diff: scratchpad/sc11-r1b-ci/sc699-fix.diff). Owner ruling: FOLD into this branch (test-only, makes main's jest job honest). Author of the diff = reviewer #2 → it must NOT review round 3; a fresh reviewer does.
- e2e job on GitHub fails one different spec on most develop pushes → filed SC-735 (Backlog, related to SC-11). OUT OF SCOPE for SC-11; tell Scott main's Plugin CI e2e job may show red.
- 2026-12-12 r3a (implementer): `f5888bda` test(SC-699) fix, `cc14c530` ci(docs) set-default. Tip `cc14c530` on base 3a6b97e5. Branch = c354a291, fd4b8ef7, f5888bda, cc14c530.
- r3 review → fresh orchestration:reviewer (#3; neither r1 survey nor r1b author). Brief: sc11-brief-r3-review.md. r3b battery → implementer (resume).
- 2026-12-12 r3 review (reviewer #3): LAND-READY. 0 blocker/high/medium. LOW-1/LOW-2 (release-notes wording, settings line) → owner applied the prescribed text to sc11-release-notes-7.0.0.md. INFO-2 (ci.yml has no concurrency group; a develop deploy between the two main-step pushes could make set-default non-FF) → DROPPED: at release develop == release sha, so no develop push races it; a failed set-default is re-runnable. INFO-1/3/4/5 → no action (INFO-4: latest/ links 404 until the main-push docs job finishes — say so to Scott). Build at tip byte-identical to 3a6b97e5: main.js 1468956 B sha256 4604d97c…12ce, styles.css 454052 B sha256 cd9f2a2b…49d1.
- 2026-12-12 r3b battery (implementer) at cc14c530: ALL MATCH — tsc/lint clean; jest 15413/2; lifecycle 63/64 (G-S112 = SC-719 only; SC-725 folders moved aside); e2e 1006/1022 ok, 0 failed, 16 known-bug, 558/558; shots 656; freeze 280/280; parity 0/0/24. Report sc11-r3b-battery.md.
- LAND-READY: branch sc11-release-7-0-0, dse tip cc14c530dbcbbaac53898318804577476420e176. Staged release sha = that tip (lands FF onto develop 3a6b97e5).
- 2026-12-12 chore dry-run of release steps 1/2/4: all OK; build hashes MATCH; main push is FF (e38d4de4 ancestor of cc14c530).
- 2026-12-12: posted the release-ready comment (sc11-comment-release-ready.md) on SC-11; state In Progress + Needs Review. Description patched to point at it (the stale inline command stays, marked stale). Waiting on: dispatcher landing, then Scott's run of the five steps. After he releases: promote workspace CHANGELOG Unreleased → dated 7.0.0 header, close SC-11, update handoff.
- 2026-12-12 LANDED (dispatcher): dse develop `cc14c530` (FF from 3a6b97e5, sha unchanged = staged release sha); workspace merge `833f3961` (pointer bump `af870e2c`), bookkeeping `2534d931`. wt-finish hit the gitlink "commits don't follow merge-base" variant; finished by hand per land-stack. dse main still `e38d4de4`; no tag, no release. Ledger copied to docs/superpowers/dse-overhaul/build-ledgers/sc11-release-7-0-0/; this dir stays for Scott's commands. Worktree removed. dse-verify CURRENT = cc14c530 with r3b numbers. SC-11 stays In Progress + Needs Review until Scott releases; then resume for workspace CHANGELOG promotion, close-out, handoff.
- 2026-12-12, Scott (relayed verbatim by dispatcher): **"Lets cut a new rc (make sure NOT to release 7.0.0 full)."** → 7.0.0-rc.4 BRAT pre-release from dse develop cc14c530, cut by the dispatcher on Scott's in-session go (rc procedure, docs/working-preferences.md; pre-release, not Latest; main untouched). Owner task: write rc4-notes.md only (shape = rc.2/rc.3 body). The 7.0.0 notes + commands file stay unchanged for the final release.
- 2026-12-12 rc.4 notes (reviewer #4 draft → owner): rc4-notes.md ready. Owner rulings: FLAG A (SC-678 mid-word field-name pick still doubles the word; still test.failing at cc14c530) → kept in rc.4 AND added to sc11-release-notes-7.0.0.md Known issues (a factual correction; the SC-11 comment's collapsed copy lacks this one line — the file is what the command uses; mention at final close-out). FLAG B → replaced the unverified updater claim with the neutral BRAT/community-store line. FLAG C → docs rewrite stays under Behind the scenes (rc.3 shape). FLAG D (SC-702, SC-703, SC-699 not in known issues) → DROPPED: rare edge cases (link setting off / focus after a phase change / only after a failed first sync); not worth a user-facing line.
- 2026-12-12, Scott (relayed verbatim by dispatcher), re community PRs #83/#84: **"1. they can go in now and we can get another rc out the door and we restage adn check again."** / **"2. we can keep this as a menu item - we can include that before 7.0.0 goes out the door"** / **"3. Can we land #83?"** → dispatcher squash-merged #83 `8f503043` (ds-it creature without `amount` counts as listed instances or 1; GH #27 closed) and #84 `326bc19c` (negotiation ⋮ menu Reset item; GH #21 stays open). dse develop = `326bc19c`; workspace main `deb9a688`. Dispatcher battery on a tree byte-identical to 326bc19c (local merge 6df40f15): tsc/lint clean; jest 15432/2; e2e 1008/1024 ok, 0 failed, 16 known-bug, 560/560; lifecycle 63/64 (G-S112 = SC-719); shots 656 (byte-identical to cc14c530); freeze 280/280; parity 0/0/24. Owner tasks: rc5-notes.md (changes since rc.4 = cc14c530); restage final 7.0.0 at 326bc19c (commands SHA + hashes, 7.0.0 notes); check again.
- 2026-12-12 rc5-notes.md written by owner (2 changes: #83 amount, #84 Reset argument; rc.4 header/known issues carried; migration link pinned to 326bc19c).
