# SC-738 — PR intake 2026-12-15 — decisions ledger

Ticket: SC-738 (Linear, team Steel Compendium). Owner: Fable ticket-owner.
Worktree: `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15` (dse branch `pr-intake-2026-12-15`,
cut from dse develop `bd07269a58000a15063c12a0cee1e7db45b98297`). Superproject worktree HEAD `16a89e7d`.
PR heads fetched into the worktree's dse clone as `refs/pr/<n>`.

## Scott's rulings (verbatim, dated)

- **2026-12-15, Scott:** "Thre are new PRs in the repo - please look over these, review the code, and pull in what
  makes sense, then release 7.0.2"
- **Standing (relayed by dispatcher, 2026-12-15):** go with the recommended approach unless something desperately
  needs him; anything for him must be one or two lines.
- **Standing (HANDOFF 2026-12-12, Scott):** "I will likely make a few hotfix releases in the coming weeks/months. Also
  others has asked to make PRs and I said I would merge"

## Dispatcher constraints (2026-12-15)

- GitHub read-only for the owner and every worker: no PR comments, merges, closes, base edits, pushes.
- No pushes, ever. A PR that needs a fix first = "needs contributor change", left out.
- Deliver: per-PR verdict; merge order with exact head shas that squash-merges cleanly in sequence onto develop;
  full battery passed on a local merge of exactly those heads in that order; resulting tree hash.
- 7.0.2 kit updated the SC-737 way in this ledger dir, nothing run; `SHA=<placeholder>`; notes with merged PRs +
  contributor thanks + expected hashes from the gated build.

## PRs (heads at intake)

| PR | Author | Head | Base | Subject |
|---|---|---|---|---|
| #300 | LegendaryGatz | 7087d454 | develop | feat(initiative): open a statblock from the tracker (#78) — +954 −93 |
| #301 | LegendaryGatz | cb63558d | develop | fix(characteristics): quoted score "+2" drawn as +2 (#289) |
| #302 | LegendaryGatz | 5ebe709f | develop | fix(scc): Unknown SCC code card names the real insert command (#290) |
| #303 | LegendaryGatz | bf864c4a | develop | fix(counter): quoted/non-number current_value steps as a number (#258) |
| #304 | LegendaryGatz | 2d39cea3 | develop | fix(settings): Enable rolling help text no longer names ds-roll (#288) |
| #305 | LegendaryGatz | 7f4afca7 | develop | fix(roll): "Power Roll + Reason + 2" adds the 2 (#286) |
| #306 | LegendaryGatz | 1ab7cd1a | develop | fix(montage): typing when Set limits opens replaces Success limit (#295) |
| #307 | LegendaryGatz | 475b11dd | develop | fix(montage): Montage Test insert no longer writes `_dse_anchor` (#285) |
| #308 | LegendaryGatz | 6a2c5b02 | develop | fix(conditions): `High Ground` matches slug `high-ground` (#231) |
| #309 | hunkyukang | 223809f8 | **main** (mb 1c7300bd) | fix(conditions): keep non-Latin letters in custom condition keys (#114) |

Every PR is a single commit. #308 and #309 both edit `src/elements/conditionDisplay.ts`; #300 and #308 both edit
`src/elements/initiative/model.ts` and `docs/initiative-tracker.md`. No PR touches `CHANGELOG.md`.

## Owner decisions

- 2026-12-15: release-scope rule — a PR goes into 7.0.2 if it passes review and the full battery. #300 is a feature;
  it is judged on review risk, not on the version number (Scott named 7.0.2 and asked to "pull in what makes sense").
- 2026-12-15: the plugin `CHANGELOG.md` 7.0.2 section and the workspace `CHANGELOG.md` get bullets for every merged
  PR, as one docs-only commit on the worktree branch that the dispatcher lands AFTER the GitHub merges (rebased onto
  the merged develop). The release sha is then that commit; `main.js` is unaffected by it.

## Rounds

