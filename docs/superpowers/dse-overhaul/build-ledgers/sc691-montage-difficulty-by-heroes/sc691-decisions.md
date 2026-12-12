# SC-691 decisions ledger — set the montage test difficulty from the number of heroes

Effort: `sc691-montage-difficulty-by-heroes` · worktree `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes`
· dse branch `sc691-montage-difficulty-by-heroes` cut from `develop` @ `a0e55f6b` · workspace `origin/main` @ `0d6f4897`.

Workers: read THIS file, never the tracker.

## Scott rulings (verbatim, dated)

### 2026-11-23 — ticket title + description (the whole spec so far)

Title: "set the test difficulty (easy, medium, hard) based on the number of heroes"

> request from an rc user.  I want to talk about this one

No comments on the ticket as of 2026-11-24. Project: DSE 7.0.0.

**Consequence: nothing lands on this ticket until Scott has talked it through.** Round 1 is a
mock/evidence round that gives him a picture to talk about. It is not a sanctioned design.

### Earlier Scott rulings that bear on the design

- SC-191 guide text (`src/elements/montage/GuideView.ts:81` quotes him): the montage guide
  "shouldnt take up a bunch of screen real estate". The guide already prints the book's
  limits table with the foot "For five heroes. ±1 to both per hero over or under five, minimum 2."
- Working preference (2026-06-19): "Stop trying to minimize work. We will always try to do the
  right thing, even if that means taking extra time to do it. Consistency is important."
- Scott is colorblind: a pressed/selected state never rests on colour alone.

## The rule being automated (Draw Steel Heroes, "Montage Test Difficulty", book source line 21311)

| Difficulty | Success limit | Failure limit |
|---|---|---|
| Easy | 5 | 5 |
| Moderate | 6 | 4 |
| Hard | 7 | 3 |

"for groups with five heroes". Then:

> For four or fewer heroes, decrease the success limit and failure limits by 1 (to a minimum of 2)
> for every hero fewer than five. For example, if a group has only three heroes, an easy montage
> test has a success limit and failure limit of 3.
> For six or more heroes, increase the success and failure limits by 1 for every hero more than five.

The book's word is **Moderate** (the ticket title says "medium"; "Medium" is the book's word for a
single test's difficulty, a different table). The element's guide already says Moderate.

## Current state of the element (dse `a0e55f6b`)

- `success_limit` / `failure_limit` are free-entry numbers in the block's YAML; 0 means unset.
- The ⋯ menu item "Set limits…" opens `MontageSetLimitsModal` (`src/elements/montage/ConfigModals.ts`):
  two number inputs, Cancel / Save. `setMontageLimits` (`model.ts:787`) writes them.
- Heroes are rows on the board (`participants`); "Add a hero" / "Remove a hero" (SC-690) are ⋯ menu items.
- Nothing ties the limits to the number of heroes today.

## Owner calls (ticket-owner, not Scott — each is reported to Scott in the ask)

### 2026-11-24 — O1: round 1 mocks "difficulty chips inside the Set limits… sheet" (option A)

The sheet gains a Difficulty row of three chips, Easy / Moderate / Hard. Each shows the two limits
it would set for the heroes on the board now. Pressing one fills the two number fields; Save writes
them as today. The numbers can still be typed by hand. No new YAML key, and the limits do not move
on their own when a hero is added or removed later.

