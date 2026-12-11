# SC-419 F report (fix round, steps 1, 2, 4)

**Executive summary**

1. STATUS: DONE. Three commits on `sc419-dse-7-docs`: `14ce5088` (element pages, R4-X), `cabac792` (everything else, R4-Y + test), `66f40adc` (media fixes + three text nits). Head `66f40adc`. Not pushed.
2. Every FOLD item in both rulings is applied as prescribed, except the media items (R4-X L7 hover-menu clip, `common-fields-collapsed.png` focus ring), which wait for "G done".
3. jest `test/unit/docs test/unit/build`: 19 suites, 250 tests, all pass. `docsExamples` is now 26 (was 25): README.md is a page.
4. `mkdocs build --strict`: passes, 0 WARNINGs (the only WARNING-matching line is mkdocs's own 2.0 notice). `tsc --noEmit`: clean. Lint (`eslint src main.ts e2e`) does not cover `test/`, so it was not run.
5. Deferred-term grep: 0 hits. Colour-word grep: only the pre-existing initiative-tracker swatch names/`color: teal` and migration-map data; none in lines I added.
6. I touched nothing under `src/`, `demo-vault/`, or the harness. No docs-shots / lifecycle / e2e / Obsidian was run.
7. Pre-existing noise: the first jest run printed a `findDriftedTokens ... targetMap undefined` TypeError from `visual-harness/obsidian-light-island.mjs` (a pretest hook), then tests ran and passed. The second run (docsExamples alone) did not print it. Possibly the gate worker's activity; not caused by this round.

## X findings (docs/ in the dse worktree)

- M1 fixed: `characteristics-element.md` (annotation 1: "Don't put quotes around a score: `might: "+2"` shows ++2"), `statblock.md` (Characteristics note), `yaml-basics.md` ("When in doubt, quote a name or a piece of text ... Don't quote a number you want drawn as a number ... `"+2"` is drawn as ++2").
- M2 fixed: `Features.md` "4. Long text and lists" (lines that follow each other are joined; blank line before every bullet).
- M3 fixed: tip boxes now use each page's own field. Characteristics (`might: 2`, no list), Counter (`current_value: 10`, no list; rule 3 says the block has no indentation), Skills (`style: chips`, skill/custom skill), Values row (`value_height: 2`, a new value). Checked the other 7 pages' boxes (stamina-bar, initiative, statblock, Features, featureblock, negotiation, montage): all already use their own field and lists.
- L1 fixed: `initiative-tracker.md` field table, `malice` Needed No, "Starts at 0 if missing".
- L2 fixed: `skills-element.md` both places, now `1/10` and "1 of the group's 10 skills" (group sizes checked in `SkillsData.ts`).
- L3 fixed: `Features.md` metadata note ("key: value lines indented under it (no `-`)").
- L4 fixed: `values-row-element.md` shows the longer form: `- name: Size` with `effect: 1M` on the next line.
- L5 fixed: `initiative-tracker.md` minion-modal alt text no longer mentions the kill line.
- L6 fixed: `statblock.md` label bullet ("A statblock you write yourself says Monster ... one from the compendium (or a snapshot of one) says Companion, Retainer or Summon"). Confirmed against `statblockKindNoun`.
- L7 fixed (step 3, below): `skills-style-list.png` and `scc-reference.png` regenerated; no clipped menu fragment.
- L8: no docs change, per ruling.

## Y findings

- H1 fixed: `running-an-encounter.md` (both bullets: paste after `statblock: scc.v1:`; Ctrl/Cmd pick copies with `scc:` in front) and `troubleshooting.md` "Failed to resolve hero statblock reference" row. Grepped the rest of docs and README: the other places (`initiative-tracker.md` tab, `compendium-reference.md`, `compendium-links.md`) already say `scc:` is needed; no other copy of the bad advice.
- M1 fixed: `README.md` Known limitations (list-item limit applies in both views).
- M2 fixed: `yaml-basics.md` "The colon with no space" paragraph; `troubleshooting.md` `(parse)` row gets the Implicit-keys wording, and the `type: must be object` row now says "in a one-line block" (small addition to stay consistent with the probe evidence).
- M3 fixed: Skills exception sentence added in `yaml-basics.md` (misspelled field bullet) and `troubleshooting.md` (the "A mistake that shows no error at all" note).
- M4 fixed: `getting-started.md` step 2, three modes (Source mode / Reading view / Live Preview), with the Live Preview sentence.
- M5 fixed: `getting-started.md` step 4, used the second option (keep the image; "An ability card, for example, looks like this:").
- M6 fixed: `hero-suite.md` fences `ds-char`, `ds-stam`, `ds-ct`; steps 2.2, 3.2, 4.2 say "Replace the lines between the two backtick lines so they read".
- M7 fixed: `common-element-fields.md` collapse table in the Field / What it is / Needed? / Example shape, text as prescribed.
- M8 fixed: `compendium-sync.md` ("Sync is also in the command palette ... next to the migration command"). Check for updates stays settings-only.
- L1 fixed: `yaml-basics.md` ("Most error cards are titled ...", links to compendium-reference.md#when-you-see-a-message-instead-of-a-card, anchor exists).
- L2 fixed: `running-an-encounter.md` Reset encounter state sentence (round to 1, Malice 0 with empty log, action buttons, per-round gain kept, asks to confirm). Verified against `resetEncounter`.
- L3 fixed: `rolling.md` step 1 and the "Only one characteristic is used" limit (order Might, Agility, Reason, Intuition, Presence; `Power Roll + Agility or Might` offers Might). Verified against `parse.ts`.
- L4 fixed: `settings.md` Start collapsed names `collapsed:` and the older `collapse_default:`.
- L5 fixed: `README.md` link now `./docs/compendium-links.md`, text "Link to entries by code".
- L6 fixed: `common-element-fields.md` "KIT: Panther" in the table too (src draws the upper-case type label), "the element draws with no menu at all" (also dropped the doubled "no menu").
- L7 fixed: `common-element-fields.md` example line `# …the rest of the statblock…` replaces `...`.
- L8 fixed: `mkdocs.yml` comment ("no new pip package; CI pins mkdocs-material 9.8.2, so ...").
- L9: DROPPED per ruling.
- L10 fixed: `writing-blocks.md` "on a line inside a callout".
- L11 fixed: `test/unit/docs/docsExamples.test.ts` reads `README.md` as a page (header comment updated). 26 tests pass, so the README's `ds-hr` and `ds-scc` examples parse.
- L12 fixed: full command names in `writing-blocks.md`, `reference-vs-snapshot.md` (table header), `customizing-a-monster.md` (two bullets, rewrapped).

## Not applied as prescribed

Nothing. One judgement call: the M5 option (kept the existing image, changed the sentence) because I did not re-check the statblock default fixture image.

## Follow-ups

None new.

## Artifacts

Scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-f-p4k9/` (`f-jest.log`, `f-jest-ex.log`, `f-mkdocs.log`, `f-tsc.log`, `site/`).

## Step 3: media and owner nits (after "G done")

- Cause, hover clip: Obsidian note shots were taken with the pointer wherever it was left, which can be over the card, so its menu button showed half-clipped at the image's top edge. Fix: `visual-harness/obsidian-camera.mjs` parks the pointer at (2,2) and waits 300 ms before every note capture (docs-only loop).
- Cause, focus ring: clicking the collapse control leaves it focused. Fix: `visual-harness/docs-shots.mjs` blurs `document.activeElement` before each browser shot. `entry.ts` untouched.
- Regenerated with `npm run docs-shots -- --only=<file>` (one run each): `common-fields-collapsed.png`, `skills-style-list.png`, `scc-reference.png`. Read each PNG: no focus ring on the last chevron, no clipped fragment at the top right, content unchanged.
- Owner nits: yaml-basics.md "such as a characteristic score or a Stamina bar's numbers" (rewrapped); troubleshooting.md "Failed to resolve hero (or creature) statblock reference …"; mkdocs.yml comment already read "(no new pip package; CI pins mkdocs-material 9.8.2, …)" from `cabac792`, no change.
- `docs-shots` also rewrote tracked `demo-vault/.obsidian/appearance.json` (added `"showRibbon": true`); I reverted it with `git checkout` so it is not in the commit. The git-ignored demo-vault folders were left.
- Checks after: jest `test/unit/docs test/unit/build` 19 suites / 250 tests pass; `mkdocs build --strict` passes with 0 WARNING lines; `npx tsc --noEmit` clean; `npm run lint` clean (an ESLint `.eslintignore` deprecation notice only).
- Owner page shots (1440x1000, top of page, from the strict-built site served by a throwaway node server): `sc419-f-index-top.png`, `sc419-f-getting-started-top.png`, `sc419-f-gm-trackers-top.png`, `sc419-f-troubleshooting-top.png` in this directory.

## Home page reorder (owner follow-up)

- docs/index.md: intro, licence line, then **What do you want to do?** cards first. A new **What it looks like** section follows the glossary line: the Reading view / Live Preview note, then sample.png inside `??? example "See what the blocks look like"` (collapsible; the image is 1400x6002, so a width attribute would still be very tall). Image file unchanged.
- mkdocs --strict: pass, 0 WARNING lines. jest docs+build: 19 suites / 250 tests pass.
- sc419-f-index-top.png re-shot after waiting for networkidle and every image `complete`. The earlier dimness was not a mid-fade: the computed opacity/filter chain on sample.png and its ancestors is empty. The picture is just dark and downscaled.
