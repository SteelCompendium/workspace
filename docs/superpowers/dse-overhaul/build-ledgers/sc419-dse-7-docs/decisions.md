# SC-419 — DSE 7.0.0 documentation — decisions ledger

Owner: ticket-owner (Opus 5.5), dispatcher session e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: /home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs (branch sc419-dse-7-docs
in every submodule). Cut from workspace origin/main 27378b7e; dse develop 44bab481.
Workers read THIS file, never the tracker.

## Scott's rulings (verbatim, dated)

### 2026-11-27 — ticket description (SC-419), verbatim

> We need really good docs for the DSE plugin.  We have a lot of users that can function in
> obsidian, but have never coded before.  Assume our audience is not super technical. Things
> like yaml are foreign to them and I want the docs to really help them.  The goal is for the
> docs to be comprehensive, but not overwhelming.  For example, a giant wall of text that has
> instructions for building a statblock is not as useful as example codeblocks, screenshots,
> etc.  Use bullets, numbered lists, screenshots, codeblocks, concise language, etc where
> appropriate. Im not sure if there are standard "best practices" for documentation
> organization, but if so, we should follow it.  DSE docs are in a mkdocs for material
> website, so we have a lot of flexibility in breaking out pages.
>
> I think the elements can have a couple different parts: there is the creation of Elements
> (commands, raw yaml, the yaml schema, options, etc) and also the usage of the Element in its
> rendered form (how to edit health in the initiative tracker, etc).  You will need to develop
> the doc pages in a way that make both of these easy to digest.
>
> There are a lot of screenshots that already exist and some gifs too - you should use these.
> If you need additional screenshots and gifs, you are welcome to add automation to capture
> those.

### Standing rules that apply (from docs/working-preferences.md, quoted)

> "Anything we are delaying until after 7.0.0 needs to get clearly documented in the site
> documentation. Clarity with what works and what doesnt is important so I dont need to be
> addressing a ton of 'why doesnt X work?'" (SC-135, 2026-08-16)

- Scott is colorblind: never let colour alone carry meaning in a screenshot caption or prose.
- Never create a tag/release on draw-steel-elements. Never deploy docs (mike) — Scott's call.

### 2026-12-10 — answer to the 2026-11-27 direction ask (relayed verbatim by the dispatcher)

> sc-419: lets go with your recommendations

