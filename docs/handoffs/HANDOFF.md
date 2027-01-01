# Handoff — Steel Compendium workspace (canonical router)

> # ⛔ NEVER TAG OR RELEASE `draw-steel-elements`
> **Standing order (Scott, 2026-07-31):** *"7.0.0 will not be ready to cut until the visual
> overhauls to DSE are fully complete. Do not make any tags (even rc tags... that's how we got
> into the mess)."*
>
> No tags. No GitHub releases. **No RC or pre-release tags either.** `6.0.0-rc1` shipped as a
> regular release, auto-updated ~120 users onto an RC, and got the plugin **delisted from the
> community store** — costing a permanently retired major version and a throwaway `6.0.1`.
> Releasing is **Scott's action alone**: prepare the commands, never run them. Betas use BRAT.
> Full rule: [`../working-preferences.md`](../working-preferences.md) → "Deploy & landing".
>
> **Release gate: 7.0.0 ships only when SC-97 (Steel UI parity) is complete.**

> **2026-11-27 — project wind-down.** Scott: MCDM said he needs to shut down (their community policy bars AI use). Plan: finish the DSE 7.0.0 release. **Revised 2026-12-10, Scott: "The deferred tickets will be worked on after 7.0.0 - do not delete them"** — keep every `Deferred from 7.0.0` ticket, worktree and branch. Both home pages (steelcompendium.io and /v2) now carry a "no longer actively developed" notice (v2 `457b617f5d`, org site `2e587120`, workspace `c34ec65f`; deployed and checked live). **2026-12-12, Scott, asked whether the plugin README, docs or release notes should get that line:** "skip for now. I will likely make a few hotfix releases in the coming weeks/months. Also others has asked to make PRs and I said I would merge". So no notice in the plugin. Hotfix releases after 7.0.0 are expected, and community PRs will be merged.


