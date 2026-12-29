# Working preferences & collaboration conventions

How Scott (project owner) works and what he expects from agents on this project. This file
is the canonical home for preferences and cross-cutting conventions — **never store these
in machine-local agent memory** (Scott works across multiple computers; per-machine state
is invisible everywhere else). Technical footguns belong in their owning doc
(`git-workflow.md`, `worktrees-and-submodules.md`, sub-repo docs), not here.

## How Scott reviews and reports

- He finds issues by browsing the **rendered v2 site** (or, for the DSE plugin, rendered
  elements in **Obsidian**), not the source markdown, and reports them qualitatively
  ("Rapid-Fire isn't linked in the kit table"). His root-cause hunches are often right —
  take them seriously.
- Verify your own work against rendered output too: regenerate (`gen` + `site`) and
  inspect `v2/docs/...`, or use the visual harnesses (plugin:
  `draw-steel-elements/visual-harness/`, `npm run shots` / `npm run obsidian-shots`;
  site: browser screenshots via playwright-core + Brave, see
  `v2/.repo-docs/troubleshooting.md` → e2e section). **Never do blind CSS/design work** —
  render and look.

## Do the right thing over minimizing work

Scott's explicit direction (2026-06-19): *"Stop trying to minimize work. We will always
try to do the right thing, even if that means taking extra time to do it. Consistency is
important."* Don't bias recommendations toward the smallest-blast-radius option or frame
"minimal work" as a virtue. When an existing pattern already solves a parallel problem,
mirror it fully rather than approximating it. Still surface trade-offs and effort
honestly — but recommend the *correct/consistent* option, not the cheapest.

The same instinct applies to coverage: when asked for a "full comprehensive audit" (e.g.
SCC link sweeps), deliver breadth and document what's deferred. He'll accept a
scoped/deferred tail when the rationale is sound. (Linking density policy itself:
`steel-etl/docs/linking-guide.md`.)

## Scott is colorblind — design and evidence implications (disclosed 2026-08-09)

Scott: *"sorry I didnt realize it was purple before; im colorblind"* (SC-132, reacting to
the violet temp-stamina bar he'd perceived as something else — the blue/purple axis at
minimum is unreliable for him). Consequences for all design work and review evidence:

- **Never let hue be the only channel** for a state or category — pair color with shape,
  position, texture, label, or icon (the Steel design language's materials/notches/glyphs
  already lean this way; keep it that way deliberately).
- **Name the colors in prose** when presenting options or describing what a screenshot
  shows ("the violet segment", "amber at winded") — he may not see the distinction being
  discussed, and unnamed color references can silently mislead his picks.
- Blue-vs-purple contrasts specifically should never carry meaning alone.

## Brainstorming & design questions

Prefer **open-ended prose questions** over rigid multiple-choice UI (`AskUserQuestion`):
his design answers are often hybrids the fixed options can't capture, and he'll reject a
single-select to elaborate in his own words. Lead with a recommendation + reasoning and
invite nuance; reserve option lists for genuinely binary/mutually-exclusive forks.

## Surface visible progress

Invisible work (refactors that deliberately preserve appearance, infrastructure) *feels*
like zero progress to someone looking at the running app — that perception cost is real
(2026-07-06: *"what was actually accomplished? we've been burning tokens…"*). So:

1. When work is invisible by design, **proactively explain in plain English what changed
   and why it isn't visible** — before he asks.
2. **Get him in front of rendered output early**; lean toward visible/demonstrable
   milestones.
3. **Right-size review overhead**: full per-task subagent review + top-model final
   reviews are for correctness-critical work; be sparing on low-risk mechanical or
   CSS-value tasks.

## Deferred functionality must be documented in the user-facing docs (Scott's rule, 2026-08-16)

From the SC-135 rulings: *"Anything we are delaying until after 7.0.0 needs to get clearly
documented in the site documentation. Clarity with what works and what doesnt is important
so I dont need to be addressing a ton of 'why doesnt X work?'"* When a feature ships
partially (a mode unsupported, a phase deferred to a backlog ticket), the shipping ticket's
scope **includes a plain-language "what works / what deliberately doesn't yet" section in
the plugin's site docs** — written for his non-technical userbase, not as internal ticket
references. A deferral without that docs note is incomplete work.

## UI principle: explicit read-only states

When a UI can't persist edits (e.g. DSE elements on Obsidian canvas), show that
**explicitly** (badge/banner/disabled affordance) — never let controls look interactive
while silently discarding changes. Prefer a reusable framework-level affordance over a
one-element patch (DSE ships `data-dse-readonly` stamped by the pipeline when
`!canPersist`, plus shared badge CSS).