This adopts every recommendation in the 2026-11-27 SC-419 comment (R1 design report §8):
- Q1 Live Preview: docs SAY Live Preview works ("drawn when the cursor is outside the
  block"); keep teaching Reading view as "the view where it always draws"; list the few
  Live Preview gaps. Replace every "Reading mode only" claim (README, index, getting-started).
- Q2 Deferred features: keep them UNMENTIONED (SC-407 stands: no sidebar, encounter builder,
  hero trackers, ds-roll). Apply the SC-135 rule to limits of SHIPPED features: a
  "What works and what doesn't yet" section on every element page + one known-limitations.md.
- Q3 Template: the R1 exemplar (docs/initiative-tracker.md) is THE shape for every element
  page. Content tabs only for true either/or alternatives.
- Q4 Reset turns clears Triggered: keep the plugin's behaviour; fix the docs
  (running-an-encounter.md) to match. No product ticket.
- Q5 hero-suite.md: make it a real short tutorial ("Track your hero": a session note with a
  Stamina bar, a Counter and Characteristics, built step by step).

### 2026-12-10 — cross-ticket note (SC-707 owner, relayed)
> the SC-707 implementer says the docs describe an initiative `statblock` as text or an inline
> object. The parser only reads text.
Owner check: develop's OLD initiative-tracker.md lines 98/137 say "string or object"; the R1
rewrite already says "`statblock:` takes text only" (line ~684). Resolved by this branch; no
other page on develop says inline object. SC-707 touched writing-blocks.md + compendium-sync.md
on develop (545a4804) — rebase onto it and keep its changes.

## Owner rulings

- 2026-11-27: Pipeline = R1 design round (audit + IA + style guide + one exemplar page,
  rendered) -> Scott direction check (one batched ask) -> implementation rounds by page group
  -> independent review -> land-ready.
- 2026-11-27: Deferred/hidden 7.0.0 elements (release audit §11, SC-407) stay out of the docs;
  do not resurrect pages removed by SC-407.

## Follow-up rulings
(none yet)

## Round log
- 2026-11-27 R1 dispatched: orchestration:reviewer (design + exemplar initiative-tracker page),
  brief sc419-r1-brief.md, report sc419-r1-design.md. Ticket -> Awaiting.
- 2026-11-27 R1 DONE (reviewer): dse branch head 5e41a982 (870f4f10 nav+extensions+yaml-basics
  placeholder, 4e163355 initiative rewrite, 9e326ead drop polyfill.io, 5e41a982 color spelling).
  mkdocs WARNINGs baseline 8 / branch 8. jest 14805 passed / 2 skipped (fresh, no shots cache).
  Report sc419-r1-design.md (IA §2, template §3, style guide §4, media §6, plan R2-R6 §7).

## Follow-up rulings (owner, 2026-11-27, on R1 follow-ups)
- FOLD into the round that owns the page: sidebar-text leaks (writing-blocks, stamina-bar,
  skills-element, negotiation-tracker); running-an-encounter errors (Triggered sentence pending
  Scott Q4, "click the circle" -> portrait for heroes, Malice "arrows" -> − / +); undocumented
  aliases ds-negotiation-tracker / ds-value-row; migrating-to-7 broken ../CHANGELOG.md link;
  one home each for reference-vs-snapshot and per-block prefs (already in IA).
- FOLD into R6: mkdocs.yml dead assets (stylesheets/extra.css, javascripts/mathjax.js,
  javascripts/tablesort.js), unpinned mermaid unpkg URL, unpinned CI mkdocs-material; full
  npm run docs-shots (stale initiative-tracker-stamina-modal.png may be regenerated earlier,
  in R3, with --only).
- TICKET: ds-initiative has no schema so in-block autocomplete offers nothing -> filed SC-707
  (Backlog, related to SC-419). Out of scope for SC-419.
- ACCEPT drive-by: polyfill.io removed from extra_javascript (9e326ead).
- 2026-11-27: Direction ask posted to Scott (Q1 Live Preview, Q2 deferred features, Q3 template,
  Q4 Reset turns + Triggered, Q5 hero-suite tutorial or drop). R2+ waits on his answers.
- 2026-12-10 Owner rebased sc419-dse-7-docs onto dse develop 545a4804 (clean; head 15afbf93).
  Ticket -> Awaiting, Needs Review removed.
- 2026-12-10 R2 dispatched: 4 parallel orchestration:implementer lanes, each in its own dse git
  worktree off 15afbf93 (/home/scott/code/steelCompendium/worktrees/sc419-lane-{a1,a2,b,c},
  branches sc419-lane-*), disjoint file ownership; brief sc419-r2-lanes-brief.md; reports
  sc419-r2-<lane>-report.md. Lanes do not touch mkdocs.yml / docs-manifest / CHANGELOG / src.
- PLAN after R2: R3 integration (implementer): merge 4 lanes into sc419-dse-7-docs, nav,
  known-limitations.md + troubleshooting.md, docs-examples parse test, mkdocs asset cleanup,
  SC419-MEDIA capture (manifest entries + full docs-shots), CHANGELOG, full battery, page
  shots -> R4 independent Opus review (fact-check vs src, examples render, style guide) ->
  fix -> scoped re-review -> land-ready. Remove lane worktrees (git worktree remove) in R3.
- 2026-12-10 CORRECTION: SC-707 LANDED (in 545a4804): initiative tracker blocks now suggest
  their fields (incl. nested hero/creature fields). Lane A1 told via SendMessage. The exemplar
  docs/initiative-tracker.md lines ~673-674 ("No autocomplete inside this block") are now
  WRONG -> R3 must fix (no lane owns that file).

## R2 follow-up rulings (owner, 2026-12-10)
- A1 DONE sc419-lane-a1 @ 8ce89d4e (warnings 8->15, all cross-lane links). A2 DONE
  sc419-lane-a2 @ b6b9d728 (8->8).
- FOLD R3: initiative-tracker.md:673-674 autocomplete limit is wrong (already in R3 brief).
- FOLD R3: autocomplete exists only for initiative tracker, Stamina bar, Skills (A1 read
  src/authoring/schemaSuggest.ts: def.schema or authoring.suggestSchema). VERIFY against src,
  then add "No field suggestions while typing yet" to the What-works section of each element
  page that lacks them, and fix advanced-usage.md:140-141 (claims every element has
  autocomplete) to link writing-blocks.md#autocomplete-inside-a-block.
- FOLD R3: settings.md:191 link -> advanced-usage.md per-block prefs home (if lane C hasn't);
  settings.md:154 link -> stamina-bar.md#change-recoveries (if lane C hasn't).
- FOLD R3: initiative-tracker.md Full Heal row: also removes all temporary Stamina (verify in
  StaminaEditModal).
- FOLD R3: index.md cards for known-limitations.md and troubleshooting.md.
- FOLD R3: stamina-bar-modal.png + initiative-tracker-stamina-modal.png stale ("Spend
  Recovery" -> "Heal Recovery Value"): the full docs-shots regenerates them; eyeball both.
- TICKET: /ds montage insert writes `_dse_anchor: 4c19ff` (deferred-sidebar leftover) ->
  filed SC-717 (Backlog, related SC-419, SC-403). Out of scope here.
- Anchors other lanes link to (keep): writing-blocks.md#blocks-inside-callouts-and-quotes,
  skills-element.md#layouts-style, stamina-bar.md#recoveries-and-winded.
- B DONE sc419-lane-b @ 4aaae9f8 (real warnings 8->17, all cross-lane links to lane C pages).
- ACCEPT: compendium-reference.md has no YAML tip box (no YAML in that block).
- FOLD R3: writing-blocks.md says the compendium-reference command always writes ds-scc —
  wrong: it writes ds-sb / ds-feature / ds-featureblock for those three families, ds-scc for
  everything else (lane B verified in src). Fix in writing-blocks.md (+ anywhere else it's said).
- FOLD R3: statblock-side-by-side.png is stale (760px, looks like statblock.png; manifest wants
  1200px two-column) — the full docs-shots regenerates it; eyeball it.
- FOLD R3: if lane C didn't already, retarget compendium-sync.md's link to
  statblock.md#use-a-creature-from-the-compendium -> compendium-reference.md.
- FOLD R4 review: verify lane B's carried-over unverified facts ("+2" == "2" for
  characteristics; companion card shows its level 1 abilities).
- DROP: stale comment in src/elements/scc/definition.ts (code comment, not user-facing; no
  src changes on this docs ticket).
- TICKET: roll: "Power Roll + Reason + 2" drops the +2 -> filed (see below), docs keep it as a
  limit.
  -> SC-718 (Backlog, related SC-419).
- C DONE sc419-lane-c @ fd399fc5 (8->20, all links to lane B pages).
- ACCEPT C drive-bys (values-row name+effect form, styling valid fragment, settings labels).
- FOLD R3 (all, verify each against src first; lane C read the pre-merge base, so some may
  already be fixed by lanes A1/B):
  * initiative-tracker.md: `/ds` writes `ds-it` (first alias), not `ds-initiative`.
  * statblock.md + writing-blocks.md: insert-reference command block names (ds-sb /
    ds-feature / ds-featureblock vs ds-scc) — say it correctly everywhere.
  * writing-blocks.md: a snapshot keeps a trimmed `metadata:` block (not "drops metadata");
    its per-block appearance overrides section links to advanced-usage.md.
  * retarget compendium-sync.md#referencing-a-compendium-entry-in-your-notes and
    #what-renders-and-what-doesnt-yet links (index, README, common-element-fields,
    migrating-to-7) to compendium-reference.md.
  * wherever a page says "the example /ds writes", name the block name /ds writes (first alias).
  * FACT-CARRY CHECK: lane C's report lists ds-scc and rolling facts it removed from its pages;
    confirm every one is on compendium-reference.md / rolling.md (lane B); add any missing.
- DROP: migrating-to-7 optional Skills "Skill List" header note — R4 reviewer may raise it if a
  user would actually hit it.
- 2026-12-10 R3 integration dispatched (orchestration:implementer), brief
  sc419-r3-integration-brief.md.
- 2026-12-10 Dispatcher: dse develop -> 1c7e9c73 (SC-694 Sync keeps an edited compendium note;
  CHANGELOG + maybe sync docs). New baselines: jest 15116/2; lifecycle 63/64 (G-S112 fails on
  clean develop too, SC-719); e2e 951/970 ok 0 failed 19 known-bug 540/540; shots 636, freeze
  280/280, parity 0/0/24. R3 told via SendMessage to rebase onto 1c7e9c73 after merges (keep
  both CHANGELOG entries; carry SC-694 doc facts into lane C's structure).
- Owner fast-forwarded the worktree superproject 27378b7e -> ca49e16e (workspace main) and
  updated v2 (457b617f) + steelCompendium.github.io (2e587120) to their pins, on branch
  sc419-dse-7-docs. dse submodule left to R3.
- 2026-12-11 R3 DONE_WITH_CONCERNS: dse head d5901ce8 on develop 1c7e9c73. mkdocs 0 warnings,
  --strict passes. jest 15142/2 (15116 + 26 new). tsc/lint clean. lifecycle 63/64 + G-S97
  fails on branch after docs-shots (passes with demo-vault/DS Compendium + Harness moved aside;
  passes on fresh develop) — UNDIAGNOSED. e2e: no clean run (host saturated by other e2e runs;
  infra timeouts only). Branch touches visual-harness/entry.ts (#mount maxWidth lifted when
  width>760) -> shots/freeze/parity REQUIRED.
## R3 follow-up rulings (owner, 2026-12-11)
- TICKET: Rolling setting help text names ds-roll ("The ds-roll element always rolls") ->
  SC-720 (Backlog). Docs omit rolling-settings.png until then (accepted).
- GATE ROUND G (implementer): shots+freeze+parity (entry.ts), full e2e on a less-loaded host,
  G-S97 diagnosis (is docs-shots-then-lifecycle a pre-existing develop interaction or caused by
  this branch's harness changes?).
- FOLD fix round: common-fields-collapsed.png focus ring on last chevron (blur before capture),
  if cheap.
- DROP: random dice in rolling-result-card.png / rolling-modifiers-open.png (content correct;
  bytes vary per run, not gated). DROP: sample.png 1.3 MB (pre-existing, not this ticket).
- R4-X verifies "+2 == 2" characteristics and companion level-1 abilities.
- 2026-12-11 R4-X, R4-Y (orchestration:reviewer) + G (orchestration:implementer) dispatched.
- 2026-12-11 R4-X DONE: FIX-REQUIRED (0 HIGH, 3 MEDIUM, 8 LOW), report sc419-r4-x-review.md.
  Docs-examples test probed non-vacuous (3/3 breaks caught). "+2"==2 true unquoted; companion
  level-1 true ("abilities and traits").
## R4-X rulings (owner)
- FOLD fix round F: M1 (warn against quoting scores on characteristics-element.md:117,
  statblock.md:173; and qualify yaml-basics.md:109 "When in doubt, quote it" so it doesn't
  apply to numbers), M2, M3 (each element page's tip box uses THAT element's own field and
  list examples; no list rule where the block has no lists), L1-L6 per report text, L7 (clipped
  hover menu in skills-style-list.png / scc-reference.png: move the pointer away / capture fix
  in docs-manifest, re-run docs-shots --only for those two, eyeball) if cheap, else drop with note.
- TICKET: quoted "+2" drawn as "++2" -> SC-721 (Backlog).
- L8: no docs change now; SC-717 description updated to mention the gm-trackers.md sentences.
- 2026-12-11 R4-Y DONE: FIX-REQUIRED (1 HIGH, 8 MEDIUM, 12 LOW), report sc419-r4-y-review.md.
  entry.ts width lift reasoned safe (all frozen widths 300-660, parity passes no width).
  Deferred guard not weakened. docs-examples test probed non-vacuous.
## R4-Y rulings (owner)
- FOLD fix round F: H1, M1-M8, L1-L8, L10, L11 (add README.md to docsExamples pages), L12,
  each per the report's prescribed text (verify against src as you go).
  H1 fix direction: tell readers the code needs `scc:` in front when written under
  `statblock:` (or to use the Ctrl/Cmd pick, which copies `scc:<code>`), on
  running-an-encounter.md and troubleshooting.md and anywhere else the same advice appears.
- DROP: L9 media cosmetics (nothing wrong; cosmetic crops not worth a capture round).
- TICKET: "Unknown SCC code" card names a nonexistent command -> SC-722 (Backlog).
- DROP: stale collapsed comment in scc/definition.ts (code comment; same as earlier drop).
- 2026-12-11 Fix round F dispatched (fresh orchestration:implementer; no author of R2/R3),
  brief sc419-f-fix-brief.md. Media items (R4-X L7 hover-menu clip, focus ring) wait until
  gate worker G finishes (G is running lifecycle/e2e in the same worktree).
- 2026-12-11 F DONE (media pending): head cabac792 (14ce5088 R4-X fixes, cabac792 R4-Y fixes + README in docsExamples). jest docs/build 250 pass, mkdocs --strict 0 warnings. Scoped re-reviews sent to R4-X and R4-Y (each reviews only fixes of its own findings).
- 2026-12-11 R4-X re-review APPROVED (cabac792). New LOW N1 (yaml-basics.md:110-111 'a Stamina value' vs statblock quoted stamina) -> FOLD into F's media step: reword to 'such as a characteristic score or a Stamina bar's numbers'.
- 2026-12-11 R4-Y re-review APPROVED (cabac792; H1 re-probed: scc.v1:/scc: codes resolve, bare fails as docs warn). Two LOW nits -> FOLD into F's media step: mkdocs.yml:17-18 comment wording '(no new pip package; CI pins mkdocs-material 9.8.2)'; troubleshooting.md:63 'hero (or creature) statblock reference'.
- 2026-12-11 Usage-limit stop: G died mid-run (reading G-S97 test). Resumed via SendMessage at head cabac792 (docs/test delta only since d5901ce8). Lane worktrees already removed by R3. Superproject worktree ff'd to workspace main 3f2a00df (v2/github.io pins unchanged). dse branch already on develop 1c7e9c73.
- 2026-12-11 G DONE on d5901ce8 (delta to cabac792 is docs/test only; src/harness/e2e diff empty):
  shots 636, freeze 280/280 OK, parity 0/0/24. e2e 950/970 ok 1 failed 19 known-bug 540/540;
  the 1 failure INIT-W10 (timing, load 41-48) passed alone -> 951 effective. lifecycle 62/64 as
  run: G-S59 failed under load, passed alone; G-S112 = SC-719 -> 63/64 effective (expected).
  G-S97 passes with DS Compendium/Harness aside; fails on CLEAN DEVELOP after docs-shots too ->
  PRE-EXISTING -> TICKET SC-725 (Backlog). develop's docs-shots conditions.gif "Done" flake is
  already fixed by this branch (R3 drive-by) -> no ticket.
- F media step released (resume F): R4-X L7, focus ring, N1, R4-Y two LOW nits, + fresh owner
  page shots.
- 2026-12-11 F step 3 DONE: head 66f40adc (camera parks pointer before docs note captures;
  docs-shots blurs focus before browser shots; 3 PNGs regenerated; nits). jest docs/build 250
  pass, mkdocs --strict 0, tsc + lint clean. R4-Y asked for scoped re-review of 66f40adc.
- Owner eyeball of index top: "What do you want to do?" cards sit below a full-height sample
  gallery -> FOLD (F): cards first, image after and smaller. F resumed.
- 2026-12-11 R4-Y re-review of 66f40adc APPROVED (camera change gated by DOCS_MODE; docs-shots blur only in runBrowserShots; PNGs clean; nits correct). index.md reorder in progress by F.
- 2026-12-11 F index reorder DONE: head 48b4c2c5 (docs/index.md only; cards first, sample image in a collapsible). Owner eyeballed index + getting-started shots. Final chore dispatched: full jest/tsc/lint at 48b4c2c5 + workspace CHANGELOG bullet in the worktree superproject.
- 2026-12-11 Dispatcher rule: any FULL e2e or lifecycle run must be wrapped: flock /tmp/dse-full-gate.lock <cmd> (/home/linuxbrew/.linuxbrew/bin/flock). Docs builds/single-test reruns exempt. Currently running: final chore (jest/tsc/lint only) — no lock needed.
- 2026-12-11 FINAL: dse 48b4c2c5 on develop 1c7e9c73: tsc, tsc -p e2e, lint rc=0; jest 15144
  passed / 1 skipped (shots cache present). Superproject worktree branch d051af24 (workspace
  CHANGELOG bullet) on main 3f2a00df; dse pointer bump left to the lander.
  Result comment posted to SC-419 (no ask; ticket stays Awaiting until landed).
  LAND-READY reported to dispatcher.

## LANDED (2026-12-11)
- dse develop 48b4c2c5 (pushed 1c7e9c73..48b4c2c5, 61 commits); workspace main merge 89531295,
  bookkeeping 0dc852c5. Worktree removed. Ledger preserved at
  docs/superpowers/dse-overhaul/build-ledgers/sc419-dse-7-docs/ (copy taken before this
  section). dse-verify CURRENT carries SC-419 numbers + the SC-725 workaround.
- develop CI (Plugin CI + docs ci, which publishes the `dev` docs) started on push.
- Ticket -> Done; landed comment posted. Follow-ups: SC-717, SC-718, SC-720, SC-721, SC-722, SC-725
  (all Backlog), plus SC-707 (landed before this ticket).