- r1 (dispatched 2026-12-15): three reviewers (Opus) in parallel — A: #300; B: #308 #309 #301 #305; C: #302 #303 #304
  #306 #307. Plus r1-merge (implementer, Sonnet): sequential squash merge of all ten in the worktree + fast gates.
- r1 agents: Reviewer A (#300) a7422e5089a5ed9ee; Reviewer B (#308 #309 #301 #305) a8f29a0e5b411bcf2; Reviewer C (#302
  #303 #304 #306 #307) ae6773ecdd1c30f41; merge worker (implementer) ae6b849a3f08942b0 — order #304 #302 #301 #305
  #303 #306 #307 #308 #309 #300, plus alt 309→308 conflict check. Briefs: sc738-brief-common.md,
  sc738-brief-r1-review.md, sc738-brief-r1-merge.md.
- r1 Reviewer B done (report sc738-r1-review-B.md): #308 MERGE (notes); #301 MERGE (notes); #305 MERGE (notes);
  **#309 DON'T MERGE — needs contributor change** (flips SC-257 `test.failing` → full jest red; conflicts with #308 in
  both orders; misses combining marks `\p{M}`). Correct order 308 → 309 once #309 is rebased.

## Owner rulings on r1-B (2026-12-15)

- **#309: OUT of 7.0.2** — needs contributor change (retarget develop, rebase after #308, move into `slugConditionKey`,
  SC-257 `test.failing` → `test`, add `\p{M}`). Reported to dispatcher; no GitHub action by us.
- Follow-up 1 (#308 `comparableSlug` → Unicode), 2 (NFC in `conditionKeysEqual`), 5 (Cyrillic й→и): FILE one Backlog
  ticket "non-Latin condition keys after #309" linking SC-738.
- Follow-up 3 (`docs/yaml-basics.md:110-112` quoted score claim too broad, ds-hero) and 4
  (`docs/initiative-tracker.md:680-682` separators only for a–z/0-9): FOLD into the owner's docs commit (CHANGELOG
  commit) after the merges — verify first.