## Secrets: ask before touching (Scott's rule, 2026-08-28)

Never move, copy, or re-home a secret/token/credential — even to a tool's documented
location (e.g. extracting `LINEAR_API_KEY` from his dotfiles into
`~/.config/linear/api_key`) — without asking first. Propose the exact command and let him
run or approve it. Diagnosing where a secret lives and why it isn't visible is fine;
relocating it is his call.

## Deploy & landing

- Scott decides deploys (`just deploy*`) separately from landing source to `main` —
  don't run deploy recipes unprompted. **Exception to know about:** any push to the
  `v2` submodule's `main` auto-deploys the site via CI — details in
  [`git-workflow.md`](git-workflow.md) → "Committing, merging & deploying".
- **Docs are part of "done"** — route every new fact per the `CLAUDE.md` routing table
  before calling a task complete. He asks for this explicitly.
- His actions to prep-not-run: npm publish, `gh release create`, release calls — reduce
  them to a queued 5-minute action (Linear comment + exact commands).

### ⛔ NEVER create a tag or release on `draw-steel-elements` (standing order, 2026-07-31)

**No tags. No GitHub releases. Not even an RC or pre-release tag.** Scott's words: *"Do not
make any tags (even rc tags... that's how we got into the mess)."*

This is not caution, it is scar tissue. `6.0.0-rc1` was published as a regular GitHub
release; Obsidian auto-updated ~120 real users onto a release candidate, and because
`6.0.0-rc1` is not a valid `x.y.z` plugin version the plugin was **delisted from the
community store**. Recovery cost a burned major version (6.0.0 is permanently retired), a
throwaway `6.0.1` re-release of 5.1.1, and days of waiting on Obsidian's mirror.

- **7.0.0 is gated on the DSE visual overhaul being fully complete** (SC-97), not on the
  code merely working. Scott's call, stated 2026-07-31.
- Tagging/releasing is **Scott's action alone**. Prep it — bump commands, changelog slice,
  the exact `gh release create` line — and hand it over. Never run it.
- **Exception, 2026-11-20:** Scott explicitly approved, in-session, a 7.0.0 beta for
  testers who asked for one: `7.0.0-rc.1`, a pre-release cut from `develop` `129beb18`.
  This was a one-off. **The standing order still holds**, and every later rc needs his
  explicit go, given in the session where it is cut.
- **2026-11-23:** Scott explicitly asked, in-session, for `7.0.0-rc.2` ("make the rc.2
  release … only installable with BRAT", notes = changes since rc.1), cut from `develop`
  `758a8956` by the procedure below (draft → verify assets → publish as pre-release, not
  Latest). Same rule: every later rc needs his explicit go in the session that cuts it.
- **2026-11-23:** Scott explicitly asked, in-session, for `7.0.0-rc.3` ("Land this and cut
  the rc.3 release"), cut from `develop` `aee83dc1` by the same procedure. Same rule again.
- **2026-12-12:** Scott explicitly asked, in-session, for a new rc ("Lets cut a new rc (make
  sure NOT to release 7.0.0 full)"): `7.0.0-rc.4`, cut from `develop` `cc14c530` (the sha staged
  for the final 7.0.0) by the same procedure. Same rule again.
- **2026-12-12 (later):** after community PRs #83/#84 went into `develop`, Scott asked for
  another rc ("they can go in now and we can get another rc out the door and we restage
  adn check again"): `7.0.0-rc.5`, cut from `develop` `326bc19c` by the same procedure.
- **2026-12-12 (evening):** Scott explicitly told the dispatcher, in-session, "Go ahead and
  release 7.0.0". The dispatcher ran the five steps of the SC-11 release commands file:
  a clean clone and build at `develop` `2822d4ab` with matching hashes, then
  `gh release create 7.0.0 … --latest`, then the dse `main` fast-forward `e38d4de4..2822d4ab`.
  7.0.0 is Latest. **The standing order still holds for every later tag or release**,
  including 7.0.x hotfixes: each one needs his explicit go in the session that cuts it.
- **2026-12-14:** Obsidian's automated community review rejected 7.0.0, and SC-736 fixed it.
  Scott then said, in-session, "go ahead and release 7.0.1". The dispatcher ran the same five
  steps at `develop` `1c7300bd`, with matching hashes. 7.0.1 is Latest, and dse `main` went
  `2822d4ab..1c7300bd`. The same rule holds for every later release.
- **2026-12-15:** Scott, in-session: "Thre are new PRs in the repo - please look over these,
  review the code, and pull in what makes sense, then release 7.0.2". SC-738 reviewed and gated the
  PRs. The dispatcher squash-merged 9 of the 10 open PRs and released 7.0.2 at `develop` `59292597`
  (the same five steps, with matching hashes), and dse `main` went `1c7300bd..59292597`. When Scott
  says "pull in what makes sense", the reviewing owner decides which PRs, and the dispatcher merges
  them. Scott is not asked about each PR.
- **2026-12-16:** Scott, in-session, after asking for #310, #311, #312 and then #309 to be merged:
  "Then we can cut a release: either minor or patch depending on what is going into it". All four
  were bug fixes, so it was a patch: 7.0.3, released at `develop` `052e838a` by the same five
  steps, with matching hashes, and dse `main` went `59292597..052e838a`. When Scott leaves the
  version to the agent, fixes only means a patch and a new feature means a minor. The same rule
  holds for every later release.
- **2026-12-20:** Scott, in-session: "review the open PRs and merge what you can, then release a
  patch (assuming there are no minor changes). If anything shouldnt be merged, let me know". 14
  PRs were merged; #329 and #337 were held (each has a defect a reviewer reproduced, and each adds
  new user-facing behaviour, so neither fits a patch). 7.0.4 was released on 2026-12-22 at
  `develop` `16d204f3` by the same five steps, with matching hashes, and dse `main` went
  `052e838a..16d204f3`. A PR that would turn a requested patch into a minor is held and reported,
  not merged.
- **2026-12-23:** Scott, in-session: "you can ship the 332 hotfix". 7.0.5 was released the same
  day at `c764bc5b` with that one fix. Lifecycle, e2e, shots and freeze were taken from Plugin CI
  on the release commit (all four are CI jobs now), not re-run locally.
- **2026-12-23:** Scott, in-session: "Merge PRs that are ready and cut a new release for them. 345
  can be included as well with you fix." #343, #344 and #345 were merged and 7.0.6 was released
  the same day at `ab65144c`.
- **2026-12-23:** Scott, in-session: "7.0.7 is good to release". 7.0.7 was released the same day
  at `e3815d85` with the #340 fix.
- **2026-12-27:** Scott, in-session: "lets get ready for a 7.1.0 rc release. Update the changelog
  in preparation; handle #359 - implement or whatever is needed; then cut the rc release". #359
  landed first (`just release` removed, `prep_release` writes all four version files).
  `7.1.0-rc.1` was cut from `develop` `f70afc0b` by the procedure below (clean clone and build,
  draft, verify the three files, publish as pre-release and not Latest). Latest stayed 7.0.7 and
  dse `main` stayed `e3815d85`. It is a minor because #329 (`squad_id`) is a feature. The same
  rule holds: every later rc and the final 7.1.0 need his explicit go in the session that cuts it.
- **2026-12-28:** Scott, in-session: "If the 337 review passes, lets get it merged and cut a rc.2
  release." The re-review passed, #337 was squash-merged (`509e07ee`), and `7.1.0-rc.2` was cut
  from `develop` `a105fb3d` by the same procedure. Latest stayed 7.0.7 and dse `main` stayed
  `e3815d85`. That go covered rc.2 only; any later rc and the final 7.1.0 still need their own.
- **2026-12-29:** Scott, in-session, after asking for a check for new bug reports: "If not, I think
  we should cut 7.1.0". No issue had been filed against either rc. The release commit `30db9c60`
  (`just prep_release 7.1.0`, `## Unreleased` promoted) landed on `develop`, Plugin CI was green
  on it, 7.1.0 was published as Latest from a clean clone, and dse `main` was fast-forwarded to
  `30db9c60` after the release existed. The same rule holds for every later release.
- **How a beta is shipped safely, when Scott approves one.** BRAT ≥ 1.1 installs from
  GitHub releases and reads `manifest.json` from the release's attached files, so a BRAT
  beta does need a release. What keeps it out of the store is the following:
  - **`main` is never touched.** The store reads `manifest.json` at the HEAD of the
    default branch (`main`, which stays on the current stable version), then downloads
    the release whose tag matches that version. Never merge the rc version bump to `main`.
  - **Mark it a pre-release and not Latest:** `gh release create <tag> --target <develop-sha>
    --prerelease --latest=false`. Check afterwards that `gh api
    repos/SteelCompendium/draw-steel-elements/releases/latest` still returns the stable tag.
  - **Change the version only in the uploaded manifest copy.** Run `jq '.version =
    "7.0.0-rc.N"' manifest.json` into a scratch dir and upload that copy; commit nothing.
    The manifest uses the `rc.N` form on purpose, overriding the old "keep it strictly
    `x.y.z`" rule: an `x.y.z` rc manifest would leave testers with the final number
    already installed, so they would never be offered the real release. The store never
    reads the rc manifest, because `main` doesn't point at it.
  - Obsidian's own updater won't move a user from `7.0.0-rc.N` to `7.0.0`. Testers update
    through BRAT, and the release notes say so.

## Linear: approval asks must be self-contained (Scott's rule, 2026-08-08)

When a ticket needs Scott's approval, **the last comment must contain a clearly-marked
section stating exactly what he is being asked to approve — self-contained, even if that
duplicates images or content from earlier comments.** He should never have to scroll the
thread to reconstruct the ask. Shape: a heading like "**What you're approving**", the
enumerated decision(s), and the deciding evidence (images inline, re-uploaded if needed)
right there in the same comment. The operational side lives in the `linear-flow` skill.

### Lead with the one-line ask; mechanics below (learned 2026-08-18, SC-156)

A sanction ask whose honest summary was "two words of text changed in a screenshot — say
yes" was written as a hash table with freeze-regime rationale first; Scott's response was
"I'm confused what the ask from me is." Rule: the ask's **first line** states the decision
in plain words and its visible consequence ("Approve: the starter hero's two ability rows
now say brutal-slam / thunder-roar; nothing else changes"). Hash lists, baseline counts,
and procedure go **below** that, for the record — never in the way of it. If the reader
would need the mechanics to decide, the ask is not yet self-contained.

## Linear: screenshots are the review medium (Scott's rule, 2026-08-02)

Scott reviews visual work *in Linear, from the attachments*. Two standing rules:

- **Default: images go INLINE in comments** (Scott, 2026-08-02) — context text travels with the
  image, and the thread becomes a change-over-time visual history he can review and comment on.
  Before/after pairs and A/B candidate sets are posted inline in the narrating comment **before**
  the issue is flagged `Needs Review`.
- **Root-level attachments are reserved for durable reference material** — the baseline "before"
  shot, design-reference/target images guiding implementation — things findable without
  scrolling the thread.

Operational mechanics (the exact tool-call sequence, curl shape, and the 60-second-expiry
footgun) live in the `linear-flow` skill (`.claude/skills/linear-flow/`) — read it before
attaching screenshots.

## Linear status & label convention (Scott's rule, 2026-07-31)

Team: **Steel Compendium** (`SC-*`). Statuses mean specific things — don't improvise.

| State | Means |
|---|---|
| **Todo** | Not yet started. Nothing is happening and nobody is waiting. |
| **In Progress** + **`Needs Review`** label | **Needs Scott.** A decision, a taste check, a "can this close?" — anything requiring his eyes. **Both** the status and the label, always together. |
| **Awaiting** | An **agent is actively working it**, *or* it is blocked on something **external** (an upstream publish, a third party, a mirror). Not a parking spot. |
| **Backlog** | Someday/maybe. |
| **Done** / **Canceled** / **Duplicate** | Terminal. |

The operational side of working this convention (thin-ticket comment rule, screenshot
attachment mechanics) lives in the `linear-flow` skill (`.claude/skills/linear-flow/`).

Rules that follow from this:

- **Never leave something in `Awaiting` because it is merely blocked on other internal work** — that is `Todo`. `Awaiting` implies motion or an outside party. (SC-11 and SC-4 had both drifted into `Awaiting` this way and were corrected.)
- **When you need Scott's input, don't bury it in a report** — set the issue to `In Progress` + `Needs Review` so it shows up when he filters. A question he never sees is a blocked project.
- **If a ticket needs review but has a thin description** (old TaskNotes imports especially), **add a comment saying what he is actually being asked to look at** and where. "Needs Review" with no context just moves the confusion.
- Filtering the `Needs Review` label should always give a complete, current list of what is waiting on him. Keep it honest — remove the label when the answer lands.

## The orchestration workflow (v2, 2026-08-27)

Multi-ticket sessions run as three tiers: a **Sonnet dispatcher** (mechanics only — spawns
ticket-owners, routes wakeups, serializes landings, never reads or writes Linear comment
content); a **Fable ticket-owner per active ticket** (judgment — runs its own worker
dispatch and review pipeline, and writes and posts every Scott-facing Linear comment
itself, traceability footer included); and right-sized **Sonnet/Opus/Haiku workers** doing
the implementation, exactly as before. Scott's flow: he reviews `In Progress` tickets in
Linear, leaves comments, then tells the dispatcher "comments added" (in bulk or per-ticket)
to wake the affected owners; he typically runs 1–5 tickets concurrently.

The workflow ships as the portable **`orchestration` plugin** (skills
`orchestration:orchestrate` for the dispatcher, `orchestration:ticket-owner` for the Fable
role, plus the shared posting script) with this repo's specifics in the project adapter
**`.claude/orchestrate/PROJECT.md`**.

**Supersedes** the 2026-08-10 ("orchestrator workflow") and 2026-08-22 ("token economics")
model below, in which a single Opus orchestrator both judged work and wrote every
Scott-facing comment. That model's token economics held up, but the orchestrator's own two
duties — judgment and communication — were its failure points: it missed things and
self-corrected visibly mid-thread (SC-198), and its Linear comments were verbose and
written in abstract vocabulary Scott found hard to parse. v2 splits those duties onto a
dedicated Fable ticket-owner and demotes the top-tier role to pure mechanics. Full rationale
and design: `docs/superpowers/specs/2026-08-27-orchestration-v2-design.md`.

## Parallel agents

Scott runs multiple agents concurrently (commits authored e.g. "Vexa" may land on
`origin/main` mid-session, in several repos at once). Before committing docs or assuming
HEAD state: `git fetch` and check `origin/main..HEAD` both ways in every touched repo;
integrate by rebasing your commits onto `origin/main` (structural work already landed
wins — re-apply your intent inside the new structure). Doc conventions can change
mid-session; re-read `CLAUDE.md` / doc rules before doc edits.

### `.superpowers/sdd/` is shared global state — namespace your ledger (learned 2026-07-31)

Worktrees isolate *code*; they do **not** isolate the SDD scratch dir. `.superpowers/sdd/`
lives in the **shared main checkout**, so every concurrent effort writes to the same
namespace. Generic filenames (`progress.md`, `task-3-report.md`) get silently overwritten by
whichever agent finishes last. This has already cost real build history: the plan-20 ledger
opens with *"(Previous ledger for SC-88 — complete and landed — overwritten here.)"*, and the
tree carries the scars of after-the-fact disambiguation (`task-3-report-{d3,d4,sc88}.md`,
`task-8-report.plan-18-stale.md`).

**Rule: prefix every ledger, brief, report and diff with the effort ID from task 1** — plan 21
did this right (`p21-progress.md`, `p21-task-N-report.md`). Never open a bare `progress.md`.
Alternative: keep the ledger inside its own worktree, but then **copy it out before
`just wt-rm`** — the dir is gitignored and `wt-rm` is `rm -rf`.

A related hazard: an agent working in a worktree can still *leak edits into the shared main
checkout* (plan 21's Task 5 caught and reverted exactly this). If you touch anything outside
your worktree path, verify `git -C <main-checkout> status` is clean before reporting done.

**Never `rm -rf` the shared `.superpowers/` dir — it is everyone's, not yours (learned
2026-09-06, the hard way).** An SC-306 session, tidying its own scratch into its worktree,
ran `rm -rf workspace/.superpowers` and deleted ~100 efforts' ledgers, every in-flight
brief/report/crop, and the machine-local DSE freeze tooling (`check-freeze.sh`,
`freeze-baseline.sha256` and all its dated backups) in one stroke. Nothing tracked was
harmed; nothing gitignored was recoverable. Rules: (1) delete only your own effort's
subdirectory, by its prefixed name, never the parent; (2) the freeze baseline + script are
cross-effort infrastructure — regenerate per `dse-verify` if lost, never "clean up";
(3) the `superpowers` plugin's subagent-driven-development skill and this project's
orchestration adapter BOTH use `.superpowers/sdd/` — an agent following the plugin's
"relocate scratch into the worktree" idea must move, not remove, and only its own subdir.

## The v2 site is a reference, not gospel (Scott, 2026-08-02)

The v2 site is **MVP-state** — usable as the design reference for plugin parity work, but not
the polished finished product. Consequence for parity efforts: when the plugin's design is
*better* than the site's (e.g. the kit signature-ability inline render), the right move is to
**converge on the best design and file a v2-site ticket** to bring the site up — never to
degrade the plugin to match an MVP page. "Do the right thing" (his standing preference)
explicitly extends to changing the site when parity work reveals its gaps.

## Two products, don't conflate

The **DSE Obsidian plugin** (`draw-steel-elements/`, renders element code blocks in
Obsidian) and the **v2 compendium site** (`v2/`, MkDocs, built by steel-etl) are separate
products. The plugin touches the site in exactly one place: `v2/docs/stylesheets/palette.css`
is the read-only source of brand `--sc-*` hex values for the plugin's "Steel" theme.
Visual QA for plugin work happens in Obsidian, not on the v2 site.

