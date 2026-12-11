# SC-393 decisions ledger — EncounterData max_stamina NaN for text stamina

Worktree: /home/scott/code/steelCompendium/worktrees/sc393-stamina-nan (branch sc393-stamina-nan in every submodule)
DSE tracked branch: develop @ 0d69ec9 at worktree creation (2026-10-19).

## Ticket ask (description, verbatim)
"Ask: decide the encounter behaviour for text stamina (prompt for a number, treat as 0 with an
explicit badge, or refuse to add with a message) and make it explicit per the read-only-state
principle in `docs/working-preferences.md`."

Code sites: src/drawSteelAdmonition/EncounterData.ts ~:701 (hero) and ~:779 (creature),
`max_stamina = +(resolved.stamina)`. Cases: summoner champions `SPECIAL`, minions `5 | 5`,
beastheart companions `= yours` (reachable after SC-390).

## Scott rulings
- 2026-10-21 (comment 250e8f3f, verbatim — a question back, NOT answers to Q1-Q5):
  "These are all on statblocks associated with a hero, right?  Summons and companions?  Are these even supported in the
  initiative tracker? They should never show up in the \"enemy groups\" section of the initiative tracker since they are
  part of the heroes.  Please check this -  I think there is a Rival Summoner which would have summons - do those have
  max stamina as a number?"
  Owner reading: Scott's position = hero-side summons/companions must never appear in the tracker's enemy groups.
  Q1-Q5 remain OPEN. Dispatcher relay of 2026-10-21 said "left his answers" — incorrect; no implementation until answered.

## Owner rulings / round log
- 2026-10-19: Round 1 = survey + options (reviewer). No code change until Scott picks a behaviour.
- 2026-10-19: r1 done -> sc393-r1-survey.md. Key facts: live code path is src/elements/initiative/resolveRefs.ts:122/:158
  (EncounterData.ts is a test oracle only); NaN renders "NaN/NaN Steady" with no error and the first click writes
  `.nan` into the user's note (HIGH integrity). Inventory: 46 `N | N` minions, 14 `= yours`, 4 `SPECIAL`.
- 2026-10-19 owner rulings on r1 side findings:
  - champion `flavor: 'Stamina: Your maximum Stamina'` (steel-etl) -> filed SC-452 (Backlog). OUT OF SCOPE here.
  - quoted `max_stamina: "60"` rejected by tracker -> FOLD into the implementation round (same validation code).
  - NaN bar labels itself "Steady" -> FOLD (NaN-safe state helper).
  - cross-cutting fixes 1-6 in survey §4 -> all in scope regardless of Scott's pick.
- 2026-10-19: asked Scott (one consolidated comment): Q1 `N | N` parse, Q2 `= yours`/`SPECIAL` B3+ vs B2,
  Q3 explicit `max_stamina: 0` = unset, Q4 repair of `.nan` notes silent vs Notice, Q5 hero-link (B4) as Backlog.
- 2026-10-21: r2 = scoped survey answering Scott's 2026-10-21 question (reviewer). Also resets worktree onto
  dse origin/develop bc4a0c5 + superproject origin/main (no code on branch yet).

## Baselines (dispatcher, 2026-10-21) — land-ready must be on dse develop 772c3cd or newer
dse develop 772c3cd (SC-457: shared `fenceLanguage` rule in src/framework/host/blockPrefix.ts; lifecycle G-S14).
jest 5536 passed / 1 skipped / 233 of 234 suites; lifecycle 31/31; e2e 89/93 (4 known-bug) + coverage 64/64;
shots 580; freeze 280/280; parity 0/0/24. New lifecycle scenario id if needed: G-S21.
Superproject must be rebased onto origin/main at land-ready.
Worker footguns for every brief: adapter §8 #9, #11, #12, #13 (devbox run -c, no compound cd, no glob rm,
one gate per call, exit codes from a script file, private scratch subfolder).