- Follow-up 6 (roll parser `+ 2 + 1` keeps last, `- N` ignored; predates #305): FILE Backlog ticket.
- INFO (users who added the bonus by hand now count it twice): goes in the 7.0.2 notes as a one-line heads-up.
- Filed: SC-739 (non-Latin condition keys after #309), SC-740 (roll parser `+ 2 + 1` / `- N`). Both Backlog, related SC-738.
- r1 Reviewer A done (sc738-r1-review-A.md): **#300 MERGE (notes)** — 0 BLOCKER/HIGH/MEDIUM; no note writes; shots 656,
  freeze 280/280; e2e manifest 564 pairs (+4) → full run should read `coverage: 564/564`.
- Owner ruling: **#300 IN 7.0.2** (Scott: "pull in what makes sense"; reviewed safe, writes nothing, freeze intact).
  LOW-1 (focus flag), LOW-2 (book icon + "+" print; needs print rebaseline sanction), LOW-3 (tap target): FILED as
  SC-741 (Backlog). Follow-up 4 (dse-verify e2e numbers 564/564) → dispatcher bookkeeping at landing; in the report.
- r1 Reviewer C done (sc738-r1-review-C.md): #302 MERGE; #303 MERGE (notes: quoted "5" written back as number 6 after a
  step, intended); #304 MERGE (notes: only comments in docs-manifest; #288 screenshot half undone); #306 MERGE; #307
  MERGE. #303 turns CTR-Q01 into a plain test → full e2e known-bug 16 → 15.
- Owner rulings: **#302 #303 #304 #306 #307 IN 7.0.2.** Follow-up 1 (rolling-settings.png, #288 half) FILED SC-742
  (Backlog); GitHub #288 stays open (dispatcher). Follow-up 2 ("Sync compendium" into commandNames.ts): DROP — no
  current bug, refactor only. Follow-up 3 (strip AI trailers in squash messages): dispatcher's standing practice; in
  the merge list.
- **Final set: #304 #302 #301 #305 #303 #306 #307 #308 #300 (nine). #309 out.** Expected full e2e:
  `0 failed`, known-bug 15, `coverage: 564/564 pairs`.
- r1-merge done (sc738-r1-merge-report.md): **GATED** dse `9d7073e2fc145e0ca7bdb9129c305ad6800422e6`, tree
  `94abee38046b679478ecc569a3144decedc93f8d` = bd07269a + squash #304 #302 #301 #305 #303 #306 #307 #308 #300 (#309
  conflicts with #308 in both orders, skipped). tsc/lint clean; lint:review 0/41; jest 15531/1 (+49); lifecycle 63/64
  (G-S112 = SC-719); e2e `1014/1029 ok, 0 failed, 15 known-bug, coverage: 564/564 pairs`; shots 656; freeze 280/280;
  parity 0/0/24; `require("fs")` 0. main.js `06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82`,
  styles.css `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536` (changed by #300 only; freeze intact).
  Owner verified: chain, authors, no trailers, PR heads unchanged and OPEN. Note: global `merge.ff=false` → squash
  needs `-c merge.ff=true` (drop as follow-up; local-only quirk, noted in report).
- r2-docs dispatched (implementer, Sonnet): brief sc738-brief-r2-docs.md. Release notes drafted by owner:
  sc738-release-notes-7.0.2.md.
- r2-docs done (sc738-r2-docs-report.md): dse docs commit `65adb168c6d521977ef7b0296c0c6f306610570d` (tree
  `82eb217f652af2c9f91914972d3ee1399a70aae5`) on `9d7073e2`: plugin CHANGELOG 7.0.2 entries for the nine PRs +
  scoped `docs/yaml-basics.md` (ds-hero wants a plain number; verified hero/schema.yaml:48, hero/model.ts:117-119) and
  `docs/initiative-tracker.md` (separator rule only for a-z/digits/accents). Superproject `7d7fc5fb` (workspace
  CHANGELOG Unreleased bullet; dse pointer unstaged). tsc/lint clean, lint:review 0/41, jest 15531/1; main.js/styles.css
  byte-identical to the gated build. Owner read both diffs (docs-only): accepted.
- Kit written: sc738-release-commands-7.0.2.sh (SHA=<placeholder>), sc738-release-notes-7.0.2.md. Supersedes the
  SC-737 kit.
- **LAND-READY (2026-12-15)** — handed to dispatcher: merge list (nine PRs), gated tree `94abee38…`, then land worktree
  `pr-intake-2026-12-15` (docs commit rebased onto merged develop + superproject `7d7fc5fb` + pointer bump), then release.
- **LANDED + RELEASED (dispatcher, 2026-12-15):** nine PRs squash-merged in order, develop `29fb65fa` tree `94abee38`
  (= gated). Docs commit rebased `59292597` (tree `82eb217f`, as expected). Workspace merge `75299a05`; ledger copied
  `d877ff46`. **7.0.2 published 2026-12-15T19:21:04Z**, Latest, tag at `59292597`, assets cmp-identical (main.js
  `06527260…`, styles.css `0e8d6e3c…`). dse main `1c7300bd..59292597` (ff). CI green (Plugin CI 49624191521, ci
  49624191518). Issues #78 #289 #290 #258 #286 #295 #285 #231 closed by hand; #288, #114 open; #309 untouched.
- Close-out (owner, 2026-12-15): SC-738 → Done. Workspace CHANGELOG 7.0.2 bullet promoted to a dated
  `## 2026-12-15 — DSE plugin 7.0.2 released (draw-steel-elements 59292597)` section + this ledger re-synced to
  build-ledgers, in worktree `sc738-closeout` (chore worker). #309: owner's call — tell the contributor what to change;
  draft `sc738-pr309-comment-draft.md` for the dispatcher to post.
- Close-out done: SC-738 **Done** (closing comment posted, state verified). Worktree `sc738-closeout` commit `ce9280ef`
  (CHANGELOG dated 2026-12-15 section + ledger re-sync), LAND-READY for the dispatcher. #309 comment drafted
  (`sc738-pr309-comment-draft.md`) for the dispatcher to post.
