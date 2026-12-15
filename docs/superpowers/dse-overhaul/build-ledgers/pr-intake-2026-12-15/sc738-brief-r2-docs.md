# SC-738 r2-docs — one docs-only commit on top of the nine merged PRs

Read `sc738-brief-common.md` in this dir first; everything there applies. Then read `decisions.md` (the "Owner
rulings" sections) and `sc738-r1-merge-report.md` in this dir.

Scott's ruling (verbatim, from the ledger): "Thre are new PRs in the repo - please look over these, review the code,
and pull in what makes sense, then release 7.0.2"

## Trees

- dse: `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements`, branch
  `pr-intake-2026-12-15`. Its HEAD must be the merge worker's final head `9d7073e2fc145e0ca7bdb9129c305ad6800422e6` (tree `94abee38046b679478ecc569a3144decedc93f8d`), clean.
  Verify before writing; if it differs, stop and report.
- superproject: `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15` (branch `pr-intake-2026-12-15`).
  **The workspace-level `CHANGELOG.md` you edit is
  `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/CHANGELOG.md` — never anything under
  `/home/scott/code/steelCompendium/workspace/`.**

`pwd`-check every write path: it must start with `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/`.

## Task

### A. dse — ONE commit, message `docs: 7.0.2 changelog for the community PRs; scope two doc claims (SC-738)`, no trailers

1. `CHANGELOG.md` `## 7.0.2` section: keep the existing SC-737 `[INTERNAL]` entry (move it last). Add, above it, one
   entry per merged PR in the file's existing style (`- [FEATURE]`/`- [FIX] **bold one-line result** (#<PR>).` then an
   indented "Before: … Now: …" line or two). Plain words, the user's view. Say once, in the section's first line, that
   these come from community contributor LegendaryGatz. Facts to use (verified by review — do not invent more):
   - #300 FEATURE: a book button after a tracker row's name opens the hero's/creature's statblock note in a new tab when
     it comes from a `statblock:` line; the Stamina windows (and a minion squad's Stamina pool window) have an **Open
     statblock** button; opening changes nothing in the note.
   - #305 FIX: "Power Roll + Reason + 2" now adds the 2; before, the 2 was dropped. Anyone who added that bonus by hand
     (stepper, a skill, or `bonus:` in ds-roll) should remove it, or it counts twice.
   - #301 FIX: a quoted characteristic score (`"+2"`) is drawn as +2, not ++2 — in `ds-char`/statblocks (see 3 below).
   - #303 FIX: a counter whose `current_value` is quoted or not a number steps as a number; after a step it is saved as
     a plain number.
   - #308 FIX: a hand-written condition key like `High Ground` matches the condition `high-ground`.
   - #306 FIX: in a montage, typing as soon as **Set limits** opens replaces the Success limit instead of appending
     (before: typing 7 over 4 gave 47).
   - #307 FIX: inserting a Montage Test, Party or Project block no longer writes an `_dse_anchor:` line.
   - #302 FIX: the "Unknown SCC code" card names the real insert command.
   - #304 FIX: the **Enable rolling** setting's help text no longer names `ds-roll`.
   Check each against the actual diff (`git -C <dse> show <squash commit>`) and correct the wording if a fact is off.
2. `docs/yaml-basics.md` ~lines 110-112 (from #301): the text says a quoted score is fine everywhere. Verify against
   `src/elements/hero/schema.yaml:48-52` (or wherever the hero schema lives) whether `ds-hero` accepts a quoted score;
   if it does not, scope the sentence to the elements that do (`ds-char`, statblocks). Minimal edit.
3. `docs/initiative-tracker.md` ~lines 680-682 (from #308): the "separators count the same" sentence only holds for
   a–z/0-9 keys. Verify (`src/utils/Conditions.ts` `comparableSlug`/`conditionKeysEqual`), then scope it in a few words.
4. Nothing else. No `src/`, no tests, no `package.json`/`manifest.json` (version is already 7.0.2).

Gates after the commit: tsc, lint, jest (full — some tests read docs/CHANGELOG), `npm run build` and confirm `main.js`
and `styles.css` sha256 are byte-identical to the merge worker's build (`06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82` / `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536`). If any docs
check script exists in `package.json` (e.g. a docs link check / mkdocs build), run it too.

### B. superproject — ONE commit, message `docs(changelog): DSE 7.0.2 takes nine community PRs (SC-738)`, no trailers

In the worktree's `CHANGELOG.md` `## Unreleased`, rewrite the existing bullet that starts
`- **DSE plugin 7.0.2 (prepared, not released): no feature changes;` so it reads as 7.0.2 (prepared, not released)
carrying: the statblock button in the initiative tracker (#300), eight community bug fixes by LegendaryGatz (one short
clause each, or a compact list), and the existing SC-737 maintenance text. Keep it one bullet, plain words.
**Stage only `CHANGELOG.md`** — do NOT stage the `draw-steel-elements` pointer (the dispatcher bumps it at landing).

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/sc738-r2-docs-report.md` —
executive summary first: dse commit sha + its tree, superproject commit sha, gate lines, `main.js`/`styles.css` sha256
(and "identical to merge build: yes/no"), and the exact diff of both commits (`git show --stat` + the docs hunks).