## Round log (cont.)
- 2026-10-21: r2 done -> sc393-r2-sides.md. 55/64 hero-side (35 summoner minions, 4 champions, 14 companions,
  2 retainer-summoner minions); 9 Director-side (Rival Summoner summons, all `N | N`). Rival Summoner itself numeric.
  Tracker: heroes[] may reference a statblock (single actors OK); no hero-side squads; builder puts all in enemy groups.
  Worktree reset: dse 772c3cd, superproject ff to origin/main da4d8aa (no commits on branch).
- 2026-10-21: posted consolidated ask (comment 2), items 1-7:
  1 refuse hero-side in enemy groups, per-row (rec) vs block card; 2 hero-side squads own ticket — 7.0.0 or later?;
  3 heroes[] text stamina -> "Stamina not set" + Set max Stamina button; 4 `N | N` -> N; 5 max_stamina 0 = unset;
  6 silent `.nan` repair; 7 stamina_of hero link -> Backlog. Q1-Q5 of comment 1 are superseded by this list.

## Scott ruling 2026-12-10 (relayed verbatim by the dispatcher; answers comment 3fe843cf items 1-7)
"sc-393: go with recommended approach"
Owner reading — the recommendation of each item in comment 3fe843cf (2026-10-21) is now the ruling:
1. Refuse hero-side creatures in Enemy groups, in the tracker AND the builder — **refuse just that row, not the
   whole tracker.** Row shows a plain message, e.g. "Wolf is a beastheart companion. It belongs to a hero, so it
   can't be an enemy. Move it under heroes." No stamina or turn controls on that row; rest of the encounter works.
   Also catches hero-side statblocks with real numbers (e.g. the 22 retainers).
2. Hero-side minion squads -> their own ticket, not this one. Until it ships, the item-1 row message says plainly that
   summoner minions can't be tracked yet, and the plugin's site docs say so too. (Scott did not state 7.0.0 vs later;
   filed as Backlog — Scott is cutting 7.0.0 after the remaining tickets, so "later" by default.)
3. Companion/champion in Heroes list (`= yours`, `SPECIAL`) -> "Stamina not set" row: works for turns/conditions;
   badge quotes the statblock, e.g. `Stamina not set: statblock says "= yours"`; bar empty and grey; stamina controls
   disabled; a Set max Stamina button asks for a number and writes `max_stamina:` onto that entry in the note;
   on canvas (note not editable) badge shows without the button. Prompt only on click, never on load.
4. `N | N[ | N]` -> N per minion (pool = N x amount).
5. Hand-typed `max_stamina: 0` -> "not set" (same badge). Builder must stop writing 0; leave field out.
6. Existing `.nan` in notes -> repair silently on load (no popup).
7. `stamina_of:` hero link -> Backlog ticket.
Fixed regardless: NaN never accepted/saved/shown; heal buttons can't produce NaN; quoted `max_stamina: "60"` accepted;
builder and tracker read Stamina the same way; NaN-safe state label (no "Steady" on NaN).
Side rule (comment mechanics): SCC code `monster.minion.summoner.`, `monster.champion.`, `monster.companion.`,
`monster.retainer.`, `monster.summon.` = hero side; everything else incl. all `monster.rival.` = enemy side.
Inline/homebrew statblocks (no code) aren't checked.
Promised to Scott: screenshots of the refused row and the "Stamina not set" row before anything lands.

## Baselines (dispatcher, 2026-12-10) — rebase onto dse develop 545a4804
jest 15101 passed / 2 skipped; lifecycle 64/64; e2e 949/969 ok, 0 failed, 20 known-bug, coverage 540/540 pairs;
shots 636; freeze 280/280; parity 0/0/24.
- 2026-12-10 (owner, new session): filed SC-715 (hero-side squads home, Backlog) and SC-716 (`stamina_of:` link, Backlog).
  Both OUT OF SCOPE here. SC-393 -> Awaiting, Needs Review removed.