### 2026-12-24 — unattended ticket session (dispatcher roster; IN FLIGHT)
Scott, 2026-12-24: at work, few design answers; "pick up tickets and work through them". Owners run on **Opus** this session (his Fable quota is limited), picked by title: clear bugs, no `question`/`needs review`, no open PR.
- **Landed (19), none deployed, none published:** DSE #288; SC-415, SC-746, SC-747, SC-749, SC-752 (data-sdk-npm `v3` `8b14cf1`); SC-412, SC-394, SC-413, SC-748, SC-753, SC-705, SC-751, SC-418, SC-452, SC-758, SC-756, SC-759 (steel-etl `main` `9d8e18d`); SC-285 (workspace docs). Each ledger: `docs/superpowers/dse-overhaul/build-ledgers/<worktree name>/`.
- **Scott's to veto before the next deploy:** SC-418 added 12 Conduit 4th-level domain feature codes (registry 3,109); SC-759 replaces unified `chapter/perks.md` and `chapter/rewards.md` with one file per book (`chapter/heroes/perks.md`); SC-746 declared the SDK not meant to read published `md` files.
- **Scott's actions:** `just deploy` (SC-413's API urls and every steel-etl fix above go live only then); the next SDK release (five SDK fixes under Unreleased).
- **Also landed after the list above:** SC-760, SC-755 (steel-etl `main` `f1db0fd`), DSE #266 (dse `develop` `480d0381`, Plugin CI run 51637405803 not yet read).
- **Resumed 2026-12-24 after the limit reset.** SC-761 landed (steel-etl `main` `8235c7b`). Plugin CI on the #266 commit `480d0381` (run 51637405803) is green.
- **Landed since the reset:** SC-757, SC-345, SC-765, SC-766, SC-768, SC-762, SC-764, SC-769, SC-771, SC-772, SC-773, SC-774, SC-775, SC-346, SC-777, SC-778, SC-776, SC-781, SC-779, SC-782, SC-783, SC-785, SC-787, SC-793, SC-792, SC-342, SC-314, SC-803, SC-369, SC-313 (steel-etl `main` `e4c2b0f`); SC-420, SC-805 (data-sdk-npm `v3` `c414811`); SC-745, DSE #339, SC-740, DSE #352, DSE #221, DSE #251, DSE #360, DSE #353, DSE #334, DSE #366, DSE #342 with #365, DSE #358, DSE #246, DSE #249, DSE #368, DSE #356, DSE #324, DSE #371, DSE #372, DSE #349, DSE #377, DSE #262, DSE #379, DSE #367, DSE #200, DSE #181, DSE #370, DSE #378 (dse `develop` `c3bf15d7`, Plugin CI green on it, run 52033269980, no re-runs; the #370 run 52020623143 needed one `shots-freeze` re-run for the same 503 in setup; the gh367 `evidence/` dir, 3.1 MB, is only in `.superpowers/sdd/gh367/evidence/` on this machine; the #349 run 51912552357 needed one `shots-freeze` re-run for a 503 in setup). 83 landed in all; none deployed, released or published.
- **Waiting on Scott's decision:** SC-806 (sc-md featureblocks fail the schema; options A/B/C with a recommendation of A are in the ticket comment; no code written; ledger `build-ledgers/sc806-sdk-scmd-featureblock-schema/`).
- **More for Scott to veto before the next deploy:** **SC-313 changes the published data shape** (plain features/traits get one `effects` entry per paragraph, list or table, 273 of 984 change; full text moves to `metadata.content`; anyone reading `effects[0].effect` as the full text breaks; plugin boxes get taller). Revert steel-etl `e4c2b0f` before deploying if unwanted. SC-772 added the code `mcdm.heroes.v1/rule.treasure/imbue-weapon` (registry 3,110). **Held v2 patches** (SC-767, apply with or after the deploy): `build-ledgers/sc345-search-echelon-lore/sc345-v2.patch` and `build-ledgers/sc346-search-noise/sc346-v2.patch`. Also held: `build-ledgers/sc802-downtime-project-name-twice/sc802-v2.patch` plus `sc802-workspace.patch` (SC-802, with SC-799's fix inside: the 16 downtime project pages show the name once; ticket In Progress + `Needs Review`; cannot go live without SC-796). **Apply order the SC-802 owner tested** on v2 `b890d08a2a`: SC-345, SC-346, SC-782, SC-791 (plain diffs: `git apply --index`, commit each), then SC-796, SC-802 (`git am`); push v2 (deploys); then on workspace main `git am -3` the SC-796 workspace patch, then SC-802's (plain `git am` fails on SC-796's); close SC-796, SC-802, SC-799. Optional, also held: `build-ledgers/sc314-effects-bullet-list-flattened/sc314-r1-v2-list-bottom-margin.patch` (SC-314; removes about 19px of extra space under cards that end in a list). Also held: `build-ledgers/sc796-downtime-project-export-buttons/sc796-v2.patch` plus `sc796-workspace.patch` (SC-796, permalink/pin/MD/PNG buttons on the 16 downtime project pages and a PNG-download fix on every card page; whole fix in v2, ticket In Progress + `Needs Review`; `git am` the v2 patch on v2 main, then the workspace patch (CHANGELOG, `DESIGN.md`), never before, its text is untrue until v2 is pushed). Also held: `build-ledgers/sc791-search-html-codes/sc791-v2.patch` (SC-791, search results show codes such as `&lt;`; the whole fix is in v2, ticket left In Progress + `Needs Review`; any order with the others; whoever applies it adds the line in `sc791-changelog-bullet.md` to `CHANGELOG.md`). Also held: `build-ledgers/sc782-free-triggered-action-label/sc782-v2.patch` (SC-782; before or after the deploy; until applied, Search & Filter on the Features page keeps the old labels; when applied, remove the last sentence of the SC-782 bullet in `CHANGELOG.md`). SC-770 (remove `roamlinks`) and SC-754 need a v2 push, so they are his.
- **In flight:** none. `gh359` LANDED 2026-12-27 (dse `develop` `f70afc0b`, workspace merge `0dd5c797`; `just release` removed, `prep_release` writes all four version files; CHANGELOG prep done under `## Unreleased`; rc notes at `build-ledgers/gh359/gh359-rc-notes.md`; Plugin CI green on `f70afc0b`, run 52226105153; the #382 merge run 52223180923 went green on a re-run after one `NEGO-O22` e2e red, filed as #385). 84 landed in all. **`7.1.0-rc.1` PUBLISHED 2026-12-27** from `f70afc0b` as a pre-release, not Latest (Latest is still 7.0.7, dse `main` still `e3815d85`); sha256 `main.js` `e89a16b2…`, `styles.css` `bd055e86…`; notes = `build-ledgers/gh359/gh359-rc-notes.md`. Scott is hand-testing; the final 7.1.0 needs his explicit go. **Scott, 2026-12-27, in-session: "lets get ready for a 7.1.0 rc release. Update the changelog in preparation; handle #359; then cut the rc release."** After `gh359` lands and Plugin CI is green on that commit, the dispatcher cuts `7.1.0-rc.1` by `docs/working-preferences.md` → "How a beta is shipped safely" (pre-release, not Latest, `main` untouched, version only in the uploaded manifest copy). Earlier: **Scott, 2026-12-26: finish these four and pause; start no new tickets.**
- **PRs, 2026-12-27 (Scott: merge what is ready, post the 337 findings, re-review 329, review 382-384):** merged by squash 363 `0db6dcb8`, 362 `f218ad59`, 364 `8c4c433f` (dse `develop` `8c4c433f`; issues #270, #269, #278, #361 closed; their CHANGELOG entries are in the PR bodies, to write at release; Plugin CI: see the end of this line). 337: findings and the tested diff posted as a PR comment (issuecomment-8137070766); waits on the contributor; a feature, for the next minor. 329: re-reviewed at `f766f0d3` (merge), squash-merged as `58b9c13a`, #238 closed; **the next plugin release is now a minor**; its `[FEATURE]` CHANGELOG entry (reviewer's wording, not the PR's `[FIX]` one) is to write at release, with the note that 7.0.7 and earlier show an error card for a note that uses a `squad_id`; worktree `pr-review-init` removed. Plugin CI is green on all four merge commits (`0db6dcb8` run 52211671042 after one `shots-freeze` re-run for the setup 503; `f218ad59`; `8c4c433f`; `58b9c13a` run 52213083533). The workspace pin for `draw-steel-elements` is still `c3bf15d7`; bump it at the next landing. 382, 383, 384: reviewed (merge, all three) and squash-merged as `5cc328c0`, `fb40227f`, `28e575db`; #236, #211, #206 closed; dse `develop` is `28e575db`; Plugin CI runs 52223180923, 52223203863, 52223225421 not read yet; the `gh359` owner is adding their CHANGELOG entries. Beside the diffs, not filed: the Edit form drops a YAML `# comment` line on save (also on `c3bf15d7`; compare #227); no shot shows the open Recoveries popover.
- **2026-12-28:** PR 337 re-reviewed at `99b58672` (verdict merge; negative controls red as expected; four rare low-severity paths filed as #388, probes at `build-ledgers/pr-review-2026-12-26/pr337-rereview-probe.test.ts.md`), squash-merged as `509e07ee`, #277 closed by hand. Its CHANGELOG entry landed as `a105fb3d` (worktree `pr337-changelog`, workspace merge `0f401c0e`, removed). Plugin CI green on `509e07ee` (run 52308020072) and `a105fb3d` (run 52308168736). **`7.1.0-rc.2` PUBLISHED 2026-12-28** from `a105fb3d` on Scott's in-session go ("If the 337 review passes, lets get it merged and cut a rc.2 release"): pre-release, not Latest; Latest still 7.0.7, dse `main` still `e3815d85`; sha256 `main.js` `228dd222…`, `styles.css` `bd055e86…`. No open PRs. Filed for Scott: DSE #387 (release-notes format with issue links; plugin and site link to the release pages; three choices open in the issue) and SC-817 (the v2 site half). The final 7.1.0 still needs his explicit go.
- **2026-12-29: 7.1.0 RELEASED** on Scott's in-session go ("If not, I think we should cut 7.1.0"; no bug reports against rc.1 or rc.2). Release commit `30db9c60` (worktree `rel-710`, workspace merge `9cf2feea`, removed); Plugin CI green on it (run 52569334446); published as Latest, tag `7.1.0` on `30db9c60`; sha256 `main.js` `228dd222…` (identical to rc.2), `styles.css` `bd055e86…`; dse `main` fast-forwarded `e3815d85` → `30db9c60`. `CHANGELOG.md` has no `## Unreleased` header now: add one with the next entry. Reviews running on PRs 389, 390, 391, 392, 393, 394 (three `orchestration:reviewer` agents, scratch under the session scratchpad `pr-review-*`); nothing merged yet.
- **PR reviews, 2026-12-29 to 12-31 (nothing merged or posted; merging waits on Scott):** verdicts from three `orchestration:reviewer` agents, patches in `build-ledgers/pr-review-2026-12-29/`. 389 (`12b23439`) merge first; 390 (`42ddc41b`) merge after 389 with `combined-lint-fix.patch` (unused `knownBug` import breaks lint once both are in). 392 (`a0730db3`) merge; side effects to state in its CHANGELOG entry: a link in a `ds-*` block's own YAML no longer opens from the editor, nor one after a stray backtick on the same line. 393 (`fffe0dfe`) ask for a change: a quoted block above the main one now wins, so a tracker referencing such a note errors or shows the wrong creature; `suggested-393-unquoted-first.patch`. 391 (`f6f0b15f`) merge; optional `suggested-391-form-pin.patch` (edit-form Save refused, `experimental` only). 394 (`d9f57a10`) merge after 391 using `394-rebased-onto-develop-plus-391.patch` (one conflict in `writeBlock`, one test line); trim its CHANGELOG entry; decide whether it closes #210. All ten commits carry an AI trailer: write the squash messages by hand; close issues by hand. Second batch, reviewed 2026-12-31, all verdict merge, no blocking findings: 395 (`6f63499e`; reaches all users through the in-note save scanner, not only the sidebar: say so in its CHANGELOG entry), 397 (`b8a33f92`; `experimental` only; optional `suggested-397-stale-body.patch`), 396 (`9fc0a076`; a low pre-existing gap to add to #398: a fence in a quote indented under a list item is missed), 400 (`11cd107e`; e2e driver only, fixes #399). They merge cleanly with each other and with 389-394; the only conflict in the set is 391 with 394.
- **2027-01-01, Scott: merge the nine ("yes, agreed").** Squash-merged with hand-written messages, issues closed by hand: 391 `00415e0e` (#381), 392 `d175f54d` (#110), 395 `348c597d` (#203), 396 `fbe45414` (#259), 397 `52c8ce45` (#374), 400 `f0518a7e` (#399), 389 `7bc0c428` (#275), 394 `cf05d77a` (#141), 390 `d5986500` (#146). dse `develop` had moved to `7353d7b8` (another session's review-warning cleanup), so 389 was rebased (two e2e spec conflicts: the PR's assertions kept), 394 rebased onto 391 (the `undo` capture goes inside `if (!held)`; reviewer's test-line fix applied), 390 rebased with the unused `knownBug` import dropped; each was pushed to the contributor's branch with `--force-with-lease` and merged after its PR CI went green. Plugin CI green on every merge commit through `cf05d77a`. CHANGELOG entries for the batch landed as `7f1b8e31` (worktree `pr-batch-changelog`, workspace merge `b1fe089f`, removed); 397 and 400 have none (`experimental` only, test only). **Open with Scott:** 393 (take the reviewer's "unquoted block wins" patch, or accept "first block wins" and warn in the changelog; nothing posted yet); #210 left open (394 gives the notice and keeps the unsaved value, it does not revert the card, and does not cover a refused write). New, unreviewed: PRs 401, 402.
- **Queue, not started:** DSE #342, #334, #249, #246, #324, #349, #353, #355, #358, #359, #360; SC-763. Held as design calls: SC-750, DSE #354 and #357 (wait on a data release).
- **Footnote:** v2 `origin/main` is at `b890d08a2a` (AI-disclosure banner) while workspace `main` pins `86f1b88990`; left alone.

### 2026-12-24 — draw-steel-elements#251: the open sidebar card follows an outside edit to `prefs:` or the collapse keys (LANDED 2026-12-24, dse develop `484c31e4`; NOT released)
- **Cause:** the sidebar's in-place refresh used the fresh `prefs:` and collapse keys only for the next save; the open card kept those of its first draw.
- **Fix:** `applyReservedKeys` (`src/framework/pipeline.ts`), called by `SidebarPanel` after the pending save has settled. Attributes become what a fresh draw would stamp. The fold is resolved again only if a collapse key changed. The review found that a montage or initiative tracker with its own window open ignored the edit; fixed.
- **Rule:** the reader's own fold still beats a changed `collapsed:` line, as measured on the in-note block. An edit to any other line never moves the fold.
- **No CHANGELOG entry:** the sidebar is behind `experimental` (#173).
- **Filed:** #356 (a pinned statblock is cut off at sidebar width), #365 (lifecycle `G-S61` can go red on any branch; a tried patch is in the issue). Measurements added to #342.
- **Not verified:** popout windows, mobile, a real print during a refresh.
- **Ledger:** `docs/superpowers/dse-overhaul/build-ledgers/gh251-sidebar-prefs-outside-edit/`. Gate numbers: dse-verify CURRENT.

### 2026-12-24 — draw-steel-elements#221: embedded tracker at 0/30 after Reset encounter was already fixed by SC-576; now tested
- **Finding:** never embed-specific. SC-576 (in 7.0.0) redraws from the written note. No product change, no CHANGELOG entry.
- **Tests:** INIT-X08 (Reading view), INIT-X09 (Live Preview). Red on the `97a9c93b` source, on Obsidian 1.14.4 and 1.15.1.
- **Not probed:** hover previews, canvas, pop-out windows, mobile.
- **Ledger:** `gh221-embedded-tracker-reset-stamina/` (copy to `build-ledgers/`).

### 2026-12-24 — draw-steel-elements#352: old `roles:` blocks keep Retainer, Companion and Champion
- **Fix:** the legacy-key shim's organization set (`src/model/StatblockConfig.ts`) now has the SDK reader's nine names (SC-415). `[Retainer, Harrier]` in either order shows "Retainer Harrier". `docs/statblock.md` lists all nine.
- **Known, accepted:** a list with two organizations, one of them a new name (`[Minion, Champion]`), now shows only the last. One combined entry (`- Harrier Retainer`, the old compendium's form) is not split; the card shows both words as before.
- **Not verified:** an old `roles:` block in a real Obsidian; shots, freeze, parity.
- **Ledger:** `gh352-statblock-roles-organization/` (copy to `build-ledgers/`).
- **After landing:** fill the sha, gate line and CI link in `gh352-closing-comment-draft.md`, post it, close #352, remove its `in progress` label.

### 2026-12-24 — draw-steel-elements#339: the migration report note no longer claims links were updated when they may not have been (LANDED 2026-12-24, dse develop `ceb80e08`; NOT released)
- **Fix:** the setting read in the Move click travels window -> `main.ts` -> `execute` -> report. Off or unreadable: how to fix a link, plus old and new path of every moved file. The end-of-run Notice and two docs pages made the same claim and are fixed.
- **Rule:** the plugin cannot see the user's answers to Obsidian's prompts, so the text never says more than "only if you told it to". `linksSentence` is shared by the window and the note.
- **Filed:** #353. Known: #269. **Not verified:** unreadable setting in real Obsidian, macOS, Windows, phones.
- **Ledger:** `gh339-migration-report-links/` (under `docs/superpowers/dse-overhaul/build-ledgers/`).

### 2026-12-23 — draw-steel-elements#340: two cards in one embed or hover preview both keep saving (LANDED 2026-12-23, dse develop `f657ae67`; after 7.0.6, NOT released)
Goal: with two different counters in one embedded or hovered section, a + on one stopped the other from saving until the note was reopened (clicks lost).
- **Cause:** after Alpha saves, Obsidian keeps Beta's card and gives it the new section text. `rebaseCardPin`'s drawn-from check (SC-607) laid that new text over the note as it was when the card was mounted, so it never matched again and every write was refused. Any two cards that save, all four places (embed and hover, Reading view and Live Preview).
- **Fix:** the snapshot keeps the section text and the card's line of the mount too, and those are compared. The strict line map and the twin rule still decide. The review found one regression in the first version (a save landing 220-285 ms after a hover starts), fixed in the last commit. Rule: dse-verify, "The part of the MOUNT, not of now".
- **Proof:** unfixed, jest 25 of 33 red and all 6 cells of the new lifecycle scenario `G-S340` red; fixed, all green. Randomized model, 120,000 sequences: no outside edit overwritten.
- **Accepted:** residual R2 (SC-621: the drawn section deleted while an identical one takes its name) can now also happen after another card's save, as it always could without one.
- **Filed:** #350 (two rare hover sequences still refused until reopened, as before). Not verified: Obsidian 1.16.x, mobile, popout windows.
- **Ledger:** `docs/superpowers/dse-overhaul/build-ledgers/gh340-two-counters/`. Gate numbers: dse-verify CURRENT.

### 2026-12-23 — draw-steel-elements#347: lifecycle G-S11 no longer reads the sidebar before it has opened (LANDED 2026-12-23, dse develop `e7367bd2`)
Goal: fix the one flake left after #333. Harness only; no plugin change.
- **Cause:** the plugin writes the anchor into the note first and opens the sidebar after it (its panel is there 4 to 12 ms later on GitHub runners, 280 pins); the harness read the sidebar at once.
- **Fix:** `c3bc3ead`. `t.sidebarPanel()` waits, right after the anchor is on disk, until the sidebar holds a panel (`G-S10`, `G-S11`, `G-S12`); no assertion changed. After any FAIL the runner closes the sidebar (after the screenshot), so one failure no longer fails later sidebar scenarios (unless the sidebar opens only after that clean-up).
- **Proof:** with the opening held 500 ms the old harness is red 10/10 (`G-S11`), 5/5 (`G-S10`) and 5/5 (`G-S12`) locally with the issue's message, and 5/5 on GitHub (`G-S11`); the new one is green in all. With no injected delay, only the disk poll at 1 ms instead of 100 ms, the old harness was red in 1 of 10 GitHub cells (0 of 10 locally), the new one in 0 of 10. With `G-S11` made to fail: old harness four reds, new one only `G-S11`, 5/5. GitHub run 51343713861 (a throwaway branch): part 2 x 40 on fresh VMs, 40 green, 640/640 scenarios.
- **Limit:** none of the 200 pins in those 40 cells met the race. The 40 greens show no new flake (0 of 40 still allows up to 7.2% for a part, 95% one-sided); they do not by themselves show that the fix works, the forced runs do. No lifecycle flake is known open now.
- **Review (Opus):** LAND, no high or medium finding.
- A sidebar that takes up to 15 s to open is now green, as in the other sidebar scenarios.
- **Found on the way, not fixed here:** #351 (two pins before the sidebar has opened make two sidebar tabs).
- **Branch:** worktree and dse branch `gh347-gs11`.
- **Gates:** dse-verify CURRENT.
- **Required check (DONE 2026-12-23, ruleset 30320869 `develop: required checks`):** `test` and `lifecycle` (the aggregate job, never `lifecycle-part (N)`) are required on `develop`; `shots-freeze` waits on #346 and `e2e` on #325. Lifecycle stays a required LOCAL gate for landing a plugin change.
- **Ledger:** `docs/superpowers/dse-overhaul/build-ledgers/gh347-gs11/`.

### 2026-12-22 — draw-steel-elements#333: the lifecycle jobs are back in Plugin CI (LANDED 2026-12-22, dse develop `63ec9cfb`; one flake left open then, #347, fixed 2026-12-23)
Goal: put the `lifecycle-part` x7 matrix and the `lifecycle` aggregate back in `plugin-ci.yml`, on evidence from GitHub runners. Workflow and docs only; no product or harness code.
- **What:** `26f9e1fa` reverted (one conflict, in the held-jobs comment that `202e6ff2` had edited), plus a job comment on reading a red cell (exit 1 = a failed scenario, exit 2 = the run could not be set up). No job logic changed. Plugin docs say lifecycle is a CI job.
- **Sample on GitHub:** a throwaway workflow ran each part 40 times (2 x 20; runs 51166776363 and 51180180602), every cell a fresh VM: 279 of 280 cells green, no exit-2 error. `G-S7a`, `G-S61`, `G-S115`, `G-S83` and `G-S59`: 0 red in 40 each. Job minutes per cell 3.8 to 7.9, about 42 runner-minutes per run. Tally: `tally333.py` and `gh333-tally.txt` in the ledger.
- **Open: #347, not fixed here.** Fixed 2026-12-23, see above. The one red (part 2 copy 7): `G-S11`, then `G-S12`, `G-S33`, `G-S40` on the sidebar it left open. Likely a harness race (the sidebar is read before the plugin has opened it), not reproduced on demand. Decision (ticket-owner): all seven parts in CI, nothing held; about 1 lifecycle run in 40 can go red on it.
- **Branch:** worktree and dse branch `gh333-lifecycle-ci`, on develop `418bfa1e`; landed shas `ee876277` (workflow) and `63ec9cfb` (docs), PR #348. The real workflow on the PR: run 51193256955, all green.
- **Gates:** tsc, lint, `lint:review`, jest, `--check-parts`: dse-verify CURRENT. Lifecycle, e2e and shots were not re-run locally; the PR run did all three on the landed commit.
- **Required check (DONE 2026-12-23, ruleset 30320869 `develop: required checks`):** `test` and `lifecycle` (the aggregate job, never `lifecycle-part (N)`) are required on `develop`; `shots-freeze` waits on #346 and `e2e` on #325. Lifecycle stays a required LOCAL gate for landing a plugin change.
- **Ledger:** `docs/superpowers/dse-overhaul/build-ledgers/gh333-lifecycle-ci/`.

### 2026-12-22 — draw-steel-elements#254: lifecycle G-S61 no longer fails on a torn disk read (LANDED dse develop `202e6ff2`, 2026-12-22)
Goal: one of the flakes that held the lifecycle CI jobs (#333). Harness only; no product change.
- **Cause:** the recorder reads the note from disk every frame, and Obsidian's write is not atomic. The note stays empty for as long as the write is in flight; on a local ext4 disk that was mostly the second of two back-to-back writes, whose open waits for the first one's write-back; on GitHub runners the first write also stalled (60 to 170 ms), cause not established. Proven: the write itself was in flight for the whole tear (53 to 301 ms on runners, for tears of 3 frames or more). Not established: why the runner's writes stall.
- **Fix:** while it records, the recorder wraps the adapter's `writeFile` and judges a torn frame against the write in flight. A torn run with no write in flight still fails. A missed write, a write still in flight at the end and a wrapper error fail too. No threshold, cap, sleep or retry moved.
- **Proof on GitHub:** run 51101279542 (throwaway branch, deleted): 60 copies of part 4, 60 green; 8 of them had a torn run of 3 or more frames, which the old rule would have failed; all 70 torn frames explained. The old recorder under an injected 200 ms write gap: red 3 of 3; the new one: green 3 of 3.
- **One residual:** a single write stall over 1000 ms still fails G-S61 by the catch-up cap.
- **Controls:** the standing probe controls have a new patch and new verdicts (T changed; T0, W0-W4 added). See dse-verify, "Standing probe controls".
- **Branch:** worktree and dse branch `gh254-gs61`: `2eea94aa`, `c5a76da9`, `78b7e224`, `202e6ff2` (docs), on develop `0cbf6d4a`. The same three test commits were `dd4b8135`, `fb0b3ed5`, `96a39d05` on `13b7cb06` and `81afe103`, `5a59f8dc`, `9a25b578` on `16d204f3` while `develop` moved. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh254-gs61-torn-read/`. Gate numbers: dse-verify CURRENT.
- **Still open for #333:** nothing; #331 is fixed too (see the #323 entry below).

### 2026-12-22 — draw-steel-elements#332: the menu panel stays under a resting pointer; the cause of lifecycle G-S83's red is fixed (LANDED 2026-12-22, dse develop `0cbf6d4a`)
Goal: one of the four flakes that held the lifecycle CI jobs (#333). The red was a real product bug, so this is a product fix plus a harness change. Cause and footguns: dse-verify, the G-S83 bullet.
- **Cause:** a card's own + redraws the card about 415 ms after the press. In a hover preview and a Reading pane the card is moved, loses `:hover`, and the panel vanished under a resting pointer. The runner red is this mechanism (probe run 50645958227).
- **Fix:** `adoptView` holds the panel revealed until the next `mousemove` or `mouseover` (`data-dse-chrome-hold`; `mouseover` because a wheel scroll moves the card from under a still pointer without a `mousemove`, a regression the review caught). G-S83 holds the + write until the pointer rests on the pencil, and has a new cell, `form pane rv`.
- **Branch:** worktree and dse branch `gh332-gs83`, landed at `0cbf6d4a`.
- **Proof on GitHub:** run 51106764795 (throwaway branch). Old harness with a 100 to 200 ms write delay: old product red 30/30; new product no "never hits" in 50 runs, at delays up to 250 ms (4 other reds: 1 setup timeout at 200 ms, 3 "edit form opened" at 250 ms). New harness: old product red 10/10; new product no "vanished" in 80 runs (one setup timeout in 50 G-S83-only runs; part 5 green 30/30). Unforced green runs alone would prove little: the red was about 3 in 449 G-S83 runs.
- **Proof at the landed code:** run 51126414618. Old product red 10/10 (5 old harness at 150 ms, 5 new harness); new product 0 red in 60 G-S83-only runs; part 5 15 runs, G-S83 green in all, one red on `G-S59`, the first scenario after launch (posted on #331; its message is reproduced and fixed there).
- **Not covered:** a press that spans the redraw (#342); a Live Preview pane (#334). Popout windows and touch devices were not tried in a real Obsidian. The cause of one other G-S83 red (run 50645958227, first attempt) is not known.
- **Filed:** #334, #342. Start-up timeout data posted on #331.
- **Ledger:** `docs/superpowers/dse-overhaul/build-ledgers/gh332-gs83/`.
- **Still open for #333:** nothing; #254 and #331 are fixed too.

### 2026-12-22 — draw-steel-elements#237: lifecycle G-S115 cell (g) no longer flakes (LANDED 2026-12-22, dse develop `13b7cb06`)
Goal: one of the four flakes that held the lifecycle CI jobs (#333). Cause, fix, numbers: dse-verify, the G-S115 bullet. Harness only; no product change.
- **Branch:** worktree and dse branch `gh237-gs115g`: `8951483e` (fix), `13b7cb06` (README), on develop `e0e7b92d`. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh237-gs115g/`.
- **Proof on GitHub:** run 51103127240 (throwaway branch, deleted): old wait red when forced, new wait green; unforced 0 red in 120 runs for cell (g). Unforced green runs alone would be weak evidence: at the old rate (5 in 123) that many greens have a chance of about 0.7 % (upper 95 % bound on the remaining rate: 2.5 % per run).
- **Filed:** #340 (two different counters in one embedded section: the second stops saving), #341 (a + refused once in a large note while Obsidian re-indexes it).
- **Still open for #333:** nothing; #254 is fixed too (#332 is fixed, see the entry above; #331 is fixed, see the #323 entry below).

### 2026-12-20 — draw-steel-elements#323: shots and freeze in Plugin CI, lifecycle pinned and local (option B; STATE: reviewed, landing by the owner; the owner updates this entry)
Goal (Scott, 2026-12-19): "I want the lifecycle, shots and freeze in CI" and every contributor able to run the full suite. **Scott chose option B on 2026-12-20: "lets go with option B."** Everything lands except the two lifecycle CI jobs; no tag or release.
- **Branch / PR:** dse submodule branch `gh323-ci-gates` **LANDED 2026-12-20 on dse develop at `5eca7d82`** (35 commits on develop `b9cb1a46`; rebased twice while contributor PRs were being merged; the hold commit that #333 reverts is `26f9e1fa`), PR #326. Superproject branch `gh323-ci-gates` holds the docs (dse-verify, PROJECT.md, this entry, the ledger copy); the dse gitlink is bumped at landing (`land-stack`). Landed shas: dse develop `5eca7d82`; workspace `main`: the merge commit `merge gh323-ci-gates into main`. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/` (decisions D1-D6 and the round log in `gh323-decisions.md`; per-round reports).
- **What lands in CI:** `shots-freeze` (`npm run shots` strict, then `npm run freeze`); `test` also runs `--check-parts` (the part-table drift guard; a jest test runs the same check). `test`, `e2e` and `shots-freeze` run on every PR and on pushes to develop/main.
- **What was held, and where (#333 puts it back, see its entry above):** the `lifecycle-part` x7 matrix and the `lifecycle` aggregate. One workflow-only commit, `ci: hold the lifecycle jobs until the flaky scenarios are fixed (#323)`, removes them from `plugin-ci.yml`; issue **#333** adds them back by reverting that commit once the four flaky scenarios are fixed and a 40 to 60 copy matrix of each part is clean. Lifecycle stays a required LOCAL gate for landing a plugin change (`npm run obsidian-lifecycle`, `-- --part=N/7`); the docs said "lifecycle is not a CI job yet" until #333.
- **Why held (the real stability tally, unplanted runs on GitHub, all heads):** `lifecycle` 28 runs, 6 red (about 202 cell-runs): `G-S7a` x2 (#331), `G-S61` x2 (#254), `G-S115` cell (g) x1 (#237), `G-S83` `form lp` x1 (#332). All six between 01:00 and 02:30 UTC on 2026-12-20; the runners were not slower in the red runs. `shots-freeze` 29 runs, 0 red; `e2e` 17 runs, 0 red (8 of 57 the week before, #325); `test` 17 runs, 0 red. CI has no retries, so a check red about 1 run in 5 for unrelated reasons stays out. Since then #237 and #332 are fixed (the entries above); #254 (see its 2026-12-22 entry) and #331 (next bullet) are fixed too; none remains. **The four flake issues are to be worked by separate agents AFTER landing**; prove a fix with a throwaway branch whose workflow runs one part as a matrix of 40 to 60 copies.
- **#331 (G-S7a) FIXED 2026-12-22** (dse develop `a4c94aec`): harness, not product. On a cold runner the window had not painted when the first scenario ran, so its note was never drawn; the lifecycle harness now waits for the window's first animation frame. Forced with a held GPU process, `G-S7a` and the other scenarios seen red in the first position (`G-S59`, and `G-S115` / `G-S83` run alone) fail with the runners' exact messages on the old harness and pass on the new one. GitHub run 51099428925: 40/40 on cold VMs, 12 of which waited past the old click time. **#333 (put the lifecycle jobs back): see its entry above.** Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh331-gs7a/`.
- **What else was added:** (1) Shots render on a hermetic fontconfig with 12 vendored fonts (`visual-harness/fonts/`) and a sha256-pinned emoji font, because the frozen bytes differed between Scott's machine and GitHub's runner (134 of 280 identical; cause: host fontconfig `rgba` + font choice). Now 656/656 PNGs are identical on both. (2) `npm run freeze` and its baseline moved INTO the repo (`visual-harness/freeze/baseline.sha256`: the 280 old lines unchanged + 40 added); the machine-local `check-freeze.sh` + `freeze-baseline.sha256` are retired. A sanctioned rebaseline is now a commit to that file after Scott's sanction (PROJECT.md §7, dse-verify "Freeze semantics"). (3) `DSE_SHOTS_STRICT=1` (CI) fails on skipped sweeps, a non-pinned app.css, a missing emoji font and the host-copy pin `PARTIAL`. (4) Lifecycle launches a repo-pinned Obsidian by default (below), with a part table + drift guard (`lifecycle-parts.mjs`: a scenario in no part, or in two, exits 2), `--part=N/7`, `--check-parts`, and `--obsidian=installed` for the old behaviour. (5) Two lifecycle harness fixes for Chrome 150: G-S52 (d) (fractional growth vs whole scrollTop, within 1 px) and `t.ev`. (6) Docs: CONTRIBUTING.md (eight checks run locally, CI runs seven, what to install, macOS/Windows), PR template, `visual-harness/README.md`, `.repo-docs/` (incl. troubleshooting: the four flaky scenarios and what to do), `e2e/README.md`, plugin `AGENTS.md`.
- **The pin and why:** lifecycle runs Obsidian **1.15.1** (app + installer, Electron 43 / Chrome 150), pinned in `visual-harness/obsidian-lifecycle.pin.mjs`. 1.16.1 (what Scott runs) is an Insiders build: the launcher refuses it without a paid login and fork PRs get no secrets, so it cannot be the same for everyone. 1.15.1 is the newest public release. Consequence: nothing in CI covers the 1.16 slice of G-S112 (jest's slice model only); run it with `--obsidian=installed` on a machine with an Insiders 1.16 asar. Supersedes the SC-719 entry's "CI-bearing facts" bullet below. e2e stays on 1.14.4 (separate pin, deliberately). #199 is resolved by the pin.
- **Required-check names to set (Scott's step; repository settings, NOT done):** `test` and `shots-freeze` now on `develop` and `main`; `e2e` at his call; the aggregate `lifecycle` (never `lifecycle-part (N)`) once #333 is in (see its entry above).
- **Measured (final head, this round):** tsc clean, lint 0 errors / 1 warning, `lint:review` 0 / 42, jest 15659 passed / 1 skipped (15636 + 23 from develop's five commits), `--check-parts` ok, **lifecycle 64/64** on the pinned 1.15.1 (parts 21/16/9/4/7/4/3 ok in 187 / 307 / 375 / 289 / 372 / 290 / 200 s; the only lifecycle evidence for the landing, since the CI jobs are held), strict shots rc 0, 656 PNGs in 685 s and all 656 hashes identical to the pre-#323 bytes, freeze 320/320, parity 0 gaps / 0 undeclared / 24 declared. e2e was not re-run locally; it ran on the PR (run 50639552039 at `5e15472c`, green). Re-measured at the landed head `5eca7d82` after the last rebase (develop had gained four more contributor commits): tsc clean, jest 15682 passed / 1 skipped, `--check-parts` ok, lifecycle 64/64 (179 / 301 / 376 / 289 / 372 / 290 / 200 s), PR run 50640783146 green (`test` 6m45s, `e2e` 8m16s, `shots-freeze` 13m20s). Stability tally and per-job GitHub minutes: `dse-verify`, "CI: shots and freeze are in; lifecycle is NOT a CI job yet", and CURRENT.
- **Issues:** filed #324 (lifecycle FAIL screenshot is taken after cleanup), #325 (e2e failed on 8 of 57 recent runner runs), #330 (stale PNGs in the shots dir can pass a local freeze), #331 (G-S7a), #332 (G-S83 form lp), #333 (add the lifecycle jobs back). Commented with runner data: #254, #237, #199. The emoji font and app.css are fetched from github.com / raw.githubusercontent.com (cached; a cold-cache outage turns strict CI red). All throwaway probe branches on origin are deleted (only `gh323-ci-gates` remains); their workflow runs stay readable by run id.
- **Verification commands:** `git -C draw-steel-elements log --oneline origin/develop..gh323-ci-gates` (the branch's commits), `npm run obsidian-lifecycle -- --check-parts` (`parts ok: 7 parts, 64 scenarios`), `npm run freeze` after a full `npm run shots` (`freeze OK (320/320 ...)`), `gh pr checks 326`.

### 2026-12-19 — SC-719 / draw-steel-elements#287: mixed-ending heading hover + G-S112 (LANDED dse develop `230514d0`, 2026-12-19)
Goal was lifecycle 64/64 on clean develop (63/64 since Obsidian self-updated to 1.16.1 on 2026-12-09). Two things were wrong. (1) Harness: G-S112's anti-vacuity check assumed the 1.15 hover slice (a stray LF in a CRLF heading hover's part); 1.16.1 cuts after the heading line's whole line break, so every write was correct and only the precondition failed. (2) Product: on 1.16.1 the SC-619 drop removed a REAL blank line in a mixed note (CRLF heading line over an LF-only line), so + was refused with a false "changed on disk first" (safe, nothing written). `cardLinkLine` now reads the part as it is first and drops the LF only if that does not line up (no version check); G-S112 is version-exact and has a new cell (h) for the mixed note; the "CRLF converted to LF while the hover is open" residual is gone (it saves).
- **Branch:** worktree `sc719-gs112-crlf-hover`, dse submodule branch `sc719-gs112-crlf-hover`, head `230514d0` on develop `060eff11` (superproject pin commit last; the dispatcher lands: no push or tag was done). Ledger preserved in `docs/superpowers/dse-overhaul/build-ledgers/sc719-gs112-crlf-hover/`.
- **Gates at `230514d0`:** tsc clean, lint 0 / 1, `lint:review` 0 / 42, jest 15587 / 2, e2e `1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs` (496 s), lifecycle 64/64 on 1.16.1 (parts 183 / 324 / 403 / 294 / 391 / 292 / 203 s) and part 7 3/3 on pinned 1.15.1 (202 s). Shots, freeze, parity carry (no stylesheet and no shots fixture changed).
- **CI-bearing facts (for the decision to make lifecycle a required check):** the lifecycle harness launches the NEWEST locally installed asar (1.16.1 here) while e2e and Plugin CI pin Obsidian 1.14.4. `DSE_LIFECYCLE_ASAR=<x.y.z>` now pins the lifecycle Obsidian (exit 2 if absent or if the running version differs). On 1.16.1 (measured) G-S112 stays green with the SC-619 drop removed: only jest (both slice models) and a pinned 1.15.1 part-7 run hold that path, so a CI that runs one Obsidian must keep jest or add the pinned run. Nothing runs a second version automatically. Lifecycle host needs: Xvfb (own display `:160-:199`), an installed Obsidian at `/usr/bin/obsidian` (or `DSE_LIFECYCLE_BIN`), at least one `~/.config/obsidian/obsidian-<x.y.z>.asar` (the app must have self-updated once; CI would have to download one), bash and tar, no network. Per-part wall times above (about 35 min for the seven parts; part 3 is the longest at about 400 s).
- **Not fixed, reported:** a second + inside the Notice rate-limit window is refused with no Notice (predates this change; seen on the pre-fix bundle).

### 2026-11-22 — DSE 7.0.0 in-progress wave (dispatcher session `e255a3cd-5cdb-4dc4-83be-b58e80eb1057`)
Scott: "work through those [DSE 7.0.0 in-progress] tickets 3 at a time". Dispatcher on Opus 5.5 (Scott's `/model`
pick). Owners spawned fresh as `orchestration:ticket-owner` (no `model` arg), briefed from their existing ledgers +
worktrees (prior owners were in earlier sessions).

| Ticket | Worktree / ledger (`.superpowers/sdd/<same>/`) | State |
|---|---|---|
| SC-644 | `sc644-settings-reach-open-blocks` (removed) → preserved `build-ledgers/sc644-settings-reach-open-blocks/` (whole dir, incl. the `sc644-r5-e2e-flake-bundle/` SC-657 cites) | **landed** dse develop `fefd9029`, workspace `c09b4a1f`; jest 13902/2 fresh, lifecycle 64/64, e2e 664/669 (5 known-bug, 418/418); ticket **Done** 2026-11-23 |
| SC-679 | `sc679-suggest-enter-double-value` (removed) → preserved `build-ledgers/sc679-suggest-enter-double-value/` (incl. `sc679-on-sc443.patch`) | **landed** dse develop `8c08bce2`, workspace `440cb7c7`; jest 13944/2 fresh, lifecycle 64/64, e2e 668/673; **SC-443 must apply `sc679-on-sc443.patch`** (its e2e tests for SC-679); ticket **Done** 2026-11-23 (follow-ups SC-681, SC-682 in Backlog) |
| SC-641 | `sc641-negotiation-missing-interest` (removed) → preserved `build-ledgers/sc641-negotiation-missing-interest/` | **landed** dse develop `bdf0255e`, workspace `d91ea21e`; jest 13861/2, lifecycle 64/64, e2e 660/667 (7 known-bug, 418/418); ticket **Done** 2026-11-22 |
| SC-672 | `sc672-counter-malformed-block` (removed) → preserved `build-ledgers/sc672-counter-malformed-block/` | **landed** dse develop `957e4b11`, workspace `f2446052`; jest 14013/2, lifecycle 64/64 (G-S63 flaked once → SC-689), e2e 682/687; filed SC-686, SC-689; SC-442 must turn CTR-W01/W02 `knownBug('SC-672')` into plain tests; ticket **Done** 2026-11-23 (empty block = counter at 0 changeable via a new ticket) |
| SC-434 | `sc434-ci-e2e` (removed) → preserved `build-ledgers/sc434-ci-e2e/` | **landed** dse develop `f42546b8`, workspace `02cd6d6a`; CI-only (new `e2e` job); dse-verify CI bullets + CURRENT applied; first develop CI run 45110788719 green (e2e 658/667, 0 failed); ticket **Done** 2026-11-22; remote branch `sc434-ci-e2e` left on GitHub (safe to delete) |
| SC-671 | `sc671-counter-unknown-keys` (removed) → preserved `build-ledgers/sc671-counter-unknown-keys/` | **landed** dse develop `d582e7ff`, workspace `3788ccd0`; jest 13936/2 fresh, lifecycle 64/64, e2e 668/673 (5 known-bug, 418/418); filed SC-684, SC-685; SC-442 must turn its `CTR-U01` SC-671 marker into a plain test (and keep both `e2e/README.md` rows); ticket **Done** 2026-11-23 |
| SC-443 | `sc443-e2e-editor-insert` (removed) → preserved `build-ledgers/sc443-e2e-editor-insert/` | **landed** dse develop `758a8956`, workspace `f6137bbe`; jest 14271/2 fresh, lifecycle 64/64, e2e 772/779 (7 known-bug, 466/466); SC-679 patch applied; filed SC-687 (Medium: insert command with cursor inside a block breaks it — shipped commands, maybe 7.0.0 fix wave), SC-688 (Low); ticket **Done** 2026-11-23 |
| SC-442 | `sc442-e2e-counter-topup` (removed) → preserved `build-ledgers/sc442-e2e-counter-topup/` | **landed** dse develop `9be108c9`, workspace `47917052` (after rc.2; not in it); tests only; jest 14438/1, lifecycle 64/64, e2e 794/805 (11 known-bug, 476/476); ticket **Done** 2026-11-23 |

**2026-11-23: `7.0.0-rc.2` released (Scott's explicit in-session go)** — GitHub pre-release, not Latest, BRAT only, tag at dse `develop` `758a8956`; assets built from a clean detached checkout (`npm ci` + `npm run build`, node 24); uploaded `manifest.json` = repo manifest with `version` → `7.0.0-rc.2` (nothing committed); `styles.css` byte-identical to rc.1's. Verified: `releases/latest` = 6.0.2, `main` manifest = 6.0.2, no tag-triggered workflow. Notes = the six user-facing fixes since rc.1 (SC-671/672/675/679/641/644) + known issues (list-item save, SC-687, SC-678). SC-442 is NOT in rc.2. Gap: dse's own `CHANGELOG.md` only got SC-679's bullet since rc.1; the other five live in the workspace `CHANGELOG.md` only.

Queue: empty — all eight tickets of this wave landed.
**2026-11-23:** Scott: "Work on sc-683" → SC-683 (DSE Scaling: allow it to go to 30%) owner spawned; worktree `sc683-scaling-30pct`. **Landed** 2026-11-23: dse `develop` `aee83dc1`, workspace merge `040454e3`; ledger preserved to `docs/superpowers/dse-overhaul/build-ledgers/sc683-scaling-30pct/`; worktree removed. Scott confirmed ("Looks good", and "Yeah this is great" on the ticket) → owner closed it **Done**.

**2026-11-23: `7.0.0-rc.3` released (Scott's explicit in-session go: "Land this and cut the rc.3 release")** — GitHub pre-release, not Latest, BRAT only, tag at dse `develop` `aee83dc1`; assets built from a clean detached checkout (`npm ci` + `npm run build`, node 24); uploaded `manifest.json` = repo manifest with `version` → `7.0.0-rc.3` (nothing committed); `styles.css` byte-identical to rc.2's; `main.js` carries the 30%–120% Card size. Verified: `releases/latest` = 6.0.2, `main` manifest = 6.0.2, no tag-triggered workflow; ci + Plugin CI green at `aee83dc1`. Notes = SC-683 (Card size to 30%) + the unchanged known issues + SC-442 (more real-Obsidian Counter tests) under Behind the scenes.
**2026-11-23: usage limit hit** mid-wave; SC-672, SC-679, SC-443 owners stopped (429) and were resumed via `SendMessage` after reset. If a later session finds them dead: spawn a fresh `orchestration:ticket-owner` per ticket briefed from its ledger.
Needs Review (on Scott, not queued): SC-538, SC-393.

### 2026-11-24 — DSE 7.0.0 wave 2 (same dispatcher session `e255a3cd-5cdb-4dc4-83be-b58e80eb1057`)
Scott: "continue working through 7.0.0 tickets 2 tickets at a time". Base: dse develop `aee83dc1`, workspace `04005f1f`.

| Ticket | Worktree / ledger (`.superpowers/sdd/<same>/`) | State |
|---|---|---|
| SC-690 | `sc690-montage-remove-hero` (removed) → preserved `build-ledgers/sc690-montage-remove-hero/` | **landed** dse develop `a0e55f6b`, workspace `64e739f3`; jest 14716/1, lifecycle 64/64, e2e 833/843 ok 0 failed 10 known-bug, 486/486 pairs. Ticket In Progress + `Needs Review` (confirm flow: menu item not per-row; logged actions go with the hero; non-blocking). |
| SC-691 | landed 2026-12-11 — dse develop `c4e67a05`, workspace merge `81cb09f3`; ledger in `build-ledgers/sc691-montage-difficulty-by-heroes/` | **landed** — ticket In Progress + `Needs Review` with a "can this close?" ask for Scott (owner `a5f02a1047ead6907`). Filed SC-723, SC-724, SC-726, SC-728 (Backlog). |
| SC-441 | `sc441-e2e-sync-migration-modals` (removed) → preserved `build-ledgers/sc441-e2e-sync-migration-modals/` (holds marker notes for SC-653 / SC-702 / SC-703 / SC-706 fixers) | **landed** dse develop `e783b068`, workspace `a8d29703` (merge finished by hand: submodule-merge "Could not read" variant, now in land-stack); tests only; jest 14991/1, lifecycle 64/64, e2e 929/950 ok 0 failed 21 known-bug, 540/540 pairs. Ticket In Progress + `Needs Review` (ask: close once landed). Filed SC-702, SC-703, **SC-706 (High: changing Destination then re-syncing overwrites the user's notes)**. |
| SC-688 | `sc688-suggest-after-colon-no-space` (removed) → preserved `build-ledgers/sc688-suggest-after-colon-no-space/` | **landed** dse develop `4b233886`, workspace `e65115d2`; jest 14730/2 fresh, lifecycle 64/64, e2e 843/852 ok 0 failed 9 known-bug, 486/486 pairs; styles.css unchanged. Owner closed it **Done**. |
| SC-391 | `sc391-scc-prose-renderers` (removed) → preserved `build-ledgers/sc391-scc-prose-renderers/` | **landed** dse develop `44bab481`, workspace `39eaf219`; jest 14806/1, lifecycle 64/64, e2e 845/854 ok 0 failed 9 known-bug, 487/487 pairs; shots 636 (+44), freeze 280/280. Ticket In Progress + `Needs Review` (four non-blocking choices). Filed SC-704, SC-705. |
| SC-387 | `sc387-cleanup-orphans` (removed) → preserved `build-ledgers/sc387-cleanup-orphans/` | **cleanup run 2026-12-10 by the dispatcher** per Scott "go with recommended for each": wip/* backups pushed (dse sc471/sc663/sc667/sc691, workspace sc471/sc667) and verified; six finished envs archived under `refs/archive/sc387/` (ARCHIVE OK) then removed (sc191-montage-design, sc-201, sc201-finish, sc201-project-cards, sc-277, sc-300) + `dse-hotfix-6.0.2` git worktree; 81 merged local dse branches deleted (PRUNE OK; list in the ledger); origin `linked-compendium` / `schema-update` kept (no ruling). **Done** (closed by owner). For after 7.0.0: before SC-471 resumes Scott must run the two delete commands in its closing comment; SC-471 and SC-667 say Awaiting but have no owner (SC-667 fix unreviewed). |
| SC-419 | `sc419-dse-7-docs` (removed; lane worktrees removed by the owner) → preserved `build-ledgers/sc419-dse-7-docs/` | **landed 2026-12-11** dse develop `48b4c2c5`, workspace `89531295` (Scott: "lets go with your recommendations"); jest 15144/1, e2e 950/970 1 failed (INIT-W10 load flake, passes alone) 19 kb 540/540, lifecycle 63/64 (SC-719; G-S97 needs the SC-725 workaround after docs-shots); docs build 0 warnings, --strict passes. Filed SC-717/718/720/721/722/725. **Done.** |
| SC-706 | `sc706-destination-change-overwrites` (removed) → preserved `build-ledgers/sc706-destination-change-overwrites/` | **landed** dse develop `17187e4c`, workspace `4248c5a0`; jest 15018/2 fresh, lifecycle 64/64, e2e 936/956 ok 0 failed 20 known-bug, 540/540 pairs; styles.css unchanged. Owner closed it **Done**. Filed SC-708, SC-709. **Note for whoever owns SC-653:** a Sync into a changed Destination that already holds files now opens the "Existing compendium folder found" window, trash button included — a parent-folder move (`Notes/DS Compendium` → `Notes`) offers to trash `Notes`; "Keep everything" is safe; SC-653's fix should cover both paths. |
| SC-694 | `sc694-sync-replaces-edited-note` (removed) → preserved `build-ledgers/sc694-sync-replaces-edited-note/` | **landed 2026-12-10** dse develop `1c7e9c73`, workspace `765d6ac1` (Scott: "keep and land as-is"); jest 15116/2, lifecycle 63/64 (G-S112 fails on clean base too → SC-719, High), e2e 951/970 ok 0 failed 19 known-bug, 540/540; styles.css unchanged. Follow-up SC-714 (design question). **Done.** |
| SC-707 | `sc707-initiative-schema-suggest` (removed) → preserved `build-ledgers/sc707-initiative-schema-suggest/` | **landed** dse develop `545a4804`, workspace `23fbc0e6` (superproject merge hit the SC-441 gitlink variant again; finished by hand per land-stack); jest 15101/2, lifecycle 64/64, e2e 949/969 ok 0 failed 20 known-bug, 540/540 pairs; styles.css unchanged. Ticket Done. Filed SC-712, SC-713. Note for SC-419's owner: the SC-707 implementer says the docs describe an initiative `statblock` as text or an inline object, but the parser only reads text (unchecked). |
| SC-693 | `sc693-ds-list-enter-stale-token` (removed) → preserved `build-ledgers/sc693-ds-list-enter-stale-token/` | **landed 2026-12-11** dse develop `a6dc9321`, workspace merge `3009f093` (Scott's ruling "1"); jest 15255/2 (no shots cache), lifecycle 63/64 (G-S112 = SC-719), e2e 999/1015 ok 0 failed 16 known-bug 553/553; owner closed it **Done** and posted the G-S112 diagnosis on SC-719 (left Backlog) (owner `a940599194068f5a5`). Owner notes: SC-719 = Obsidian self-updated to 1.16.1 on 2026-12-09 (G-S112 passes on 1.15.1; test expectation, not plugin); duplicate e2e ids `CTR-U01`/`CTR-W01`/`CTR-W02` on develop. Local-only backup branches `sc693-pre-rebase-{r7,r9,r11,r13,r13b,r13c}` remain in the workspace repo (pre-rebase superproject tips, superseded by the landing; never push; safe to `branch -D` after 7.0.0). |
| SC-710 | `sc710-edited-note-trash-second-sync` (removed) → preserved `build-ledgers/sc710-edited-note-trash-second-sync/` | **landed 2026-12-11** dse develop `294372be`, workspace merge `4d90c515`; jest 15413/2 fresh, lifecycle 63/64 (G-S112 = SC-719), e2e 1006/1022 ok 0 failed 16 known-bug 558/558; styles.css unchanged; owner closed it **Done** (owner `aee9eeef5b3b718ba`). Filed SC-732. Backup branches `sc710-pre-rebase-*` deleted at landing (owner's ask). |
| SC-692 | `sc692-insert-several-cursors` (removed) → preserved `build-ledgers/sc692-insert-several-cursors/` | **landed** dse develop `e38f7838`, workspace `99d656b2`; jest 15044/2 fresh, lifecycle 64/64, e2e 944/964 ok 0 failed 20 known-bug, 540/540 pairs; styles.css unchanged. Ticket In Progress + `Needs Review` (non-blocking: block at each cursor vs refuse). Filed SC-711. |
| SC-711 | `sc711-lp-quote-list-insert` (removed) → preserved `build-ledgers/sc711-lp-quote-list-insert/` | **Backlog (Obsidian limit, Scott 2026-12-10)** — was parked on Scott — survey only: Obsidian's Live Preview draws no fenced block anywhere inside a plain quote (Obsidian's own code blocks included), so nothing to land; asks him to close it as an Obsidian limit (→ Canceled, then `just wt-rm sc711-lp-quote-list-insert`) or pick one of three alternative shapes. On "SC-711 has new comments", resume its owner. |
| SC-682 | `sc682-ds-list-picked-row` (removed) → preserved `build-ledgers/sc682-ds-list-picked-row/` | **landed** dse develop `23f3e61b`, workspace `e3202399`; jest 14724/2 fresh, lifecycle 64/64, e2e 841/851 ok 0 failed 10 known-bug, 486/486 pairs; styles.css unchanged. Ticket In Progress + `Needs Review` (try it, close). Filed SC-693. |
| SC-687 | `sc687-insert-inside-block` (removed) → preserved `build-ledgers/sc687-insert-inside-block/` | **landed** dse develop `bb3a3d10`, workspace `de55c2d4`; jest 14674/2 fresh, lifecycle 64/64, e2e 810/820 ok 0 failed 10 known-bug; styles.css unchanged. Ticket In Progress + `Needs Review` (wording / move-below-vs-refuse ask; non-blocking). Filed SC-692. |

**2026-12-10 — Scott's rulings to finish 7.0.0 (verbatim, relayed to owners):** SC-694 "keep and land as-is.  File a new ticket to resolve later"; SC-693 "1"; SC-419 "lets go with your recommendations"; SC-691 "yeah this is right.  go with your recommended"; SC-538 "Im not ready to deal with this right now.  I want to release 7.0.0 without resolving this in a formal way."; SC-393 "go with recommended approach"; SC-711 "obsiain limit, put in backlog to deal with later"; SC-387 "go with recommended for each". Landed Needs Review tickets (SC-687/690/682/391/441/692): "ill look at these". Sync bugs: "Do the \"HIGH\" ones. others stay in backlog" → SC-653 + SC-710, spawned after SC-694 lands (same code). SC-333 walkthrough: "Frankly i dont have the bandwidth for this.  If you think its ready, lets assume its good". Release: "Dont release yet, lets finish the last few tickets for 7.0.0". Owners: resumed SC-694 `af302413ba33dc9b5`, SC-693 `a940599194068f5a5`, SC-419 `a3221922a7ba1f2b2`, SC-691 `a5f02a1047ead6907` (Fable), SC-711 `af822b73ca0a4ef66`, SC-387 `ae5fc169149d6f213`; fresh (Opus) SC-538 `a8b321ece50294c2d`, SC-393 `af38884b138ead121`. After SC-694 landed: fresh (Opus) SC-653 `a931b7ea6a91acd67` (existing worktree), SC-710 `aee9eeef5b3b718ba` (`sc710-edited-note-trash-second-sync`), run in parallel; land serially. **2026-12-10 ~evening: 5-hour usage limit killed all six running owners (SC-691/693/653/393/419/710); resumed via SendMessage 2026-12-11 on Scott's "continue".** Open asks to Scott: SC-714 scope (owner's reading = the keep-vs-replace design question) and whether to work SC-719 (lifecycle G-S112 failing on clean develop, High) for 7.0.0.

**2026-12-11 — the last 7.0.0 tickets have all landed, and every owner is closed out.** Landing order: SC-691 `c4e67a05`, SC-653 `bcaf10bc` (also fixes SC-701), SC-693 `a6dc9321`, SC-393 `5561e4c3`, SC-710 `294372be`. dse develop is `294372be`. dse main `e38d4de4` (6.0.2) is still its ancestor.
Gates at `294372be` (SC-710's run on that exact head): jest 15413/2, e2e 1006/1022 ok 0 failed 16 known-bug 558/558, lifecycle 63/64 (G-S112 = SC-719), shots 656, freeze 280/280, parity 0/0/24.
No owners are running. Still open in the DSE 7.0.0 project:
- SC-333 (walkthrough), which Scott said to treat as good.
- 22 Backlog tickets, deferred until after 7.0.0.
- Seven In Progress + Needs Review tickets that are landed and waiting on Scott: SC-687/690/682/391/441/692/691. SC-653 has also landed and waits on him, but it has no project.
SC-733 (summoner minion as an enemy, moved out of SC-393) is In Progress + Needs Review with no project.
SC-719 diagnosis (posted by SC-693's owner): Obsidian self-updated to 1.16.1 on 2026-12-09. G-S112 passes on 1.15.1 but fails on 1.16.1 because the test expects a line break that 1.16.1 no longer writes. This is a test fix, not a plugin bug.
2026-12-12: Scott approved the SC-11 release prep ("Sure thats fine"). Fresh owners (Opus) started: SC-11 in `sc11-release-7-0-0` (prep only; no tag, release or dse-main push), and the duplicate e2e ids fix in `e2e-dup-ctr-ids` (Scott: "please just fix this now"; that owner files its own ticket). Land the dup-id fix first; SC-11 stages the release sha after it.
SC-734 (the duplicate e2e ids) landed 2026-12-12: dse develop `3a6b97e5`, workspace merge `7ba39788`. Comment-only; no test id was ever duplicated. Ledger preserved at `build-ledgers/e2e-dup-ctr-ids/`; owner closed it **Done** (owner `a744d629770c6b2ff`).
SC-11 release prep landed 2026-12-12: dse develop `cc14c530` (the release sha), workspace merge `833f3961` (wt-finish hit the "commits don't follow merge-base" gitlink variant; finished by hand per land-stack). The branch has 4 commits: finalized CHANGELOG, 5 docs screenshots refreshed, a test-only SC-699 race fix, and `mike set-default --push latest` in `ci.yml`. The bundle is byte-identical to `3a6b97e5`. Every gate was run in full at `cc14c530` and matches. dse main is still `e38d4de4`. Ledger copied to `build-ledgers/sc11-release-7-0-0/`. **Keep `.superpowers/sdd/sc11-release-7-0-0/` in place until Scott has released**, because `sc11-release-commands.sh` reads `sc11-release-notes-7.0.0.md` from there. SC-11 is In Progress + `Needs Review`, waiting on Scott to run the 5 steps (publish the release first, then push main). **After he releases, resume owner `a7347fc07d5915981`**: it promotes the workspace CHANGELOG, closes SC-11 and updates this handoff. If develop moves before he releases, resume it to restage the sha. Filed SC-735 (GitHub e2e job flakes; main's CI may show red after the release push).
2026-12-12: on Scott's explicit go ("Lets cut a new rc (make sure NOT to release 7.0.0 full)"), the dispatcher cut **`7.0.0-rc.4`** from develop `cc14c530`. It is a BRAT-only pre-release, not Latest (Latest is still 6.0.2), and dse main is untouched at `e38d4de4`. The assets were built from a clean clone; `main.js` and `styles.css` hashes match the staged 7.0.0 build, and the uploaded manifest copy says `7.0.0-rc.4`. Notes by the SC-11 owner: `.superpowers/sdd/sc11-release-7-0-0/rc4-notes.md` (+ `rc4-notes-trace.md`). The owner also added one known-issue line (SC-678) to the final 7.0.0 notes file.
Also 2026-12-12 (Scott): a Fable 5.2 subagent triaged the 13 open PRs across draw-steel-elements, steel-etl, data-sdk-npm and data-gen (read-only: no comments or merges). Report: `docs/superpowers/pr-triage-2026-12-12/report.md`. It recommends merging 10 (the seven steel-etl PRs, data-sdk-npm #16 together with steel-etl #21, and dse #83/#84 after e2e), and closing 3 (dse #77, data-sdk-npm #12, data-gen #93). Scott: "Go ahead with your recommendations". The dispatcher squash-merged steel-etl #14/#15/#16/#17/#18/#20/#21 (main `6970c079`) and data-sdk-npm #16 (v3 `e8dde7b3`), each with the contributor as author and no AI trailers, and closed the 3 with the report's notes. **dse #83/#84 are held open until Scott releases 7.0.0**, because merging them would move develop off the staged release sha `cc14c530`. The Fable agent `a3b454d42e0a9e6eb` is doing (B) env `pr-intake-2026-12`: steel-etl and data-sdk-npm pointer bumps, SCC docs for #20 and CHANGELOG bullets. The dispatcher lands it, then runs `just deploy` with the vault stashed. (B) landed: workspace merge `a87a5c2d`. `just deploy` ran 2026-12-12: v2 `d726e3ba64`, org-site API `e7101b1a`, data-unified `9638b880c` + release `v4.20261212194525`, pointers `083fb619`. Scott published `steel-compendium-sdk` **3.1.1** (data-sdk-npm v3 `9e5eef7`). The dispatcher added the 3.1.1 CHANGELOG entry (v3 `058e8fc`) and the workspace pointer bumps (`6da77504`, `01ff78c7`). (A) done 2026-12-12: #83+#84 merged locally onto develop `cc14c530` pass the full battery. tsc/lint clean; jest 15432/2 (+19 from the PRs); e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs` (+NEGO-R09/R10); lifecycle 63/64 (G-S112 = SC-719); shots 656 byte-identical; freeze 280/280; parity 0/0/24. The gate env was removed. **Scott 2026-12-12: "they can go in now and we can get another rc out the door and we restage adn check again"; #84 "keep this as a menu item".** The dispatcher squash-merged #83 `8f503043` and #84 `326bc19c` into develop; the tree is identical to the gated merge. Issue #27 was closed by hand; #21 stays open. Workspace pointer `deb9a688`. **The 7.0.0 release sha is no longer `cc14c530`.** The SC-11 owner restages at `326bc19c`: new commands and hashes, 7.0.0 notes, rc.5 notes, and re-checks. **`7.0.0-rc.5` was cut 2026-12-12** from develop `326bc19c`: a BRAT-only pre-release, not Latest (Latest is still 6.0.2), dse main still `e38d4de4`. The release assets are byte-identical to the build; `main.js` sha256 is `e7c3b720…`, and `styles.css` is unchanged from cc14c530. The notes are by the SC-11 owner (`rc5-notes.md`). **7.0.0 restaged at `326bc19c`** (SC-11 owner, 2026-12-12), with no new commit. The commands file now carries the new SHA, and `main.js` is expected to hash to `e7c3b720…0174`. The 7.0.0 notes mention #83/#84. Plugin CI on 326bc19c is red in e2e only (AUTH-C09 and CTR-W12, the SC-735 flake pattern; added to SC-735); the local battery on the identical tree had 0 failed. The restaged SC-11 comment is posted. Waiting on Scott to run the 5 steps. After that, resume owner `a7347fc07d5915981` to add the workspace CHANGELOG #83/#84 bullets, promote Unreleased → 7.0.0, close SC-11 and update the handoff.
2026-12-12, Scott: "There are still sc tickets that are marked "in progress" - can we land those? … Can you go with the recommended approach for them unless they desperately need my attention". The owners closed SC-687/682/391/441/690/692/691/653 **Done** with no code; ledgers re-synced (`c9725262`, `83d569f6`). SC-733 ("Yes" = a summoner minion with its own `max_stamina` is a converted enemy) needed code. **SC-733 landed 2026-12-12**: dse develop `2822d4ab` (3 commits on `326bc19c`), workspace merge `f9c9d17f`. Gates: jest 15471/1, e2e 1008/1024 ok 0 failed 16 known-bug 560/560, lifecycle 63/64, shots 656, freeze 280/280, parity 0/0/24. Ledger at `build-ledgers/sc733-converted-minion/` (owner `af38884b138ead121` closes it out). **The 7.0.0 release sha is no longer `326bc19c`.** SC-733 closed Done. **7.0.0 restaged at `2822d4ab`** (SC-11 owner, 2026-12-12; no new commit): expected `main.js` sha256 `171c7089…bde7b`, `styles.css` unchanged; Plugin CI run 49040461537 green (test + e2e); `rc6-notes.md` drafted (no rc.6 without Scott's go); third SC-11 staging comment posted. Waiting on Scott: rc.6 first, or run the 5 release steps.
**7.0.0 RELEASED 2026-12-12** on Scott's "Go ahead and release 7.0.0": the dispatcher ran the 5 steps. The release https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.0 is Latest, with tag `7.0.0` at `2822d4ab` and 3 assets cmp-identical to the clean build. Notes line 51 was fixed beforehand ("any 7.0.0-rc"). dse main went `e38d4de4..2822d4ab` (fast-forward), so main = develop. The SC-11 owner `a7347fc07d5915981` closed it out: workspace CHANGELOG promotion (dated `## 2026-12-13` DSE plugin 7.0.0 section, with the #83/#84 bullets), final ledger snapshot, **SC-11 closed** (GitHub's publish time is 2026-12-13T01:30:29Z). CI on main at `2822d4ab` is green: Plugin CI run 49051475598 (test + e2e) and the docs deploy `ci` run 49051475569. gh-pages is at `86a15283`, and `versions.json` lists 7.0.0 (alias latest) and dev. Close-out landed as workspace merge `dd7d1e4b`; env removed. Next: the deferred tickets (SC-604, SC-368, SC-367, SC-571, SC-486, SC-663, plus Backlog).
**2026-12-13: Obsidian's automated review REJECTED 7.0.0** (5 errors: four disallowed `eslint-disable` comments at main.ts:889, CompendiumSearchModal.ts:33, CompendiumSyncService.ts:268/471, ReferenceResolver.ts:66, plus `innerHTML` in visual-harness/shim/obsidian.ts:42; many warnings, mostly e2e/ and visual-harness/). Scott's verbatim report: `.superpowers/sdd/dse-obsidian-review-701/scott-report-2026-12-13.md`. Fresh owner (Opus) `a8002da81b6f9642c` files its own ticket, works in `dse-obsidian-review-701` from `2822d4ab`, and prepares a follow-up release (likely 7.0.1) without running it: the release needs Scott's explicit go. **SC-736 landed 2026-12-14**: dse develop `1c7300bd` (9 commits on `2822d4ab`), workspace merge `ca6fd6b3`. `lint:review` 0 errors / 41 warnings; jest 15477/1, e2e 1008/1024 ok 0 failed, lifecycle 63/64, shots 656, freeze 280/280, parity 0/0/24. dse main is still `2822d4ab` (7.0.0). The 7.0.1 commands and notes are in `build-ledgers/dse-obsidian-review-701/` (`sc736-release-commands-7.0.1.sh`, `SHA=1c7300bd`). SC-736 is In Progress + Needs Review, waiting on Scott's go for 7.0.1. **7.0.1 RELEASED 2026-12-14** on Scott's "go ahead and release 7.0.1": the dispatcher ran the 5 steps. https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.1 is Latest, tag `7.0.1` at `1c7300bd`, assets cmp-identical (`main.js` `eea54dfe…`). dse main went `2822d4ab..1c7300bd`, so main = develop. SC-736 closed **Done**; the workspace CHANGELOG has a dated 7.0.1 section (merge `ce851d4a`). Obsidian's review rescans a new release on its own (per Obsidian staff on the forum). To hurry it, Scott signs in at community.obsidian.md and presses "Check for new releases" on the plugin. If the re-review still flags something, open a new ticket. CI on main at `1c7300bd` passed: Plugin CI run 49299662272 (test + e2e) and docs `ci` run 49299662063. `versions.json` lists 7.0.1 (latest), 7.0.0 and dev. **2026-12-14: Obsidian's review PASSED 7.0.1.** Warnings remain: e2e/ and CSS lint, a `fast-uri` advisory, missing artifact attestations, and behaviour notes. Scott's verbatim report is at `.superpowers/sdd/dse-review-warnings-701/scott-report-2026-12-14.md`. A fresh owner (Opus) `ae167ac0c62b23564` files its own ticket and works in `dse-review-warnings-701` from `1c7300bd`. Release-process changes such as attestations go to Scott as a one-line ask, and any 7.0.2 needs his go. **SC-737 landed 2026-12-14**: dse develop `bd07269a` (4 commits on `1c7300bd`), workspace merge `bd87deb0`. It keeps gray-matter out of the bundle (no fs require or eval), adds a build guard, updates fast-uri to 3.1.9 and prepares 7.0.2. jest 15482/1, e2e 1008/1024 ok 0 failed, lifecycle 63/64, `main.js` `53d6b11f…`. The 7.0.2 kit is in `build-ledgers/dse-review-warnings-701/`. dse main is still `1c7300bd` (7.0.1). SC-737 is In Progress + Needs Review; the owner's two yes/no asks to Scott are release 7.0.2? and add release attestations (a workflow that attests the assets on publish)? Next: the deferred tickets (SC-604, SC-368, SC-367, SC-571, SC-486, SC-663, plus Backlog).
**2026-12-15, Scott:** "Thre are new PRs in the repo - please look over these, review the code, and pull in what makes sense, then release 7.0.2". That is his explicit go for 7.0.2. He did not answer the attestations question, so the dispatcher treats it as not now. 10 open dse PRs: #300-#308 by LegendaryGatz and #309 by hunkyukang. Fresh owner (Opus) `a36c4033165fbaad6` in env `pr-intake-2026-12-15` from `bd07269a`, ledger `.superpowers/sdd/pr-intake-2026-12-15/`. It is read-only on GitHub: it reviews and gates a local merge, then gives a merge order with head shas plus a tree hash, and updates the 7.0.2 kit. The dispatcher squash-merges, verifies the develop tree and releases 7.0.2. Afterwards, resume SC-737 owner `ae167ac0c62b23564` to close SC-737. **SC-738 result:** 9 of 10 merged. The dispatcher squash-merged #304 #302 #301 #305 #303 #306 #307 #308 #300 (contributor as author, `--match-head-commit`, AI trailers stripped). Develop is `29fb65fa`, and its tree `94abee38` equals the gated tree. The owner's docs commit was rebased on top: `59292597` (tree `82eb217f` as expected). Workspace merge `75299a05`. #309 was left out (it needs a contributor rebase onto develop after #308; SC-739). Backlog filed: SC-739/740/741/742. Battery: jest 15531/1, e2e 1014/1029 ok 0 failed 15 known-bug 564/564, lifecycle 63/64, shots 656, freeze 280/280, parity 0/0/24. The 7.0.2 kit is `build-ledgers/pr-intake-2026-12-15/sc738-release-commands-7.0.2.sh` (SHA filled: `59292597`). Clean build hashes match (`main.js` `06527260…`, `styles.css` `0e8d6e3c…`). **7.0.2 RELEASED 2026-12-15** (Scott's go: "…then release 7.0.2"). The release https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.2 is Latest, tag `7.0.2` at `59292597`, assets cmp-identical. CI on the release commit was green before publishing. dse main went `1c7300bd..59292597`, so main = develop. Issues #78 #289 #290 #258 #286 #295 #285 #231 were closed by hand; #288 and #114 stay open. Resumed for close-out: SC-738 owner `a36c4033165fbaad6` (CHANGELOG dating, SC-738 Done, a possible #309 contributor note, which the dispatcher posts) and SC-737 owner `ae167ac0c62b23564` (SC-737 Done; attestations = Backlog at most). **Both closed Done.** Attestations are filed as SC-743 (Backlog, needs Scott's yes). The workspace CHANGELOG now has a dated 7.0.2 section (merge `5b0aacb8`). The dispatcher posted the owner's change-request comment on PR #309 (retarget to develop, rebase after #308, `\p{M}`, flip the SC-257 `test.failing`). The PR stays open. CI on main at `59292597` is green: Plugin CI 49626143564 (test + e2e) and docs `ci` 49626143696. `versions.json` lists 7.0.2 (latest), 7.0.1, 7.0.0 and dev. No owners running.
**2026-12-15 (late), Scott:** "Go ahead with your recommendations" for putting contributor setup into the dse repo. Filed **SC-744**, covering CONTRIBUTING.md + a PR template (target `develop`, no CHANGELOG edits), `lint:review` in Plugin CI, and the contributor-relevant `dse-verify` content in dse's docs. Fresh owner (Opus) `ae57c4e6e7b6826c0` is working in env `sc744-contributor-setup` from develop `59292597`, with its ledger in `.superpowers/sdd/sc744-contributor-setup/`. The dispatcher lands it. Another agent of Scott's is reviewing the new community PRs (#310–#312); that is not this session's work. While SC-744 ran, that session merged #309–#312 and released **7.0.3** (tag at `052e838a`, 2026-12-16T05:28Z; dse main = `052e838a`). **SC-744 landed 2026-12-16**: dse develop `fc741146` (3 commits on `052e838a`), workspace merge `071ee685`. It adds CONTRIBUTING.md, a PR template, the `lint:review` CI step (fails on errors only), contributor docs in `.repo-docs/`, and a dse-verify note to keep that copy in sync. Owner battery: lint:review 0/42, jest 15560/2, e2e 1017/1030 ok 0 failed 13 known-bug 564/564, lifecycle 63/64. Ledger copied to `build-ledgers/sc744-contributor-setup/`. The owner filed SC-745 (Backlog: `.repo-docs` still describes the Vue 3 layout). Develop Plugin CI run 49730910405 passed, including the first live `lint:review` step, and so did docs `ci` 49730910255. **SC-744 is closed Done.** No owners are running.

**2026-12-23 — 7.0.7 RELEASED** (Scott, 2026-12-23: "7.0.7 is good to release"). Release commit `e3815d85` ("chore(release): prepare 7.0.7") on `f657ae67`; the only product change since 7.0.6 is the #340 fix (two cards in one embed or hover preview both keep saving). Local gates: tsc clean, lint 0 errors, `lint:review` 0 errors / 42 warnings, jest 15842 passed / 2 skipped, build ok. Lifecycle, e2e, shots and freeze were NOT run locally: Plugin CI run 51440253158 on `e3815d85` is green for `test`, `e2e`, `shots-freeze` and `lifecycle`. Clean-clone build hashes: `main.js` `21001a27…8427e`, `styles.css` `9209e985…4c09a` (same as 7.0.6); assets cmp-identical; `releases/latest` = 7.0.7; dse `main` `ab65144c..e3815d85`. Notes: `docs/superpowers/dse-overhaul/build-ledgers/release-7.0.7/`. No further skills wanted for now (Scott, same day). Open from the session: #339, #341, #342, #334, #346, #349, #350, #351, #325, #324; #329 and #337 wait on their contributors.

**2026-12-23 — 7.0.6 RELEASED** (Scott, 2026-12-23: "Merge PRs that are ready and cut a new release for them. 345 can be included as well with you fix."). Squash-merged to dse develop: #343 `2271b697` (#240), #344 `7f683f1c` (#281), #345 `4b6f4556` (#330; the agent rebased it onto develop and pushed one commit to the contributor branch, `fs.rmSync` -> `fs.unlinkSync` in `visual-harness/freeze/frozen-class.mjs`, PR checks incl. all seven lifecycle parts green at `e60a41c9`); issues closed by hand. Release commit `ab65144c` ("chore(release): prepare 7.0.6") on `4b6f4556`: CHANGELOG, version files, one sentence in `docs/writing-blocks.md` (#344) and the two Conditions doc images regenerated with `npm run docs-shots -- --only=…` (#343; `docs-shots` also rewrites `demo-vault/.obsidian/appearance.json`, revert that). Local gates: tsc clean, lint 0 errors, `lint:review` 0 errors / 42 warnings, jest 15806 passed / 2 skipped, build ok. Lifecycle, e2e, shots and freeze were NOT run locally: Plugin CI run 51354347205 on `ab65144c` is green for `test`, `e2e`, `shots-freeze` and `lifecycle`. Clean-clone build hashes: `main.js` `04234966…dbca0`, `styles.css` `9209e985…4c09a` (same as 7.0.5); assets cmp-identical; `releases/latest` = 7.0.6; dse `main` `c764bc5b..ab65144c`. Notes: `docs/superpowers/dse-overhaul/build-ledgers/release-7.0.6/`. Filed #349 (local full shots fails `HOST COPY DRIFTED` since Obsidian 1.16.2 was installed here). #340 and #347 owners still in flight; neither is in 7.0.6.

**2026-12-23 — 7.0.5 RELEASED** (Scott, 2026-12-23: "you can ship the 332 hotfix"). Release commit `c764bc5b` ("chore(release): prepare 7.0.5") on develop `63ec9cfb`; the only product change since 7.0.4 is the #332 menu-panel fix. Local gates at `c764bc5b`: tsc clean, lint 0 errors, `lint:review` 0 errors / 42 warnings, jest 15771 passed / 2 skipped, build ok. Lifecycle, e2e, shots and freeze were NOT run locally: Plugin CI run 51335976386 on `c764bc5b` is green for `test`, `e2e`, `shots-freeze` and `lifecycle` (all seven parts). Clean-clone build hashes: `main.js` `8e92066c…8b21c`, `styles.css` `9209e985…4c09a`; release assets cmp-identical; `releases/latest` = 7.0.5; dse `main` `16d204f3..c764bc5b`. Notes: `docs/superpowers/dse-overhaul/build-ledgers/release-7.0.5/`. **Same day, on Scott's go ("go with your recommendations"):** ruleset `develop: required checks` (id 30320869) requires `test` on `develop`, with bypass for repository admins and organization admins so maintainer pushes and `wt-finish` still work; add `shots-freeze` after a few more clean runs (#346), `lifecycle` after #347 (fixed 2026-12-23), `e2e` after #325. Opus owners in flight: #340 (two counters in one embedded section) and #347 (G-S11). PRs #343, #344 and #345 are reviewed, not merged (Scott asked for the review only): #343 and #344 are merge-ready patches; #345 needs `fs.rmSync` -> `fs.unlinkSync` at `visual-harness/freeze/frozen-class.mjs:35` (its own test fails on the devbox Node 24.12.0). Linear SC-739 closed (shipped in 7.0.3); SC-657 and SC-257 were already Canceled as moved to GitHub. A full local `npm run shots` on this machine fails `HOST COPY DRIFTED` since Obsidian 1.16.2 was installed on 2026-12-21 (CI unaffected; issue to be filed).

**2026-12-22 — 7.0.4 RELEASED** (Scott, 2026-12-20: "review the open PRs and merge what you can, then release a patch (assuming there are no minor changes)"). The session agent reviewed (itself for #313, #319, #320, #321, #322; Opus reviewers for the rest), squash-merged and released. Merged to dse develop: #313, #314 (rebased by the agent over #328), #315, #316, #318, #319, #320, #321, #322, #327 (rebased over #315), #328, #335, #336, #338; their issues closed by hand. **Held, not merged: #329** (changes notes saved by a released version: a plain `captain_of` on the second same-named squad moves to squad 1 on load; also adds `captain_of: <name> (squad N)` syntax) **and #337** (offers to trash files edited before 7.0 as "not changed"; adds a new window). **2026-12-23: findings posted on both PRs on Scott's go.** #337: the fix asked for is, for a `migrated:` manifest, to list a file only if its hash also equals `newFiles[relativePath]`. #329: Scott chose an optional `squad_id` on the minion entry over `(squad N)` ("I dont want to be breaking syntax in the future"): `captain_of` matches a `squad_id` first, then a name; the tracker writes an id only when promoting onto a squad whose name is shared; a released-shape plain shared name keeps leading both squads, marked ambiguous, never reinterpreted on load; ids are NOT auto-generated on every squad. The contributor was asked to rework (PR comment 2026-12-23). Both wait on the contributors and go in the next minor. Release commit `16d204f3` ("chore(release): prepare 7.0.4") on develop `13b7cb06`: tsc clean, lint 0 errors, `lint:review` 0 errors / 42 warnings, jest 15763 passed / 2 skipped, lifecycle 64/64 on pinned Obsidian 1.15.1 (part 7 re-run after rebasing onto the G-S115 fix; it was 2/3 before), Plugin CI run 51118491561 green (`test`, `e2e`, `shots-freeze`). Shots, freeze and parity were not run locally (CI's `shots-freeze` covers the first two). Clean-clone build hashes: `main.js` `f7403135…c131e`, `styles.css` `fd31a866…c4a83`; release assets cmp-identical; `releases/latest` = 7.0.4; dse `main` `052e838a..16d204f3`. Notes: `docs/superpowers/dse-overhaul/build-ledgers/release-7.0.4/`. Follow-ups filed: #339 (migration report note still says links were updated). Open from the same session: lifecycle flakes #331 (G-S7a), #254 (G-S61), #332 (G-S83) each have an Opus owner in flight (#237 G-S115 fixed and landed at `13b7cb06`); #333 re-adds the lifecycle CI jobs once they are fixed (`git revert 26f9e1fa`); #340 (high: two different counters in one embedded section, one stops the other saving) and #341 are product bugs found by the #237 work, not fixed. **No required status checks are set yet**: recommended `test` + `shots-freeze` now, `e2e` after #325, `lifecycle` after #333; that is a repository setting and waits on Scott's go. The repo-local `dse-pr-review` skill agreed with Scott is written (`.claude/skills/dse-pr-review/`, 2026-12-22).

**2026-12-16 — 7.0.3 RELEASED** (Scott, in one session: "merge #310, #311, #312 and post the note on #309", then "if its ready to merge, please do so. Then we can cut a release: either minor or patch"). No owners or tickets: the session agent reviewed, merged and released directly. Squash-merged dse #311 `1909ea69`, #312 `036f6fe0`, #310 `f3b8408d` (rebased over #312 by the agent, pushed to the contributor branch, CI green) and #309 `1dba5835` (hunkyukang; the agent added one line so e2e COND-C04 closes its window; SC-257 and SC-739 are fixed by it and can be closed). Prepare commit `052e838a` (CHANGELOG 7.0.3, version files). Gates at `052e838a`: tsc and lint clean, `lint:review` 0 errors / 42 warnings, jest 15558 passed / 4 skipped (fresh worktree), Plugin CI run 49721775839 green (test + e2e), lifecycle 63/64 (G-S112 = SC-719), `styles.css` byte-identical to 7.0.2 so shots, freeze and parity were not re-run. Release https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.3 is Latest, assets cmp-identical to the clean build (`main.js` `82629f40…`), dse main `59292597..052e838a`. Issues #114 #273 #261 #260 closed by hand. Notes: `docs/superpowers/dse-overhaul/build-ledgers/release-7.0.3/`. Also this session: steel-etl #22 merged (`cb2f05c`) and v2 redeployed (`86f1b889`). The uncommitted demo-vault edits in the main dse checkout were left alone.

Open asks to Scott: SC-714 scope.

**2026-11-26: Scott: "Let the ticket owners run under opus 5.5 and continue"** → owners spawned with `model: "opus"` for the rest of this wave (Fable limit hit). Not a standing preference.
Queue (dispatcher's order, refreshed 2026-11-27 from the DSE 7.0.0 Backlog; sync/migration tickets one at a time since they share code): sync lane (held until SC-694 lands — same code) SC-710 (High), SC-695, SC-698, SC-702, SC-700, SC-701, SC-699, SC-697, SC-696, SC-703, SC-357; other lane: empty.
Not queued: SC-11 (cutting 7.0.0 is Scott's), SC-333 (Scott's app walkthrough), SC-538 / SC-393 (Needs Review, on Scott).


### 2026-11-20 — shipping-element data-loss wave (dispatcher session `5812b474-3aec-46a6-8f06-0ef85cf1e10a`)
Scott: "Data loss or broken on shipping elements" — SC-671, SC-672, SC-675, SC-679. Dispatcher on Opus 5.5
(Scott's `/model` pick); owners spawned as `orchestration:ticket-owner`, no `model` arg (agent def → Fable).

| Ticket | Worktree | Ledger | State |
|---|---|---|---|
| SC-671 (counter write deletes unknown YAML keys) | `sc671-counter-unknown-keys` | `.superpowers/sdd/sc671-counter-unknown-keys/` | **in flight** (spawned 2026-11-20) |
| SC-672 (malformed counter block: raw error / first press deletes text) | `sc672-counter-malformed-block` | `.superpowers/sdd/sc672-counter-malformed-block/` | **in flight** (spawned 2026-11-20) |
| SC-675 (insert not on an empty line: broken block) | `sc675-insert-nonempty-line` (removed) | preserved: `build-ledgers/sc675-insert-nonempty-line*` | **landed** dse develop `3b47e55b`, workspace `49ac1c10`; jest 13855/2, e2e 658/667 (9 known-bug, 418/418 pairs), lifecycle 63/64 (G-S61 torn-read = SC-668, same on base); also fixes SC-462; SC-443 rebase notes in the ledger |
| SC-679 (accept empty suggestion + Enter writes a second value) | `sc679-suggest-enter-double-value` | `.superpowers/sdd/sc679-suggest-enter-double-value/` | **in flight** (spawned 2026-11-20) |

Landing: one at a time via `land-stack` from the main checkout; dse tracked branch `develop`.
**2026-11-20: usage limit hit** after SC-675 landed. SC-671 (owner `a5f2f26de852340d3`), SC-672 (`a4867b9c9ce40061c`), SC-679 (`acca47a32c790f855`) told to rebase onto `3b47e55b`, then to checkpoint (commit + ledger) and stop. Resume: `SendMessage` the owner; on "No transcript found", spawn a fresh `orchestration:ticket-owner` briefed from its ledger.


### 2026-10-19 — DSE 7.0.0 backlog bug wave (dispatcher session `be71a0a9-199f-4e14-967b-191935312b05`)
Scott: "work through the backlog/todo tickets you can (bugs, etc.), 2–3 at a time; Opus for most,
Fable if a ticket needs it". Dispatcher on Opus 5.5. Owners spawned as `orchestration:ticket-owner`
with `model: opus`, posting `--model opus-5.5`. Stamina-modal bugs (SC-427/430/431/432/433, SC-428)
touch the same surface — run them **one at a time** to avoid rebase conflicts.
**2026-11-10:** Scott: "lots of tickets in backlog marked for DSE 7.0.0 — work through them. Only 3 at a time; Opus 5.5 for all." Hourly cron `030ac2e3` (session-only). Queue after the bugs: e2e rollout SC-436/437 (High), SC-434/438-441 (Medium), SC-442-447 (Low); SC-480 waits on SC-556.

| Ticket | Worktree | Ledger | State |
|---|---|---|---|
| SC-430 (stamina modal: first Apply click swallowed) | `sc430-apply-click` (removed) | preserved: `build-ledgers/sc430-apply-click*` | **landed** dse develop `7644fb3`, workspace `4a7b18d`; e2e 61/72, 11 known-bug |
| SC-393 (EncounterData max_stamina NaN for text stamina) | `sc393-stamina-nan` (removed) | preserved: `build-ledgers/sc393-stamina-nan/` | **landed 2026-12-11** dse develop `5561e4c3`, workspace merge `538c4fbd`; jest 15385/1, lifecycle 63/64 (G-S112 = SC-719), e2e 1005/1021 ok 0 failed 16 known-bug 558/558, shots 656; owner closed it **Done**; Scott's open question (may a summoner minion with its own `max_stamina` be an enemy? unanswered = stays refused) moved to **SC-733** (In Progress + `Needs Review`, no project) (owner `af38884b138ead121`). Filed SC-715, SC-716, SC-729, SC-730, SC-731 (Backlog). |
| SC-290 (write-back drops fence info string) | `sc290-info-string` (removed) | preserved: `build-ledgers/sc290-info-string*` | **landed** dse develop `c78a06b`, workspace `e827b13`; jest 4787, e2e 63/73; filed SC-453–457 |
| SC-429 (minion pool modal bugs) | `sc429-minion-pool` (removed) | preserved: `build-ledgers/sc429-minion-pool*` | **landed** dse develop `8ab5e91`, workspace `0188a5d`; jest 4806 |
| SC-260 (replaceSource writes unchanged body) | `sc260-noop-write` (removed) | preserved: `build-ledgers/sc260-noop-write*` | **landed** dse develop `f818002`, workspace `0eda112`; jest 4810; filed SC-459 |
| SC-450 (aria-pressed / data-pressed drift audit) | `sc450-aria-pressed` (removed) | preserved: `build-ledgers/sc450-aria-pressed*` | **landed** dse develop `c616e22`, workspace `4e652d5`; jest 4849 / 228 suites; new shots gate |
| SC-427 (stamina modal Apply label / 1e3 / Reset) | `sc427-apply-label` (removed) | preserved: `build-ledgers/sc427-apply-label*` | **landed** dse develop `d58cf6a`, workspace `04882a0`; jest 4950, e2e 71/76, 5 known-bug; closes half of SC-425 |
| SC-455 (block in callout/blockquote: click does nothing) | `sc455-callout-write` (removed) | preserved: `build-ledgers/sc455-callout-write*` | **landed** dse develop `b6b08f3`, workspace `8bc5338`; jest 5242, lifecycle 27/27, e2e 80/85; filed SC-461–464 |
| SC-360 (flaky sidebarInitiative jest test) | `sc360-flaky-undo` (removed) | preserved: `build-ledgers/sc360-flaky-undo*` | **landed** dse develop `7817133`, workspace `502d471`; jest 5013; also fixes SC-383 (Backlog, linked — close on Scott's say) |
| SC-431 (stamina modal: Escape in a field closes the modal) | `sc431-escape-field` (removed) | preserved: `build-ledgers/sc431-escape-field*` | **landed** dse develop `ab34293`, workspace `15c6651`; jest 5262, e2e 83/87, 4 known-bug, 57/57 |
| SC-460 (stray CR above a block: Reading-view edits don't save) | `sc460-stray-cr` (removed) | preserved: `build-ledgers/sc460-stray-cr*` | **landed** dse develop `84636a9`, workspace `373070d`; jest 5329, lifecycle 28/28 (G-S12); filed SC-471 |
| SC-422 (text-size prefs miss surfaces outside an element root) | `sc422-textscale-surfaces` (removed) | preserved: `build-ledgers/sc422-textscale-surfaces*` | **landed** dse develop `8d075db`, workspace `c18d561` (Scott: "looks good, land it"); jest 5552; shots text-scale lines over 5 chrome surfaces |
| SC-459 (lifecycle G-S8 passes with scroll pin disabled) | `sc459-scroll-pin-gate` (removed) | preserved: `build-ledgers/sc459-scroll-pin-gate*` | **landed** dse develop `0267b8a`, workspace `ed591f9`; build byte-identical; G-S8 two-phase; filed SC-470, SC-472 |
| SC-356 (button host-leak sweep misses modal-only buttons) | `sc356-hostleak-modal-buttons` (removed) | preserved: `build-ledgers/sc356-hostleak-modal-buttons*` | **landed** dse develop `ea56712`, workspace `87af8b8` (Scott: A30); jest 5607; modal host-leak 10/9/38/228 |
| SC-468 (conditions modal: keyboard pick moves focus to the cog) | `sc468-conditions-pick-focus` (removed) | preserved: `build-ledgers/sc468-conditions-pick-focus*` | **landed** dse develop `3480231`, workspace `cd99ce0`; jest 5336, e2e 85/89, 63/63; filed SC-473 (custom-colour field focus style, with SC-361), SC-474 |
| SC-457 (fence with a space before the language loses writes) | `sc457-fence-space-lang` (removed) | preserved: `build-ledgers/sc457-fence-space-lang*` | **landed** dse develop `772c3cd`, workspace `da4d8aa`; jest 5536, lifecycle 31/31 (G-S14); fenceScan.ts now imports `fenceLanguage`; filed SC-477, SC-480 (needs Scott), SC-481, SC-487 |
| SC-471 (Send-block-to-sidebar hotkey dead on the opening fence line) | `sc471-sidebar-hotkey-fence` | `.superpowers/sdd/sc471-sidebar-hotkey-fence/` | **parked; no longer land-ready** — develop moved 143 commits (SC-457, SC-487 touch the same code); needs a semantic merge round (SC-487's `'unregistered'` result in sendFromCommand, alias gate → isMountableAlias, aliasAtLine vs post-SC-487 fence rules, ```js test) + scoped re-review; round-7 brief written; starts when Scott clears the leftovers: untracked `draw-steel-elements/test/dom/framework/zzSc471RevProbeQ8z.test.ts` + 3 scratch worktrees `<scratchpad>/sc471-rev-r1-q8z/{base,r1,headlc}` (refused at a permission prompt; never via another agent); G-S16 reserved; filed SC-475 |
| SC-474 (conditions modal: click on cog/swatch misses with Add dropdown open) | `sc474-conditions-dropdown-click` (removed) | preserved: `build-ledgers/sc474-conditions-dropdown-click*` | **landed** dse develop `e31e1a0`, workspace `569c847`; jest 5384, e2e 88/92, 64/64 |
| SC-470 (scroll pin covers only the clicking pane; other panes / Sync still jump) | `sc470-scroll-pin-panes` (removed) | preserved: `build-ledgers/sc470-scroll-pin-panes*` | **landed** dse develop `1c271b5`, workspace `1e6a2e0`; jest 5428, lifecycle 30/30 (G-S15); filed SC-478, SC-479; updated SC-472 |
| SC-476 (in-fence autocomplete fails with extra words on the opening line) | `sc476-autocomplete-info-words` (removed) | preserved: `build-ledgers/sc476-autocomplete-info-words*` | **landed** dse develop `aaa88b7`, workspace `bd2ae27`; jest 5399; **SC-457 must swap fenceScan.ts's local `fenceLanguage` copy for the blockPrefix.ts import** |
| SC-349 (skills print shots clipped at 2400 px) | `sc349-skills-print-clip` (removed) | preserved: `build-ledgers/sc349-skills-print-clip*` | **landed 2026-11-06** dse develop `69b5c0d4`, workspace `ae9ae2c8`; harness grows the viewport for tall captures + new `capture clip OK` gate; **SANCTIONED 40-line freeze rebaseline** (Scott "sanctioned", f5db4077; backup `pre-sc349-bak`; dispatcher-verified 280/280); 143 PNGs change bytes; jest 6483; filed SC-484, SC-562; unblocks SC-367/SC-368; owner `abcc53b359654d9d7` |
| SC-466 (legacy ds-stamina-bar write adds default keys) | `sc466-stamina-bar-defaults` (removed) | preserved: `build-ledgers/sc466-stamina-bar-defaults*` | **landed** dse develop `08206e3`, workspace `379a40d`; jest 5446, e2e 89/93 (STAM-W11); filed SC-482, SC-483 |
| SC-362 (harness can't render by-SCC display cards) | `sc362-harness-scc-cards` (removed) | preserved: `build-ledgers/sc362-harness-scc-cards*` | **landed** dse develop `bc4a0c5`, workspace `d5f77e1`; shots 580; freeze widened 276 → 280 (backup `pre-sc362-bak`); **Done 2026-11-05** (Scott: "These looks right") |
| SC-478 (Live Preview pane jumps on another pane's / Sync tracker write) | `sc478-livepreview-scroll` (removed) | preserved: `build-ledgers/sc478-livepreview-scroll*` | **landed** dse develop `2c61511`, workspace `7151822`; jest 5797, lifecycle 33/33 (G-S18); filed SC-491, SC-496 |
| SC-482 (other ComponentWrapper blocks write default keys) | `sc482-wrapper-default-keys` (removed) | preserved: `build-ledgers/sc482-wrapper-default-keys*` | **landed** dse develop `3973b56`, workspace `da28109`; jest 5696; filed SC-485, SC-486 (needs Scott), SC-493, SC-494 |
| SC-433 (stamina modal: Temp Stamina minus / lower typed value do nothing) | `sc433-temp-stamina-minus` (removed) | preserved: `build-ledgers/sc433-temp-stamina-minus*` | **landed** dse develop `e4c5cf6`, workspace `47cbf03`; jest 5711, **e2e 101/101, 0 known-bug**; negative stored temp now counts as 0 |
| SC-477 (unterminated trailing fence: save drops the note's trailing newline) | `sc477-unterminated-newline` (removed) | preserved: `build-ledgers/sc477-unterminated-newline*` | **landed** dse develop `d152ea4`, workspace `47b8ee1`; jest 5769, lifecycle 32/32 (G-S28); owner chose keep-the-newline (Scott can reverse on the ticket) |
| SC-488 (edit form dropdown shows first option, not the real default) | `sc488-form-real-default` (removed) | preserved: `build-ledgers/sc488-form-real-default*` | **landed** dse develop `0dff966`, workspace `905a99a`; jest 5812; next FormModal ticket can start (SC-489/493/494) |
| SC-465 (stamina modal: focus lost when a heal button disables itself) | `sc465-heal-focus` (removed) | preserved: `build-ledgers/sc465-heal-focus*` | **landed** dse develop `e8f6a14`, workspace `9af6e4c`; jest 5743, e2e 104/104, 69/69; filed SC-495 |
| SC-485 (initiative tracker writes default keys) | `sc485-initiative-default-keys` (removed) | preserved: `build-ledgers/sc485-initiative-default-keys*` | **landed** dse develop `53e1e48`, workspace `f17c398`; jest 5840, e2e 108/108; statblock-only combatant keeps following its statblock (owner's call, stated on ticket); filed SC-500, SC-503 (needs Scott) |
| SC-492 (stamina bar Edit pencil also opens the Stamina editor) | `sc492-stamina-pencil` (removed) | preserved: `build-ledgers/sc492-stamina-pencil*` | **landed** dse develop `9f08f06`, workspace `dc6bb9a`; jest 5847, lifecycle 34/34 (G-S32); also fixed Collapse (released) + Pin; filed SC-498, SC-502 |
| SC-487 (Pin to sidebar with a zero-width space after the name) | `sc487-pin-zwsp` (removed) | preserved: `build-ledgers/sc487-pin-zwsp*` | **landed** dse develop `a993a60`, workspace `918d25c`; jest 5958, lifecycle 36/36 (G-S33); filed SC-499, SC-507, SC-508; **SC-471 must reconcile `registration.ts` (`'unregistered'` result) when it lands** |
| SC-497 (Obsidian 1.15.0 host-copy pin bump — shots red machine-wide) | `sc497-obsidian-115-pin` (removed) | preserved: `build-ledgers/sc497-obsidian-115-pin*` | **landed** dse develop `907f55c`, workspace `34872c0`; shots green again on 1.15.0; freeze 280/280; filed SC-501 |
| SC-489 (edit form Save rewrites typed values via field transforms) | `sc489-form-transform-rewrite` (removed) | preserved: `build-ledgers/sc489-form-transform-rewrite*` | **landed** dse develop `66f474b`, workspace `e948864`; jest 5859; filed SC-504, SC-506; next FormModal: SC-493, SC-494 |
| SC-495 (shared stepper loses focus when −/+ disables at its limit) | `sc495-stepper-focus` (removed) | preserved: `build-ledgers/sc495-stepper-focus*` | **landed** dse develop `c98bd82`, workspace `a77fd84`; jest 5872, e2e 114/114, 79/79 |
| SC-498 (stamina bar can't be opened from the keyboard) | `sc498-stamina-bar-keyboard` (removed) | preserved: `build-ledgers/sc498-stamina-bar-keyboard*` | **landed** dse develop `b624eef`, workspace `900d2c4`; jest 5889, lifecycle 35/35 (G-S36); filed SC-505 |
| SC-493 (edit form: emptied raw-YAML box turns blocks into an error card) | `sc493-form-empty-yaml` (removed) | preserved: `build-ledgers/sc493-form-empty-yaml*` | **landed** dse develop `efc17de`, workspace `710871e`; jest 6003; owner chose refuse-Save over writing `{}` (Scott can reverse); filed SC-509 (High), SC-510; SC-494 next |
| SC-501 (host-leak sweep skips 20 gallery records instead of 10) | `sc501-hostleak-exemptions` (removed) | preserved: `build-ledgers/sc501-hostleak-exemptions*` | **landed** dse develop `054c9c5`, workspace `ab30ff5`; boundary 20 → 12 (8 were SC-279's collapsed Modifiers); harness-only; filed SC-512, SC-513 |
| SC-505 (keyboard Collapse/Pin on the stamina bar drops focus) | `sc505-collapse-pin-focus` (removed) | preserved: `build-ledgers/sc505-collapse-pin-focus*` | **landed** dse develop `a0365a4`, workspace `a779142`; jest 6052, e2e 123/123, 87/87; fix in shared chrome (all 19 elements); filed SC-511 (Unpin focus target needs a decision) |
| SC-494 (edit form Save drops a stamina bar's collapsed: line) | `sc494-form-collapsed-line` (removed) | preserved: `build-ledgers/sc494-form-collapsed-line*` | **landed** dse develop `7046eb0`, workspace `701d173`; jest 6026; `withReservedKeys` now on every block write-back; filed SC-514, SC-515 |
| SC-509 (High: edit form Save updates the note but the card shows old content) | `sc509-form-save-refresh` (removed) | preserved: `build-ledgers/sc509-form-save-refresh*` | **landed** dse develop `c2758a2`, workspace `71699b9`; jest 6058, lifecycle 37/37 (G-S40); filed SC-518 (Low), SC-519 (Medium) |
| SC-500 (three initiative buttons lack control ids → e2e coverage) | `sc500-initiative-control-ids` (removed) | preserved: `build-ledgers/sc500-initiative-control-ids*` | **landed** dse develop `38f94f4`, workspace `4edac81`; e2e coverage 82/82, jest 6027; filed SC-516, SC-517 |
| SC-479 (Reading view jumps when an embedded note's tracker changes) | `sc479-embed-scroll-pin` (removed) | preserved: `build-ledgers/sc479-embed-scroll-pin*` | **landed** dse develop `71437da`, workspace `5a74b2d`; new lifecycle G-S42 (40/40; full run now two `--only` halves); filed SC-522 (Live Preview host also jumps), SC-531 (lifecycle trust-dialog start-up race) |
| SC-512 (host-leak sweep never checks the enabled roll Reset button) | `sc512-roll-reset-hostleak` (removed) | preserved: `build-ledgers/sc512-roll-reset-hostleak*` | **landed** dse develop `f89f69f`, workspace `dba7333`; host-leak 114/684; harness-only; filed SC-521 |
| SC-502 (Live Preview: stamina bar menu buttons can't be mouse-clicked) | `sc502-lp-stamina-menu-click` (removed) | preserved: `build-ledgers/sc502-lp-stamina-menu-click*` | **landed** dse develop `c558759`, workspace `2978de0`; jest 6105, lifecycle 39/39 (G-S44), e2e 124/124; fixes SC-523 part 1; filed SC-520 |
| SC-519 (Medium: edit form opened right after an in-card click starts stale) | `sc519-form-stale-open` (removed) | preserved: `build-ledgers/sc519-form-stale-open*` | **landed** dse develop `253aa5f`, workspace `1f1b389`; jest 6074, lifecycle 38/38 (G-S45); filed SC-523, SC-524; SC-510 next |
| SC-510 (Low: edit form preview shows a stale error while typing a reference) | `sc510-form-preview-stale-error` (removed) | preserved: `build-ledgers/sc510-form-preview-stale-error*` | **landed** dse develop `08c086c`, workspace `5e92621`; jest 6099; filed SC-525 |
| SC-513 (host-leak sweeps never check click-revealed buttons) | `sc513-hostleak-click-revealed` (removed) | preserved: `build-ledgers/sc513-hostleak-click-revealed*` | **landed** dse develop `ed368f6`, workspace `8e3c56c`; harness-only; button host-leak 145/870, 28-record boundary; Recoveries popover → SC-526, state-change kinds → SC-527; G-S47 unused |
| SC-527 (host-leak sweeps: state-change-only kinds) | `sc527-hostleak-state-kinds` (removed) | preserved: `build-ledgers/sc527-hostleak-state-kinds*` | **landed** dse develop `4f73043`, workspace `1fab455f`; harness-only; button host-leak 157/942, 34-record boundary; filed SC-530 (kind key ignores `aria-checked`); G-S51 unused |
| SC-522 (Live Preview note jumps when a tracker in an embedded note changes) | `sc522-lp-embed-scroll` (removed) | preserved: `build-ledgers/sc522-lp-embed-scroll*` | **landed** dse develop `ad018cd`, workspace `fa894e0d`; new lifecycle G-S52 (45/45, now three `--only` parts); a click in an LP embedded card no longer selects the embed; filed SC-533 (landed), SC-538 (embedded tracker shows an old version after its note changes); SC-537 needs a trivial merge in livePreviewScrollHold.test.ts |
| SC-481 (after a save to one of two identical blocks, the other vanishes from Reading view) | `sc481-twin-block-vanish` (removed) | preserved: `build-ledgers/sc481-twin-block-vanish*` | **landed** dse develop `458abe3`, workspace `262f8456`; new lifecycle G-S53 (42/42); SC-480 turned out unrelated; split out SC-537 (Live Preview callout twins) |
| SC-537 (Live Preview: identical callout twins show the wrong number / write the first block) | `sc537-lp-callout-twins` (removed) | preserved: `build-ledgers/sc537-lp-callout-twins*` | **landed** dse develop `dabfb518`, workspace `7f058b42`; new lifecycle G-S57 (46/46); filed SC-540 (click in a callout card opens source), SC-543 (not a bug, parked), SC-544 (three twins, two quick clicks), SC-545 (plugin off/on: LP callout clicks save nothing), SC-547 (40-block callout scroll +5 ms/frame) |
| SC-531 (lifecycle harness start-up race in the trust-dialog observer) | `sc531-lifecycle-trust-race` (removed) | preserved: `build-ledgers/sc531-lifecycle-trust-race*` | **landed** dse develop `4deb8cf`, workspace `584bf24d`; harness-only (lifecycle + e2e trust-dialog script waits for `document.body`) |
| SC-533 (each tracker draw spent ~0.35 s on chrome border reads) | `sc533-chrome-border-reflow` (removed) | preserved: `build-ledgers/sc533-chrome-border-reflow*` | **landed** dse develop `f81a277`, workspace `764c928e`; tracker redraw ~840 → ~500 ms; new lifecycle G-S54 (43/43); filed SC-535 (plugin off/on hangs Obsidian with an LP tracker on screen); expect a textual conflict for SC-520 in mountChrome.ts |
| SC-530 (host-leak button sweep keys ignore aria-checked) | `sc530-hostleak-aria-checked` (removed) | preserved: `build-ledgers/sc530-hostleak-aria-checked*` | **landed** dse develop `97284051`, workspace `b27ec651`; harness-only; button host-leak 161/966, boundary unchanged; `sc530-r1-proto` not landed |
| SC-525 (Low: retyping a reference mid-lookup shows "Reference nesting too deep") | `sc525-ref-nesting-retype` (removed) | preserved: `build-ledgers/sc525-ref-nesting-retype*` | **landed** dse develop `34f46cf`, workspace `8234d0e4`; filed SC-536 (Medium: self-reference nests forever; false nesting error with two panes), SC-539 (e2e CHR-F02 flake) |
| SC-536 (Medium: self-reference nests forever; false nesting error with two panes) | `sc536-ref-cycle-guard` (removed) | preserved: `build-ledgers/sc536-ref-cycle-guard*` | **landed** dse develop `fb24f8a2`, workspace `436c3c54`; new lifecycle G-S56 (44/44; runs last, detaches other leaves); filed SC-541 (Pin on a reference-only feature writes an anchor into the body), SC-542 (sidebar nested error card wraps per letter); SC-543 filed by SC-537's owner |
| SC-543 (Live Preview: two identical tall-reference blocks draw one card) | `sc543-lp-tall-ref-twins` (removed) | preserved: `build-ledgers/sc543-lp-tall-ref-twins*` | **not a bug** (CodeMirror keeps only near-viewport blocks in the DOM); **Canceled 2026-11-05** (Scott confirmed); dse-verify LP probe rule already in row 4 |
| SC-539 (Low: e2e CHR-F02 sometimes fails) | `sc539-e2e-chrf02-flake` (removed) | preserved: `build-ledgers/sc539-e2e-chrf02-flake*` | **landed** dse develop `88cb7db9`, workspace `80a3bc8a`; harness-only (e2e parks the Xvfb pointer); same cause as SC-529/SC-534 (should be resolved; re-check); filed SC-546 (startXvfb race) |
| SC-472 (scroll pin's fixed 2.5 s timer can run out before Obsidian redraws) | `sc472-scroll-pin-timer` (removed) | preserved: `build-ledgers/sc472-scroll-pin-timer*` | **landed** dse develop `0698550f`, workspace `727a683d`; pins/holds release on the redraw with a load-aware backstop (2.5 s + 30 painted frames, 20 s cap); 64 px phantom fixed; new lifecycle G-S59 (49/49 in five parts); split out SC-548 |
| SC-538 (embedded tracker can show an old version and refuse clicks after its note changes) | `sc538-embed-stale-tracker` (kept, clean at `d689b719`, needs a rebase if built) | `.superpowers/sdd/sc538-embed-stale-tracker/` | **2026-12-10 → Backlog, no fix in 7.0.0 (Scott: "release 7.0.0 without resolving this"); still in project DSE 7.0.0; worktree kept, not rebased.** Was: 2026-11-05 parked on Scott again**: Obsidian bug-report text posted; NOT rare (ordinary flows 6/6–18/18: tracker-pane damage+heal, edit+Undo, Reading→LP); reply "build it" (redraw workaround) or "wait" for Obsidian; filed SC-559, SC-560 (Backlog, no project); r2 left `/tmp/dse-obsidian-lifecycle-68beW0` and `-t6HKqf` (remove by literal path at teardown); owner `a69c7ad51233149dc`; lifecycle id G-S60 |
| SC-558 (remove the remaining decorative coloured left stripes, DESIGN.md rule 7) | `sc558-left-stripes` (removed) | preserved: `build-ledgers/sc558-left-stripes*` | **landed 2026-11-10** dse develop `10db67e3`, workspace `9ed36292`; Scott's rulings (error card C, advancement well C, …; "new baselines are good"; quote edge removed); SANCTIONED 78-line print rebaseline applied (backup `.pre-sc558-bak`), freeze 280/280; jest 6591; filed SC-564 (v2 site stripes, High) and SC-571 |
| SC-367 (Steel card-head crest, eyebrow and right-rail titles are 60–80% of the site's size) | `sc367-cardhead-title-scale` (kept, dse `69b5c0d4`) | `.superpowers/sdd/sc367-cardhead-title-scale/` | **2026-11-06 parked on Scott**: header size A-ink (recommended) / A-px / C / leave; crest on/off for statblock, class, project heads; fold in SC-237 cost chips?; 0 of 280 freeze lines move; filed SC-563 (crest icon outline vs filled, purple TRAIT label); overlaps SC-368; owner `ad6ae6ca23b78a7cf`; lifecycle id G-S65 |
| SC-368 (Steel card-head name colour: one accent vs the site's two) | `sc368-cardhead-name-accent` (kept, dse `69b5c0d4`) | `.superpowers/sdd/sc368-cardhead-name-accent/` | **2026-11-06 parked on Scott**: card-name colour options D/A/B/C posted (D recommended); no option moves frozen print bytes; overlaps SC-367 (card-head CSS); owner `a367ad2cfc16bcd97`; lifecycle id G-S66 |
| SC-534 (e2e CHR-L01 flakes under load; SC-529 duplicate) | `sc534-e2e-chrl01-flake` (removed) | preserved: `build-ledgers/sc534-e2e-chrl01-flake*` | **landed** dse develop `eaf64ba6`, workspace `f34fe648`; test-only (single hover + default click; `ClickOptions.cdp` removed); SC-529 closed as duplicate |
| SC-546 (Low: e2e runner can take another runner's Xvfb display) | `sc546-e2e-xvfb-race` (removed) | preserved: `build-ledgers/sc546-e2e-xvfb-race*` | **landed** dse develop `423e798d`, workspace `e10ddcfa`; harness-only (e2e, lifecycle and docs-shots use `scripts/xvfb-owned.mjs`, `-displayfd`); jest 6272 / 250 of 251; un-rebased worktrees can still race, so concurrent lifecycle owners rebase |
| SC-544 (Live Preview: two quick clicks on three identical callouts write the middle's click into the lower block) | `sc544-lp-callout-quick-clicks` (removed) | preserved: `build-ledgers/sc544-lp-callout-quick-clicks*` | **landed** dse develop `711f740d`, workspace `5afe7640`; `replaceSource` flushes the note's other pending views first (`ViewRegistry.flushPendingWrites`); new lifecycle G-S61; lifecycle now 48/48 in FOUR `--only` parts; filed SC-549, SC-550, SC-552 |
| SC-540 (Live Preview: a click on a card control inside a callout turns the callout into raw source) | `sc540-lp-callout-click-source` (removed) | preserved: `build-ledgers/sc540-lp-callout-click-source*` | **landed** dse develop `f7c9c7ce`, workspace `9e246a3a`; `armClickShield` marks LP-callout roots and a rebuilt card's detached subtree `interactive-child` (also fixes Advance round in an LP embed); new lifecycle G-S62 (47/47); SC-463 closed as duplicate; r5 implementer glob-rm'd 6 shared /tmp lifecycle dirs (relayed to owners) |
| SC-545 (after plugin off/on, clicks on cards in an open LP callout save nothing) | `sc545-lp-callout-replug-clicks` (removed) | preserved: `build-ledgers/sc545-lp-callout-replug-clicks*` | **landed** dse develop `09ece2eb`, workspace `94f45fd1`; unload stashes each LP callout/embed card's widget context and the new instance redraws it (`host/replugRemount.ts`), `setViewData` rebuild only for a note with an undrawn block; new lifecycle G-S63 (50/50, part 3); filed SC-557 (G-S61 (e) flake); no SC-535 overlap found |
| SC-552 (block edit form opened right after a click on an identical block saves into the twin below) | `sc552-twin-form-after-click` (removed) | preserved: `build-ledgers/sc552-twin-form-after-click*` | **landed** dse develop `31d8f779`, workspace `900307b3`; the form pins its block at open and maps it through edits (`host/lineMap.ts`), stays open while its note is shown; also fixes SC-549 (own commit `ceb83fa7`; close together); new lifecycle G-S64 (51/51, part 3); SC-556 (strict Save) stays Backlog for Scott; owner left a note to recheck SC-523 part 2 |
| SC-547 (LP twin check slows scrolling in a callout holding many blocks) | `sc547-lp-twin-check-perf` (removed) | preserved: `build-ledgers/sc547-lp-twin-check-perf*` | **landed** dse develop `ea78ebf8`, workspace `0db7e677`; per-pass fence cache (linear, ~7 → ~0.9 ms/keystroke at 40 blocks); also fixed SC-537's two-kinds-in-one-callout gap; no new lifecycle scenario |
| SC-548 (LP pane also redraws DSE blocks in its hidden Reading view on writes to an embedded note) | `sc548-lp-hidden-reading-redraw` (removed) | preserved: `build-ledgers/sc548-lp-hidden-reading-redraw*` | **closed Canceled by its owner** (does not happen: Obsidian's Reading renderer returns early for an off-screen element, 0 hidden renders in 72 writes; SC-472 r1 misread visible renders); docs-only landing workspace `f01215de`; no code change |
| SC-490 (montage board: pin the hero-name column while the board scrolls sideways) | `sc490-montage-pin-hero-column` (removed) | preserved: `build-ledgers/sc490-montage-pin-hero-column*` | **landed 2026-11-05** dse develop `248e202b`, workspace `9ab7c810`; Scott approved the look ("The \"after\" screenshots look great"), no narrower column; jest 6470, lifecycle 51/51 (G-S13 extended), e2e 128/128, shots 592 (board-scroll gate now fine/coarse × dark/light), freeze 280/280; owner `a93339efe1995b107` |
| SC-557 (lifecycle G-S61 (e) flakes under load: 4 stale frames, limit 3) | `sc557-gs61-stale-frame-flake` (removed) | preserved: `build-ledgers/sc557-gs61-stale-frame-flake*` | **landed** dse develop `d689b719`, workspace `0c703c9c`; harness-only (catching-up frames not counted, 1000 ms cap, failed/torn disk reads fail the phase); 0 FAIL in 26+ loaded runs; dse-verify G-S61 control sets updated for SC-552's pins + 4 standing probe controls |
| SC-511 (keyboard "Unpin from sidebar" drops focus to the page) | `sc511-sidebar-unpin-focus` (removed) | preserved: `build-ledgers/sc511-sidebar-unpin-focus*` | **landed** dse develop `eafe76e1`, workspace `fc073f0b`; focus goes to the next panel's note link, else the panel above, else the empty-state message (keyboard only) with a focus ring; e2e 128/128 89/89, jest 6287; filed SC-551 (lifecycle port 9262 race); optional ring-colour change offered to Scott on the ticket |
| SC-551 (two lifecycle runs started together can share CDP port 9262) | `sc551-lifecycle-cdp-port-race` (removed) | preserved: `build-ledgers/sc551-lifecycle-cdp-port-race*` | **landed** dse develop `367a2f1d`, workspace `6e16742a`; harness-only (lifecycle + camera use an OS-assigned CDP port proven ours by `scripts/cdp-owned.mjs`; docs-shots passes exit 2 through); jest 6326 / 252 of 253; filed SC-553 (e2e chromedriver port race), SC-554 (camera runs share one user-data-dir), SC-555 (docs-shots gif step 8, pre-existing) |
| SC-561 (lifecycle G-S59 sometimes times out) | `sc561-gs59-timeout` (removed) | preserved: `build-ledgers/sc561-gs59-timeout*` | **landed 2026-11-10** dse develop `6153acfe`, workspace `e2ea8b70`; harness only (8x CPU throttle removed from G-S59, phase (c) re-runs a too-slow scroll); filed SC-570 |
| SC-435 (e2e rollout Tier 1: minion stamina pool modal) | `sc435-e2e-minion-pool` (removed) | preserved: `build-ledgers/sc435-e2e-minion-pool*` | **landed 2026-11-10** dse develop `2ee2e405`, workspace `e680c94c`; test-only plus `data-dse-control` ids; e2e 163/164 + 1 known-bug (SC-572), coverage 113/113; jest 6584; filed SC-566/567/568/569/572/573/574; SC-436/437 reuse `e2e/driver/pool.ts`, `dse.editedFences`, the `minion-pool` modal kind and the squad fixtures |
| SC-436 (e2e rollout Tier 1: conditions modal) | `sc436-e2e-conditions-modal` (removed) | preserved: `build-ledgers/sc436-e2e-conditions-modal*` | **landed 2026-11-10** dse develop `97a9c93b`, workspace `4b2a9aab`; test-only plus ConditionsModal `data-dse-control` ids; e2e 249/260 + 11 known-bug, coverage 161/161; jest 7050; filed SC-580/581/582/583/585/586 and SC-587 (question for Scott: Escape in the icon search); SC-257/355/384 reproduced and marked |
| SC-437 (e2e rollout Tier 1: initiative tracker) | `sc437-e2e-initiative-tracker` (removed) | preserved: `build-ledgers/sc437-e2e-initiative-tracker*` | **landed 2026-11-10** dse develop `32441332`, workspace `5d67d825`; test-only plus `data-dse-control` ids; e2e 199/206 + 7 known-bug, coverage 142/142; jest 6765; filed SC-575, SC-576 (High), SC-577, SC-578, SC-588, SC-589, SC-590 (design question for Scott); SC-579 canceled |
| SC-556 (outside edit while a block's edit form is open; Save goes to an identical block) | `sc556-outside-edit-open-form` (removed) | preserved: `build-ledgers/sc556-outside-edit-open-form*` | **landed 2026-11-10** dse develop `f69b8fd6`, workspace `d868ea92`; Scott chose option 1 (Save writes nothing, Notice, form stays open); embeds rebased by their own link; G-S64 phases (v)-(z); jest 6634/2 fresh worktree; superproject branch was cut from `e1d3d1e0`: its 5 CHANGELOG commits squashed onto main by the dispatcher; filed SC-584; SC-480 unblocked |
| SC-576 (Reset encounter leaves the tracker showing a half-cleared encounter) | `sc576-reset-encounter-display` (removed) | preserved: `build-ledgers/sc576-reset-encounter-display*` | **landed 2026-11-10** dse develop `fbaba3da`, workspace `47732819`; tracker rebuilds from a fresh parse of the reset note; failed re-parse shows the reload error card (clears on outside update, pinned sidebar too); e2e 251/260 + 9 known-bug; jest 7056; no lifecycle id used (G-S74 free); squad pips after Reset stay SC-575 |
| SC-480 (twin block save after the note changes) | `sc480-twin-save-after-note-change` (removed) | preserved: `build-ledgers/sc480-twin-save-after-note-change*` | **landed 2026-11-11** dse develop `eeed5182`, workspace `acdfe26e`; a click on a block deleted from outside is never saved into an identical twin (nothing written, Notice); owner ruled refuse-when-ambiguous itself after SC-556's precedent and said so on the ticket for Scott to overrule; new lifecycle G-S73, 53/53, part 5 is `G-S59 G-S49 G-S73`; jest 7076 non-skipped; no follow-ups filed |
| SC-575 (Reset encounter leaves a minion squad's action pips pressed) | `sc575-reset-squad-pips` (removed) | preserved: `build-ledgers/sc575-reset-squad-pips*` | **landed 2026-11-11** dse develop `734d7745`, workspace `d2ef9b4d`; Reset clears a squad's shared action pips; e2e 255/262 + 7 known-bug, 163/163; jest 7085; no lifecycle id used (G-S76 free); captain-undo on Reset stays SC-590 |
| SC-572 (minion pool modal condition icons not keyboard-reachable) | `sc572-pool-modal-condition-keyboard` (removed) | preserved: `build-ledgers/sc572-pool-modal-condition-keyboard*` | **landed 2026-11-11** dse develop `a339e7b3`, workspace `450aa37e`; condition icons are "Remove <condition>" buttons, Enter/Space remove, focus stays in the modal; e2e 254/262 + 8 known-bug, 163/163; modal host-leak 39 kinds / 234; jest 7082; no lifecycle id used (G-S75 free); filed SC-591 (icon size/contrast, needs Scott), SC-592, SC-593 |
| SC-584 (two embed shapes refuse a block edit form's Save although nothing is ambiguous) | `sc584-embed-form-save-refusals` (removed) | preserved: `build-ledgers/sc584-embed-form-save-refusals*` | **landed 2026-11-11** dse develop `eaa8742a`, workspace `4a40fb21`; a form opened right after a + in a hover preview or embed is pinned at the host's own + write; a `^id` callout embed saves into the embedded callout; new lifecycle G-S77, 54/54, part 5 is `G-S59 G-S49 G-S73 G-S77`; lifecycle part 3 at the ~480 s line (may need a split); jest 7177 non-skipped; superproject CHANGELOG squashed onto main after a conflict; filed SC-594, SC-595 (Medium: a click in a hover-preview form closes it, edit lost), SC-596 |
| SC-566 (minion pool modal: on overkill, Apply and the info line show the full damage) | `sc566-pool-modal-overkill` (removed) | preserved: `build-ledgers/sc566-pool-modal-overkill*` | **landed 2026-11-11** dse develop `b4e7b4f4`, workspace `349cb6e5`; Apply label and info line state what the pool loses; write path unchanged; jest 7088; e2e 255/262 + 7 known-bug; no lifecycle id used (G-S78 free); note left on SC-573 (disabled Apply will read "Deal 0 damage") |
| SC-577 (Initiative: Malice can go negative) | `sc577-malice-negative` (removed) | preserved: `build-ledgers/sc577-malice-negative*` | **landed 2026-11-11** dse develop `93b3a382`, workspace `251c75be`; Malice floors at 0 (− disabled at 0, negative round gain floors, stored negative counts as 0); e2e 258/264 + 6 known-bug, 164/164; jest 7107; no lifecycle id used (G-S79 free); note left on SC-578 (Advance round shares the clamped-log gap) |
| SC-567 (minion pool modal: ticking more minions than the damage kills leaves Apply disabled) | `sc567-pool-modal-overticked-apply` (removed) | preserved: `build-ledgers/sc567-pool-modal-overticked-apply*` | **landed 2026-11-11** dse develop `f2889351`, workspace `2ffcf99a`; surplus ticks are unticked latest-first when the damage drops; owner chose trim over tooltip reword and offered Scott the swap on the ticket; e2e 256/263 + 7 known-bug (new POOL-K06); jest 7098; no lifecycle id used (G-S80 free) |
| SC-573 (minion pool modal: pool at 0 with a minion alive leaves Apply disabled) | `sc573-pool-zero-apply` (removed) | preserved: `build-ledgers/sc573-pool-zero-apply*` | **landed 2026-11-11** dse develop `6c7216e8`, workspace `19fe3c15`; at pool 0 (or below) with minions alive Apply reads "Kill N minion(s)" and kills them, pool written as 0; new e2e POOL-K07; e2e 259/265 + 6 known-bug, 164/164; G-S81 unused |
| SC-578 (Initiative: Malice quick-add logs the typed amount even when the pool clamped) | `sc578-malice-clamped-log` (removed) | preserved: `build-ledgers/sc578-malice-clamped-log*` | **landed 2026-11-11** dse develop `c3fd8323`, workspace `a3ad004b`; the Malice log records the applied change plus `requested` when capped at 0, shared `applyMaliceChange`; e2e 260/265 + 5 known-bug (SC-578 off), 164/164; CHANGELOG squashed onto main after a conflict; G-S82 unused |
| SC-595 (a click inside a block edit form opened from a hover preview closes it) | `sc595-hover-form-click-closes` (removed) | preserved: `build-ledgers/sc595-hover-form-click-closes*` | **landed 2026-11-11** dse develop `94133a5a`, workspace `f67d971c`; any DseModal opened from a hover preview guards clicks at its document and re-pushes its keymap scope (Esc works); new lifecycle G-S83 in part 5 (55/55); SKILL proposal applied incl. new section "Hover preview modals (SC-595)"; filed SC-597, SC-598 |
| SC-574 (minion pool modal: custom conditions don't appear; a condition listed twice is removed twice) | `sc574-pool-modal-custom-conditions` (removed) | preserved: `build-ledgers/sc574-pool-modal-custom-conditions*` | **landed 2026-11-11** dse develop `ec26b709`, workspace `f18fb885`; custom conditions get the tracker's fallback icon and can be removed; a click removes one entry by position (the double removal never reproduced in the app); new e2e POOL-C07, POOL-C08; e2e 262/267 + 5 known-bug, 164/164; G-S84 unused |
| SC-593 (e2e CENSUS-07 can hit its 45 s timeout under heavy load) | `sc593-census07-load-timeout` (removed) | preserved: `build-ledgers/sc593-census07-load-timeout*` | **landed 2026-11-11** dse develop `4f0c87f2`, workspace `d8e2347b`; e2e/ only: census asks CDP once per scope element (CENSUS-07 about 10 s at loadavg 50-61, was 42.6 s or timeout); no CHANGELOG; G-S85 unused |
| SC-592 (minion pool modal: removing a condition rewrites the user's condition list in a different format) | `sc592-pool-modal-condition-rewrite` (removed) | preserved: `build-ledgers/sc592-pool-modal-condition-rewrite*` | **landed 2026-11-11** dse develop `79da77f8`, workspace `6c78d7fa`; cause was the initiative model's save (every save rewrote plain-name conditions); plain strings stay strings, authored objects keep unknown keys and order; new e2e POOL-C09, POOL-C10; e2e 264/269 + 5 known-bug; filed SC-599, SC-600; G-S86 unused |
| SC-597 (a modal opened from a hover preview by keyboard closes by itself about 300 ms later) | `sc597-hover-modal-keyboard-closes` (removed) | preserved: `build-ledgers/sc597-hover-modal-keyboard-closes*` | **landed 2026-11-11** dse develop `e5b6f9f2`, workspace `de24722e`; Enter/Space on the stamina bar and a montage cell now activate with a click, so the window stays open; new lifecycle G-S87 in part 5 (56/56); SKILL proposal applied; filed SC-601 |
| SC-588 (Initiative: keyboard focus drops to the page after Advance round, captain, reset or Malice quick-add) | `sc588-initiative-focus-after-rebuild` (removed) | preserved: `build-ledgers/sc588-initiative-focus-after-rebuild*` | **landed 2026-11-11** dse develop `e0e49d4d`, workspace `7e75532f`; Reading view keeps focus on the rebuilt control; Live Preview still loses it on save (SC-602); filed SC-602, SC-603; e2e 270/274 + 4 known-bug (SC-588 off), 169/169; CHANGELOG squashed onto main after a conflict; G-S88 unused |
| SC-600 (initiative: a creature group whose instance list doesn't match its amount loses its conditions) | `sc600-group-amount-mismatch-conditions` (removed) | preserved: `build-ledgers/sc600-group-amount-mismatch-conditions*` | **landed 2026-11-12** dse develop `d984b115`, workspace `7625c76e`; Scott's option A: existing instances kept, grow/trim at the end; `.inf`/`.nan` amount is an invalid amount (froze before); new e2e INIT-AMT-E01/E02; e2e 306/309 + 3 known-bug; G-S89 unused |
| SC-570 (e2e RECOV-R07 once saw two note writes for one Catch breath press) | `sc570-recov-r07-double-write` (removed) | preserved: `build-ledgers/sc570-recov-r07-double-write*` | **landed 2026-11-11** dse develop `ce4937ef`, workspace `ddee3b5f`; test-only: the plugin never wrote twice, the spec counted a late stepper debounce write; RECOV-R07 now settles it first, +3 jest; SC-517 closed as duplicate; SKILL note replaced; G-S90 unused |
| SC-598 (a second click within ~150 ms of opening a window from a hover preview closes it) | `sc598-hover-modal-fast-second-click` (removed) | preserved: `build-ledgers/sc598-hover-modal-fast-second-click*` | **landed 2026-11-12** dse develop `8b84b635`, workspace `0508591d`; `managedModal.ts` focuses the preview itself for the opening click (synthetic click, `interactive-child`); a re-open from a focused preview no longer switches it to source; new lifecycle G-S91 in part 5 (57/57, part 5 ~395 s, ceiling ~420 s); SKILL proposal applied; filed SC-604, SC-606 |
| SC-594 (a + / - click in a hover preview of a heading link does nothing when an identical counter sits elsewhere in the note) | `sc594-hover-heading-card-write` (removed) | preserved: `build-ledgers/sc594-hover-heading-card-write*` | **landed 2026-11-12** dse develop `da2bdbc6`, workspace `3d81d85d`; card writes in hover previews / embeds placed through the `hover-link` event or embed `src`, confirmed by the note text, else refused; new lifecycle G-S92 as its own part 6 (58/58, SIX parts); SKILL proposal applied incl. "Hover card writes (SC-594)"; CHANGELOG squashed onto main after a conflict; filed SC-607 |
| SC-603 (Initiative: keyboard focus drops to the page after Apply in the minion pool modal or a roster cell edit) | `sc603-focus-after-pool-apply` (removed) | preserved: `build-ledgers/sc603-focus-after-pool-apply*` | **landed 2026-11-12** dse develop `5f7c5336`, workspace `6cb9adf8`; focus returns to the rebuilt opener after pool Apply and the Conditions window (Reading view, pinned sidebar); e2e 278/282 + 4 known-bug, 171/171; CHANGELOG re-applied onto main after a conflict; filed SC-608, SC-609; G-S94 unused |
| SC-606 (editing a logged Montage action fails to open its window when the hero's entry has no skills list) | `sc606-montage-edit-no-skills` (removed) | preserved: `build-ledgers/sc606-montage-edit-no-skills*` | **landed 2026-11-12** dse develop `7866426e`, workspace `94036d17`; montage hero without `skills_used` works at every site, key added only when a skill is logged; +22 jest; filed SC-610; G-S95 unused |
| SC-596 (a block edit form on a block embed or hover of a block can save into an identical block after an outside edit before open; latent) | `sc596-hover-embed-form-wrong-block` (removed) | preserved: `build-ledgers/sc596-hover-embed-form-wrong-block*` | **landed 2026-11-12** dse develop `c6077860`, workspace `91e55314`; live with a second pane open; forms placed like card writes (`rebaseCardPin`), text search deleted, refusing pins; some shapes newly refuse under Scott's 2026-11-10 ruling; new lifecycle G-S96 in part 6 (59/59), G-S64 (zh) re-targeted; jest 10624/2 (2880-cell sweep); first wt-finish merge conflicted (branch predated SC-606), aborted and redone; SKILL proposal applied |
| SC-601 (suspected: Compendium search opened while a hover preview is being edited may close the preview on the first click) | `sc601-compendium-search-hover` (removed) | preserved: `build-ledgers/sc601-compendium-search-hover*` | **landed 2026-11-12** dse develop `231f2a3b`, workspace `f88262ec`; reproduced; the search installs the shared hover-preview click guard (`hoverPreviewGuard.ts`) and refuses a pick into a closed editor with a Notice; new lifecycle G-S97 in part 6 (60/60, part 6 230 s); SKILL proposal applied |
| SC-610 (a Montage block with an empty or nameless hero entry throws when the board looks a hero up) | `sc610-montage-nameless-hero` (removed) | preserved: `build-ledgers/sc610-montage-nameless-hero*` | **landed 2026-11-12** dse develop `3ad68185`, workspace `e1386d50`; non-hero participant items skipped on the board, kept as typed on write, empty items dropped; +52 jest; CHANGELOG re-applied onto main; G-S98 unused |
| SC-607 (a + / - in a hover preview that stayed open while the note changed can write a different, identical counter) | `sc607-open-preview-stale-card-write` (removed) | preserved: `build-ledgers/sc607-open-preview-stale-card-write*` | **landed 2026-11-12** dse develop `c329ff35`, workspace `71b17faa`; drawn-from rule (strict line map from the card's mount snapshot); new refusals incl. a moved section (F1, under Scott's 2026-11-10 ruling); new lifecycle G-S99 in part 6 (61/61, part 6 ~300 s: next scenario needs its own part); jest 11595/2; SKILL proposal applied; filed SC-612, SC-616, SC-619 |
| SC-580 (Conditions modal: typing a condition name does not open the Add search, though the docs say "or just start typing") | `sc580-conditions-type-to-search` (removed) | preserved: `build-ledgers/sc580-conditions-type-to-search*` | **landed 2026-11-12** dse develop `93e8e48c`, workspace `27c0fff9`; typing opens the Add search (docs made true; Scott offered the reverse); e2e 285/288 + 3 known-bug (SC-580 off), 172/172; filed SC-613; G-S100 unused |
| SC-608 (Initiative: an outside edit to the note while a tracker window is open closes the window and drops keyboard focus to the page) | `sc608-outside-edit-tracker-window` (removed) | preserved: `build-ledgers/sc608-outside-edit-tracker-window*` | **landed 2026-11-13** dse develop `c0995beb`, workspace `04ea6a63`; an outside edit closes the open tracker window with a Notice and returns focus to the rebuilt control (Reading view, Live Preview); the pinned sidebar's Apply after an outside edit is no longer lost; e2e 328/331 + 3 known-bug, 174/174; no new tickets; G-S103 unused |
| SC-616 (DSE lifecycle: G-S91 "title rv" sometimes fails: the hover preview is gone 700 ms after the second press) | `sc616-gs91-hover-flake` (removed) | preserved: `build-ledgers/sc616-gs91-hover-flake*` | **landed 2026-11-13** dse develop `1cc54eac`, workspace `eef07402` (harness only: G-S91 releases the second press after an in-page 11 ms timer, gate from the end of the opening dispatch, inconclusive-only re-run up to twice; no CHANGELOG; no lifecycle id used); dse-verify G-S91 note, SC-598 residual, G-S83 footgun 12, CURRENT applied from the owner's proposal |
| SC-568 (Two jest suites time out at 5 s on a loaded host: twin-reuse, initiative-default-keys) | `sc568-jest-load-timeouts` (removed) | preserved: `build-ledgers/sc568-jest-load-timeouts*` | **landed 2026-11-13** dse develop `b1e4f027`, workspace `8a8c822f`; jest default timeout 30 s, five time-dependent suites off the wall clock; jest 11857/2, `taskset -c 0 -w 11` 0 failed x4; bundle identical so lifecycle / e2e / shots / freeze / parity carry; no CHANGELOG (test setup only); G-S114 unused; dse-verify "Jest timeouts under load" replaces "Load-sensitive jest suites" |
| SC-571 (Kit print: the signature ability's target cell runs flush into the page's right edge) | `sc571-kit-print-target-cell` (kept, clean at dse `b1e4f027`) | `.superpowers/sdd/sc571-kit-print-target-cell/` | **parked on Scott** (2026-11-13; owner `a555ec1f672bf5e8b`; options A / B / C asked on the ticket, `Needs Review`; resume the owner on Ready for Agent; lifecycle id G-S118 reserved). Queue note: SC-615 (Initiative quick-add focus) waits for SC-614 to land (same focus area) |
| SC-569 (Minion pool modal: when a group holds two squads, both modals have the same title) | `sc569-minion-pool-modal-title` (removed) | preserved: `build-ledgers/sc569-minion-pool-modal-title*` | **landed 2026-11-14** dse develop `6785fa06`, workspace `a478566d`; the pool window names the squad when a group holds several; e2e 342/345 + 3 known-bug, 176/176 (POOL-E06/E07); jest 11918/1 (shots cache); follow-ups SC-634, SC-635, SC-636; G-S119 unused |
| SC-439 (e2e rollout (Tier 2): ds-negotiation) | `sc439-e2e-negotiation` (removed) | preserved: `build-ledgers/sc439-e2e-negotiation*` | **landed 2026-11-14** dse develop `8a81c5a7`, workspace `fc3848ab`; negotiation e2e + jsdom tests; e2e 478/500 + 22 known-bug, 287/287; jest 12552/1 (shots cache); filed SC-637..SC-642, SC-648, SC-649; no CHANGELOG; G-S122 unused |
| SC-643 (Empty "Destination folder" makes Sync offer to move the whole vault to the trash; High) | `sc643-sync-empty-destination` (removed) | preserved: `build-ledgers/sc643-sync-empty-destination*` | **landed 2026-11-14** dse develop `7b9e82cf`, workspace `8df833cb`; blank Destination = DS Compendium, vault root / outside vault refused, trash guarded; jest 12681/2 fresh; e2e unchanged 484/504; filed SC-653 (High), SC-654; G-S126 unused. Cross-effort: SC-440 must flip its SC-643 SET-C03 marker and use `syncOptions()?.releaseTag` |
| SC-653 ("Existing compendium folder found" offers to trash any non-empty Destination folder, including the user's notes; High) | `sc653-existing-folder-trash` (removed) | preserved: `build-ledgers/sc653-existing-folder-trash/` | **landed 2026-12-11** dse develop `bcaf10bc`, workspace merge `95fd1c14` (option (i) built, Q1 unanswered; also fixes SC-701, close with it); jest 15221/1, lifecycle 63/64 (G-S112 = SC-719), e2e 978/994 ok 0 failed 16 known-bug 553/553; ticket In Progress + `Needs Review` with a "close once landed?" ask for Scott (owner `a931b7ea6a91acd67`). Filed SC-727. |
| SC-627 (Montage: "Add a hero" accepts a name already on the board, giving two rows that mirror each other) | `sc627-montage-duplicate-hero` (removed) | preserved: `build-ledgers/sc627-montage-duplicate-hero*` | **landed 2026-11-14** dse develop `afd1436c`, workspace `73aa6a9d`; Add a hero refuses a name already on the board (case- and padding-insensitive, owner's call, Scott may overrule); MONT-H07 plain, MONT-H08/H09 new; jest 12922/2 fresh; e2e 570/593, 23 known-bug, 416/416 pairs; lifecycle 64/64; G-S129 unused |
| SC-628 (Montage: hand-typed values of the wrong type break the card or concatenate; Low) | `sc628-montage-wrong-type-values` (removed) | preserved: `build-ledgers/sc628-montage-wrong-type-values*` | **landed 2026-11-14** dse develop `10c271fe`, workspace `69504cbd`; typed top-level values kept as typed, quoted numbers read as numbers, wrong-shaped title / description / block an Invalid data error card; filed SC-655 (Medium, no project: logged-action wrong types still deleted); jest 13307/2 fresh; e2e 585/604, 19 known-bug, 416/416 pairs; lifecycle 64/64; G-S132 unused |
| SC-629 (Montage: rounds ran out with nothing logged shows "Final result: Not started" next to "Total Failure"; Low) | `sc629-montage-final-result` (removed) | preserved: `build-ledgers/sc629-montage-final-result*` | **landed 2026-11-14** dse develop `3e88b3f5`, workspace `20b3a772`; out of rounds with nothing logged reads Total Failure (rulebook); MONT-W03 plain; filed SC-658; jest 13325/2 fresh; e2e 592/608, 16 known-bug, 416/416 pairs; lifecycle 64/64; G-S135 unused |
| SC-631 (Montage: the "skill already used" warning misses a skill typed in other casing; Low) | `sc631-montage-skill-casing` (removed) | preserved: `build-ledgers/sc631-montage-skill-casing*` | **landed 2026-11-15** dse develop `2777484c`, workspace `05104110`; skill-reuse warning ignores casing and spaces, names the stored spelling (shared `matchKey`); K04 plain, MONT-L12 new; jest 13334/2 fresh; e2e 597/612, 15 known-bug, 417/417 pairs; lifecycle 64/64; G-S138 unused |
| SC-650 (Montage: an outside edit to the note while a montage window is open closes the window and drops keyboard focus to the page; Low) | `sc650-montage-outside-edit-window` (removed) | preserved: `build-ledgers/sc650-montage-outside-edit-window*` | **landed 2026-11-15** dse develop `42c26272`, workspace `6e30e36a`; outside change closes a montage window with a Notice and returns focus (SC-608 handling, `windowHandoff.ts`); filed SC-662 (Medium), SC-663, SC-666, SC-667; jest 13448/1 cached; e2e 622/631, 9 known-bug, 417/417 pairs; lifecycle 64/64; G-S140 unused |
| SC-662 (Pinned sidebar: an outside change to the note loses what a sidebar card was about to save (Conditions, stamina bar, montage); Medium) | `sc662-sidebar-pending-saves` (removed) | preserved: `build-ledgers/sc662-sidebar-pending-saves*` | **landed 2026-11-15** dse develop `129beb18`, workspace `d545f243`; pinned sidebar keeps pending saves and outside changes for all 22 pinnable elements; fixes SC-550 (owner closes it); pinned Conditions / Resource / Surges / Tokens and pinned edit forms fixed; jest 13703/1 cached; e2e 658/667, 9 known-bug, 418/418 pairs; lifecycle 64/64; G-S146 unused |
| SC-443 (e2e rollout (Tier 3): editor insert paths (insert commands, /ds suggest, schema autocomplete, compendium search + insert); Low) | `sc443-e2e-editor-insert` | `.superpowers/sdd/sc443-e2e-editor-insert/` | **in flight** (spawned 2026-11-15 from dse `129beb18`; lifecycle id G-S151 if needed; CENSUS ids from 30) |
| SC-581 (Conditions modal: once a condition has a colour, the window offers no way to clear it) | `sc581-condition-colour-clear` (removed) | preserved: `build-ledgers/sc581-condition-colour-clear*` | **landed 2026-11-13** dse develop `2074a152`, workspace `8fc885a3`; a Default button in the Color row removes `color:`; e2e 330/333 + 3 known-bug, 176/176; modal host-leak 40/240; no new tickets; G-S110 unused |
| SC-585 (Conditions modal: removing the last condition by keyboard while the Add search is open drops focus to the page body) | `sc585-conditions-last-remove-focus` (removed) | preserved: `build-ledgers/sc585-conditions-last-remove-focus*` | **landed 2026-11-13** dse develop `3a5986d3`, workspace `f159848a`; focus stays in the Add search's input; e2e 331/334 + 3 known-bug, 176/176 (COND-R07); no new tickets; G-S111 unused |
| SC-619 (DSE: in a note saved with Windows line endings, + / - in a hover preview does nothing when an identical counter sits elsewhere in the note) | `sc619-crlf-hover-refusal` (removed) | preserved: `build-ledgers/sc619-crlf-hover-refusal*` | **landed 2026-11-13** dse develop `df92a3f6`, workspace `f61e6e09`; a + / - or form Save in a heading hover of a CRLF note saves into the hovered counter (`cardLinkLine` drops the stray LF); accepted residual: CRLF converted to LF while the hover is open refuses until reopened; jest 11817/2, lifecycle 63/63 (G-S112 in part 7); no new tickets |
| SC-621 (in a hover preview or embed, an outside write that removes one of two identical counters and also edits a nearby line can still save into the other counter) | `sc621-part-pin-one-sided-edit` (removed) | preserved: `build-ledgers/sc621-part-pin-one-sided-edit*` | **landed 2026-11-13** dse develop `27120710`, workspace `a79ab0c1`; rule P at the rebase (`rebaseCardPin`) refuses the ticket shape with the Notice instead of writing the other counter; residuals R1-R3 accepted; jest 11892/2, lifecycle 64/64 (G-S115 in part 7, 200 s); SC-624 filed and closed (fixed by SC-568) |
| SC-438 (e2e rollout (Tier 2): ds-montage and its three modals) | `sc438-e2e-montage` (removed) | preserved: `build-ledgers/sc438-e2e-montage*` | **landed 2026-11-14** dse develop `f6e504c7`, workspace `1acbadc6`; montage e2e + jsdom tests; e2e 415/428 + 13 known-bug, 233/233; jest 12125/1 (shots cache); filed SC-625..SC-632; no CHANGELOG; G-S120 unused |
| SC-626 (Montage: keyboard focus drops to the page after every write or strip toggle) | `sc626-montage-focus-after-write` (removed) | preserved: `build-ledgers/sc626-montage-focus-after-write*` | **landed 2026-11-14** dse develop `11fbded6`, workspace `fa7c9875`; montage keeps keyboard focus after a write, strip toggle or window close; e2e 437/446 + 9 known-bug, 235/235; jest 12167/1 (shots cache); filed SC-650; G-S123 unused. Queue note: next SC-625, then SC-627/628/629/631 one at a time |
| SC-625 (Montage: any write deletes YAML keys the montage does not know, top-level and inside each logged action) | `sc625-montage-unknown-yaml-keys` (removed) | preserved: `build-ledgers/sc625-montage-unknown-yaml-keys*` | **landed 2026-11-14** dse develop `76520b1f`, workspace `c231c8b0`; montage writes keep keys the montage does not use (`model.ts`); e2e 484/504 + 20 known-bug, 287/287; jest 12575/2 fresh; filed SC-652; ledger has notes for SC-637; G-S125 unused |
| SC-637 (Negotiation: any write deletes YAML keys the negotiation does not know; Medium) | `sc637-negotiation-unknown-yaml-keys` (removed) | preserved: `build-ledgers/sc637-negotiation-unknown-yaml-keys*` | **landed 2026-11-14** dse develop `620d5774`, workspace `9f35b804`; negotiation writes keep unknown keys (top level, motivations, pitfalls, currentArgument; WeakMap per instance); NEGO-X06/X07 plain; jest 12913/2 fresh; e2e 567/591, 24 known-bug, 416/416 pairs; lifecycle 64/64; G-S127 unused; extra wrong-type crashes added to SC-638 |
| SC-638 (Negotiation: hand-typed values of the wrong type break the card or draw a seal that disagrees with the ending; Low) | `sc638-negotiation-wrong-type-values` (removed) | preserved: `build-ledgers/sc638-negotiation-wrong-type-values*` | **landed 2026-11-14** dse develop `12aaf5b5`, workspace `3dbc3950`; wrong-type text shown as text, wrong-shaped structure an Invalid data error card, fractional standing follows the seal; NEGO-W02/W03 plain, W08..W11 new; e2e driver `openNote(rel, { errorCard: true })` (SC-628 needs it too); jest 13032/2 fresh; e2e 576/597, 21 known-bug, 416/416 pairs; lifecycle 64/64; G-S131 unused |
| SC-641 (Negotiation: a block with no Interest written opens already over, and Reset of a block with only current values ends it too; Low) | `sc641-negotiation-missing-interest` | `.superpowers/sdd/sc641-negotiation-missing-interest/` | **parked on Scott** 2026-11-14 (owner `aed5500b91afb031b`): Q1 starting Interest when a block writes none (a. Interest 2 / b. Interest 2 + Patience 3 / c. Interest 3 / d. Invalid data card); Q2 Reset on a block with no starting values (a. Q1 defaults / b. write `initial_*` on first change / c. hide Reset); worktree cut at dse `12aaf5b5`, no code yet, `npm ci` not run; G-S133 reserved |
| SC-642 (Negotiation: pressing Complete Argument with Enter drops keyboard focus out of the card; Low) | `sc642-negotiation-complete-focus` (removed) | preserved: `build-ledgers/sc642-negotiation-complete-focus*` | **landed 2026-11-14** dse develop `09c879f2`, workspace `299cfa31`; Complete Argument hands focus to the first Motivation / Pitfall chip / Lie box (shared `controlFocus.ts`); NEGO-F02/L02 plain, F03/F04/L04/L05 new; filed SC-656; jest 13317/2 fresh; e2e 591/608, 17 known-bug, 416/416 pairs; lifecycle 64/64; G-S134 unused |
| SC-649 (Negotiation: the argument's power roll counts a motivation, pitfall or Reuse that the card does not show as chosen; Low) | `sc649-negotiation-roll-counts` (removed) | preserved: `build-ledgers/sc649-negotiation-roll-counts*` | **landed 2026-11-15** dse develop `5f962390`, workspace `03690df6`; roll / Same Argument / Complete Argument count only what the card shows chosen; K11-K13 plain, NEGO-A14 new; jest 13345/1 cached; e2e 598/613, 15 known-bug, 417/417 pairs; lifecycle 64/64; G-S136 unused |
| SC-640 (Negotiation: two motivations with the same name give a blank chip, and a motivation with no name gets an empty label; Low) | `sc640-negotiation-motivation-names` (removed) | preserved: `build-ledgers/sc640-negotiation-motivation-names*` | **landed 2026-11-15** dse develop `cefa9ca8`, workspace `20d3c40f`; same-named entries share one labelled chip, per-row Spent fixed, nameless entries labelled on screen, `sameName` matching (owner's calls, Scott may overrule); NEGO-W04/W05, K06/K07/K10 plain, W12/W13 new; jest 13390/1 cached; e2e 611/622, 11 known-bug, 417/417 pairs; lifecycle 64/64; G-S141 unused |
| SC-651 (Choosing "Custom" in the settings Preset dropdown shows "Custom" although nothing changed; Low) | `sc651-preset-custom` (removed) | preserved: `build-ledgers/sc651-preset-custom*` | **landed 2026-11-15** dse develop `fcc7278e`, workspace `9c897df3`; a Custom pick snaps back to the derived preset, nothing saved; SET-D16 plain; filed SC-664 (website twin); jest 13406/2 fresh; e2e 613/622, 9 known-bug, 417/417 pairs; lifecycle 64/64; G-S143 unused |
| SC-434 (CI: run the real-Obsidian e2e tests (`npm run e2e`) on GitHub for every DSE push; Medium) | `sc434-ci-e2e` | `.superpowers/sdd/sc434-ci-e2e/` | **parked on Scott** 2026-11-15 (owner `a0656310d6f81df03`): may it push dse branch `sc434-ci-e2e` and open a draft PR against `develop` to trial the new `e2e` job on GitHub (green, one red commit breaking NEGO-C01 with its artifact, drop it, close unmerged)? default: `e2e` not a required check; runner `ubuntu-24.04`; branch `e2cf866e` on `42c26272` (`.github/workflows/plugin-ci.yml`, `e2e/README.md`), local CI sim 622/631 in 347 s; superproject not yet rebased; G-S145 reserved |
| SC-656 (Negotiation: an outside edit to the note while a negotiation button has keyboard focus drops focus to the page; Low) | `sc656-negotiation-outside-edit-focus` (removed) | preserved: `build-ledgers/sc656-negotiation-outside-edit-focus*` | **landed 2026-11-15** dse develop `d62f0b26`, workspace `f77d5a19`; focus stays on the same negotiation control across an outside change (kept tier and fallbacks vetoable on the ticket); filed SC-670; jest 13642/1 cached; e2e 646/655, 9 known-bug, 417/417 pairs; lifecycle 63/64 (G-S61 only); G-S147 unused |
| SC-667 (Live Preview: after a montage write inside a callout, the editor sometimes takes focus and the callout opens as raw source; Low) | `sc667-lp-callout-montage-focus` | `.superpowers/sdd/sc667-lp-callout-montage-focus/` | **stranded** — owner gone, no live agent (found by the SC-387 survey 2026-11-27): fix `f8f54362` written and gated but never reviewed (reviewer stopped without a report); applies cleanly to develop; Linear still says Awaiting. Scott's call via SC-387 (finish the review or leave it deferred). |
| SC-648 (Negotiation: opening the options menu with Enter shows it at the top-left corner of the window; Low) | `sc648-negotiation-menu-position` (removed) | preserved: `build-ledgers/sc648-negotiation-menu-position*` | **landed 2026-11-15** dse develop `e1be1775`, workspace `13c52870`; keyboard-opened options menu anchors under the button; NEGO-R06 plain, +1 pair; filed SC-659; jest 13327/2 fresh; e2e 596/611, 15 known-bug, 417/417 pairs; lifecycle 64/64; G-S137 unused |
| SC-639 (Negotiation: Reset drops keyboard focus to the page; Low) | `sc639-negotiation-reset-focus` (removed; the owner also pushed the dse feature branch to origin) | preserved: `build-ledgers/sc639-negotiation-reset-focus*` | **landed 2026-11-15** dse develop `a9f0af1d`, workspace `f177dc68`; Reset hands focus to the rebuilt card's ⋮ button; K05, NEGO-F01, NEGO-L03 plain; filed SC-660, SC-661; jest 13353/2 fresh; e2e 607/620, 13 known-bug, 417/417 pairs; lifecycle 64/64; G-S139 unused |
| SC-646 (A failed compendium Sync from the settings tab leaves an "Uncaught (in promise)" error in the console; Low) | `sc646-sync-uncaught-promise` (removed) | preserved: `build-ledgers/sc646-sync-uncaught-promise*` | **landed 2026-11-15** dse develop `ad21dc87`, workspace `cbf15bcd`; six sync entry points and the migration paths no longer drop a failed promise; SET-C04 plain; `main.ts` sync path (parked SC-653 rebases onto it); jest 13403/2 fresh; e2e 612/622, 10 known-bug, 417/417 pairs; lifecycle 64/64; G-S142 unused |
| SC-652 (DSE: any write deletes a prefs: map the plugin cannot use, and a collapsed: line that is not true/false; no priority) | `sc652-wrapper-keys-kept` (removed) | preserved: `build-ledgers/sc652-wrapper-keys-kept*` | **landed 2026-11-15** dse develop `bab0dbb2`, workspace `c65d33a2`; writes keep `prefs:` and odd `collapsed:` lines; SC-514 looks fixed (not closed); filed SC-665, SC-668 (G-S61 red on base, not in the project), SC-669; jest 13607/1 cached; e2e 627/636, 9 known-bug, 417/417 pairs; lifecycle 63/64 (G-S61 only, base too); G-S144 unused |
| SC-663 (Pinned sidebar montage: the board-corner "Add a hero" button has no width, so the keyboard cannot reach it; Low) | `sc663-sidebar-add-hero-width` | `.superpowers/sdd/sc663-sidebar-add-hero-width/` | **parked on Scott** 2026-11-15 (owner `ad3c53b2c69c916d5`): the narrow-board rule that hides the corner "+" is SC-191's deliberate design (Add a hero stays reachable from the header icon, which takes focus in the pinned sidebar at base); (a) keep a small "HERO +" strip and land the fix, or (b) close as working as designed (owner's pick); fix at dse `0fe92037` on `bab0dbb2` (screen-only CSS, MONT-B15, freeze 280/280, two narrow montage shots 30 px taller); G-S148 reserved |
| SC-442 (e2e rollout (Tier 2): ds-counter top-up; Low) | `sc442-e2e-counter-topup` | `.superpowers/sdd/sc442-e2e-counter-topup/` | **in flight** (spawned 2026-11-15 from dse `bab0dbb2`; lifecycle id G-S149 if needed; CENSUS ids from 18) |
| SC-586 (Conditions modal: two small display mismatches from hand-written YAML (named colour opens the chooser at white; empty icon presses no choice)) | `sc586-conditions-yaml-display` (removed) | preserved: `build-ledgers/sc586-conditions-yaml-display*` | **landed 2026-11-13** dse develop `14521bf0`, workspace `bc4754b0`; hand-written colours seed the chooser (CSS Color 4 via canvas readback), blank icon presses Use default; e2e 334/337 + 3 known-bug, 176/176 (COND-H01..H03); jest 11833/2; no new tickets; G-S113 unused |
| SC-613 (Conditions window: after clicking the window's title or blank space, typing does not open the Add search) | `sc613-conditions-type-to-search-focus` (removed) | preserved: `build-ledgers/sc613-conditions-type-to-search-focus*` | **landed 2026-11-13** dse develop `9b94baf2`, workspace `0ce7dee8`; typing after a title / blank-space click opens the Add search (window-document keydown listener); e2e 338/341 + 3 known-bug, 176/176 (COND-N12..N15); jest 11853/2; no new tickets; G-S116 unused |
| SC-614 (Initiative: removing a condition with the mouse while Add condition has keyboard focus drops focus to the page) | `sc614-conditions-mouse-remove-focus` (removed) | preserved: `build-ledgers/sc614-conditions-mouse-remove-focus*` | **landed 2026-11-14** dse develop `506786cb`, workspace `8e89cfa1`; removing a condition (mouse or keyboard) keeps focus in the tracker; e2e 340/343 + 3 known-bug, 176/176 (INIT-F15/F16); jest 11900/1 (shots cache); no new tickets; G-S117 unused |
| SC-615 (Initiative: clicking a roster cell while typing in a quick-add box drops keyboard focus to the page) | `sc615-initiative-quickadd-focus` (removed) | preserved: `build-ledgers/sc615-initiative-quickadd-focus*` | **landed 2026-11-14** dse develop `a5313f9d`, workspace `784aa292`; a roster click from a tracker text box moves focus to the creature's cell; e2e 424/437 + 13 known-bug, 233/233 (INIT-F17..F25); jest 12133/1 (shots cache); no new tickets; G-S121 unused |
| SC-440 (e2e rollout (Tier 2): plugin settings tab) | `sc440-e2e-settings-tab` (removed) | preserved: `build-ledgers/sc440-e2e-settings-tab*` | **landed 2026-11-14** dse develop `941b814f`, workspace `91896adf`; `data-dse-control` ids on settings controls, settings manifest, `SET-*` e2e and CENSUS-16..17, jsdom settings suites; filed SC-644, SC-645 (Medium), SC-646, SC-647, SC-651 (Low); jest 12875/1 cached; e2e 560/586, 26 known-bug, 416/416 pairs; lifecycle 64/64; G-S124 unused |
| SC-644 ("Collapsible by default", "Start collapsed" and "Show edit button" settings don't reach blocks that are already open; Medium) | `sc644-settings-reach-open-blocks` | `.superpowers/sdd/sc644-settings-reach-open-blocks/` | **parked on Scott** 2026-11-14 (owner `a88815f4f914fa813`): confirm "Start collapsed" leaves already-open blocks alone and collapses only blocks drawn afterwards (else one constant `START_COLLAPSED_REACHES_OPEN_BLOCKS` in `pipeline.ts` + tests + review); otherwise land-ready at dse `2762beb5` on `10c271fe` (needs a rebase onto `09c879f2`); e2e 589/606, 17 known-bug; filed SC-657 (SET-X03/X04 e2e flake); preserve `sc644-r5-e2e-flake-bundle/` with the ledger; G-S130 reserved |
| SC-602 (Live Preview: keyboard focus drops to the page when an element's own save redraws its block) | `sc602-live-preview-focus-on-save` (removed) | preserved: `build-ledgers/sc602-live-preview-focus-on-save*` | **landed 2026-11-12** dse develop `711844f3`, workspace `dc969e9e`; framework carries focus across the Live Preview remount (`livePreviewFocusCarry.ts`); 14 new LP e2e tests; e2e 304/307 + 3 known-bug, 174/174; SC-605 not covered; G-S104 unused |
| SC-582 (Conditions modal: colour swatches are announced by hex code instead of their colour name) | `sc582-swatch-colour-names` (removed) | preserved: `build-ledgers/sc582-swatch-colour-names*` | **landed 2026-11-12** dse develop `dcc53f0f`, workspace `57390031`; swatch accessible name is the colour name; G-S106 unused |
| SC-605 (Live Preview: a half-typed Malice quick-add is lost when the tracker's own save redraws the block) | `sc605-lp-quickadd-draft-on-save` (removed) | preserved: `build-ledgers/sc605-lp-quickadd-draft-on-save*` | **landed 2026-11-13** dse develop `63e00d7e`, workspace `b229fccb`; framework carries view state across the Live Preview remount (`livePreviewStateCarry.ts`); e2e 315/318 + 3 known-bug; filed SC-620; G-S107 unused |
| SC-583 (Conditions: a hand-written `key: Dazed` (capital D) is treated as a custom condition, and picking Dazed then adds a duplicate) | `sc583-condition-key-case` (removed) | preserved: `build-ledgers/sc583-condition-key-case*` | **landed 2026-11-12** dse develop `d0561a68`, workspace `aced7fb4`; condition keys match regardless of case, spelling kept; new e2e COND-K01..K05; e2e 290/293 + 3 known-bug; filed SC-617, SC-618; G-S105 unused |
| SC-609 (Initiative: clicking a roster cell while the detail row's Stamina control has keyboard focus drops focus to the page) | `sc609-roster-click-focus` (removed) | preserved: `build-ledgers/sc609-roster-click-focus*` | **landed 2026-11-12** dse develop `622b0904`, workspace `b84f0159`; focus moves to the clicked roster cell (Reading view); new e2e INIT-F13, INIT-F14; e2e 280/284 + 4 known-bug; filed SC-614, SC-615; G-S102 unused |
| SC-604 (a double-click on the stamina bar's numbers opens the Stamina window and closes it again at once) | not created yet (`sc604-double-click-flashes-window`) | `.superpowers/sdd/sc604-double-click-flashes-window/` | **parked on Scott** (yes/no asked on the ticket, Needs Review label; owner recommends yes) owner `a4ef9b91ff42a003c`; lifecycle id G-S101 reserved |
| SC-589 (Initiative: a half-typed Malice quick-add is lost when you press Advance round) | `sc589-malice-quickadd-lost-on-rebuild` (removed) | preserved: `build-ledgers/sc589-malice-quickadd-lost-on-rebuild*` | **landed 2026-11-11** dse develop `b5d18f79`, workspace `bf58ad8e`; per-view quick-add draft with caret survives every whole-tracker rebuild (Reading view, pinned sidebar); Live Preview still loses it (SC-605); new e2e INIT-M10, INIT-M11; e2e 272/276 + 4 known-bug; G-S93 unused |
| SC-486 (ds-encounter writes its `_computed` cache on render) | `sc486-encounter-computed-write` (kept, clean at `6270e84a`) | `.superpowers/sdd/sc486-encounter-computed-write/` | **2026-11-10 parked on Scott**: save only on user edit (rec) / never save / keep |
| SC-563 (Steel crest icon outline vs filled; site tints the trait eyebrow) | `sc563-crest-fill-eyebrow-tint` (removed) | preserved: `build-ledgers/sc563-crest-fill-eyebrow-tint*` | **landed 2026-11-13** dse develop `1516f894`, workspace `bb149285`; Steel action crests draw the solid DrawSteelGlyphs glyphs (I1), trait eyebrow stays grey (E-B), villain skull kept (offered MCDM's glyph); font licence notices survive the minifier; 76 shots change, none frozen; filed SC-565, SC-622, SC-623 |
| SC-612 (a form or card on one of two identical counters writes the other when an outside change deleted it) | `sc612-twin-deleted-wholenote-pin` (removed) | preserved: `build-ledgers/sc612-twin-deleted-wholenote-pin*` | **landed 2026-11-13** dse develop `1f1ae442`, workspace `a587b658`; rule P refuses (Notice) when the note cannot tell which twin was meant; lifecycle 62/62 with new part 7 G-S108; e2e 330/333 + 3 known-bug, 176/176; filed SC-621 |
| SC-526 (Recoveries popover buttons take Obsidian's button styling) | `sc526-recoveries-popover-hostleak` (removed) | preserved: `build-ledgers/sc526-recoveries-popover-hostleak*` | **landed 2026-11-06** dse develop `6270e84a`, workspace `3de70f67`; Scott chose A ("A looks better than A30"); CSS only + the button sweep opens the popover by a real click; host-leak 163/978; jest 6492; SC-528 (faint −/+ in dark) stays Backlog; owner `ad2e5e61a7a2ea323` |
| SC-520 (Live Preview: block at the top of a callout has unclickable menu buttons) | `sc520-lp-callout-menu-click` (removed) | preserved: `build-ledgers/sc520-lp-callout-menu-click*` | **landed 2026-11-05** dse develop `7bd8040b`, workspace `106033e2`; Scott chose B (LP menu ~14px left); CSS only (SC-540 covers the click path); new lifecycle G-S49 (52/52; part 5 `G-S59 G-S49`, before G-S56); jest 6474; filed SC-561 (G-S59 timed out once); owner `a7ef617e160fa2659` |
| SC-518 (block edit form Save: keyboard focus lands on the page body) | `sc518-form-save-focus` (removed) | preserved: `build-ledgers/sc518-form-save-focus*` | **landed** dse develop `9be397e`, workspace `29892f90`; new lifecycle G-S50 (41/41); filed SC-529 (e2e CHR-L01 times out under load) |
| SC-483 (block edit form Save writes untouched defaults) | `sc483-form-save-defaults` (removed) | preserved: `build-ledgers/sc483-form-save-defaults*` | **landed** dse develop `54f8f88`, workspace `ff02abc`; jest 5601; filed SC-488, SC-489, SC-492 |
| SC-432 (Spend Recovery heals for free without a pool) | `sc432-free-recovery` (removed) | preserved: `build-ledgers/sc432-free-recovery*` | **landed** dse develop `95981f1`, workspace `e63c2e0` (Scott: "Looks good, land it"); jest 5582, e2e 95/98, 3 known-bug (SC-433), 66/66; unblocks SC-433, SC-465 |
| SC-454 (delete dead src/utils/CodeBlocks.ts) | `sc454-dead-codeblocks` (removed) | preserved: `build-ledgers/sc454-dead-codeblocks*` | **landed** dse develop `71ac43a`, workspace `3e70b42`; jest 5257 / 229 suites; `main.js` byte-identical; no CHANGELOG |
| SC-364 (delete dead resolveCollapsePrefs / declaredCollapsePrefs) | `sc364-dead-collapse-prefs` (removed) | preserved: `build-ledgers/sc364-dead-collapse-prefs*` | **landed** dse develop `188755b`, workspace `0e18652`; jest 5257 unchanged; `main.js` byte-identical; no CHANGELOG |
| SC-326 (montage board clips instead of scrolling) | `sc326-montage-scroll` (removed) | preserved: `build-ledgers/sc326-montage-scroll*` | **landed** dse develop `0ce76dd`, workspace `182ed55`; jest 5408, lifecycle 29/29 (G-S13); Done 2026-10-21; filed SC-467, SC-490 (pin hero-name column, Scott: "great idea") |
| SC-361 (conditions swatch focus indicator vs. selected) | `sc361-swatch-focus` (removed) | preserved: `build-ledgers/sc361-swatch-focus*` | **landed** dse develop `424f47b`, workspace `ccb212e` (Scott: option B, Lucide check, check on pipette OK); reconciled with SC-356 (block "F.", HOSTLEAK_KNOWN_LEAKS now empty); jest 5703, e2e 96/99 (COND-E07); SC-473 Duplicate |
| SC-366 (not-installed card link uses host link colour) | `sc366-notinstalled-link`, `sc366-stripe-remove` (both removed) | preserved: `build-ledgers/sc366-notinstalled-link*` | **landed** dse develop `ba20072` (link) + `8d890f9` (stripe removed), workspace `0fac4d4` + `0124590`; **Done 2026-11-05**; filed SC-469, **SC-558** (Todo, DSE 7.0.0: the other left stripes — error card, role, tier, nested feature card; needs a design round with crops for Scott before code) |
| SC-456 (e2e note-integrity check sees only a fence's first token) | `sc456-e2e-fence-integrity` (removed) | preserved: `build-ledgers/sc456-e2e-fence-integrity*` | **landed** dse develop `c03db7a`, workspace `1bbc515`; test-only; jest 5374/1 (inferred), 231 of 232 |
| SC-428 (Catch Breath at full Stamina) | `sc428-catch-breath` (removed) | preserved: `build-ledgers/sc428-catch-breath*` | **landed** dse develop `9ed8dc6`, workspace `7122648`; e2e 68/76, 8 known-bug; filed SC-458 |
| SC-453 (CRLF notes: sidebar can't find blocks, mixed endings) | `sc453-crlf` (removed) | preserved: `build-ledgers/sc453-crlf*` | **landed** dse develop `6bcf9c8`, workspace `af3b960`; jest 4908 / 229 suites, lifecycle 26/26; filed SC-460 |
| SC-324 (kit icon buttons drop mount-time tooltip) | `sc324-kit-tooltip` (removed) | preserved: `build-ledgers/sc324-kit-tooltip*` | **landed** dse develop `f8e050f`, workspace `14f4e13`; jest 4767 |
| SC-426 (initiative detail row stale after grid-cell stamina edit) | `sc426-detail-stamina` (removed) | preserved: `build-ledgers/sc426-detail-stamina*` | **landed** dse develop `a89ffd9`, workspace `6f27ee8`; e2e 62/72, 10 known-bug |

**(RESOLVED by SC-497 landing 2026-10-23)** Shots gate was red machine-wide (found 2026-10-23 by SC-488): Obsidian auto-updated to 1.15.0 on 2026-10-22 18:09; shoot.mjs host copy pinned to 1.14.0 → `HOST COPY DRIFTED` (3 rules, spacing/quoting only); PNGs still written, freeze 280/280, but host-leak/text-scale checks never run. Pin-bump ticket **SC-497** (filed by the SC-488 owner; owner `a19f69ccca48b56cf`, worktree `sc497-obsidian-115-pin`) lands FIRST; all owners told not to patch the pin in their branches and to re-run shots on top of it.** **2026-10-24 ~12:00–12:03Z: session-limit 429 ("resets 9:10am ET") killed all four owners (SC-479/502/510/513) + their reviewers; resumed 09:11 ET.** **2026-10-24 ~06:34–06:42Z: session-limit 429 ("resets 4:10am ET") killed all four owners (SC-479/502/512/519) + implementers; resumed 04:12 ET.** **2026-10-24 ~01:31–01:39Z: session-limit 429 ("resets 11:10pm ET") killed all four owners (SC-494/500/505/509) + one worker each; resumed 23:11 ET.** **2026-10-23 ~20:40–20:42Z: session-limit 429 ("resets 6:10pm ET") killed all four owners (SC-487/493/495/498) + their implementers; resumed 18:12 ET.** **2026-10-23 ~15:06–15:12Z: session-limit 429 ("resets 1:10pm ET") killed all four owners (SC-487/489/492/495) + one worker each; resumed 13:11 ET.** **2026-10-22 ~10:42–10:47Z: WEEKLY-limit 429 ("resets Oct 23, 7am ET") killed all five owners (SC-478/485/487/488/492) + their workers; idle ~26 h; resumed 2026-10-23 08:17 ET.** **2026-10-22 ~05:38–05:46Z: sixth session-limit 429 ("resets 4:20am ET") killed all five owners (SC-279/465/477/478/488) + their implementers; resumed 04:21 ET; SC-279 landing hold still active.** **2026-10-22 ~00:36–00:44Z: fifth session-limit 429 ("resets 11:20pm ET") killed all five running owners (SC-279/356/361/478/482) + one worker each; resumed 23:22 ET.** **2026-10-21 ~19:05Z: fourth session-limit 429 ("resets 6:20pm ET") killed seven owners (SC-279/356/361/366/432/478/482) + one worker each; resumed 18:22 ET. SC-483's reviewer was separately hung (footgun 13: `rm -r` of e2e/.out run dirs) — stopped and resumed with orders not to retry the delete.** **2026-10-21 ~14:33–14:42Z: third session-limit 429 ("resets 1:20pm ET") killed six owners (SC-349/362/457/478/482/483) + one worker each; resumed 13:21 ET.** **2026-10-21 ~09:56–10:06Z: session-limit 429 ("resets 8:20am ET") killed all five running owners (SC-349/362/457/466/470) and one worker each; resumed 08:21 ET via SendMessage, owners told to resume their own workers.** **2026-10-21 06:44Z: session-limit 429 ("resets 3:20am ET") killed the SC-474 owner + its reviewer `ade8c14da949660c5`; resumed at 03:20 ET by the hourly cron.** **2026-10-20 ~11:00: all three owners killed by an Opus weekly-limit 429 ("resets Oct 23, 7am ET"); resumed via SendMessage.** **Process exited once (2026-10-19 evening); all three owners resumed via SendMessage — transcripts survived.** Stamina-modal queue empty after SC-465. **Landing hold lifted 2026-10-22 ~05:15 ET (SC-279 landed).** **Landing order (2026-10-22 01:30 ET):** SC-279 lands next — once its owner says its final battery has started on a named develop sha, hold every other landing until SC-279 lands (develop moved 9× during its round; each move costs a ~35-min battery). At landing apply its regenerated `sc279-rebaseline.txt` (2 roll print lines; Scott sanctioned A1).  Other queued: SC-472, SC-479, SC-496 (scroll-pin follow-ups, unblocked), SC-477/SC-480/SC-481 (after SC-457), SC-362,  SC-367, SC-368. **Footgun 12 (2026-10-20):** two reviewers collided on a shared `<scratchpad>/gate.sh`; workers use per-agent subfolders.

**Lifecycle scenario ids reserved for in-flight tickets (dispatcher-assigned 2026-10-21):** SC-326 = G-S13, SC-457 = G-S14, SC-470 = G-S15, SC-471 = G-S16; G-S17 offered to SC-466, G-S18 to SC-478; G-S19 to SC-482, G-S20 to SC-483; next free G-S21. Owners must not put a fixed total in a scenario header.

**2026-11-05 ~04:00Z: WEEKLY-limit 429 ("resets Nov 6, 6am ET") killed the SC-349 and SC-526 owners and SC-526's r2 implementer `a71b0555e3ffba414` (plus SC-349's reviewer, probably); resumed 2026-11-06 06:02 ET, owners told to resume their own workers.** **▶ 2026-11-05 ~00:20–00:28Z: Scott labelled 8 parked tickets "Ready for Agent"** (SC-349, 362, 366, 490, 520, 526, 538, 543). Dispatcher resumed owners SC-543 `a66a68d76eadac0b1`, SC-366 `ada65be058c51a785`, SC-362 `a51499a8ad77c5f08`, SC-490 `a93339efe1995b107`, SC-349 `abcc53b359654d9d7` (dse develop `d689b719`); then SC-520 `a7ef617e160fa2659`, SC-526 `ad2e5e61a7a2ea323`, SC-538 `a69c7ad51233149dc` as SC-543 (Canceled), SC-362 and SC-366 (Done) closed without code. SC-490 landed (dse develop `248e202b`). SC-538 parked on Scott again ("build it" / "wait"). Started SC-558 (owner `a740f110a6fb9c29b`); its design round is now parked on Scott. SC-520 landed (dse develop `7bd8040b`). SC-349 landed (dse develop `69b5c0d4`; 40-line sanctioned rebaseline applied; Done). SC-526 landed (dse develop `6270e84a`). Started SC-367 (owner `ad6ae6ca23b78a7cf`, `sc367-cardhead-title-scale`, G-S65) and SC-368 (owner `a367ad2cfc16bcd97`, `sc368-cardhead-name-accent`, G-S66), both design-ask-first and overlapping in card-head CSS. Bug queue in the project is empty apart from tickets parked on Scott.

**▶ RESUMED by Scott 2026-10-30 ~01:35Z** (develop unchanged at `71437da`; all 4 workers then owners resumed via SendMessage; hourly cron re-created as `d14e5ef5`). **⏸ Was PAUSED by Scott 2026-10-24 ~19:05Z.** Hourly dispatcher cron `2153e189` deleted. Each running worker was told to stop at a safe point and write a "PAUSED — partial" report; each owner to log a "Paused by Scott" ledger entry and stop. To resume: SendMessage each worker, then each owner; re-create the hourly cron if wanted. Paused pairs (owner / worker): SC-518 `acb656df997a47bba` / r3 implementer `a7a6eb68144e5cfbd` · SC-520 `a7ef617e160fa2659` / r1 reviewer `ac8ce4267cbc678bd` (then rebase onto `71437da`) · SC-527 `a6b87eb03f6639c5a` / r2 implementer `a75f0bf6c8ff432a7` · SC-522 `a207f929efc479489` / r1 worker `ab29016d2a82150ae`. dse develop `71437da`.

**Owner agent IDs (resume via SendMessage, this session only):** SC-422 `aea03f697034b7b81`, SC-460 `a2fe1cf2d802fc480`, SC-432 `aecf248d85b66d1cf`, SC-393 `aa44523c0f8bfd578`, SC-326 `adf690ba205d17079`, SC-361 `a384ddd52322a652e`, SC-456 `a785dc53b5fa0a15c`, SC-366 `ada65be058c51a785`, SC-459 `a64ef97f44ebca0f8`, SC-356 `aed7773db5a1c1258`, SC-468 `ab7ba01e85f01d742`, SC-457 `a722847fdf11a5f78`, SC-471 `aaa9a5cb17cfe2a28`, SC-474 `a3ed0aee21971e7dd`, SC-470 `a5dd8356869449178`, SC-476 `aeb79f40f2915ea82`, SC-349 `abcc53b359654d9d7`, SC-466 `aeac0dc2098ecd961`, SC-362 `a51499a8ad77c5f08`, SC-478 `a8659e758789aefe9`, SC-482 `ae42833dcb44d5215`, SC-483 `a5c0e5fab1483d21b`, SC-279 `a63422f0e27bd8115`, SC-406 `a59c31308a4efdbac`, SC-433 `af4d3de213509acc4`, SC-477 `aa7fc95f53e12d06b`, SC-488 `ab2675ba8a098df34`, SC-465 `a4f7d6ed8d2ab4217`, SC-485 `a578954e587942944`, SC-492 `a30f3ca80c97f3fb0`, SC-487 `a95468e0866545f84`, SC-497 `a19f69ccca48b56cf`, SC-489 `af2e3947801b6c5b7`, SC-495 `aa02575c36f9a2f5c`, SC-498 `afa6611908b94015c`, SC-493 `a6b015893ec97104c`, SC-501 `a3510ae9fc5f58ef6`, SC-505 `a3e15e0e38ea16d9d`, SC-494 `a5e356743e24cc6d5`, SC-509 `a6370367ec3f30c74`, SC-500 `a6140595504f5e5e5`, SC-479 `a5005348ab6d37b6a`, SC-512 `a5c9a5658afd37557`, SC-502 `a2c803c9becf19c88`, SC-519 `a591408811f6cd5b9`, SC-510 `a47adada3eec44f82`, SC-513 `aaed2ff3038a69206`, SC-526 `ad2e5e61a7a2ea323`, SC-520 `a7ef617e160fa2659`, SC-518 `acb656df997a47bba`. Scott (2026-10-20 22:30): run 5 at once; an hourly session cron (:13) resumes owners killed by a usage-limit 429 once the window resets.

**2026-10-21 ~14:20 ET — Scott: pick up every `Ready for Agent` ticket, one subagent each.** Resumed this session's owners for SC-326, SC-356, SC-361, SC-366, SC-393, SC-422, SC-432; spawned fresh owners for SC-279 (`a63422f0e27bd8115`, existing worktree `sc279-roll-ux`) and SC-406 (`a59c31308a4efdbac`, close-out / follow-up). Lifecycle ids assigned: SC-393 & SC-422 G-S21 (only one will need it — first to ask keeps it), SC-279 G-S22, SC-432 G-S23, SC-361 G-S24, SC-356 G-S25, SC-406 G-S26. SC-356 and SC-361 both touch the Conditions modal — whichever lands second: both add a host re-grounding block labelled "E." at the same spot in styles-source.css → keep both, relabel the second "F."; delete the SC-361 entry from HOSTLEAK_KNOWN_LEAKS in shoot.mjs; re-run shots. FNX-1905 (other team) skipped.

### 2026-10-16 → 10-18 — DSE 7.0.0 release gating wave (dispatcher session): 3 of 4 LANDED, SC-279 parked on Scott
Dispatcher session `ccf88852-abad-4ff1-b77d-d01d75c79d94` (running on Fable, not Sonnet — Scott did not
switch it). Owners spawned as `orchestration:ticket-owner` with `model: opus` (Opus 5.5, per Scott).
Decision record: `draw-steel-elements/docs/superpowers/dse-7.0.0-release-audit.md` (landed, dse develop
`f8693b5`, workspace `efb1ba4`). Deferred work carries the Linear label **`Deferred from 7.0.0`**.

| Ticket | Owner worktree | Ledger | State |
|---|---|---|---|
| SC-406 (experimental switch, hide deferred surfaces, drop legacy sync command) | `sc406-gating` (removed) | preserved: `docs/superpowers/dse-overhaul/build-ledgers/sc406-gating*` | **landed** dse develop `05a6ff3`, workspace `0254b68`; no freeze change (274/274), jest 4429 |
| SC-372 (text-scale prefs inert — token block declared on `:root`) | `sc372-textscale` (removed) | preserved: `docs/superpowers/dse-overhaul/build-ledgers/sc372-textscale*` | **landed** dse develop `1a4c6d3`, workspace `19e6852`; freeze 276/276 unchanged, jest 4732; two new text-scale shots lines recorded in dse-verify CURRENT; split-out SC-422 (surfaces still ignoring Small/Control) |
| SC-279 (roll UI/UX cleanup) | `sc279-roll-ux` (removed) | preserved: `build-ledgers/sc279-roll-ux*` | **landed 2026-10-22** dse develop `c0e761b`, workspace `6d89ada`; freeze rebaselined (2 roll print lines, Scott "approved", backup `pre-sc279-bak`); jest 5737, shots 592; filed SC-409, SC-410 |
| SC-407 (docs/CHANGELOG/README prune) | `sc407-docs-prune` (removed) | preserved: `docs/superpowers/dse-overhaul/build-ledgers/sc407-docs-prune*` | **landed** dse develop `a337460`, workspace `c8648d5`; no freeze change (274/274), jest 4432; restore map in audit doc §11a |

Landing order: whichever is land-ready first; one at a time via `land-stack`; dse tracked branch is
`develop`. SC-372 and SC-279 owners were told to rebase onto `05a6ff3` before reporting land-ready.

**Session closed 2026-10-18 with SC-279 still open.** dse `develop` is at `0d69ec9` (SC-372 `1a4c6d3`
+ Scott's `just build` recipe committed directly on his instruction); workspace main `0e46e1b`. SC-407
and SC-372 are Done; SC-406 is landed but stays `Needs Review` until Scott answers "close?" and the
optional placeholder-card prefix question. **To resume SC-279 in a new session:** spawn a fresh
`orchestration:ticket-owner` (Scott asked for `model: opus`) briefed with ticket SC-279, the adapter,
ledger `.superpowers/sdd/sc279-roll-ux/` (machine-local, this machine) and worktree `sc279-roll-ux`
(already exists — do NOT `wt-new`; dse branch `sc279-roll-ux`, superproject branch `sc279-roll-ux`,
both unpushed). Its pending round: Scott's Q1–Q4 answers + freeze approval A1, rebase onto
`origin/develop`, CHANGELOG/docs reconcile against SC-407's prune, full battery incl. e2e, re-review.
At landing the dispatcher applies `sc279-rebaseline.txt` (2 roll print lines; regenerate if SC-372
moved them) and re-bumps the superproject pointer. Also open: SC-11 release checklist should gain
"date the `## 7.0.0 (unreleased)` CHANGELOG header"; grooming note SC-326 → DSE 7.0.0 project. Grooming note for Scott: SC-326 (montage board clip) should join the DSE 7.0.0 project now
that montage ships.


### 2026-09-23 → 09-29 — DSE 7.0.0 queue (dispatcher session): COMPLETE, all 17 tickets landed
Dispatcher session `a56f19e1-5165-4bc8-92ee-d6eeff34f029` (Opus 5.5). Owners were spawned as
`orchestration:ticket-owner` with `model: opus` (Opus 5.5, per Scott) and post with `--model opus-5.5`.
The "fable" in older Linear footers comes from the skill's posting example. 2 owners in flight at a time.
Out of scope: SC-340, SC-343 and SC-331, which other sessions owned (SC-343 and SC-340 have since
landed), and SC-336, SC-339, SC-290 and SC-260, which were folded into that work.

**Final roster (Tue 2026-09-29).** dse `develop` is at `9ded832`. No tags, no DSE `main`
change, no deploy. dse-verify's current expected numbers: freeze **262/262**, parity **24 declared**,
lifecycle 19, jest 4218.

| Ticket | Result | dse develop | workspace | Freeze / sanction |
|---|---|---|---|---|
| SC-328 | landed | `c524fd2` | `70ce86b` | 16-line rebaseline, Scott "sanctioned" (`afd0e15a`) |
| SC-241 | landed | `46c0c4c` | `afacc53` | — |
| SC-240 | landed | `f6fb208` | `7fb9d6d` | — |
| SC-288 | landed | `3b25127` | `6dc0dfe` | — |
| SC-282 | landed | `6c4f6aa` | `218726e` | — |
| SC-243 | landed | `e9bc15e` | `1e828b2` | — (Scott: "Option A is fine") |
| SC-230 | landed | `1adfe29` | `52ae8e0` | — (Scott: "option A is good") |
| SC-272 | landed | `36635e9` | `49b38c8` | — (singular labels; site follow-up SC-369) |
| SC-236 | landed | `ade5064` | `2f658ef` | 8-line rebaseline on **"Option A is good"** (`b4241ded`), confirmed "sanctioned" by Scott 2026-10-02 |
| SC-255 | landed | `b029baa` | `1172c3c` | 20-line rebaseline on **"this looks good."** (`ec5cf1c9`), confirmed "sanctioned" by Scott 2026-10-02 |
| SC-231 | landed | `272c444` | `63dea11` | 55-line rebaseline on **"this looks good."** (`fb3a9458`), confirmed "sanctioned" by Scott 2026-10-02 |
| SC-284 | landed | `825ea51` | `a2356f8` | 6-line rebaseline, Scott "sanctioned" (`4bf8299f`) |
| SC-338 | landed | `afd6ae3` | `f2140b2` | — (Scott: "1. yes / 2. yes") |
| SC-317 | landed | `5a20d5f` | `7329c9b` | — (Scott: "looks good") |
| SC-235 | landed | `6dca388` | `ff2f08f` | — (option B, 15px; parity 16 → 14) |
| SC-318 | landed | `dfb7395` | `6857acc` | 2-line widening 260 → 262, Scott "Sanctioned" (`8ee73a15`) |
| SC-232 | landed | `9ded832` | `43ea28a` | 78-line rebaseline, Scott "1. A / 2. ok / 3. sanctioned" (`bd88a398`); parity 14 → 24 |

Scott confirmed all three rebaselines (SC-236, SC-255, SC-231) with "sanctioned" on 2026-10-02.
The effort scratch dirs were cleaned the same day. The ledgers live in `build-ledgers/`, and the
`.pre-*-bak` baselines are kept.

**SC-232** landed 2026-09-29 (option A card-name sizes plus the new header slots). Its ledger and rebaseline map are preserved at `build-ledgers/sc232-cardname-scale/`, and its worktree is removed. Spin-offs: SC-367/368/370/371/373/374/375.

**How to resume.** When Scott hands a ticket back (Ready for Agent label), SendMessage its owner
"<KEY> has new comments; fetch newest-first". If "No transcript found", spawn a fresh
`orchestration:ticket-owner` (model opus) briefed from the ledger dir. Land via land-stack. The
main checkout's dse carries Scott's live vault dirt (`demo-vault/Welcome.md`, `justfile`,
`compendium-manifest.json`, `demo-vault/montage 1.md`), so stash-wrap it for every landing.

**Lessons recorded in the repo this wave:**
- land-stack pre-fetch step (a two-sided gitlink merge needs the branch commits in the main
  checkout's submodule, fetched by absolute path);
- adapter footgun §8.9 (never pkill by pattern);
- adapter footgun §8.10 (a failed `cd` put a worker's git ops in the main checkout; always
  `git -C <abs path>`);
- dse-verify dated records for each rebaseline and widening.

**Gaps:** usage limits (session and one weekly) repeatedly killed the owners, and the longest
idle stretches were Fri 17:15 → Sun 08:10 and Sun 21:10 → Mon 07:39. Owners resumed cleanly from their ledgers every time.

### 2026-09-13 (overnight) — IN-FLIGHT: SC-299 / SC-126 / SC-92 (dispatcher session)
Scott asked for three Todo tickets to be finished while he sleeps. Dispatcher (this session,
scratchpad id `7694ddcf-550f-41a1-b639-c563d81974ca`) spawned one Fable ticket-owner each:

| Ticket | Worktree | Ledger dir | Repos expected |
|---|---|---|---|
| SC-299 DSE Montage Card refinements (High) | **LANDED 2026-09-18** — dse `develop` @ `d124cc3` (14 commits on `5a5ed49`), workspace `c97ec08`; ledger md preserved at `build-ledgers/sc299-montage/` (gate logs + evidence PNGs dropped; evidence is on the ticket); worktree removed. Ticket In Progress + Needs Review (one batched, reversible ask: one-tap buttons log with no skill/note; only earlier-round empty cells editable). Spin-offs SC-326, SC-327. | — | — |
| SC-126 Parity guard: background-color polarity check (Medium) | **LANDED 2026-09-18** — dse `develop` @ `5a5ed49`, workspace `72dd3c8`; ledger preserved at `build-ledgers/sc126-*`; worktree removed. Ticket In Progress + Needs Review (non-blocking veto on `bg-color` being non-declarable). Spin-offs SC-321, SC-322. | — | — |
| SC-92 Feature filter: signature abilities | **DONE 2026-09-14** (landed + deployed by a later owner session: v2 `b9a37c0`, workspace `8e043f1`; ledger at `build-ledgers/sc92-*`) | — | — |

All three landed (SC-92 09-14, SC-126 + SC-299 09-18); nothing in flight from this wave. Open for Scott: the SC-126 veto ask and the SC-299 batched ask, both Needs Review. Main checkout carried
Scott's live vault dirt (`demo-vault/Welcome.md` + `compendium-manifest.json`) — stash-wrap
per land-stack §2c. Stale worktrees pre-existing this session (not ours, left alone):
sc115-evidence, sc155-featureblock-type, sc191-montage-design, sc196-light-contrast, sc-201,
sc201-finish, sc201-project-cards, sc-277, sc-300, sc315-stroke.

### 2026-09-07 — SC-308 (Wode Hag "Snackies for Sweeties"): LANDED + DEPLOYED, Done
Statblock/featureblock ability bodies now use the SDK's nested `effects[]` model in exact
source order (a paragraph carries the tier table under it; no hoisting of the power roll
above a preceding Trigger/Effect/Special; header-less test tables labeled from the bold
test they follow). Folds SC-309 (statblock JSON/YAML carries every Effect/Special/Trigger/
Malice paragraph). steel-etl `bdab23e`, data-sdk-npm v3 `69c8d49` (featureblock schema
`effects`), v2 `09aabfe41f` (dice highlight scoped to the clicked table) → deployed
2026-09-07 (v2 `4e18939`, API `98e0370`, data-unified `fb83a78` / v4.20260908021459).
Ledger + final reviews preserved in `docs/superpowers/dse-overhaul/build-ledgers/sc308-*`.
**Footgun added (adapter §8.8):** a worker ran `steel-etl site --config pipeline.yaml` and
the builder wiped its cwd (no `docs_dir`); steel-etl `ff0614b` now refuses empty/cwd/`.git`
docs_dir. Spin-offs: SC-310 (Heroes Divine Dragon, same bug in `ability.go`/`ability_cards.go`,
Todo/High), SC-311 (unify the three duplicate feature parsers), SC-312 (164 pre-existing
schema-validation failures: null keywords/weaknesses/immunities).

## 2026-08-02 session end — state snapshot
**Landed to main today (all pushed):** the steel-body stack (SC-99 serif coherence all families ·
SC-108 fixture coverage, freeze 98→101 · SC-104 modal theming) and the SC-105 pair (six-slot font
token vocabulary, `--dse-font-display` retired · Option B: SS4 400 weight, body at true book
weight — Scott's pick, landed byte-identical to his approved swatch). All Linear issues Done with
before/after attachments. dse main @ `ccf465e`.
**Three repo-local skills now live** (`.claude/skills/`): `dse-verify`, `linear-flow`,
`land-stack` — procedures single-sourced out of the docs; use them instead of pasting footguns
into briefs.
**Remaining for 7.0.0 (SC-97):** SC-112 (six-slot settings UI + scales — biggest build, fully
unblocked) · SC-100 + SC-106 (Scott decisions; swatches offered) · SC-101/102/103 (structural) ·
SC-109/110/111 (guards). No worktrees exist; nothing in flight.

## 2026-08-03 — IN-FLIGHT STATE (compact-safety snapshot; trust ledgers over memory)
- **Plan 24 / SC-100: LANDED + DONE.** Scott approved gate round 3 (crest head, gradient-bleed
  dash tiles, sunk Equipment band, kept ability card). All 5 tasks complete, final whole-branch
  review MERGEABLE (0C/0I). dse main @ edc69b4, workspace merge ff4c9d4. The sanctioned
  `kit--steel-print.png` single-hash rebaseline was applied at landing → freeze 101/101 again
  (procedure + dated sign-off recorded in the dse-verify skill). Ledger preserved at
  docs/superpowers/dse-overhaul/build-ledgers/kit-tiles-sc100-ledger.md; worktree removed.
  Spin-offs filed + linked from SC-100: SC-119 (orZero/orDash), SC-120 (§D2 families);
  SC-117 got a scope note (ability-card interior's shared --dse-surface-sunken selectors).
- **Plan 23 / SC-112: LANDED + DONE** (Scott approved 2026-08-03). All 9 tasks + mid-plan
  rebase over SC-100 + final whole-branch review (caught & fixed I1: Legacy chained-picker
  tails hit the IACVT-dead :root set — nested var() fallbacks, Chromium-proven). dse main @
  809b9e8, workspace merge 3081071. Final battery: jest 2138/150 · freeze 101/101 · parity
  0/10 · obsidian-shots 132/132. Ledger preserved at build-ledgers/font-settings-sc112-
  ledger.md; worktree removed. FOLLOWUPS #42 (double slider label), #43 (generalize
  print-anchor guard), #44 (modal text-scale asymmetry) filed. NO release/tag made.
- **SC-121 filed (2026-08-03, gates 7.0.0): Steel UI refinement pass** — Scott's cleanup
  call. ROADMAP #19. **Catalog sweep DONE** (4 parallel agents, 22 defects, inventories +
  catalog in `.superpowers/sdd/sc121-audit/`); synthesis posting to SC-121 w/ batches.
  Routing: C-1 (families lack kit cardhead) → SC-120; nesting → SC-122.
- **SC-122: LANDED + DONE (2026-08-03)** — compiled CSS shipped un-flattened native nesting,
  silently dropped on old-Electron Obsidian (Chromium 106; auto-update never upgrades the
  shell); live in released 6.0.1 ~1 year; browser-harness gates structurally blind to it.
  Fix: esbuild target `["es2018","chrome106"]` + no-nesting build guard (can-fail proven,
  228→0). Plugin main @ 8871463, workspace merge 3bf34ec. Six families structurally
  recovered in real Obsidian (evidence inline on SC-122). Verification:
  `.superpowers/sdd/sc121-audit/nesting-verification.md`. Stepper-size bug INDEPENDENT
  (stays SC-121 batch 1). jest guard suite now 2141/151.
- **SC-121: DONE, FULLY LANDED (2026-08-04, dse main @ f09f6cc, workspace b33a3d5).** All
  4 batches + Scott's tweak round (crest face token inversion fixed; type chip
  right-aligned per site kwusage default; stat-row gaps). C-5 sanctioned by Scott →
  5-hash rebaseline applied, freeze **107/107**, dated sign-off in dse-verify skill.
  Pass artifacts preserved: build-ledgers/sc121-refinement-{catalog,batch-ledger}.md.
  Landed along the way: SC-106 hues (e50a761), SC-122 nesting fix (8871463). Notable
  finds fixed: dead --dse-font-mono, color-mix/text-wrap floor violations (+ 14-row floor
  guard), dead hero container query, unstyled form editor, table clip. Spin-offs: SC-123
  (site display-settings parity, 18-setting inventory — Scott to scope 7.0.0-or-after),
  SC-124 (PDF link fidelity, Backlog, post-7.0.0 per Scott), villain-action root cause on
  SC-102 (usage:"-" shadows ability_type). FOLLOWUPS #46-#50 (45 fixed in-pass). 3 modal
  taste items on the ticket, non-blocking. Battery at landing: jest 2190/154 · freeze
  107/107 · parity 0/10.
- **PLAN 25 (structural trio SC-101/102/103): ALL 7 TASKS COMPLETE, final whole-branch
  review in flight (2026-08-07).** Worktree sc10x-structural: workspace @ 9cd08cd, dse @
  ef7821d, REBASED onto main (guards+B6; FOLLOWUPS renumbered #51/52/53→#53/54/55).
  Shipped: notch on both families' head bands, villain ActionType (cost-prefix classifier
  matching steel-etl verbatim — works on real corpus; two shapes archaeology documented),
  standalone spine removal, shared nested-card frame + display-text costs, corpus-shaped
  fixtures (statblock-villain-corpus, feature-villain). Battery @ tip: jest 2289/155 ·
  shots 199 · freeze 114/119 (5 sanction-pending: statblock/feature/featureblock/
  featureblock-advancement/feature-spend --steel-print; widening 113→119 applied,
  .pre-plan25-bak backups) · parity 0/0/18-declared exit 0. **AWAITING Scott's 5-print-shot
  sanction on SC-102 (comment f8bbaadf, Needs Review set; S-decisions executed under
  recommendations, S-3 shipped scheme-invariant #e0584b).** Land via land-stack + 5-hash
  rebaseline on approval.
- **SC-109/110/111: DONE + landed** (parity declared-deferrals contract + CI; SC-111
  closed by process evidence). 4-divergence decision set parked on SC-110 (no urgency).
- **SC-125 filed** (link-preserving migration, 7.0.0 project, QUEUED — Scott: not until
  plugin done; design = shipped path-mapping, NOT SCC codes — codes changed in refactor).
- **SC-117 FIX WAVE IMPLEMENTED OVERNIGHT (2026-08-07/08, worktree sc117-audit, UNLANDED,
  awaiting Scott's visual gate):** B1 token flip (both scopes, site literals), B2 alpha
  ladder (+ flagged-for-veto --spend border -> metal-faint), B3 section-title recipe, B4
  chip cells; B5 SKIPPED (ships via plan-25's shared frame — close as delivered); R1
  FOLLOWUPS #52 line-height (parity declaration HEALED -> anti-rot forced removal, 18->16
  declared — mechanism proven in production); R2 (#56) BLOCKED on plan-25 (rules live
  there; recommendation flipped to candidate A — statblock role-gate is deliberate).
  Opus review: all PASS, 4M/4L; fix round closed M1 (hover-contaminated B6 capture —
  3-line baseline correction, print line was never contaminated), M2 (boxed-cell borders
  -> metal-faint), M3 (check-freeze now distinguishes missing vs mismatch, exits 0 on
  clean-producible — script + backup in .superpowers/sdd/), M4 (parity bg-blindness
  recorded in parity README + skill: background-color sampled but NEVER compared — file
  guard-extension ticket at landing, polarity-check first), L2 (card badge, last defect
  instance). dse @ a7050c2, workspace @ 2f32dca. Battery: jest 2249/155 · shots 189 ·
  freeze exit 0 (113/119 producible, new semantics) · parity 0/0/16. Evidence + addendum
  on SC-117 (comments 26fec165 + 34f98123). L1/L3/L4 report-noted for the gate.
- **BOTH LANDED 2026-08-08 (Scott approved both):** SC-117 fix wave (dse a7050c2, Done;
  spin-offs SC-126 parity bg-guard, SC-127 print-capture fidelity) and plan-25 structural
  trio (dse e0c93ae, workspace a0919bf; 5-hash rebaseline applied w/ dated sign-off,
  freeze 119/119 CLEAN; SC-101/102/103 Done; ledger preserved in build-ledgers/). The two
  branches' rebase was CSS-conflict-free — independently derived site values agreed.
  Print-shot dark-on-dark question answered: longstanding harness capture artifact
  (print-tokens-over-dark-scheme), NOT a bug — SC-127 fixes capture fidelity post-landing.
- **NEW CONVENTION (Scott, 2026-08-08): Linear approval asks must be self-contained in the
  LAST comment** ("What you're approving" section, evidence re-inlined) — recorded in
  docs/working-preferences.md + linear-flow skill.
- **SC-128 filed** (horizontal rules: site's two variants — ornate diamond+dots+fade vs
  plain diamond+line; reconcile with SC-103's landed notch first; interacts w/ FOLLOWUPS
  #56). Under SC-97 → SC-97 CANNOT close yet.
- **STATE (updated 2026-08-08 evening — Scott away several hours, working autonomously):**
  **LANDED today:** SC-128 (dse 77d55f3, SC-97's ornate rule + #56, Done) · SC-129 (v2
  5bb5bf6e04, site crest centering + scaling-rider proof, Done — NOTE: the v2 push
  auto-deployed the site; consequence corrected on-ticket) · SC-134 (dse 6e2f2dd, tracker
  resolves scc.v1: refs via SccRefProvider + genuine round-trip/negative-control tests,
  Done — 1 review round: I1 vacuous-test finding fixed) · SC-133 (dse 704396f, modal math:
  RC-3 magnitude clamp, RC-4 honest capped Spend Recovery w/ CB-8 disable+reason, RC-5
  take-higher anchored to LIVE pending temp, Done — 2 review rounds; reviewer executed
  jsdom probes, caught critical stale-anchor corruption in round 1; implementer's rebased
  Spend-Recovery accounting independently verified superior to reviewer's own sketch).
  Battery at current dse main 704396f: jest 2335/155 · shots 204 · freeze 119/119 ·
  parity 0/0/16. FOLLOWUPS filed today: #57 (legacy ds-hr paints nothing), #58 (SCC
  predicate 5 copies), #59 (initiative SCC-ref error UX + portrait warn), #60 (minion pool
  modal RC-3 twin). #58 COLLISION pending: sc137-138 worktree filed its own "#58" —
  renumber to #61 at that landing.
  **GATED ON SCOTT (Needs Review):** SC-130 (plugin crest, dse d3a5590 on sc130-crest —
  em-nudge, scale-proof, freeze-inert) · SC-131 (settings: NEW option D = Obsidian 1.13
  native declarative getSettingDefinitions + native search, spike PROVEN in sandbox 1.13.4,
  minAppVersion 0.15.0→1.13.0 verdict; vs built A/B/C shell; dse aa8f273+69d1eb8) ·
  SC-137 (9 essence-cost traits silently dropped by title-format slip; source normalization
  + corpus guard; steel-etl 9789b4d) · SC-138 (champion L10 advancements banded like
  beastheart; +4 SCC codes 3081→3085; steel-etl 6c42d8f) — both on sc137-138-summoner ·
  SC-78 (close-as-Done ask posted).
  **IN FLIGHT:** SC-132 round 3 (worktree sc132-stamina, Opus) — Scott's component-level
  feedback (comment d76531ae): NO layout pick yet; building option strips for temp-stamina
  materials (ephemeral), recovery-marker shapes/labels (diamonds dead — read as ornaments),
  Catch Breath control (answer function factually; remove-chip option), C height ladder
  (incl. A-channel-in-C hybrid), A temp-edge separator fix (suspected CSS bug), base-max
  mark options (the "unfamiliar separator" on winded-with-temp), dying-effect strip
  (keepers), 1-2 fresh directions, conditions-location factual answer + chips mock.
  Multi-layout-per-context is affirmed direction (D-style rail for sidebar).
  NOTHING new lands without Scott. dse landings serialize; every branch rebases at landing.
- **2026-08-10 (close of wave): SC-136, SC-107, SC-4 ALL LANDED + DONE** — dse main
  `9fb56f5` (SC-136 0a37cb8: CI skip-guard + lint gate live, token-map test KEPT per
  Scott's conditional "if we need it, approved" — it's the only token↔D3-doc sync
  enforcement; SC-107 9fb56f5: hero grid align-start + sparse fixture, shots 234).
  SC-4 closed: item 7 (Legacy-print monochrome) = leave-as-is per Scott ("don't care
  about print exports; easiest for now"), future print-exports effort owns it. Battery at
  final main: jest 2503/159+1skip · shots 234 · freeze 137/137 · parity 0/0/16 · lint
  clean, gated in CI. **SC-11 DEFERRED → Todo: Scott bug-hunts the plugin manually
  first; release sequence stays staged on the ticket; as bugs are filed the orchestrator
  fixes them.** SC-135 parked (Scott: "another day"; plan + 7 questions on the ticket).
  DSE 7.0.0 project board: every ticket Done except SC-11 (Todo, Scott's hunt) and
  SC-135 (parked). No worktrees exist; nothing in flight.
- **2026-08-10 (night): SC-125 LANDED + DONE** (dse ff63dde, workspace 980517f) under
  Scott's conditional approval — the backup condition (edited files copied to a sibling
  `<root> backup (pre-7.0.0)` folder BEFORE any rename; unbackupable = unmigrated) built
  and probe-verified; 5 impl rounds + 5 review rounds total. Landing incident: the SC-136
  agent had leaked its dse-verify skill edit into the MAIN checkout — caught by
  wt-finish's dirty-abort, relocated into the sc136-ci worktree as commit be885b7, main
  restored. **SC-11's wait-for-SC-125 recommendation is now satisfied — 7.0.0 can be cut
  at dse ff63dde whenever Scott runs the staged sequence.** Still gated: SC-136, SC-107,
  SC-4 (print-monochrome decision), SC-135 (plan discussion).
- **2026-08-10 (evening): the DSE 7.0.0 tail wave — ALL SIX DELIVERED, all gated on Scott.**
  SC-136 (CI: workspace-doc test skip-guard, FOLLOWUPS #61 lint debt cleared, lint wired
  into Plugin CI; the "ci"-vs-"Plugin CI" mystery = a mislabeled docs-deploy job; branch
  sc136-ci) · SC-107 (hero grid align-items:start Steel-scoped + sparse fixture; freeze
  unmoved; sc107-grid) · SC-4 (audit: 7 of 8 items already fixed; one live decision —
  Legacy-print monochrome — gated w/ screenshot; sc4-polish, superproject-only commit) ·
  SC-135 (plan-only: scc.v1: links unregistered; "prompt then nothing" = Live Preview;
  phased rec = click-handler now, sync-time link-format setting maybe; 7 open questions) ·
  SC-125 (migration: map from PUBLISHED release, 83.34% final coverage all-unmatched-
  explained, rename engine w/ write-ahead state + pending re-offer + danger-consent sync;
  survived FOUR probe-driven review rounds — C1/C2/C3/C3c stranding mechanisms all fixed +
  independently reproduced; branch sc125-migration, stack 85761df→8db9c6b→e9d56ba→66bf67c,
  LANDABLE) · SC-11 (release prep comment: exact sequence staged, versions verified;
  recommendation = cut after SC-125 lands). Main-checkout note: `npm run build` failing =
  stale node_modules vs SC-131's obsidian 1.13.1 typings; npm ci fixes (footgun index).
  The `orchestrate` skill now exists (.claude/skills/orchestrate/) — Scott's preferred
  mode, incl. new-machine bootstrap for his work computer.
- **2026-08-10 (later): SC-132 LANDED · SC-97 CLOSED — THE HIGH-FANTASY STEEL OVERHAUL IS
  COMPLETE.** dse main `97c71d2` (workspace `6bf9727`). Scott's four gate answers executed:
  crest light-rim fix (shared `.dse-crest` bevel-shadow artifact, pre-existing), rail state
  word dropped, rail dying = red border + red gradient ground, 5-line rebaseline SANCTIONED
  + applied with `freeze-baseline.sha256.pre-sc132-bak` backup and dated record in
  dse-verify SKILL.md; baseline WIDENED 119 → 137 (SC-132's five fixtures + SC-128's missed
  `statblock-roleless-corpus`). Battery at close: tsc clean · jest 2414/156 · shots 229/0 ·
  freeze 137/137 · parity 0/0/16 (CI). Design+impl ledgers preserved in
  docs/superpowers/dse-overhaul/build-ledgers/ (8 sc132-* files). Review trail: whole-branch
  Opus review caught a free-healing regression on the newly-editable hero sheet (H1, fixed
  via full recovery bridge with equality-pinned heal rate); scoped re-review regenerated all
  229 shots to prove the fix round pixel-inert. **7.0.0 is UNBLOCKED. Next: SC-11 release
  prep — PREP ONLY, Scott alone tags/releases, NO TAGS EVER by agents** (manifest/version
  already 7.0.0 + versions.json gating landed with SC-131; changelog written; remaining:
  stage the exact release commands + changelog slice on SC-11). Non-blocking tail: SC-110
  divergence set, SC-123 scoping, SC-125 (migration, now eligible — "plugin finished"
  condition met), SC-126/127, FOLLOWUPS #57-#62, SC-139.
- **2026-08-10 update:** SC-131 LANDED (dse 74adb05, Done — native declarative settings,
  FOLLOWUPS #61 hand-merged). SC-137 LANDED (steel-etl, Done). SC-138 LANDED twice-refined
  (steel-etl e64a063, Done — Scott diagnosed the source markdown as the real bug; parser
  allowlist reverted in favor of putting Champion Action/1 Eidos in standard fields; also
  fixed a live DSE bug: "1 Eidos" in usage → no spine/crest). SC-78 Done. SC-139 filed
  (Backlog: featureblock-before-statblock card order). FOLLOWUPS #62 = statblock-sidebar
  callout loss. **SC-132 design LOCKED after 7 rounds** (Scott's own layout: left crest
  spanning two rows, state word + big numerals/max/violet temp chip top row, full-width
  gauge bottom; N1 hairline separators; stable crest + living icon breathing at
  winded/dying; R6 fill-in cells G4-grouped; Model M + optional popover setting; dying =
  red border+ground w/ grey-steel divider; two-line rail). **PRODUCTION IMPLEMENTATION
  IN FLIGHT** (worktree sc132-stamina): re-author + integrate (hero stepper row deleted →
  bar canPersist:true; modal preview temp segment = SC-133 RC-1/RC-2 fold; candidate
  harness deleted) + EXPECTED print-freeze sanction request at the gate (SC-100
  precedent). Rail state-word and rail dying-ground go to Scott both-ways at the gate.
  SC-97 closes when SC-132 lands → then SC-11 release prep (Scott alone, NO TAGS).
- **2026-08-09 update:** SC-130 LANDED (dse f50b3bc, Done; SC-97 closes when SC-132's winner
  lands). SC-131 IMPLEMENTED per Scott's rulings (D-pages · Path A · minAppVersion 1.13.0 ·
  bottom-docked sticky preview) and REVIEW-CLEAN after 2 rounds (branch sc131-settings @
  2075f7b, jest 2354/155; reviewer decompiled obsidian-1.13.4.asar and proved the .d.ts
  render-lifecycle claim false — preview ownership now per-mount w/ cleanup contract;
  versions.json gating fixed, version-bump.mjs restored, manifest 7.0.0). Awaiting Scott's
  gate. **SC-131 LANDING CHECKLIST:** (1) FOLLOWUPS.md in the worktree is a STALE-BASE edit —
  merging wholesale would delete main's #57-#60 and roll next-id back; renumber its new
  entry (worktree "#57", lint-debt) to the next free number and hand-merge. (2) Same hazard
  in worktree sc137-138-summoner (its "#58" → renumber). (3) One-line comment fix at
  SettingsPreview.ts:9-11 (still describes the deleted per-display() owner). (4) L4 noted:
  popout-window destroy leaks one preview Component (bounded; FOLLOWUPS candidate).
  SC-132 ROUND 4 posted (branch @ 88601df): shield-blue temp strips (S1 rec), sub-bar
  placement, R6 fill-in cells (rec), G4 grouping, Model M interaction (markers SET count —
  RAW: losing recoveries common/multiple, regaining exists in exactly 2 effects); flagged
  that blue temp REVERSES the ratified SC-10/SC-106 blue=maneuver reservation (token
  question is ask #1). Scott's queue: SC-132 picks · SC-131 gate · SC-137 · SC-138 · SC-78.
- **7.0.0 remaining gate:** the five above + SC-130 (queued) + taste tail (modal items,
  SC-110 divergence set — no urgency) + SC-123 scoping + SC-125 (queued) → SC-97 closes
  when SC-128/129/130/132 land → SC-11 release checklist (Scott alone, NO TAGS).
- **Design-authority note (Scott, 2026-08-08):** stamina redesign delegated to agents via
  candidates-first (no site counterpart = original design in the Steel vocabulary);
  ClaudeDesign app is the agreed escalation path if no candidate lands.
- **SC-118 (site bug): DONE + deployed** (steel-etl b184b6a, site verified live; new SCC code
  rule.downtime/crafting-and-research-events-table, registry 3,081).
- **SC-117** (dark-mode richness audit): **IN 7.0.0 scope (Scott's call)**; runs after plan 23
  lands; first lead = sweep all --dse-surface-sunken consumers (2 kit-scope hits already fixed).
- Ledgers: .superpowers/sdd/2026-08-02-plan-23-*/progress.md (live); plan-24's preserved copy
  in build-ledgers/. Landing: font-settings via land-stack when Tasks 8-9 + final review clear.

## Active efforts
- **Release / SC-11 → 7.0.0** — the overhaul release cut. **DONE: 7.0.0 released 2026-12-13T01:30:29Z
  (tag at dse `2822d4ab`, main = develop); SC-11 is closed**; no agent action is pending here. 6.0.1
  recovery was published earlier. ✅ The community-store
  re-listing prerequisite is now **satisfied** (verified 2026-07-31, SC-96 closed). Full detail in
  the two dated sections BELOW (`6.0.0 RETIRED` addendum + `2026-07-20` wave) and
  `.superpowers/sdd/sc-11-audit-report.md`.
- **Steel UI parity → SC-97** — **ACTIVE.** Plan 19 (theme port) + plan 20 (material) + plan 21
  (typography/spacing/ink) are **LANDED into the 7.0.0-dev build**; plan 22 (body-text coherence)
  is **drafted, unblocked (C1 decided 2026-08-01), worktree ready — SC-99 is executable now**.
  Resume at
  `docs/superpowers/dse-overhaul/plans/2026-07-27-plan-22-steel-body-text-coherence.md` (STATUS
  header) + gap inventory `docs/superpowers/dse-overhaul/2026-07-23-steel-ui-gap-inventory.md`.
  Per-task history: `.superpowers/sdd/progress.md` (gitignored scratch).
  > ⚠️ **"Landed" ≠ "done."** Plans 20/21 hardened only the **5 of 32 element families** the
  > parity gate covers — the serif/ink routing in `styles-source.css:3439-3442` targets exactly
  > four selectors (`feature`, `featureblock`, `.dse-sb`, `.dse-card`). The ~20 plugin-only
  > families still render sans body, and every §B structural gap is open. **SC-97** carries the
  > full remaining scope; SC-10 was closed early (2026-07-20) and does not cover it.

> **Overall:** the **release** waits on Scott (7.0.0 not ready; never tag — see banner). **Steel
> UI is now agent-actionable**: C1 is decided and **SC-99 / plan 22 can be executed** in the
> existing `steel-body` worktree. Still Scott's alone: SC-100 (kit), SC-105 (font tokens/slab),
> SC-106 (taste-calls). Do not touch kit, and do not land — plan 22's stop condition holds
> (finish, report, Scott runs `just wt-finish steel-body`).

## 2026-07-31 — Linear ↔ repo reconciliation (drift audit)
Scott flagged possible duplicate-agent work across plans 19-22 and suspected Linear drift. Audited;
findings:
- **No code work was lost or duplicated.** Plans 19/20/21 ran *sequentially* in separate worktrees
  (`f2`/HFS → `steel-material` → `steel-type`), all landed, all worktrees since removed. Zero
  orphaned `steel-*`/`hfs`/`plan*` branches in the superproject or any submodule.
- **What the concurrent agents DID clobber was `.superpowers/sdd/` — it lives in the shared MAIN
  checkout, not per-worktree.** `progress-plan20-archive.md` says outright: *"(Previous ledger for
  SC-88 — complete and landed — overwritten here.)"* Other tells: `task-3-report-{d3,d4,sc88}.md`,
  `task-8-report.plan-18-stale.md`, and plan 21's Task 5 report self-catching a leak into the main
  checkout. **Lesson: give each effort a namespaced ledger filename (`p21-*`) from task 1, or keep
  the ledger inside its own worktree.** Build history was lost; nothing shippable was.
- **Linear fixed:** SC-91 → Done (encounter-builder minion EV; shipped + deployed 2026-07-29 but
  never moved), SC-96 → Done (store re-listed, verified), SC-11 retitled (the "land the overhaul"
  half finished 2026-07-20; only the release cut remains), **SC-97 created** for the Steel UI
  parity effort — plans 20/21/22 had *no* Linear representation at all.
- **Docs fixed:** workspace `CHANGELOG.md` Unreleased said "plugin 6.0.0" (→ 7.0.0, and the
  `roles:`/`ancestry:` shim removal corrected to 8.0.0); `REMAINING-TASKS.md` was badly stale (it
  still described D2/D3 as unlanded on `dse-framework` with everything Todo) — rewritten as a
  superseded pointer to Linear, keeping only its unique D9-deferral and D2/D3-polish catalogs.
- **Worktrees removed:** `f2` and `cardhead-spacing`, both verified fully landed. `wt-status`
  reported f2's `steel-etl` as *2 commits ahead* — **false alarm, verified by patch-id**: both were
  cherry-picked to steel-etl main as `e7ec4a2` / `51930c5` (identical patch-ids). f2's gitignored
  SDD ledger + briefs were preserved first to
  `docs/superpowers/dse-overhaul/build-ledgers/`. Tree is now worktree-free and clean.
- **Still unverified:** the Steel gates have not been re-run since the `f5923f8` → `b7ea4af`
  renumber (see below).

---

## Steel UI parity — you are here (2026-08-02: the steel-body stack is LANDED)
**Three issues COMPLETE and LANDED to main (superproject merge `eb346a3`, dse `0a3ce4d`) after
Scott's visual review (shots + live modal check in the worktree demo-vault). Landed set:**
- **SC-99 / plan 22** — serif body text on ALL ~32 element families (C1/C2 closed). Scott's
  rulings applied: EV chip joined the uniform chip family (carve-out removed); steppers stay sans
  as the future Controls-slot default.
- **SC-108 / #37** — featureblock `advancement` fixture + sidebar light shot; shots 169,
  obsidian-shots 132; **freeze widened 98→101 additions-only** (the check-freeze baseline is
  machine-local gitignored scratch — see gotchas).
- **SC-104 / #31** — Steel theme reaches modals: WeakMap registry + `DseModal.open()` stamp
  (src/ change, deliberate) + 4 token-gate widenings to `:is([data-dse-element], .dse-modal)`.

**Final branch gates (execution-verified by independent reviewers):** tsc clean · jest
**2016/144** · shots **169** · obsidian-shots **132** · parity **0 GAPs/10 WARNs/exit 0** ·
freeze **101/101** · token-coverage green · all commits attribution-free.

**LANDED 2026-08-02** via `just wt-finish steel-body`: dse `b7ea4af..0a3ce4d` (11 commits) on
origin/main; superproject merge `eb346a3` (5 docs commits + pointer bump `68b0e41`). Ledgers +
designs preserved to `docs/superpowers/dse-overhaul/build-ledgers/steel-body-*`. Worktree removed
after verification. Post-landing note: the deliverable `main.js`/`styles.css` are untracked build
artifacts — rebuild (`npm run build-no-check`) before any live-vault review; the harness compiles
its own bundle so gates stay green while the vault build lags (learned during Scott's SC-104
modal review).

Full per-task record: `.superpowers/sdd/{2026-07-27-plan-22-steel-body-text-coherence,
sc108-fixture-coverage,sc104-modal-theming}/progress.md` (gitignored scratch).

Scott also asked for **user-customisable fonts** → **SC-112** (now **in 7.0.0 scope, gates the
release**; **SIX** settable slots — Title/Body/Card-body/Label/**Controls** (interactive
components, Scott-confirmed 2026-08-02)/Mono — plus Text/Card size scales). **SC-105** defines
the token vocabulary SC-112 consumes. Site precedent to copy:
`v2/docs/stylesheets/custom_font.css` (4 family slots) + `v2/docs/javascripts/settings-core.js`
(`--sc-content-scale` 0.6–1.4, `--sc-card-scale` 0.8–1.2, both symmetric about 1.0 on purpose).

Kit (#32 / SC-100) still needs his call — do **not** touch it.

## Steel UI parity — verified state (2026-07-27, re-verified 2026-07-31)
- **Superproject** `main` = `origin/main` (`a6cfbf9`) — the 2026-07-27 docs commits were pushed,
  and two site deploys have landed since (SC-95 statblock action labels, 2026-07-29). Every
  submodule HEAD equals its `origin` tracked branch. **No worktrees exist** (both removed
  2026-07-31).
- **dse submodule** @ `b7ea4af` (7.0.0-dev; `package.json` 7.0.0 / `manifest.json` 6.0.1). Plan
  20+21 Steel work **is present** (`f5923f8` is an ancestor); the release renumber did **not**
  touch `styles-source.css` (only version strings), so plan-22's CSS line refs still hold.
- **Landed & guarded** (gap inventory §A): body serif + open line-height + cool ink on the
  **card families**; extended parity gate + two jest contracts.
- **Plan 22 drafted, NOT executed.** Its one CSS change broadens that routing to *every* element
  root so the ~20 plugin-only families (hero sheet, trackers, negotiation, …) stop rendering
  sans body (finding **C1**). CSS-only, no DOM, freeze-safe.
- **A `steel-body` worktree EXISTS** (created 2026-08-01 off dse `b7ea4af`, `npm ci` done, plan 22
  Task 1 Step 2 applied but uncommitted). Resume in it; do not cut a new one.
- **Gates last verified at `f5923f8`** (pre-renumber): tsc clean · jest **2010 / 144** · parity
  **0 GAPs / 10 WARNs / exit 0** · freeze **98/98**. The renumber changed one test's version
  string only — **re-run at `b7ea4af` to confirm** (see verification commands). Demo-vault build
  in the main checkout is from `f5923f8`; visually current (CSS unchanged), version strings stale.

## Steel UI parity — the full release scope is now in Linear (2026-07-31)
`SC-97` is the umbrella and carries a sub-issue index + suggested order. **It blocks SC-11.**

| Issue | Item | Kind |
|---|---|---|
| ~~SC-98~~ | ~~C1 direction~~ — **DECIDED 2026-08-01: serif everywhere (a)** | ✅ Done |
| **SC-99** | **Plan 22** — body-text coherence at the theme root (C1/C2) | CSS · biggest win · **unblocked, worktree ready** |
| SC-100 | #32 + D2 — kit / display stat-tile grid rebuild | DOM + Scott decision |
| SC-104 | #31 — Steel theme can't reach modals | TS |
| SC-108 | #37 — three Steel rules no fixture renders | Test gap |
| SC-101 | #33 — featureblock option cost + per-option bars | DOM |
| SC-105 | C6 + slab — body-font token / bundle a real slab | Scott + chore |
| SC-106 | Provisional Steel taste-calls (hues, gold) | Scott |
| SC-109 | #36 — wire `npm run parity` into CI | CI |
| SC-111 | Re-verify the gate battery at current main | Verification |
| SC-102 / SC-103 | #34 action spine · #35 statblock notch | DOM |
| SC-107 / SC-110 | C3 whitespace · #39/#40 parity WARNs | Cosmetic / gate precision |

**Open decisions needing Scott specifically:** SC-100 (kit: own plan vs theme-branched render vs
drop), SC-105 (font token vocabulary + whether to bundle an OFL slab — now coupled to SC-112),
SC-106 (provisional hues/gold). *SC-98 (C1) was answered 2026-08-01: serif everywhere.*

## Linear conventions — read before touching the board
`Todo` = not started · `In Progress` + **`Needs Review`** = needs Scott · `Awaiting` = an agent
is actively on it **or** it's blocked on something **external** · `Backlog` = someday.
**Never park internally-blocked work in `Awaiting` — that's `Todo`.** When you need Scott's
input, set `In Progress` + `Needs Review` (both) so it surfaces in his filter, and comment what
he's being asked to look at. Full rule: [`../working-preferences.md`](../working-preferences.md).

**Currently awaiting Scott (7):** SC-100 (kit approach), SC-105 (font tokens + slab — now
coupled to SC-112), SC-106 (taste-calls) · SC-76 (close confirm), SC-84 (zoom-dot recheck),
SC-77 (site check-in), SC-78 (Fable planning effort — looks complete, confirm close).
**SC-112** (customizable fonts) is filed but not release-gating — Scott to confirm that call.

## Steel UI parity — gotchas & lessons
- **Verification command shapes, devbox wrapping, and the freeze/parity mechanics** now live
  in the `dse-verify` skill (`.claude/skills/dse-verify/`) — read it before gating any DSE
  change.
- **Every new Steel CSS rule** must carry `[data-dse-theme='steel']:not([data-dse-print="on"])`
  or it changes the frozen `*--legacy-*`/`*--steel-print` shots. Only unfrozen steel-dark/light
  shots may change.
- **The parity gate covers only the 12 card-family pairs** (no site counterpart for plugin-only
  families), so C1's coherence can only be verified by **reading the shots**, not the gate.
- ~~**C1 preview A/B is ephemeral**~~ — **regenerated 2026-08-01 and preserved** at
  `.superpowers/sdd/shots-c1-ab/{before,after}/` (6 families, steel-dark). Note `.superpowers/`
  is gitignored: copy anything you need to keep out of it before removing a worktree.
- **Plan-22 baseline refs are pre-renumber**: it cites `f5923f8` / "6.0.0" / "jest 2010" — the
  build is now `b7ea4af` / 7.0.0; treat those as "current dse main" and re-verify counts.

## Steel UI parity — verification commands
```bash
cd /home/scott/code/steelCompendium/workspace
git status -sb | head -1                                    # main …ahead 1 (unpushed plan-22 docs)
git log --oneline origin/main..main                          # the plan-22 docs commit only
git -C draw-steel-elements rev-parse --short HEAD            # b7ea4af (or later)
git -C draw-steel-elements merge-base --is-ancestor f5923f8 HEAD && echo "Steel work present"
ls docs/superpowers/dse-overhaul/plans/2026-07-27-plan-22-steel-body-text-coherence.md
# Re-verify Steel gates at current main (do this in a FRESH worktree, never the main checkout):
#   devbox run -- bash -c 'cd <wt>/draw-steel-elements && npm run tsc && npx jest 2>&1|tail -3 && npm run parity 2>&1|tail -3'
```

---

# Handoff — 2026-07-27 addendum (⚠️ 6.0.0 is RETIRED — the plugin's next major is 7.0.0)

**Read this before acting on SC-11 below.** On 2026-07-07 the `6.0.0-rc1` release
candidate was published to `draw-steel-elements` as a **regular** GitHub release (not
marked pre-release). Consequences: Obsidian auto-updated existing users onto the RC
(~120 downloads), and around 2026-07-21/22 the plugin was **delisted from the Obsidian
community store** (`6.0.0-rc1` is not a valid `x.y.z` plugin version, and the registry
is now auto-mirrored by Obsidian's backend).

**Recovery (done 2026-07-27):**
- Deleted the `6.0.0-rc1` release + tag.
- Published **`6.0.1`** — byte-identical to 5.1.1 (tag on the 5.1.1 commit, manifest
  patched to 6.0.1) — so RC users get pulled back to stable via a normal update.
  6.0.1 chosen over 6.0.0 so version comparison beats an installed `6.0.0-rc1`.
- Plugin main: root `manifest.json`/`versions.json` → 6.0.1 (latest released);
  `package.json` → 7.0.0 (dev target); CHANGELOG/docs/deprecation strings renumbered
  (migration guide is now `docs/migrating-to-7.md`; the `roles:`/`ancestry:` shim and
  the legacy sync-command alias are now removed in **8.0.0**, not 7.0.0).
- Awaiting automatic re-listing in `community-plugins.json` (Obsidian's mirror runs
  ~hourly). **If still absent after ~2026-07-29**, contact Obsidian: resubmit via
  community.obsidian.md or ask in Discord `#plugin-dev` (the release is fixed; the
  listing needs their side).

**Rules going forward:** the version `6.0.0` is permanently retired — never cut it.
The overhaul release (everything the 2026-07-20 handoff below calls "6.0.0", and
everything Linear calls the 6.0.0 wave) ships as **7.0.0**. Scott has ruled the
current build is **not ready to release** — do not cut 7.0.0 without his go. Betas:
use BRAT, or at minimum tick "Set as a pre-release" and keep manifest versions
strictly `x.y.z`.

---

# Handoff — 2026-07-20 (DSE 6.0.0 wave LANDED + DEPLOYED · SDK 3.0.0 on npm · only the plugin release cut remains)

## Where things stand (everything verified)
The entire DSE 6.0.0 wave is **landed, deployed, and live**:
- **`steel-compendium-sdk@3.0.0` on npm** (Scott published 2026-07-20). The unpublished
  3.0/3.1/3.2 line was collapsed into one 3.0.0 (consumer-safety note in its CHANGELOG:
  2.x version-range/tag consumers unaffected). v3 tip includes the reader's
  second-role-token warning (+5 tests, 407 total).
- **`draw-steel-elements` main @ `01822bd`** — the full 6.0.0 build (F2+D6+D8+D7 + HFS
  Steel theme, 32 elements), SDK pinned to npm 3.0.0. Gates green against the published
  SDK: tsc · jest 1981 · shots 295 (zero drift). Release-ready.
- **`steel-etl` main @ `e7ec4a2`** — all site/data work incl. the 2 cherry-picked DSE
  generator fixes (#25 Children copy + kit dedup) and the `sbIsland.Eyebrow` rename.
- **Deployed 2026-07-20** (Scott's go, full `just deploy` + manual completion):
  data-unified `012d474d` + release **`v4.20260720213840`** · SCC API `8d21cd8a` ·
  v2 site `55148acee4` — verified live by curl (malice bands, class back-links,
  SC-86/87 unlinks all serving).
- Workspace main: CHANGELOG has a dated **2026-07-20** deploy section; plan docs 16–19
  brought over from the f2 branch; handoff current.
- Linear: SC-1/2/3/6/10 (features) + SC-13/86/87 → **Done**. SC-11 = the release cut.

## The one remaining step (Scott): SC-11 — cut the plugin major (was 6.0.0, now **7.0.0** — see 2026-07-27 addendum; NOT ready per Scott)
Plugin main `01822bd` is release-ready (manifest/LICENSE/lint clean — see
`.superpowers/sdd/sc-11-audit-report.md` for the audited checklist + exact commands):
```bash
cd draw-steel-elements   # main checkout, on main @ 01822bd
npm run build            # produces main.js + styles.css
# bump manifest.json/versions.json to 7.0.0 (currently 6.0.1, the recovery release), then:
gh release create 7.0.0 main.js manifest.json styles.css --title "7.0.0" \
  --notes-file <(sed -n '/^## 7.0.0/,/^## 6.0.1/p' CHANGELOG.md | head -n -1)
```
Users then update in Obsidian and re-sync the compendium (guide:
`docs/migrating-to-7.md`). No community-catalog PR needed (plugin id unchanged).

## Loose ends (small, non-blocking)
- ~~**f2 worktree**~~ — **removed 2026-07-31**, verified fully landed; its SDD ledger + briefs
  were preserved to `docs/superpowers/dse-overhaul/build-ledgers/`.
- The stale **origin** branches (`f2` in plugin/steel-etl/superproject, plus `sc10-steel`,
  `sc4-init-fix`, `d4-prefs`, `d5-rolling`, `d9-authoring`, `dse-framework`) can all be deleted —
  everything is on main. Not done yet; purely cosmetic.
- Scott taste checks, whenever: statblock-head crest deviation (1-line revert,
  flagged in SC-10/plan 19), SC-76 close confirm, SC-84 zoom-dot recheck.
- FOLLOWUPS: only #2/#3 (settings-panel design, dormant) remain open.

## Gotchas & lessons (this window — keep)
- **wt-finish/wt-rm** (memory: wt-finish-footguns): devbox swallows recipe exit codes —
  never chain `wt-finish && wt-rm`; run from the MAIN checkout; verify origin log before
  wt-rm; clean generated churn first.
- **Stale-worktree landings**: a long-lived worktree's superproject pins go stale as main
  advances — `wt-finish` would REVERT other submodules. Land scoped: push only the
  submodules the branch uniquely advances (FF-check first), cherry-pick where diverged.
- **Deploy recipe**: `just deploy` steps cd into sub-repos that have their own justfiles —
  recipe-internal `just` calls must anchor `-f "$root/justfile"` (fixed c54676c after it
  aborted the first full deploy at release-data; the deploy was completed manually:
  release-data → deploy-api → deploy-v2).
- deploy churn: restore (never commit) org-site API-timestamp + devbox.lock dirt.
- GitHub Pages lags the gh-pages push by a few minutes (`gh api repos/<o>/<r>/pages/builds/latest`).

## Verification commands
```bash
cd /home/scott/code/steelCompendium/workspace && git status -sb | head -1
git -C draw-steel-elements log --oneline origin/main -1   # 01822bd
git -C steel-etl log --oneline origin/main -1              # e7ec4a2
npm view steel-compendium-sdk version                      # 3.0.0
gh release view --repo SteelCompendium/data-unified --json tagName -q .tagName  # v4.20260720213840
curl -sL 'https://steelcompendium.io/v2/Browse/monster/devil/devil-clerk/' | grep -c 'Malice Features'  # 1
```
**Resume protocol:** verify the above; if SC-11 is cut (gh release 7.0.0 exists on
draw-steel-elements), mark SC-11 Done and archive this wave; otherwise the board is
clear — nothing is blocked on an agent.

## 2026-08-10 (evening) — Scott's bug-hunt wave 1: settings parity (SC-146 / SC-123)

Scott filed SC-140–146 from his manual bug hunt. He directed: start with the Statblock
Display settings; SC-146 + SC-123 both worked now (he doesn't care which ticket carries
what). SC-140/141/143/144/145 remain queued (Todo, untouched).

- **SC-146: LANDED, In Progress + Needs Review (close-out ask posted).** dse main
  `9083dbe`, ws merge `5b766a2`, bookkeeping `88a34ef`. Full pipeline: audit (ledgered at
  docs/superpowers/dse-overhaul/build-ledgers/sc146/) → 7 fixes → adversarial review
  (Critical: gridc label/value inversion under Steel) → fix round → delta re-review LAND.
  Battery at landed sha: tsc/lint clean · jest 2514+1skip/159 · shots 254 · freeze
  **149/149** (widened 137→149 additions-only for 4 new statblock pref fixtures;
  recorded dated in dse-verify SKILL.md; backup freeze-baseline.sha256.pre-sc146-fixround-bak)
  · parity 0/0/16.
- **SC-123: fix round 1 + rebase IN FLIGHT (Awaiting).** Worktree `sc123-settings-ports`.
  Implementation landed 7 new prefs (kwUsage, distTarget, sbCharLine, sbCharBox, sbVillain,
  fbFeatureStyle, fbStats) via conditional DOM — default output proven byte-identical
  (40-render DOM diff) — presets widened 4→9. Review: 4 Medium (worst: per-block override
  of conditional-DOM keys renders corrupt "+2Might") + 9 Low; fix-round agent has findings
  + post-fix rebase instructions (keep-both merges; adopt ◆ separators for fb flat;
  battery vs 149-line baseline; any new frozen names reported for orchestrator to apply).
  Parked for Scott at gate time: preset migration (existing Sourcebook/Index users derive
  "Custom") and the 2 site-divergent defaults (sbCharLine, sbVillain — distTarget claim was
  an audit error, corrected). FOLLOWUPS #54 (villain band) is DONE by this work — flip the
  status line at SC-123 landing.
- **Board sweep per Scott:** SC-120 + SC-65 added to DSE 7.0.0 project (SC-65 related to
  SC-142/144). SC-124/127 deliberately left out (print-export territory, Scott's SC-4
  ruling); SC-126 left out (QA infra).
- **Open question to Scott (conversation, no ticket yet):** display-family authoring
  surface — recommended collapsing ds-kit/ds-class/… into one reference-first `ds-card`
  before 7.0.0 (schemas are already public in the SDK npm as a DATA contract, but the
  plugin authoring contract is uncommitted and the family has never shipped; frees
  ds-class for his future character-management vision). Awaiting his call; if approved,
  file a ticket in DSE 7.0.0 and orchestrate.
- Main checkout: stray untracked draw-steel-elements/compendium-manifest.json (from
  Scott's build) removed pre-landing.

### SC-123 LANDED (same evening, later)
dse main `e141582`, ws merge `b6e805a`. Fix round cleared all 4 Medium + cheap Lows
(perBlock warn-and-ignore for the 3 conditional-DOM keys; print consistency; legacy border
fallbacks; distTarget default corrected everywhere + dated §8 correction appended to the
SC-146 audit), rebased over SC-146 cleanly (presets verified carrying both sides), fb ◆
separator twin added, delta re-review LAND (all live-probed). Battery at landed sha:
tsc/lint clean · jest 2540+1skip/159 · shots 314 · freeze **188/188** (orchestrator applied
+36 SC-123 variants +3 hero-sparse pre-existing gap-fix at landing; recorded in dse-verify
SKILL.md; backup pre-sc123-landing-bak) · parity 0/0/16. FOLLOWUPS #54 → DONE.
SC-123 → In Progress + Needs Review; Scott's open calls on the ticket ask: preset migration
(existing Sourcebook/Index users derive "Custom"), 2 site-divergent defaults (sbCharLine,
sbVillain — rec: leave), sticky-header + link-toggle defer proposals, per-block support for
conditional-DOM keys (feature, own ticket if wanted).

### Display families ruled INTERNAL for 7.0.0 (Scott, 2026-08-10/11) + SDK beta notices landed
Scott's rulings on the ds-* display family (conversation): keep the ten elements but
**internal** — no verbose schema docs in the DSE plugin (requirement pinned on SC-142);
reference-by-SCC is the story (already live-resolving + offline via synced vault copy;
no staleness gap — only the "Insert compendium block" SNAPSHOT command bakes YAML).
ds-card: NOT adding (internal marking makes it unnecessary). data-sdk-npm `v3` now at
`a4c2a3e`: 10 family schemas (ancestry/career/class/complication/condition/culture/kit/
perk/title/treasure) marked "BETA — subject to change without notice" (README stability
section + schema descriptions + model comments + integration.md); statblock/feature/
featureblock untouched/stable; 407/407 tests green. ws merge `ba74ec1`.
PENDING Scott's go: remove display families from the snapshot insert command in 7.0.0
(recommended; reference + inline-link inserts stay; sb/feature/fb keep snapshots).

## 2026-08-11 — Scott's 5-hour go: 7.0.0 ticket sweep (autonomous window)

Scott: "Go for implementing the things/tickets we talked about that are to be included in
7.0.0... If you finish those tickets, you can start working on the other tickets I added
today... mostly bug fixes and I dont think they need much (or any) approval from me."
Convention this window: bugs land + go Done with evidence (he vetoes by reopening).

**LANDED + DONE (dse main progression e141582 → 20a78e2):**
- SC-143 `94cfb17` — kit band-heads 12.8px→16px (rem-root conversion miss; orchestrator-
  eyeballed in lieu of review per right-sizing).
- SC-140 `c196222` — sync-status live refresh (ManifestStore.onChange + live mount on the
  SC-131 cleanup contract). FOLLOWUPS #63 filed (sync buttons lack busy state).
- SC-145 `5abfa62` — authoringAnchor() seam; pencil inside card everywhere; hr buttonless.
  Freeze widened 188→200 (12 lines, review-verified, recorded in dse-verify).
- SC-141 `23ed677` — FEATURE_TYPE_RE claims ability/trait (716 files were unreferenceable
  by code!); slug twin tie-break (92 keys); FEATUREBLOCK_TYPE_RE claims dynamic-terrain;
  action-chip actionTypeOf; featureblock feature_type SHIM (→ SC-155 upstream ticket:
  SDK fromDTO throws on all 152 corpus featureblocks). SC-156 filed (hero example.yaml
  ships 2 invalid codes; needs 9-line sanction).
- SC-149 `20a78e2` — ds-scc catch-all live; ten typed aliases + ds-rule retired (ds-rule =
  orchestrator ruling, flagged for Scott veto on ticket); friendly notice cards; insert
  routing on shared family regexes; H-1 element-restamp with stylesheet-parity oracle.
**Earlier same evening:** SDK beta notices landed (data-sdk-npm v3 a4c2a3e); SC-150/151
filed (Backlog); SC-142 carries thin-docs + snapshot-rationale requirements.

**IN FLIGHT:** SC-144 legacy-theme removal — implementer executing the 7-phase plan
(.superpowers/sdd/sc144/sc144-removal-plan.md; KEY: legacy IS the unscoped base, zero CSS
deleted; freeze 200→66 steel-print-only via sc144-freeze-baseline-66.txt + skill patch
file, orchestrator applies both at landing; silent settings migration). Then review →
land. THEN: SC-142 + SC-65 docs (after SC-144 to avoid docs/ conflicts).
**Board after this window:** 7.0.0 project has SC-11 (cut, Scott), SC-135 (parked),
SC-146/SC-123 (landed, Needs Review asks pending Scott), SC-156 (needs sanction),
SC-120 (design-gated), SC-142/SC-65 (docs, queued), SC-144 (in flight).

### Window complete (2026-08-11 early AM): 8 landed, board clear except Scott-gated items
Final landings after the last entry: **SC-144** `73b156d` (legacy theme removed; freeze
RETIRED 200→66 steel-print-only — new regime documented in dse-verify SKILL.md;
check-freeze.sh patched; FOLLOWUPS #49 archived, #57 rewritten print-only, #64 sweep filed;
workspace CHANGELOG bullet) and **SC-142/SC-65 docs pass** `cbf17fa` (README rewritten with
install/migration; 4 new pages — writing-blocks, settings, hero-suite, gm-trackers; all 22
elements documented; display families named nowhere; snapshot-why present; SC-65's legacy
readme content gone). dse main final: `cbf17fa`. Battery at final: jest 2686 · shots 200 ·
freeze 66/66 · parity 0/0/16 · tsc/lint clean.
**For Scott (Needs Review):** SC-146 + SC-123 close-outs, SC-142 (accuracy pass landed —
decide if the tutorials/screenshots ambition is phase-2 or pre-7.0.0; ALL screenshots
except roll.png are stale, list in the sc142 ledger; regeneration needs his display).
**Scott-gated remainders:** SC-11 (cut), SC-135 (parked), SC-156 (9-line sanction),
SC-120 (design), SC-155 (upstream SDK/ETL pick). No worktrees except sc142 (remove after
his review if he wants screenshot work in it — actually removed; regenerate if needed).

## 2026-08-11 (day) — Scott's review round + the camera dividend

Scott returned comments on 107/146/142. All actioned; dse main now `4615db6`:
- **SC-107** — his earlier "approved" had landed but the Done save silently no-op'd; state fixed.
- **SC-146 round 2** — his 3 findings: ledger = NO defect (stale build; site measured identical
  ×0.8 rem-root; the 4th cell = With Captain, which the SITE drops → SC-157 filed); flat
  separator now the site's full fading-lines recipe; head-notch clearance fixed screen+print.
  Re-review LAND pending his sanction of a 17-line steel-print rebaseline (pure ~9px vertical
  shift, forensically verified; rebaseline-17.txt in sdd/sc146/round2/). **GATED: In Progress
  + Needs Review — awaiting "sanctioned", then land worktree sc146-round2 (branch kept;
  worktree ALIVE, commit a9e3ac5 + auto-rebases cleanly).**
- **SC-142 phases 2a+2b LANDED** — headless docs-shots pipeline (Xvfb; obsidian-shots now
  headless too; 40 images automated) + six tutorials (Getting Started etc., camera can shoot
  Obsidian's own UI). GATED: Needs Review — Scott to read Getting Started, then Done.
- **Camera dividend: 3 real bugs found by pointing real cameras at the product** —
  SC-158 (sidebar _dse_anchor corrupted ds-scc; strictBody fix LANDED+Done, `4120f47`),
  SC-159 (search modal rows had NO CSS; fix LANDED+Done, `4615db6`; FOLLOWUPS #66 filed:
  dead --dse-* tokens outside element roots, no gate sees them), SC-157 (site drops
  With Captain — Todo, site-side). FOLLOWUPS #65 (same-code sidebar bind) also filed.
- **Session note:** hit the 200-subagent cap; continuing via SendMessage RESUMES of prior
  agents (works fine). New sessions reset the cap; CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION
  raises it.

**Awaiting Scott:** SC-146 sanction (then land sc146-round2 — the ONLY live worktree),
SC-142 confirm, SC-123 rulings, SC-158's no-migration veto window, SC-11 cut, SC-135,
SC-156 sanction, SC-155/SC-157 scheduling.

### SC-146 SANCTIONED + ROUND 2 LANDED (Scott: "146 is good to go")
dse main `3a9242f`, ws `5cccff3`. Freeze 66→67 (17-line sanctioned rebaseline + with-captain
widening; recorded in dse-verify SKILL.md; backup pre-sc146r2-bak). Battery at landed sha:
jest 2698+1skip · shots 203 · freeze 67/67 · parity 0/0/16. SC-146 → Done. No live worktrees.
Scott reviewing: SC-142, SC-123, SC-158 veto window.

### SC-123 rulings executed, defaults flip LANDED — SC-123 → Done (2026-08-12/13)
Scott's 4 rulings (his SC-123 comment; his "sc-132" messages were a typo): no preset
migration; defaults FLIPPED to site parity (sbCharLine 'two', sbVillain 'banded' —
"nobody has this code yet... do the correct thing"); sticky header → SC-160 (7.0.0, spec'd);
link toggle dropped; per-block structural → SC-161 (Backlog). Flip landed dse `221acc9`
(review: zero findings; 18-line statblock-family print rebaseline applied, count 67,
recorded in dse-verify; backup pre-sc123-defaults-bak). FOLLOWUPS #67 (steel preset ≡
defaults coupling). jest 2702 · shots 203 · freeze 67/67 · parity 0/0/16.
SC-158 veto window closed (Scott: "sc-158 is fine"). Remaining at Scott: SC-142 Getting
Started read-through, SC-11 cut, SC-135, SC-156.

## 2026-08-16 — SC-163: dse branching model changed (develop = mainline, main = 6.0.1)
Scott's directive executed with all gates green: origin/develop = full 7.0.0 line
(efdced2, incl. new plugin-ci develop trigger); origin/main FORCE-RESET to the 6.0.1 tag
(0645aca) so the gh-pages docs deploy (ci.yml, main-push-triggered) shows released content
only; main-7.0-backup (221acc9) kept as belt-and-braces. .gitmodules dse branch → develop
(all just machinery follows); workspace pin bumped to efdced2; local main checkout
submodule now ON develop; git-workflow.md owns the policy. **ALL FUTURE dse LANDINGS
TARGET develop** (wt-finish does this automatically now); at a release Scott FFs main to
the release sha (docs deploy fires) then tags. In-flight wave (sc147-inserts,
sc153-sidebar-dup, sc154-tracker-layout, sc152-sheet-styling — cut from 221acc9, an
ancestor of develop) lands normally onto develop with the usual rebase.

### 2026-08-16 — SC-165 sanctioned (Scott: "sc-165 sanctioned")
SC-165 (strip render-inert `metadata:` from snapshot insert output; synced files unchanged)
is greenlit for 7.0.0. Spawn cap means it queues for the first identity that frees, in the
dispatch queue with SC-160 (sticky header). In flight right now: SC-153 review (aab4d301),
SC-154+162 impl (a1984a), SC-164 mike impl (a13092b), SC-135 phase 1 impl (a4c1daa);
SC-152 independent review also queued (must not be aab4d301, its author). Still gated on
Scott: SC-156 3-line print sanction (unblocks landing sc147-inserts → closes SC-147/148/156).

### 2026-08-16 — SC-164 LANDED+Done; SC-154 impl complete; agent pool down to 2
SC-164 mike-versioned docs landed to develop (`9bb24c3`, ws a3ed2e8; ledger preserved).
Live gh-pages verified (root→latest, /dev/ banner, 14 legacy deep-link redirects; rollback
sha 5d662f0 on the ticket). Two flags on the ticket for Scott: main lacks branch protection
(stray pre-release push to main runs the OLD gh-deploy --force and wipes mike's layout) and
main's manifest.json (5.1.1) ≠ its tag (6.0.1) — self-heals at the 7.0.0 manifest bump.
SC-153 review returned FIX ROUND (Major: "Open in sidebar" regenerates the fence and
destroys live combat state; Medium: orphan panel after user deletes fence) — fix round 1
dispatched to aab4d301 (reviewer-as-fixer; original implementer transcript gone); LOW/INFO
deferred as FOLLOWUPS #68/#69. SC-154+162 impl complete on sc154-tracker-layout (326a8d5,
6 measured layout fixes + shield/skull fallback icons; 2-file steel-print freeze delta,
hashes at .superpowers/sdd/sc154/rebaseline.txt — needs Scott sanction at landing).
**Agent pool: a1984a + a13092b transcripts EXPIRED; spawn cap still 200/200 (fresh spawn
retried+refused). Live: aab4d301 (SC-153 fix), a4c1daa (SC-135 ph1).** Queue: SC-152 review
(MUST be a4c1daa — aab4d301 authored), SC-154 review (either), SC-153 re-review (prefer
not-aab4d301 or orchestrator), SC-165 impl (sanctioned), SC-160 impl. Stale sc133-134-bugs
worktree removed (tickets Done 08-08, tip ancestor of develop, trees clean).

### 2026-08-16 (cont) — SC-153 fix round 1 green; SC-167 filed; aab4d301 → SC-154 review
SC-153 fix `ff56aca` on sc153-sidebar-dup: bind-don't-rewrite (state survives re-press),
orphan-panel sweep (`stillAddressable`); full battery green (jest 2712+1skip · shots 203 ·
freeze 67/67 · parity 0/0/16), can-fail proven both directions. Fixer=reviewer (aab4d301),
so the SCOPED RE-REVIEW of 102b43c..ff56aca(+docs note) needs DIFFERENT eyes — queued for
the post-restart fresh pool. SC-167 filed (Backlog: explicit re-sync action; SC-153 ships
the site-docs snapshot note per the docs-clarity rule — aab4d301 adding it to the branch
now, then starting the SC-154+162 adversarial review). Scott plans a session restart to
reset the spawn cap once in-flight agents drain.

### 2026-08-16 (late) — pool DRAINED; two Scott gates live; safe to restart session
SC-154 fix round 1 done (`32236ed`: quick-add widths 6em/9.5em, placeholders verified
complete BY PIXELS; battery green; rebaseline.txt regenerated — encounter hash unchanged
from round 0, initiative moved). Evidence preserved to .superpowers/sdd/sc154/evidence/
(scratchpad dies with the session). SANCTION ASK LIVE on SC-154 (In Progress+Needs Review,
3 inline images). FOLLOWUPS #71 (input width ≡ placeholder coupling). SC-135 phase 1 DONE
on sc135-links (`51c3f18`, battery green +19 tests, docs section in) but the implementer
found LP links are CM6 spans, not anchors — the handler may not fire on the PRIMARY bug
surface; 30-SECOND MANUAL TEST ASK LIVE on SC-135 (In Progress+Needs Review). Its agent
died at the finish line on the usage-window limit (resets 2:10am ET) — work was already
committed. **Both agent identities now idle/dead — NOTHING in flight; Scott can restart
whenever.** Post-restart queue: SC-153 scoped re-review (102b43c..a0c23e4, fresh eyes),
SC-154 scoped re-review (326a8d5+32236ed, fresh eyes), SC-152 review (NOT aab4d301),
SC-165 impl (sanctioned), SC-160 impl. Scott gates: SC-156 sanction, SC-154 sanction,
SC-135 LP click test, SC-152 taste gate (post-review), SC-11 cut.

### 2026-08-16 (later) — Scott returns: SC-154 round 2 wanted; SC-135 LP confirmed broken
Scott on SC-154: "still looking really rough" — comprehensive spacing pass required
(3 named examples + "other issues"); round-2 brief at .superpowers/sdd/sc154/round2-brief.md;
sanction ask superseded (hashes will move again). SC-154 → Todo (no agent free; aab4d301
transcript EXPIRED). Scott's LP test + pasted DOM confirmed SC-135 concern #1: cm-link
spans, no anchor — phase 1b (CM6 EditorView extension: posAtCoords → link-at-position →
same actions; keep DOM handler as safety net; end-to-end xdotool proof required) dispatched
to a4c1daa (RESUMED fine — the usage-limit death was transient). SC-135 → Awaiting.
Pool: a4c1daa on SC-135 1b; NOTHING else live. Queue: SC-154 round 2, SC-153+SC-154
re-reviews, SC-152 review, SC-165, SC-160.

### 2026-08-16 (night) — SC-135 phase 1b DONE end-to-end; a4c1daa → SC-154 round 2
Phase 1b `5e56f6a` on sc135-links: CM6 extension (sccLinkAtPos.ts pure resolver +
sccLinkCm6.ts registerEditorExtension, Prec.highest REQUIRED — Obsidian's core mousedown
otherwise swallows it silently; recorded as a repo footgun candidate). PROVEN twice on
real Obsidian with OS-level clicks: folded-LP plain click navigates; raw-syntax plain
click only moves cursor; Ctrl-click navigates; Source-mode Ctrl-click navigates. Battery
green (jest 2742+1skip/169, shots 203, freeze 67/67, parity 0/0/16). Concern: popout CM6
coverage reasoned, not e2e-verified. SC-135 → Todo (done pending independent review+land;
a4c1daa authored BOTH phases — review needs different eyes, post-restart). a4c1daa now on
SC-154 round 2 (Awaiting). Queue unchanged otherwise.

### 2026-08-16 — SC-169 (element menu panel) written up; rulings taken; spec phase queued
Scott filed SC-169 (7.0.0): standard hover menu panel + whole-element collapse for HFS
containers. His 4 rulings recorded on the ticket (collapse = YAML default + session
toggles, never note-writes; edit icon gated by authoringControls; card-like opt-in only;
mobile = always-visible panel + top space, Platform.isMobile). Spec-phase brief at
.superpowers/sdd/sc169/spec-brief.md — dispatch when capacity frees (taste gate before
rollout). Queue: SC-154 r2 (in flight, a4c1daa) → re-reviews 153/154/135 → SC-152 review
→ SC-165 → SC-160 → SC-169 spec.

## 2026-08-16 (session restart) — spawn cap RESET; full parallel fan-out
Scott restarted the CLI (/resume); cap confirmed reset (fresh spawns work). Killed agent's
SC-154 round-2 partial work (uncommitted view.ts + styles-source.css, tsc/lint clean) left
in the worktree — new implementer told to build on it critically, not discard. SIX agents
live in parallel: SC-154 round 2 (impl, from partial), SC-153 scoped re-review
(102b43c..a0c23e4), SC-135 phases 1+1b review (efdced2..5e56f6a), SC-152 review
(221acc9..3e67b60), SC-165 impl (new wt sc165-snapshot-meta off develop 9bb24c3),
SC-160 impl (new wt sc160-sticky-header off 9bb24c3). Linear: SC-165/160/135/154 Awaiting.
Still queued: SC-169 spec phase (brief at .superpowers/sdd/sc169/spec-brief.md).
Scott gates open: SC-156 sanction (sc147-inserts landing), SC-154 sanction (after r2),
SC-152 taste (after review), SC-11 cut.

### 2026-08-16 (late) — three reviews back, three fix rounds live; SC-170 filed
SC-153 re-review: code LAND, 3 text/edge fixes (stale CHANGELOG line, misleading Notice on
"Create tracker block", orphan sweep must skip degraded ds-scc panels) → fix round 2 to the
reviewer. SC-135 review: FIX ROUND — H-1 middle-click navigates TWICE (mousedown+auxclick
both fire; delete auxclick), M-1 docs sentence broken, M-2 phase-1b tests vacuous (reviewer
proved real CM6 jsdom coverage feasible), L-3 multicursor gating, L-6 popout Set leak → fix
round to the reviewer; L-1/L-2/L-4 deferred as FOLLOWUPS #72; Prec.highest requirement
CONFIRMED by execution; CM6 correctly external in esbuild. SC-152 review: FIX ROUND — H-1
ds-hero double-plated (.dse-hero already IS the plate), H-2 heroic-resource/surges crop
because their padding selectors are DEAD (class on root vs descendant selector), H-3 real
@media print gets the full Steel plate — PRE-EXISTING, filed SC-170 (7.0.0, Todo), M-1
canvas-character-sheet.png stale (obsidian-sourced) → fresh fix-round agent (reviewer
transcript expired). Live: SC-154 r2, SC-153 fr2, SC-135 fr1, SC-152 fr1, SC-165, SC-160.
Queued: SC-169 spec, SC-170.

### 2026-08-16 — SC-165 LANDED to develop (`c39cf4f`) + Done
Review LAND (render fidelity proven byte-identical across 3 families; stronger than the
branch's own proof); text-only fix round (docs no longer overclaim; fidelity assertion
adopted as 3 permanent tests, can-fail proven — it catches deny-list overreach the delete
sweep structurally cannot). ws 30733d1; ledger preserved. develop moved 9bb24c3→c39cf4f:
in-flight branches cut from 9bb24c3 (sc160, sc169) rebase trivially; older ones
(sc147/152/153/154 from 221acc9, sc135 from efdced2) rebase at landing as usual —
CHANGELOG adjacent-hunk conflicts expected (keep-both). Reviewer footgun recorded in
dse-verify (double-quoted \$? through devbox reports false 0). Load-sensitive jest suites
noted: settings-tab/settings-preview time out at 5s under CPU saturation — re-run before
believing red there. Live: SC-154 r2, SC-153 fr2, SC-135 fr1, SC-152 fr1, SC-160, SC-169.
Queued: SC-170.

## 2026-08-17 (early) — SC-153 LANDED (with an INCIDENT); usage window killed 4 agents
**SC-153 landed to develop `a2fc374` + Done** (ws 6bdc630, ledger preserved). Rebased
221acc9→c39cf4f clean; jest 2729 = 2714+15 (SC-165) exact.
**INCIDENT:** wt-finish pushed sc153 to dse **main** (0645aca→a2fc374) — the sc153
worktree's superproject predates SC-163 so its .gitmodules said `branch = main`.
Recovery, all lease-guarded: dse main force-reset back to 0645aca (6.0.1); branch pushed
to develop; superproject gitlink conflict resolved by hand (merge 6bdc630, .gitmodules
kept develop). SECOND-ORDER: the restore push ran the OLD ci.yml (`gh-deploy --force`) →
gh-pages WIPED to a single mkdocs commit → force-restored to mike tip 0b3752f (latest=
6.0.1, dev, versions.json, redirects). Then found: **SC-164's develop→dev deploy has
FAILED in CI on every run** (checkout has no gh-pages → mike push non-FF) — SC-164
REOPENED (Todo) with the fix (fetch gh-pages before mike deploy); must land before SC-11.
Prevented recurrence: sc147/sc152/sc154 worktrees had the same stale .gitmodules → each
got a superproject-only "sync .gitmodules" commit; land-stack pre-flight step 0 added;
git-workflow.md documents both footguns.
**Usage window limit (resets ~1:50am ET / next window) killed 4 agents mid-task:** SC-154
r2 (was writing its Linear comment — check worktree for committed work), SC-135 scoped
re-review (battery green, mutation probes not started), SC-160 impl (mid harness
manifest), SC-169 spec (mid shoot.mjs). All resumable by SendMessage or fresh dispatch;
worktrees hold their state. SC-152 fr1 DONE (`4c92257`): hero un-double-plated, dead
resource/surges selectors fixed → 2-line print rebaseline (heroic-resource, surges)
NEEDS SANCTION; canvas-character-sheet.png stale-pending; SC-152 comment/ask NOT yet
posted (one image uploaded). Next: post SC-152 ask, resume the 4 killed agents, SC-164
CI fix, SC-170.

### 2026-08-17 — SC-164 CI fix LANDED (`e7442f2`) + Done; SC-154 r2 + SC-152 asks live
CI fix (shallow explicit-refspec gh-pages fetch before mike) landed to develop; the landing
push was the live test: **develop ci run SUCCEEDED (first ever)**, gh-pages 032d296 on top
of mike tip 0b3752f, versions.json = 6.0.1/latest + dev. SC-164 Done. SC-154 round 2 done
(`975fde6`, 12 defects incl. Scott's 3 = one root cause; 44-combo zero-inset sweep) — TASTE
+ 2-line print SANCTION ask live (In Progress+Needs Review). SC-152 fr1 done (`4c92257`) —
2-line print SANCTION + 2 taste calls ask live. Scott's queue: SC-154, SC-152, SC-156.
Live agents: SC-135 scoped re-review (resumed), SC-160 (fresh, from WIP), SC-169 spec
(resumed). Queued: SC-170. develop tip e7442f2 — all four in-flight branches now behind it
(rebase at landing; expected trivial except CHANGELOG keep-both).

### 2026-08-17 — SC-135 LANDED (`478f991`) + Done
Fresh-eyes re-review LAND (all fixes mutation-proven; L-6 popout cleanup leak-free; window-
close signature verified vs obsidian.d.ts); polish round (R-4 docs deferrals added per
Scott's clarity rule; two vacuous assertions made falsifiable — the popout one needed an
iframe, createHTMLDocument has no browsing context; R-3 teardown). Rebased efdced2→e7442f2
(CHANGELOG keep-both ×1); post-rebase jest 2790 = 2763+27 exact. wt-finish pushed submodule
OK then hit the superproject gitlink conflict again (old worktree superproject history) —
resolved by hand as before (ws 8950db7). NOTE for land-stack: worktrees whose superproject
branch predates several main merges will keep hitting this gitlink UU; resolution = checkout
the pushed tip in the main checkout's submodule, add, commit "merge <env> into main", push.
Session tally: SC-165, SC-153, SC-164, SC-135 landed+Done. Live: SC-160, SC-169. Scott's
queue: SC-154, SC-152, SC-156. Queued: SC-170.

### 2026-08-17 — SC-169 prototype at Scott's gate; SC-170 dispatched
SC-169 spec+prototype DONE on sc169-menu-panel (`1ac671a`, rebased on e7442f2): framework
chrome slot (`ElementDefinition.chrome`), withReference lifts it, `collapsed:` reserved
key + SessionStore toggles, mobile via Platform seam, panel absent from print (67/67 held),
24 new fixture names (widening pending, 8 print lines), jest 2758. Prototype on statblock/
hero/stamina; 13 evidence PNGs; Linear comment with A/B/C ownership options; orchestrator
eyeballed stacked + collapsed shots — matches Scott's spec. 5 open questions posted;
SC-169 In Progress+Needs Review. Rollout = follow-on phase after his calls. Concerns to
carry into rollout: ds-stamina double-collapse (old kit header), mobile top-space vs
card-anchored panel on stamina, mkdocs exclude_docs unvalidated locally, 3 rewritten
assertions need reviewer eye. SC-170 dispatched (wt sc170-real-print off 478f991).
Live: SC-160, SC-170. Scott's queue: SC-154, SC-152, SC-156, SC-169.

### 2026-08-17 — SC-160 LANDED (`c676d58`) + Done; freeze 67→72; SC-171 dispatched
SC-160 pipeline: impl (resumed from killed WIP) → adversarial review (real Obsidian Chromium
106; FIX ROUND: print guard inert (0,1,0) vs reveal (0,5,0), FOLLOWUPS #73 count wrong,
indent absent) → fix round (`@media screen` on reveal — one declaration path, composes with
SC-170; indent declined on evidence: Obsidian settings re-render moves DocumentFragment
children out → pinned) → fresh-eyes re-review LAND (print fix reproduces on Chromium 149
too; decline correct, stated reasons wrong) → text polish → rebased 478f991→c676d58 clean.
**Freeze widening APPLIED at landing: +5 statblock-sticky* print lines, 67→72, additions-
only proven, backup .pre-sc160-widening-bak, hashes from the REBASED tree; recorded in
dse-verify.** ws df9fb5c (superproject gitlink UU resolved by hand again — first attempt
short-circuited because the main checkout submodule hadn't fetched the new sha: FETCH
FIRST). SC-171 (color-mix sweep, 8 ungated decls; gate test that can see it) dispatched
(wt sc171-colormix off c676d58). Session tally: SC-165/153/164/135/160 landed+Done.
Live: SC-170, SC-171. Scott's queue: SC-154, SC-152, SC-156, SC-169.

### 2026-08-17/18 — SC-171 LANDED (`8b6064d`) + Done; SC-170 in scoped re-review
SC-171: review LAND (branch = base + 8 duplicated static decls, proven; floor before/after
reproduced on own Chromium-106 Obsidian; composes with SC-170); rider hardened the guard
(two-sided, rejects not()/non-color-mix or, parse-based neuter control — all mutation-
proven). Landed clean (fresh worktree, no gitlink UU); ws c6366f3; FOLLOWUPS #73 archived
to docs/followups-archive/2026-08-11-completed.md; SC-172 (Backlog) filed for the real-
engine floor probe. Deferred nit: styles-source.css doctrine comment says "both halves"
(now three). SC-170 fix round 1 done (`75a2ca4`: central snap() media derivation +
coverage assertion, 72-line widening deterministic, drift-pin test + --dse-font-controls
restored in print copy, (0,4,0) cascade test) → scoped re-review in flight; ORCHESTRATOR
DECISION: apply the 72-line realprint widening at landing (72→144; twin==realprint IS the
invariant to pin). Both usage-window kills this window resumed cleanly via SendMessage.
Session tally: SC-165/153/164/135/160/171 landed+Done. Live: SC-170 re-review.
Scott's queue: SC-154, SC-152, SC-156, SC-169.

## 2026-08-18 — SC-170 LANDED (`da96da2`) + Done; freeze 72→144 (realprint class); POOL DRAINED
SC-170: fix round → fresh-eyes re-review LAND (all mutation-proven; widening byte-
reproducible) → rebased c676d58→8b6064d (CHANGELOG keep-both) → post-rebase jest 2846 =
2836+10 exact, freeze 72/72, 72 realprint shots each == twin hash → **72-line widening
APPLIED (72→144), backup .pre-sc170-widening-bak; check-freeze.sh echo label updated
(backup .pre-sc170-bak); recorded in dse-verify incl. the NEW RULE: a sanctioned twin
rebaseline now moves TWO lines (twin+realprint) together.** ws c46d118 (gitlink UU by hand
again — fetched first this time). FOLLOWUPS #75. dse develop tip = da96da2.
**Session tally: SC-165, SC-153, SC-164, SC-135, SC-160, SC-171, SC-170 landed + Done (7).**
Filed this session: SC-167 (Backlog), SC-170 (done), SC-171 (done), SC-172 (Backlog).
NOTHING IN FLIGHT. Remaining 7.0.0 work is entirely Scott-gated:
- SC-154 (branch sc154-tracker-layout @975fde6): taste + 2-line print sanction
- SC-152 (branch sc152-sheet-styling @4c92257): 2-line print sanction + 2 taste calls
  (statgrid keep? skills collapse-by-default?) → then scoped re-review → land
- SC-156 (branch sc147-inserts): 3-line print sanction → land → closes SC-147/148/156
- SC-169 (branch sc169-menu-panel @1ac671a): prototype taste gate + 5 design calls → rollout phase
- SC-11: the cut (sequence: docs-shots pre-cut, manifest bump, main FF, tag — Scott's).
NOTE for those landings: sc154/sc152/sc147 worktrees predate develop moving 221acc9→da96da2
— rebase at landing (CHANGELOG keep-both; SC-152/154 print rebaselines: with the realprint
class now frozen, each sanctioned twin line moves its realprint sibling too → regenerate
both from the rebased tree and apply as PAIRS). Superproject gitlink UU expected on all
three (old superproject history) — fetch, checkout tip, commit "merge <env> into main".

### 2026-08-18 — SC-169 design round 2 dispatched (Scott's rulings)
Scott on the prototype: "basically what I was looking for". Rulings: consistent panel
placement across elements; panel must NOT cover the element border (winded/dying colored
borders were cropped); Q1 show all 3 options + a 4th "panel under the border"; Q2 keep
`collapsed:` AND support `collapsible:`/`collapse_default:`; Q3 remove ds-stamina's old
header (→ stamina print twin+realprint pair moves — needs sanction; agent writes
rebaseline.txt); Q4 collapsed = expand icon only; Q5 real resolved names; plus 2–3 HFS
style alternatives (his example: diagonal/chamfered left edge). Round-2 agent dispatched on
sc169-menu-panel (must rebase 1ac671a→da96da2 first; integrate harness params THROUGH
SC-170's central snap()). SC-169 Awaiting. Everything else still Scott-gated:
SC-154, SC-152, SC-156, SC-11.

### 2026-08-18 — SC-156 sanctioned → sc147-inserts LANDED (`3bc7685`); SC-147/148/156 Done
Scott asked "what is the ask" — the sanction comment led with hash mechanics; answered
plainly ("two words of text in the hero card; say yes"), he sanctioned. Rebase 221acc9→
da96da2 clean; jest 2853 = 2846+7 exact. First rebaseline under the twin+realprint pair
rule: 3 sanctioned twins → 6 hashes as 3 PAIRS (each pair identical, deterministic ×2),
regenerated from the rebased tree (the branch's old sc156-rebaseline.txt was stale by 6
landings + a class); count 144→144; backup .pre-sc156-bak; recorded in dse-verify. ws
00b40b9 (gitlink UU by hand, fetched first). Lesson → working-preferences.md "Lead with the
one-line ask". Session tally: SC-165/153/164/135/160/171/170/147/148/156 landed+Done (10).
Live: SC-169 round 2. Scott's queue: SC-154, SC-152.

### 2026-08-18 — SC-169 round 2 at Scott's gate (D+E1 shipped as default)
Round 2 `65c3aba` on sc169-menu-panel (rebased on da96da2; chrome loop routed through
SC-170's central snap()). Placement 10.00px on all 3 (harness-gated); border-not-covered
verified (orchestrator eyeballed winded stamina); old stamina header removed → 10-line
(5 pairs) rebaseline in .superpowers/sdd/sc169/rebaseline.txt — NEEDS SANCTION; options
A/B/C/D + styles E1/E2/E3 rendered as titled cards; collapsible/collapse_default supported;
expand-only + real names. Agent's "blocking: develop freeze fails on 6 hero lines" is a
FALSE ALARM: it measured at da96da2, but SC-156 (`3bc7685`) swapped exactly those 6 hero
lines while it worked — the branch renders the OLD hero; vanishes on rebase to 3bc7685.
SC-169 In Progress+Needs Review (letter picks + sanction). Nothing in flight.
Scott's queue: SC-169 picks+sanction, SC-154, SC-152.

### 2026-08-18 — SC-169 Scott picked "D and E3, sanctioned" → phase 3 (rollout) dispatched
E3 = "Hairline crown" (no chamfer; bright top hairline + upward shadow; most restrained) —
existed only in the evidence renderer, so phase 3 ships it as real CSS FIRST, then wave-1
(14 reference-capable families via lifted slot) + wave-2 (hero suite, GM trackers, counter,
characteristics, values-row, negotiation) rollout, DESIGN.md + user docs + CHANGELOG, stamina
5-pair rebaseline regenerated from the rebased tree (SANCTIONED — apply at landing as
pairs). Agent must rebase 65c3aba→3bc7685 first (SC-156 hero lines). SC-169 Awaiting.
Scott's queue: SC-154, SC-152.

### 2026-08-18 — SC-154 round 3 dispatched (control-cluster layout options)
Scott on round 2: "This looks great!" — remaining: the Malice/round/turn control cluster sits
ragged on the right with the left empty; "propose a few options for layout and I'll pick
one". Round 3 dispatched on sc154-tracker-layout (must rebase 975fde6→3bc7685; integrate
through SC-170's snap()): 3 fully-implemented options behind a fixture param (command bar /
two forged panels / expanding rail), full+500+300px, light+dark, recommendation; DEFAULT
UNCHANGED this round so freeze delta stays exactly the encounter+initiative PAIRS
(regenerate rebaseline.txt as pairs from the rebased tree). SC-154 Awaiting.
Live: SC-169 phase 3, SC-154 round 3. Scott's queue: SC-152 only.

### 2026-08-18 — SC-154 round 3 at Scott's gate; SC-169 phase 3 done → full review
SC-154 r3 `2795657` (rebased on 3bc7685): 3 options fully built behind hidden pref
`initControls` (default unchanged=stacked; allow-list tripwire demands deletion at pick):
1 command bar (RECOMMENDED), 2 two forged panels, 3 expanding rail; 30 shots + comparison
sheets; freeze delta still exactly the encounter+initiative PAIRS (byte-proven).
Orchestrator eyeballed the bands sheet. SC-154 In Progress+Needs Review (pick 1/2/3 +
sanction). SC-169 phase 3 `c15a4b4`: E3 real CSS; 31 opted in (incl. ds-scc — REVERSAL of
spec, justified: pipeline reads def.chrome off the block's own def); root-framed
box-in-a-box collapse fix; DESIGN.md + user docs; freeze delta exactly the 10 sanctioned
stamina lines; 5 new capture ids = widening candidates. Agent leaked FOLLOWUPS #76 into
main FOLLOWUPS (uncommitted) → committed as bookkeeping. FULL adversarial review dispatched
(31-element surface: note safety, ds-scc reversal, print invariants, placement across all
frames, lifecycle, real-Obsidian + PDF). Live: SC-169 review. Scott: SC-154 pick, SC-152.

### 2026-08-18 — SC-169 review: FIX ROUND (H-1 blocker); shared-checkout leak cleaned
Review: H-1 BLOCKER — ElementView.update() (rootEl.empty()+onMount) wipes chrome nodes
while data-dse-collapsed survives → collapsed element becomes an invisible zero-height
block, PERMANENT on pref-subscription rebuilds (Enable dice rolling), setCharacteristicProvider,
SidebarPanel.handleExternalChange; repro'd in real Obsidian. M-1 `collapsed:` on prose
bodies error-cards; L-1 ds-scc non-code body collapses to nameless bar hiding its notice.
Everything else LAND-quality: placement 10.00px on all 32, collapse clean on all 30, PDF
PASS (collapsed prints in full, no panel), ds-scc reversal judged RIGHT, 5 new ids
widening-ready. M-2 leak: agent wrote DESIGN.md/CHANGELOG into the SHARED main checkout →
moved into the worktree superproject (`42f444b`), main restored clean; orchestrate skill
footgun added (briefs must path workspace files to the worktree). Fix round dispatched to
the reviewer (framework-level re-mount after every rebuild + self-heal invariant + jsdom
pins + real-Obsidian re-verify). Live: SC-169 fr1. Scott: SC-154 pick, SC-152.

## 2026-08-19 — SC-169 LANDED (`062a109`) + Done; freeze 144→182; POOL DRAINED
Fix round (H-1 framework-level afterRender hook keyed on element ROOT — load-bearing for
RefUnwrapView child rebuilds; ensureCollapseInvariant; M-1 peel inside parse-failure catch
makes collapsed: work on reference/prose bodies; L-1 collapsible(ctx) veto) → fresh-eyes
re-review LAND (real-Obsidian H-1 closed across all rebuild paths) → polish (CRLF/True
peel parity via parseYaml; ds-rule dropped from user docs). Landed FF (no rebase): 10
sanctioned stamina swaps + 38-line widening (19 chrome/collapse ids × pairs; none had
ever been widened across the 3 rounds) → 182/182; backup .pre-sc169-bak; recorded in
dse-verify. ws 5712651 (CHANGELOG keep-both + gitlink UU by hand; DESIGN.md landed via the
worktree superproject after the leak fix). FOLLOWUPS #77 (stale main.js shadows main.ts
for jest — rm protocol in dse-verify). NOTE for landing hygiene: rm -f main.js styles.css
before any jest in a worktree.
**Session tally: 11 landed+Done** (165/153/164/135/160/171/170/147/148/156/169).
NOTHING IN FLIGHT. Scott-gated: SC-154 (pick layout 1/2/3 + sanction — branch @2795657,
hidden pref initControls to be DELETED at pick), SC-152 (2-line sanction + statgrid/skills
taste — branch @4c92257), SC-11 (the cut). Both branches predate develop 062a109 by many
landings — rebase at landing; SC-152/154 print rebaselines apply as PAIRS.

### 2026-08-19 — SC-173 (site: Talent Repel) LANDED to steel-etl main (`a59b5a4`)
User bug report → diagnosis confirmed (heading one level short escaping its grouping; the
TOC/prose symptom chain corrected by the agent: card-splice fails on the escaped heading).
6 headings fixed (Talent Repel + Stasis Shield + Universal Connection; Null L5 ×3), durable
`TestBookHeadingStructure` committed, registry byte-identical (3085), browser before/after.
Sweep found a BIGGER code defect: embed_cards.go:118 regex rejects headings with extra
data-attributes → 60 headings / 8 pages render as prose (Beastheart/Summoner/Fury) →
**SC-174 filed (High, Todo)**; Beastheart's 12 "ambiguous" level hits parked there (render
right once the regex is fixed). ws 7a0231b. SC-173 moved OUT of DSE 7.0.0 (Scott: mistake);
no site project exists — offered to create one. Ships on the next SITE deploy (Scott's).
NOTE: v2/docs on main is ~40 files stale from SC-138 — `git diff` vs committed generated
tree is not a review signal; use before/after regen snapshots. Live: nothing.
Scott's queue: SC-154 pick, SC-152; SC-174 is ready to dispatch on his word.

### 2026-08-20 — v2 SITE DEPLOYED (Scott-authorized): SC-173 live
`just deploy-v2` from clean synced main (steel-etl a59b5a4): v2 main 3065adc, ws 085de3a;
v2 ci SUCCESS; deploy also shipped the previously-landed-but-never-deployed SC-138 summoner
content (~40 stale files — expected). LIVE VERIFIED on steelcompendium.io/v2/Read/heroes/
classes/: Repel renders as a proper sc-head ability card (feature + ability headers,
"Talent · Telekinesis", Triggered Action chip) and has ZERO TOC anchor entries (was the
stray sidebar entry). CHANGELOG: SC-173 entry promoted to "## 2026-08-20 — v2 site deploy"
dated header (Unreleased stays on top; plugin entries remain Unreleased until the 7.0.0
cut). SC-173 Done. Scott's queue: SC-154 pick, SC-152; SC-174 on his go.

### 2026-09-06 — SC-202 (harness Obsidian host CSS): rounds 3+4 LAND-READY, round 5 in flight; SCRATCH-DIR WIPE
**You are here:** SC-202 phase 2 (fix the host-leak families before turning Obsidian's
real `app.css` on in the harness). Worktree `sc202-visual-harness-obsidian`, dse branch of
the same name @ **`5f7b8b2`** on `origin/develop` `d8bda06`: round 3 (lists/quotes/hr,
4 commits) + round 4 (headings/emphasis/links + SC-277's unclassed search input, 3
commits), both independently reviewed APPROVE, **land-ready together** with two
additions-only widenings (`sc202-r3-widening.txt` 6 lines + `sc202-r4-widening.txt` 2
lines → baseline 260). **No dispatcher ran this session — landing is Scott's/the
dispatcher's move** (`land-stack`, dse tracked branch = `develop`). Round 5 (checkboxes /
task lists, the last leak family) dispatched to a fresh implementer late 2026-09-06; then
the fetch/pin recipe + "turn the sheet on" round, which carries the ONE remaining approval
ask (option C realprint restated + every round's user-visible change summarised; Scott
2026-09-05: "work through all the rounds and ill approve at the end").
**Ledger:** `.superpowers/sdd/sc202-visual-harness-obsidian/decisions.md` (RECONSTRUCTED —
see below); snapshot in `docs/superpowers/dse-overhaul/build-ledgers/sc202-visual-harness-obsidian/`.
**INCIDENT 2026-09-06 12:45 ET:** the SC-306 search-ranking session ran `rm -rf
workspace/.superpowers` while tidying its own scratch → every effort's ledger, all SC-202
phase-1..r3 briefs/reports/crops, and the machine-local `check-freeze.sh` +
`freeze-baseline.sha256` (+ all dated backups) were deleted. Nothing tracked was touched.
**Restored:** freeze tooling regenerated from a clean `origin/develop` `d8bda06` clone —
**252 lines** (full frozen class; the lost file had 224 — 14 post-SC-191 ids had never been
widened in), cross-checked hash-for-hash against the SC-202 branch sweep; dated record in
`dse-verify` SKILL.md; expected line now `freeze OK (252/252 …)`. Footgun recorded in
`docs/working-preferences.md` + `.claude/orchestrate/PROJECT.md` §8.7. **Other efforts'
ledgers are gone for good** — rebuild from their Linear threads + `build-ledgers/` on
demand.
**Verify:** `git -C ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements log
--oneline origin/develop..HEAD` → 7 commits ending `5f7b8b2` (+ round 5's once it lands);
`bash .superpowers/sdd/check-freeze.sh ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements/visual-harness/shots`
→ `freeze OK (252/252 …)`.

### 2026-09-07 — SC-202: round 5 APPROVED, all five leak families done; rounds 3+4+5 LAND-READY at dse `189aaf1`; round 6a (fetch/pin recipe) in flight
Chain on `origin/develop` `8b65a14`: `51bfe7b 263f29f e48e761 36a01d3` (r3) `b86a3d4
fc359ed 1dcf516` (r4) `fe69d37 189aaf1` (r5), fast-forward; widenings r3 (6) + r4 (2) →
baseline 260 at landing (dispatcher's move via `land-stack`; none ran this session).
Progress notes for r3+4 and r5 posted to SC-202 (no asks). FINAL-ASK list (7 items) in
the ledger. Round 6 is split: **6a** fetch/pin recipe (pin decision: 1.14.0 `013ed841…`,
what every round measured against — stated in the final ask); **6b** turn the sheet on +
re-formulate the host-leak sweeps + residual blast radius → rebaseline file + crops;
**6c** realprint option C. 6b/6c carry the ONE remaining sanction ask. Two worker stalls
this session were the parked-on-background-job pattern (§4.1) — pid watchers resolved
both; the owner's Claude Code process also restarted once (~19:40 ET) mid re-review, a
reviewer probe mutation was left in the tree and restored by hash.
**Verify:** `git -C ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements log
--oneline origin/develop..HEAD` → 9 commits ending `189aaf1` (+6a's once it lands);
`bash .superpowers/sdd/check-freeze.sh ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements/visual-harness/shots`
→ `freeze OK (252/252 …)`.

### 2026-09-08 — SC-202: round 6a (fetch/pin recipe) APPROVED; rounds 3+4+5+6a LAND-READY at dse `742bcd9` (+ worktree justfile `d85fc4e`); round 6b (sheet ON, screen combos) in flight
Pin is **1.13.7 `f612f1e8…`** (the 2026-09-02 ruling's starting pin) — 1.14.0 is an
Insider build with no public release asset; the drift line fires on this machine by
design. `npm run host-css` / `just dse-host-css` fetch+verify the sheet into gitignored
`visual-harness/dist/`; `shoot.mjs` ensures it in-process and hashes what it injects. 6b
turns the sheet on for steel-dark/light only (0 frozen bytes move); 6c (brief drafted:
`sc202-brief-r6c-realprint.md`) re-points realprint to Obsidian's real print conditions
(option C) and ships the rebaseline file for the ONE remaining sanction ask (7 FINAL-ASK
items in the ledger). Landing still the dispatcher's move (`land-stack`, widenings r3 6 +
r4 2 → 260). **Verify:** `git -C ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements
log --oneline origin/develop..HEAD` → 11 commits ending `742bcd9` (+6b's).

### 2026-09-08 — SC-202: round 6b (real app.css ON for screen combos) APPROVED; rounds 3–6b LAND-READY at dse `d0fed38`; round 6c (realprint option C + rebaseline) in flight
The browser harness now renders steel-dark/light under Obsidian's pinned 1.13.7 `app.css`
with the real reading-view DOM chain, a sentinel that proves the sheet was applied, seven
host-leak families incl. a new "prose" one (p/img/caret + six inherited props), 258
unfrozen screen shots moved (no sanction), 0 frozen. Findings worth knowing: the
`font-family` comparison in three sweeps had been vacuous r1→6a (fixed); the camera's
Obsidian shell is Chromium 106 (no `color-mix`) — noted on SC-287. 6c re-points print to
Obsidian's real print conditions, replaces the twin==realprint byte rule with an
enumerated-delta assertion, and ships `sc202-r6c-rebaseline.txt` for the ONE sanction ask
(9 FINAL-ASK items in the ledger; draft at `sc202-comment-final-ask.md`). Landing still the
dispatcher's move. **Verify:** `git -C ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements
log --oneline origin/develop..HEAD` → 14 commits ending `d0fed38` (+6c's).

### 2026-09-13 — SC-202: ALL ROUNDS DONE; whole branch LAND-READY at dse `e12c6bd` (18 commits on develop `8b65a14`) + worktree justfile `d85fc4e`; FINAL SANCTION ASK POSTED (In Progress + Needs Review)
Round 6c (realprint = Obsidian's real print; twin-delta assertion with a measured 4-property
allowed set + self-test) reviewed APPROVE 2026-09-13 after a rate-limit gap (09-09 → 09-13;
develop unmoved). **Landing needs Scott's word on the ask, then the dispatcher applies
`sc202-r6c-rebaseline.txt` (252 lines, full replacement) + `sc202-r6c-r{3,4}widening-update.txt`
(8) → 260-line baseline** (dated backup + dse-verify record), lands via `land-stack`
(dse tracked branch `develop`; the superproject pointer bump + the justfile commit), then
SC-202 → Done. Eight design questions parked in the ask (silence = keep). Filed: SC-316
(PDF blank first page + Read-only chip prints); SC-287 note (camera shell Chromium 106).
**If Scott says "B"** (keep twin==realprint byte rule) or declines: 6c's realprint re-point
is the only part to revisit; rounds 3–6b stand. **Verify:**
`git -C ../worktrees/sc202-visual-harness-obsidian/draw-steel-elements log --oneline origin/develop..HEAD`
→ 18 commits ending `e12c6bd`; `bash .superpowers/sdd/check-freeze.sh <worktree shots>` →
`FREEZE VIOLATED (252 checksum mismatches, 0 missing)` (expected until the rebaseline is
applied); `cd <worktree shots> && sha256sum -c .superpowers/sdd/sc202-visual-harness-obsidian/sc202-r6c-rebaseline.txt`
→ 252 OK.

### 2026-09-14 — SC-202 LANDED + DONE (dse `develop` @ `e12c6bd`, workspace `76c4c9c`); sanctioned rebaseline 252 → 260 applied
Scott: "Lets land this thing". The browser harness now renders under Obsidian's pinned
real `app.css` (1.13.7, fetched + hash-verified, `npm run host-css`), with the real
reading-view DOM chain, an applied-sheet sentinel, seven host-leak families, and print
captures under Obsidian's real print conditions; `freeze OK (260/260)` is the expected
line. Tickets from his ruling: SC-317 (external-link icon), SC-318 (heading sizes), SC-319
(task-list checkbox theming); also SC-316 (PDF blank first page + Read-only chip) and a
note on SC-287 (camera shell Chromium 106). Ledgers + all round reports/reviews preserved in
`docs/superpowers/dse-overhaul/build-ledgers/sc202-visual-harness-obsidian/`. Worktree
removed. NOTHING IN FLIGHT for SC-202.