Reason for mocking this one: it is the smallest change that does the user's arithmetic, it keeps the
Director in charge of the numbers (the book: "The Director determines the success limit and failure
limit"), and it adds no second source of truth to the block.

Alternative to report to Scott (option B): store `difficulty:` in the block and derive the limits
from the roster, so adding or removing a hero moves the limits. Not mocked.

### 2026-11-24 — O2: details of the mock (owner defaults, all open for Scott)

- Hero count = the number of hero rows on the board (the same list "Remove a hero" shows).
- No heroes on the board: the chips show the book's five-hero numbers and the hint line says so.
- Each limit is clamped to a minimum of 2 on its own (3 heroes, Hard = 5 / 2).
- A chip reads as pressed whenever the two fields equal its numbers (on open, after a press, after typing).
  Two chips can be pressed at once for 1 hero, where Easy and Moderate are both 2 / 2.
- The menu item keeps its name "Set limits…".

## Round log

- R1 (mock/evidence, implementer): brief `sc691-brief-r1-mock.md`, report `sc691-r1-mock-report.md`.
  - R1 result (2026-11-24): DONE at dse `34308f70` (one commit on `a0e55f6b`, not pushed). tsc + lint clean;
    jest 14732 passed / 1 skipped (+16); shots 592, 0 shot files changed vs a clean `a0e55f6b` build;
    freeze 280/280. New control ids `montage.limits.difficulty.{easy,moderate,hard}` registered in
    `e2e/manifest/montage-limits-modal.ts` (the e2e gate will want click pairs for them). Not run: lifecycle,
    e2e, parity. Not written: docs, changelog. Evidence is from the browser harness, not real Obsidian.
  - R1 follow-up (same worker): 3-hero shots, because the `mid` fixture has 5 heroes and showed only the base numbers.

## Worker follow-ups, ruled (owner)

- Harness mock Modal renders every modal shot unframed (no Obsidian `.modal` frame): **drop for now** —
  harness infrastructure, not this ticket; revisit only if the final round's evidence needs it.
- Pre-existing: Success limit / Failure limit inputs do not left-align (labels wrap to different widths):
  **fold into the implementation round if Scott approves the sheet** (same file, same sheet, visible in the
  very screenshots he is reviewing). Mentioned to Scott in comment 1.

## Ask 1 posted — 2026-11-24

Comment 1 (`sc691-comment-1.md`, log `sc691-post-1.log`) posted with four harness shots; ticket In Progress +
`Needs Review`. Open questions put to Scott: (1) limits follow the roster or one-time fill (owner recommends
one-time fill, as mocked); (2) a "Heroes" number in the sheet for an empty board, or the five-hero fallback
as mocked; (3) rename the menu item "Set limits…" or leave it. Also told him the owner plans to fix the two
pre-existing cosmetic faults in the sheet (title tight to first row: title box bottom = first row top, no
margin; Success/Failure fields not left-aligned) in the same change unless he objects.

**State: parked on Scott. Nothing is land-ready. Branch dse `34308f70`, one commit on `a0e55f6b`, not pushed.**

Remaining work once he rules (if the mocked shape stands): e2e specs + click pairs for the three new control
ids, real-Obsidian evidence, `docs/gm-trackers.md`, CHANGELOG line, the two cosmetic fixes, full battery,
independent review (reviewer must not be the R1 implementer), scoped re-review.

## Scott ruling — 2026-12-10 (given in the dispatcher session, relayed to the owner by the dispatcher; not a ticket comment)

Verbatim, as relayed:

> sc-691: yeah this is right.  go with your recommended

It answers comment 1 (2026-11-24). What it settles, read against that comment:

- The mocked shape is approved: Difficulty row of Easy / Moderate / Hard in the "Set limits…" sheet.
- Q1 (follow the roster?): the owner's recommendation stands. **The limits are a one-time fill. No `difficulty`
  key in the YAML; adding or removing a hero never moves the limits.**
- Q2 (empty board): as mocked and as the owner said it had been left out — **five-hero numbers plus the hint line; no "Heroes" number field.**
- Q3 (menu item name): comment 1 gave no recommendation either way. Owner call O3 below.
- The two pre-existing cosmetic faults: comment 1 said "I plan to fix both in the same change unless you
  object." No objection. **Fix both.**

Dispatcher, same message: dse `develop` is now `545a4804`; baselines jest 15101 passed / 2 skipped, lifecycle
64/64, e2e `949/969 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs`, shots 636, freeze 280/280, parity
0 / 0 / 24. Workspace `origin/main` is `a8e7976d`. "Scott wants to finish the remaining 7.0.0 tickets and then cut 7.0.0."

### 2026-12-10 — O3 (owner call): the menu item keeps the name "Set limits…"

"yeah this is right" approves the mock, and the mock keeps the name. Renaming it would also rename a control
Directors already know from rc builds. The docs page and the changelog say where the difficulty buttons are.
Reported to Scott in the closing comment.

## Round log (continued)

- R2 (finish implementation, implementer): brief `sc691-brief-r2-impl.md`, report `sc691-r2-impl-report.md`.

## Base moved — 2026-12-10 (dispatcher, mid-R2)

dse `develop` is now **`1c7e9c73`** (SC-694 landed on `545a4804`); workspace `origin/main` is **`ca49e16e`**.
Baselines at `1c7e9c73` (dse-verify CURRENT): tsc + lint clean · jest **15116 passed / 2 skipped** ·
lifecycle **63/64** — G-S112 fails in all 7 cells on a clean base too, outside any branch (**SC-719**) ·
e2e **`OBSIDIAN-E2E done: 951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs`** (authoring flakes
AUTH-C12 / AUTH-S14 seen once each at high host load; both pass alone) · shots **636** · freeze **280/280** ·
parity **0 / 0 / 24**. These replace the `545a4804` numbers in brief R2 §4.

Dispatcher also asks: bring the worktree's `v2` and `steelCompendium.github.io` checkouts up to their pins.
Note: an SC-387 cleanup pushed the R1 tip `34308f70` to GitHub as `wip/sc691-montage-difficulty-by-heroes`
(a backup; our branch is untouched). Nobody on this effort pushes.
  - R2 result (2026-12-10): DONE_WITH_CONCERNS. Plugin `7d49e5aa` (4 commits) on `1c7e9c73`; superproject `0c8bfdcb`
    (1 changelog commit) on `origin/main` `3e77ecd2`; `v2` → `457b617f`, `steelCompendium.github.io` → `2e587120`.
    tsc + lint clean · jest 15136 / 1 skipped · shots 636, none changed · freeze 280/280 · parity 0 / 0 / 24 ·
    lifecycle 62/64 (G-S112 = SC-719; G-S97 red on a clean `1c7e9c73` on this host too; G-S59 one load flake) ·
    e2e: no clean single full line (host overloaded by other efforts' e2e runs; full run 834/983 ok, 130 "did not run";
    union with re-runs 983/983 ok, 549/549 pairs; +13 tests MONT-S08..S20, +9 pairs).
    Findings: title gap was a harness artefact (nothing changed); label column fixed, scoped to Set limits rows;
    an outside edit closes the sheet (SC-650), so the stale-count press is jest-pinned only; **initial focus is now
    the Easy button, was the Success limit field.**
- R3 (independent review, reviewer): brief `sc691-brief-r3-review.md`, report `sc691-r3-review-report.md`.
  Must produce the clean full e2e line.

## Worker follow-ups from R2, ruled (owner)

- G-S97 red on a clean `1c7e9c73` on this host: **ticket** if the reviewer confirms it and none exists (it blocks a
  clean lifecycle for every effort, like SC-719).
- e2e runner has no guard against concurrent runs / no retry for sessions that failed to launch: **ticket** (Backlog) —
  cost this effort a full round of re-runs; cross-effort infrastructure.
- obsidian camera dirties tracked `demo-vault/.obsidian/appearance.json`: **ticket** (Backlog), small; a worker that
  forgets to restore it commits or trips the dirty check.

## 2026-12-11 — resumed after the usage-limit stop (Scott, via dispatcher: "continue")

No leftover gate processes; worktree clean at plugin `7d49e5aa` / superproject `0c8bfdcb`; bases unchanged
(`1c7e9c73`, `3e77ecd2`). R3 reviewer dispatched (host load ~1).

Tickets filed (Backlog, related to SC-691) — out of scope for every SC-691 round:
- **SC-723** — e2e gate: concurrent runs on one host make tests report "did not run".
- **SC-724** — obsidian-shots camera leaves tracked `demo-vault/.obsidian/appearance.json` modified.
- G-S97 red on clean base: pending the reviewer's confirmation before filing.

Open owner question for R3's result: initial focus on the Easy button (was the Success limit field). In the real-Obsidian
shot the focus ring on unpressed Easy is heavier than the pressed Moderate's border. Reviewer asked for four facts.

## 2026-12-11 — dispatcher rule: shared lock for full gate runs (every brief from here on must carry it)

Every FULL e2e or lifecycle run holds `/tmp/dse-full-gate.lock`:
`/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <the usual full-e2e or lifecycle command>`
(blocks until free). Single-test re-runs do not need it. Do not kill a run already in flight; failures outside
our code under load are likely flakes — re-run just those tests. Passed to the R3 reviewer by message.

## Base moved — 2026-12-11 (dispatcher, during R3)

dse `develop` is now **`48b4c2c5`** (SC-419 landed: the DSE 7.0.0 docs rewrite — mostly `docs/*`, `mkdocs.yml`, a
docs-examples test, the CHANGELOG). Workspace `origin/main` is **`0dc852c5`**. Rebase before land-ready.
Baselines at `48b4c2c5`: tsc + lint clean · jest **15144 passed / 1 skipped** (with the shots cache) ·
lifecycle **63/64** (G-S112 = SC-719) · e2e **950/970 ok, 1 failed (INIT-W10, a load flake that passes alone),
19 known-bug, coverage 540/540 pairs** · shots **636** · freeze **280/280** · parity **0 / 0 / 24**. Full runs take the flock.

**New footgun SC-725:** G-S97 fails in any worktree once `npm run docs-shots` has run there. Move
`demo-vault/DS Compendium` and `demo-vault/Harness` aside before lifecycle and put them back after.
This is the G-S97 red the R2 implementer saw; **no separate G-S97 ticket from this effort** (SC-725 covers it).

Plan: R3 review finishes on `7d49e5aa`@`1c7e9c73` undisturbed. The rebase onto `48b4c2c5` is folded into the R4
fix round (our `docs/gm-trackers.md` and CHANGELOG edits will meet the docs rewrite), then a scoped re-review of
the rebase + fix delta.

## R3 review result — 2026-12-11 (reviewer, on `7d49e5aa`@`1c7e9c73`): FIX-THEN-LAND

Report `sc691-r3-review-report.md`. BLOCKER 0 · HIGH 0 · MEDIUM 1 · LOW 4 · INFO 7. Reviewer's gates: tsc + lint
clean · jest 15136 / 1 skipped · **full e2e under the lock: `OBSIDIAN-E2E done: 964/983 ok, 0 failed, 19 known-bug,
coverage: 549/549 pairs`** · G-S97 green with the two demo-vault folders absent (SC-725 confirmed) · G-S59 a load flake.
16 mutations, survivors M8, M11, M14.

### Owner rulings on the findings (2026-12-11)

- **MEDIUM-1 (initial focus on Easy, ring on a mouse open, stray Enter/Space fills Easy's numbers): FIX as prescribed.**
  The window opens with focus in the Success limit field, where it was before this ticket. Kit hook
  `initialFocus()` on `DseModal`, default = today's first-focusable query (every other window unchanged);
  `MontageSetLimitsModal` returns the Success limit input. MONT-S19 updated; a probe that a mouse open puts no ring on any Difficulty button.
- **LOW-1 (nothing pins the check glyph / bold of the pressed state): fold** into R4 (MONT-S10 asserts glyph visibility and font weight).
- **LOW-2 (typed `2.5` shows no check but Save writes 2): fold** — the pressed-state reflect uses the same truncate-and-clamp as the write.
- **LOW-3 (hero count not pinned to the board's rows): fold** — one jsdom case with a roster item that has no name.
- **LOW-4 (a second view's edit leaves the window open with old numbers; Save refused; pre-existing): ticket SC-726
  (Backlog). Out of scope for R4.** Correction to this ledger and to the R2 report: "an outside edit closes the sheet, so
  a stale count cannot reach a press" is FALSE for an edit made in a second view of the same note. Nothing wrong is
  written (the Save is refused).
- **INFO-6a (hint line not tied to the buttons for screen readers): fold** — `aria-describedby` from the Difficulty group to the hint.
- **INFO-6b (at one hero Easy and Moderate both show the check; docs silent): fold** — one sentence in the docs.
- **INFO-7 (develop rewrote the docs): required in R4** — re-home the SC-691 passage in the rewritten `docs/gm-trackers.md`;
  reword the "doesn't know the difficulty" entries (gm-trackers and `known-limitations.md`) so they are true.
- INFO-1..5: no action. INFO-4 (a flow-style roster is rewritten in block style on Save): **drop** — the montage's existing serializer, unchanged by this ticket.

- R4 (fix round + rebase onto `48b4c2c5`, implementer): brief `sc691-brief-r4-fix.md`, report `sc691-r4-fix-report.md`.
- R5 (scoped re-review of the R4 delta, a reviewer other than the R4 author): to follow.
  - R4 result (2026-12-11): DONE. Plugin `c4e67a05` on `48b4c2c5`; superproject `ab81ddeb` on `102fc581`. New commits
    `8887791b`, `923b6195`, `c4e67a05`; round-2 commits unchanged per range-diff except the docs commit (now only the
    CHANGELOG bullet). tsc + lint clean · jest 15171 / 1 skipped (+27) · mkdocs --strict rc 0, 0 warnings · lifecycle
    63/64 (G-S112 only) · e2e one uninterrupted run under the lock `965/984 ok, 0 failed, 19 known-bug, coverage:
    549/549 pairs` · shots 636 none changed · freeze 280/280 · parity 0 / 0 / 24. M8, M11, M14 now red.
  - R5 dispatched: scoped re-review by the R3 reviewer (did not author R4).

## R5 scoped re-review — 2026-12-11: LAND

Report `sc691-r5-rereview-report.md`. MEDIUM-1, LOW-1, LOW-2, LOW-3, INFO-6a, INFO-6b, INFO-7 all FIXED; rebase clean
(3 code/test commits `=` in the range-diff); nothing out of scope touched. Reviewer's gates at `c4e67a05`: tsc + lint
clean · jest 15171 / 1 skipped · e2e `--element=montage` 153/153 ok · mkdocs --strict rc 0 · mutations M8, M11, M14, MF
and five extra controls all red. Reviewer relied on the implementer's full e2e line and lifecycle (same head).

Owner rulings on the three new INFO items:
- INFO-N1 (typing right after open appends to the stored number, 4 → 47; same on base): **ticket SC-728** (Backlog).
  Not folded: pre-existing, and a source change now would need the whole battery and another review round.
- INFO-N2 (Shift+Tab at the first control does not wrap; Obsidian's focus trap, same on base): **drop**.
- INFO-N3 (docs wording nit; "Medium" in the Test tiers strip): **drop** — "Medium" is the book's word for a single
  test's difficulty, and the bullet reads true as written (owner read it).

## LAND-READY — 2026-12-11

- Plugin branch `sc691-montage-difficulty-by-heroes` @ **`c4e67a05`** on `origin/develop` `48b4c2c5` (4 + 3 commits; not pushed).
- Superproject branch `sc691-montage-difficulty-by-heroes` @ **`ab81ddeb`** on `origin/main` `102fc581` (1 changelog commit;
  `draw-steel-elements` pointer NOT staged — landing bumps it).
- Gates on `c4e67a05`: tsc (incl. `tsc -p e2e`) + lint clean · jest **15171 passed / 1 skipped** · lifecycle **63/64**
  (G-S112 = SC-719; run with the SC-725 folders moved aside) · e2e **`OBSIDIAN-E2E done: 965/984 ok, 0 failed,
  19 known-bug, coverage: 549/549 pairs`** (one uninterrupted run under the lock) · shots **636**, none changed ·
  freeze **280/280** · parity **0 / 0 / 24** · `mkdocs build --strict` rc 0, 0 warnings.
- **No freeze rebaseline.** No new known-bug markers. New e2e ids MONT-S08..S21 (+14 tests, +9 pairs over base).
- Tickets filed by this effort: SC-723, SC-724, SC-726, SC-728 (all Backlog).
- Comment 2 (`sc691-comment-2.md`) posted: "can this close?"; ticket In Progress + `Needs Review`.
- For the dse-verify CURRENT line after landing: jest 15171 / 1 skipped; e2e 965/984 ok, 0 failed, 19 known-bug, 549/549 pairs.

## LANDED — 2026-12-11 (dispatcher)

dse `develop` @ `c4e67a05`; workspace merge `81cb09f3`; bookkeeping commit `0408feb6`; worktree removed; ledger
preserved at `docs/superpowers/dse-overhaul/build-ledgers/sc691-montage-difficulty-by-heroes/`. Owner verified on
origin: `origin/develop` = `c4e67a05`, `origin/main` pins `draw-steel-elements` at `c4e67a05` and contains both commits.

## Close-out — 2026-12-11 (owner)

- Comment 3 (`sc691-comment-3.md`, log `sc691-post-3.log`) posted: landed note with the ask restated in full
  ("can this close?", the three owner calls, one real-Obsidian picture), so the last comment is self-contained.
- Ticket left **In Progress + `Needs Review`**: the only thing outstanding is Scott's answer. No agent work is in flight.
- On his answer: "yes" → set Done, remove `Needs Review`. A change to one of the three owner calls (menu item name,
  initial focus, title spacing) → a new small change in a fresh worktree off current `develop`; the worktree for this effort is gone.
- Open Backlog tickets filed by this effort: SC-723, SC-724, SC-726, SC-728.

## Scott ruling — 2026-12-12 (given in the dispatcher session, relayed by the dispatcher; covers every In Progress ticket)

Verbatim, as relayed:

> There are still sc tickets that are marked "in progress" - can we land those?  Im not gonna lie, I dont have much energy to look at all that text.  Can you go with the recommended approach for them unless they desperately need my attention

Applied to SC-691: the only open question was "can this close?", with three owner calls recommended as built (menu
item keeps "Set limits…"; the window opens with the cursor in the Success limit field; title spacing left alone).
The recommendation is to close as built. **No code needed. Nothing lands; the release sha does not move.**

## CLOSED — 2026-12-12 (owner)

Comment 4 (`sc691-comment-4.md`, log `sc691-post-4.log`) posted; ticket set **Done**, `Needs Review` removed.
Backlog tickets filed by this effort stay open: SC-723, SC-724, SC-726, SC-728.