- 2026-12-10: r3 = implementation (orchestration:implementer, agent a66ea65f), brief sc393-r3-brief-impl.md.
  Author of r3 code = that implementer; review must go to a fresh orchestration:reviewer.

## Baselines (dispatcher, 2026-12-10, later) — supersede the 545a4804 set; land-ready must be on dse develop 1c7e9c73+
dse develop 1c7e9c73 (SC-694). Workspace main ca49e16e.
jest 15116 passed / 2 skipped; lifecycle 63/64 — G-S112 fails in all 7 cells on a clean base too (SC-719, outside any
branch); e2e 951/970 ok, 0 failed, 19 known-bug, coverage 540/540; shots 636; freeze 280/280; parity 0/0/24.
Before land-ready: rebase dse onto 1c7e9c73, ff superproject to ca49e16e, bring the worktree's v2 and
steelCompendium.github.io checkouts up to their pins.
- 2026-12-11: 5-hour usage limit killed r3 implementer mid-e2e (2026-12-10). Branch at that point: 11 commits on dse
  1c7e9c73 (head dd9ca970), clean; no leftover gate processes. Workspace main now 3e77ecd2. Resumed the same implementer
  via SendMessage to rerun the remaining gates, shots and report.
- 2026-12-11: r3 DONE. dse head dd9ca970 (11 commits on 1c7e9c73); superproject wt 3f2a00df. Gates: jest 15195/1,
  lifecycle 63/64 (G-S112 = SC-719), e2e 957/976 ok 0 failed 19 known-bug 545/545, shots 656, freeze 280/280,
  parity 0/0/24. New e2e INIT-U01..U05, CENSUS-41. Owner eyeballed shots a + c: match the ruling.
  Owner rulings on r3 follow-ups:
  - squad group with a refused creature shows only messages (an enemy captain in that group is hidden too) ->
    DROP for now: a squad mixing a hero-side minion with an enemy captain is invalid input; the message tells the user
    the fix, and the captain shows once fixed. Reviewer may escalate if it finds a realistic case. Note in SC-715.
  - retainer-summoner minions get the "summoner minion ... can't be tracked yet" message -> ACCEPT (SC-715 covers them).
  - Set max appends `max_stamina` at entry end; quoted "60" becomes 60 on first write -> DROP (matches the tracker's
    existing key-append convention; value is equal).
- 2026-12-11: r4 = independent review (orchestration:reviewer, fresh identity), brief sc393-r4-brief-review.md.
- 2026-12-11 (dispatcher rule, all owners): every FULL e2e or lifecycle run holds one shared lock:
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>`. Single-test reruns exempt.
  Passed to the r4 reviewer; include in every later brief.

## Baselines (dispatcher, 2026-12-11) — supersede the 1c7e9c73 set; land-ready must be on dse develop 48b4c2c5+
dse develop 48b4c2c5 (SC-419: DSE 7.0.0 docs rewrite — docs/*, mkdocs.yml, docs-examples test, CHANGELOG; may touch
docs/initiative-tracker.md -> expect rebase conflicts in docs + CHANGELOG). Workspace main 0dc852c5.
jest 15144 passed / 1 skipped (with shots cache); e2e 950/970, 1 failed (INIT-W10 load flake, passes alone),
19 known-bug, 540/540; lifecycle 63/64 (G-S112 = SC-719); shots 636; freeze 280/280; parity 0/0/24. Full runs take flock.
New footgun SC-725: G-S97 fails in any worktree once `npm run docs-shots` has run there -> move
demo-vault/DS Compendium and demo-vault/Harness aside before lifecycle, put them back after.
Plan: r4 review continues on dd9ca970; the fix round (r5) rebases onto 48b4c2c5 together with the findings, then a
scoped re-review covers the delta + rebase conflict resolution.
- 2026-12-11: r4 review DONE (reviewer a482ee15): LAND-READY vs the ruling; 0 HIGH, 1 MED, 3 LOW, 4 INFO; gates match r3.
  MED-1: Summoner book :3740 + "Converting Minions into Monsters" :4370ff make `monster.minion.summoner.*` legitimate
  Director enemies (rival summoner may swap in portfolio minions; converted minions get chart Stamina; captains attach).
  The tracker refuses them and hides the squad's enemy captain (repro D4: 4 Gorrre + Rival Summoner captain).
  Owner rulings:
  - ~~2026-12-11 DROP "squad with a refused creature hides an enemy captain"~~ superseded: FOLD into r5. Hiding the rest
    of a squad violates Scott's item 1 verbatim "refuse just that row, not the whole tracker ... the rest of the
    encounter works". r5: a refused creature shows its message row; the rest of its squad (captain, other minions)
    keeps working. Builder/tracker agree.
  - MED-1 option (a) (an authored `max_stamina` on a summoner-minion entry in Enemy groups = Director conversion, not
    refused) CHANGES Scott's approved side rule -> ASK Scott (recommend (a)); not built until he answers. (b) drop the
    prefix entirely is the alternative to offer.
  - LOW-1 FOLD: Advance round / Reset turns / Reset encounter must not change refused entries in the note.
  - LOW-2 FOLD: docs sentence per the post-fix behaviour (the rest of the squad keeps working).
  - LOW-3 FOLD (owner rule): authored `max_stamina` in number OR string form is accepted iff it is a finite positive
    integer (1e3/"1e3" -> 1000 both); every other authored value (0, "0", negatives, decimals, `5 | 6`, .inf, .nan) is the
    "not set" state with its badge — never the error card; '' / null authored = absent (fall back to the statblock).
    Statblock numeric 0 -> "not set" badge like "0" (fix StatblockStamina.ts:106 `!statblockStamina`).
  - INFO x4: implementer reads them in the review; fold only if trivial and local, else list as Follow-ups.
- 2026-12-11: r5 = fix round + rebase onto 48b4c2c5 (resume r3 implementer a66ea65f). Re-review -> r4 reviewer (not an author).
  - INFO-2 FOLD: builder's refusal wording must not say "Move it under heroes" (builder has no heroes section) — say to
    add it to the generated tracker's Heroes list. INFO-1/INFO-4 no action. INFO-3 DROP (key never written by the old
    bug, never read).
- 2026-12-11: posted comment 3 (ask: MED-1 option (a) yes / no / drop the prefix; recommended yes; default if no answer
  before 7.0.0 = "No", ship as approved) with shots a-e. SC-393 -> In Progress + Needs Review. r5 runs in parallel
  (it does not depend on the answer).

## Baselines (dispatcher, 2026-12-11, later) — supersede the 48b4c2c5 set; land-ready must be on dse develop c4e67a05+
dse develop c4e67a05 (SC-691). Workspace origin/main 0408feb6.
jest 15171 passed / 1 skipped; e2e 965/984 ok, 0 failed, 19 known-bug, coverage 549/549 pairs (new MONT-S08..S21);
lifecycle 63/64 (G-S112 = SC-719; SC-725 workaround applied); shots 636; freeze 280/280; parity 0/0/24. Full runs flock.
With SC-393's +5 e2e pairs / +20 shots expect ~554/554 and ~656.

## Baselines (dispatcher, 2026-12-11, latest) — supersede c4e67a05; land-ready must be on dse develop bcaf10bc+
dse develop bcaf10bc (SC-653). Workspace origin/main 4f85564f.
jest 15221 passed / 1 skipped; e2e 978/994 ok, 0 failed, 16 known-bug, coverage 553/553 pairs; lifecycle 63/64
(G-S112 = SC-719; G-S59 may fail under load = SC-727 — rerun alone under the lock); shots 636; freeze 280/280;
parity 0/0/24. With SC-393: ~558/558 pairs, ~656 shots.

## Baselines (dispatcher, 2026-12-11, latest) — supersede bcaf10bc; land-ready must be on dse develop a6dc9321+
dse develop a6dc9321 (SC-693). Workspace origin/main e2651431+ (docs only after it).
jest 15255 passed / 2 skipped (no shots cache); e2e 999/1015 ok, 0 failed, 16 known-bug, coverage 553/553;
lifecycle 63/64 (G-S112 = SC-719); shots 636; freeze 280/280; parity 0/0/24; styles.css unchanged.
- 2026-12-11: r5 DONE. dse 6b0ca455 (14 commits on bcaf10bc), superproject ef423a9c. Gates on bcaf10bc: jest 15344/1,
  lifecycle 63/64 (G-S112), e2e 984/1000 ok 0 failed 16 known-bug 558/558, shots 656, freeze 280/280, parity 0/0/24.
  Fixed: squad-with-refused (only the refused creature refused; all-refused -> captain runs solo), LOW-1, LOW-2, LOW-3
  (note: a hand-typed `max_stamina: 0` badge now quotes it: `Stamina not set: max_stamina says "0"` — accepted), INFO-2.
  Census id now CENSUS-42 (collision). Scott has not answered comment 3 (checked 2026-12-11).
  Owner rulings on r5 follow-ups:
  - P5 (a refused entry whose `instances` length != `amount` is grown on the next write) -> FOLD into r6: violates
    item 1 / LOW-1 "nothing in the refused entry is changed"; small, same area.
  - SC-715 revisit of squad exclusion -> already noted in SC-715. No action.
- 2026-12-11: r6 = P5 fix + rebase onto a6dc9321 + full gates (resume implementer a66ea65f). Then scoped re-review of
  dd9ca970..HEAD delta by r4 reviewer a482ee15.
- 2026-12-11: r6 DONE. dse 810d577c (15 commits on a6dc9321), superproject f67b19c3. Gates on a6dc9321: jest 15381/1,
  lifecycle 63/64 (G-S112), e2e 1005/1021 ok 0 failed 16 known-bug 558/558, shots 656, freeze 280/280, parity 0/0/24.
  P5 fixed (refused entry persisted from an authored deep copy). Side effect: a `.nan` inside a refused entry is not
  repaired -> ACCEPT (refused rows show no Stamina; "nothing in the refused entry is changed" wins).
- 2026-12-11: r7 = scoped re-review (reviewer a482ee15), brief sc393-r7-brief-rereview.md.
- 2026-12-11: r7 re-review: FIX-ROUND. 0 HIGH, 1 MED (new, from r5): a refused minion listed FIRST in a squad group
  binds a `captain_of`-less captain to itself in parse (captainOfSquad takes the first minion) before refusals are
  known, so the live squad loses its captain Stamina bonus (Q1: pool 20 not 28; Q5: load strips an existing bonus and
  the next write persists it). Prescribed: in parse skip initMinionPool + reconcileOrphanedCaptainBonus for squad groups
  with a string `statblock:` ref; leave them to resolveRefs phase 3. Owner: FOLD into r8.
  INFO-1 (Reset encounter clears the refused squad's group-level pool when a live captain remains; refused entry
  byte-identical) -> DROP: group-level pool belongs to the live squad after refusal. INFO-2 (blank/null max_stamina
  gets the statblock number written on first write; pre-SC-393 behaviour) -> DROP: unchanged behaviour, correct fallback.
  Scott: still no answer to comment 3 (checked 2026-12-11).
- 2026-12-11: r8 = MED fix (implementer a66ea65f) + full gates; then r9 scoped re-review (reviewer a482ee15).
- 2026-12-11: r8 DONE. dse 16720a04 (16 commits on a6dc9321; develop unmoved), superproject f67b19c3. Gates: jest 15384/1,
  lifecycle 63/64 (G-S112), e2e 1005/1021 ok 0 failed 16 known-bug 558/558, shots 656, freeze 280/280, parity 0/0/24.
  MED fixed via `deferSquadDerivations` (all ref-bearing squads defer pool/orphan-bonus to resolveRefs phase 3).
- 2026-12-11: r9 = scoped re-review of r8 delta (reviewer a482ee15).
- 2026-12-11: r9 re-review: LAND-READY; MED-1 fixed (Q1/Q5 pool 28 bonus on, 0 writes on load); blast radius clean.
  LOW-1 (r8 regression, preview only): Edit form preview mounts on parse output only, so every ref-bearing squad now
  previews `0/… Dying`. Owner: FOLD option (a) into r10 — narrow `deferSquadDerivations` to squad groups with 2+ minion
  entries and at least one statblock ref (the only case where captain binding can change). Root cause (preview skips
  resolveRefs) filed SC-729 Backlog — OUT OF SCOPE. INFO-1 (`captain_of` can't name a statblock-named minion;
  pre-existing) filed SC-730 Backlog — OUT OF SCOPE.
- 2026-12-11: r10 = LOW-1 option (a) (implementer a66ea65f) + gates; then r11 scoped re-review (reviewer a482ee15).
- 2026-12-11: r10 DONE. dse 5561e4c3 (17 commits on a6dc9321), superproject f67b19c3. LOW-1 option (a) done
  (deferral only for squad groups with 2+ minion entries and a ref). Gates: jest 15385/1, lifecycle 63/64 (G-S112),
  shots 656, freeze 280/280, parity 0/0/24; e2e full 1004/1021 1 FAILED (CTR-W12, counter, unrelated; passes alone).
  Land rule needs a full e2e ending 0 failed -> r11 reviewer runs a fresh full e2e under the flock.
- 2026-12-11: r11 = scoped re-review of r10 delta + fresh full e2e (reviewer a482ee15).
- 2026-12-11: r11 re-review: LAND-READY at dse 5561e4c3. Reviewer's own full e2e: 1005/1021 ok, 0 failed, 16 known-bug,
  558/558 (CTR-W12 did not recur). LOW-1 (builder squads never get statblock "With Captain" bonus; pre-existing on
  develop) -> filed SC-731 Backlog, OUT OF SCOPE. INFO-1 (2+-minion ref squads preview 0/0) -> accepted, SC-729.
- 2026-12-11: posted land-ready comment 4. Ticket stays In Progress + Needs Review (comment-3 ask still open; default
  "No" if unanswered). REPORTED LAND-READY to the dispatcher: dse sc393-stamina-nan 5561e4c3 on develop a6dc9321
  (17 commits), superproject worktree f67b19c3. Landing is the dispatcher's.
  If Scott answers "yes" to comment 3 after landing: a small follow-on (authored max_stamina on a summoner-minion
  entry in Enemy groups = not refused) — new ticket or reopen per dispatcher.
- 2026-12-11: workspace CHANGELOG bullet committed on superproject branch: c5d32739 (parent f67b19c3), dse pointer left unstaged. Sent sha to dispatcher.

## LANDED / close-out (2026-12-11)
- Landed by the dispatcher: dse develop 5561e4c3, workspace merge 538c4fbd, bookkeeping 96a9fcaf. Worktree removed.
  Ledger preserved at docs/superpowers/dse-overhaul/build-ledgers/sc393-stamina-nan/.
- Owner close-out: posted landed note; SC-393 -> Done, Needs Review removed.
- The open comment-3 question (summoner minion with authored max_stamina in Enemy groups) moved to SC-733
  (In Progress + Needs Review, related SC-393, no project), self-contained ask. Shipped behaviour = "No" (refused)
  until Scott answers.
- Backlog follow-ups from this effort: SC-715, SC-716, SC-729, SC-730, SC-731 (+ SC-452 from r1).
