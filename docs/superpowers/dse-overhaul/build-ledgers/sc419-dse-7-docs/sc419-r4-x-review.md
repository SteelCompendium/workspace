# SC-419 R4-X review: element pages

**Executive summary**

1. **Verdict: FIX-REQUIRED (small).** No HIGH findings. 3 MEDIUM, 8 LOW. All fixes are prose edits on the docs pages. No src changes.
2. Reviewed branch `sc419-dse-7-docs` at `d5901ce8` (dse develop `1c7e9c73`). The worktree's `git status --porcelain` was identical before and after the review.
3. The docs-examples test passes (25/25). It is **not vacuous**: in a throwaway worktree, a misspelled required field, bad indentation and a stray leading space each failed the test (3 failed, 22 passed). A misspelled hero `max_stamina` also failed. One limit: a misspelled *optional* field (`max_vaule`) passes, because the plugin ignores unknown keys. That is plugin behaviour, and the pages document it.
4. **R3's two unverified facts are VERIFIED**, with one caveat. Unquoted `+2` parses as the number 2 for `ds-char` and `ds-sb`. But a quoted `"+2"` draws **`++2`** (MEDIUM-1). A beastheart companion's synced statblock carries its skills and its level-1 features, and the statblock view draws a Skills cell.
5. Rendered site: mkdocs built with 0 real warnings; the only WARNING line is mkdocs's own 2.0 notice. On all 13 pages, annotations, tabs, admonitions and keys render, no `(1)!` is left over, and no image is broken. I viewed all 30 images: each matches its alt text, apart from L5 and L7.
6. Policy: no deferred-feature leaks, ticket IDs or colour-only identifiers on my 13 pages.
7. MEDIUM: quoted characteristics draw `++2`; the `>-` bullet instruction merges bullets that have no blank line between them; the YAML tip box on 4 pages is the initiative tracker's, copied word for word (`max_stamina: 60`, "a new hero, a new creature").

## Method and evidence

- `devbox run -c <wt> -- npx jest test/unit/docs` gave 25 passed. Log: `.../sc419-r4-x-m3v8/jest-docs.log`. (R3 said 26; today's suite has 25. The `docs-deferred-guard` test is not under `test/unit/docs`. Nothing is missing.)
- Probe worktree 1 (`git worktree add --detach`, then removed). I made three edits:
  - stamina `max_stamina` → `max_stamnia`;
  - initiative hero `max_stamina` de-indented;
  - counter ` name:` given a leading space.

  Result: 3 failed, with the YAML/schema reasons quoted (`jest-probe.log`). Second run: a hero `max_stamnia` fails ("Hero 'Frodo Baggins' is missing … 'max_stamina'"), and counter `max_vaule` passes silently (`jest-probe2.log`).
- Probe worktree 2: a throwaway test through the real `prepareModel` (`r4xProbe.test.ts.txt`):
  - `might: +2` gives 2;
  - `intuition: "+3"` stays the string `"+3"`;
  - `formatCharacteristic('+2')` gives `"++2"`;
  - `ds-it` with no `malice:` parses, with `malice.value: 0`;
  - `ds-stam` with `curent_stamina` is silently ignored;
  - `ds-skills` with `skils:` is an error.

  Logs: `probe-plus2.log`, `probe-quoted.log`, `probe-unknown.log`.
- YAML folding check with the real `yaml` package (`fold.cjs`): under `>-`, `"- one\n- two\n- three"` becomes `"- one - two - three"`.
- mkdocs build to scratch, served locally (stopped by PID), then a Playwright pass over the 13 pages (`clip.cjs`, `clip.log`). Shots: `it-make-one.png`, `it-tabs.png`, `features-annotations.png`, `stamina-setup.png`. Each page logs one `TypeError: Failed to construct 'URL'` from Material's mike version selector, because there is no `versions.json` locally. This comes from `mkdocs.yml` `version.provider: mike` and is not on my pages (R4-Y's area); harmless when the site is served locally.
- Fact checks against `src/` (code locations are quoted with each finding). Codes I checked against the corpus: `goblin-stinker`, `angulotl-malice`, `brutal-slam` and `kit/panther` are all real SCC codes in `data/data-unified`.

## R3 carried facts

| Fact | Verdict | Evidence |
|---|---|---|
| "`+2` means the same as `2`" (statblock.md:173, characteristics-element.md:117) | **True when unquoted**. A quoted `"+2"` draws `++2` (MEDIUM-1) | Probe: `ds-char` `might: +2` gives `might: 2`, and `ds-sb` `might: +2` gives `characteristics.might: 2`. YAML 1.2 core reads `+2` as an int (`test/mocks/obsidian-core.ts:26` = the eemeli `yaml` package, same as Obsidian). `formatCharacteristic` (`src/framework/kit/CharacteristicsGrid.ts:47-52`) returns `+${value}` for a string `"+2"`, which gives `++2` |
| "a companion's card shows its skills and its level 1 abilities" (compendium-reference.md:60-61) | **True** | `data-unified/en/unified/md-dse-linked/monster/companion/beastheart/statblock/wolf.md`: the `ds-sb` carries `skills: [Track]` and features `Clamping Jaws` (`…wolf.level-1/clamping-jaws`) and `Retriever` (`…wolf.level-1/retriever`); higher levels live in `advancement-features/`. `src/elements/statblock/view.ts:245-252` draws the Skills cell. Note: Retriever is a trait, so "level 1 abilities and traits" would be more precise (optional) |

## MEDIUM

**M1. A quoted characteristic with a plus sign draws `++2`.**
`docs/characteristics-element.md:117`, `docs/statblock.md:173`.
- The pages say "A plus sign is optional: `might: +2` shows the same thing" and "`2` and `+2` mean the same thing". `yaml-basics.md:109` tells the same reader "When in doubt, quote it."
- A reader who writes `might: "+2"` gets **`++2`** on the card. A quoted `"2"` and `"-1"` draw correctly.
- Evidence: `formatCharacteristic` (`CharacteristicsGrid.ts:51`: `value >= 0 ? \`+${value}\``) receives the string from `Characteristics.parse` (`src/model/Characteristics.ts:38`) or from the SDK statblock. Probe output: `{"q":"++2","q2":"+2","qneg":"-1","n":"+2"}`.
- Fix, characteristics-element.md, annotation 1: `1. Just a number. A plus sign is optional: \`might: +2\` shows the same thing. Don't put quotes around a score: \`might: "+2"\` shows ++2.`
- Fix, statblock.md:173: `Numbers, positive or negative. \`2\` and \`+2\` mean the same thing, but don't put quotes around them (\`"+2"\` is drawn as ++2). They are drawn as +2, +3 and so on. A missing one shows **N/A**.`
- Suggested Backlog ticket for the owner: `formatCharacteristic` should coerce a numeric string, so `"+2"` draws `+2`. When it lands, drop the docs caveat.

**M2. "`- ` at the start of a line makes a bullet" under `>-` merges consecutive bullets.**
`docs/Features.md:169-171`.
- In a `>-` value, lines with no blank line between them are folded into one line, so `- one` / `- two` / `- three` becomes a single bullet, "- one - two - three". The page's example works only because it puts a blank line between bullets; the instruction doesn't say so. `yaml-basics.md` section 5 also says lines that follow each other are joined.
- Evidence: `fold.cjs` output: `"noBlank": "Intro line:\n- one - two - three"`, `"blank": "Intro line:\n- one\n- two"`.
- Fix (replace lines 169-171): `For text that runs over several lines, or has a list in it, start the value with \`>-\` and indent the lines under it. Lines that follow each other are joined into one, so put a **blank line** between paragraphs and before every bullet. A line that starts with \`- \` after a blank line is a bullet, as in the example below.`

**M3. The YAML tip box on four pages is the initiative tracker's, copied word for word.**
- Pages: `docs/characteristics-element.md:96-101`, `docs/skills-element.md:103-108`, `docs/values-row-element.md:81-86`, `docs/counter.md:101-106`.
- Each says `max_stamina: 60`, "a new item in a list (a new hero, a new creature)" and "Copy an existing hero or creature".
- None of these blocks has `max_stamina`, heroes or creatures, and Characteristics and Counter have no lists at all. A reader who has never seen YAML is told about lists of heroes on a page with none. The other pages (stamina-bar, Features, featureblock, statblock, negotiation, montage) adapt the box to their own fields.
- Fix: replace rules 1-3 in each box.
  - **Characteristics:** 1. `` `might: 2` ``; 2. `**You won't need a list here.**`; 3. `**Indentation matters.** Every line in this block starts at the left edge.`
  - **Counter:** 1. `` `current_value: 10` ``; 2. `**You won't need a list here.**`; 3. `**Indentation matters.** Every line in this block starts at the left edge.`
  - **Skills:** 1. `` `style: chips` ``; 2. `(a new skill, a new custom skill)`; 3. `Copy an existing skill and change it, rather than typing one from scratch.`
  - **Values row:** 1. `` `value_height: 2` ``; 2. `(a new value)`; 3. `Copy an existing value line and change it, rather than typing one from scratch.`

## LOW

**L1. `malice` is not needed.**
`docs/initiative-tracker.md:563`.
- The field table says `malice` is Needed **Yes**, but the parser fills `{ value: 0 }` when it is missing (`src/elements/initiative/model.ts:485`: `data.malice = data.malice ?? { value: 0 }`). The probe parsed `heroes: []` / `enemy_groups: []` with no `malice:`.
- Fix: `| \`malice\` | The Malice pool. Starts at 0 if missing | No | \`malice:\` then \`value: 3\` indented under it |`

**L2. `3/11` is a tally no group can show.**
`docs/skills-element.md:58` and `:76`.
- The group sizes are 10/10/13/12/12 (`src/utils/SkillsData.ts`), and the screenshot shows `1/10`.
- Fix: replace `3/11` with `1/10` and "3 of the group's 11 skills" with "1 of the group's 10 skills", in both places.

**L3. `metadata` is called a list, but it is a set of `key: value` lines.**
`docs/Features.md:353`.
- `yaml-basics` teaches that a list means `-` lines, so a reader may write `- level: 3`. `renderFeature.ts:415-460` reads a mapping.
- Fix: `\`metadata\` is a group of extra labels: \`key: value\` lines indented under it (no \`-\`).`

**L4. The `name:` + `effect:` form is named but never shown.**
`docs/values-row-element.md:193`. The reader can't use a form they haven't seen.
- Fix: either drop the sentence, or add one line: `(The longer form that does work is \`- name: Size\` with \`effect: 1M\` on the next line, indented to match.)` Evidence: `src/model/KeyValuePairs.ts:58-60`.

**L5. The minion-window alt text describes a line that isn't in the image.**
`docs/initiative-tracker.md:133`.
- The alt text mentions "a line saying how many minions the damage will kill". `minion-stamina-pool-modal.png` is captured at 0 damage and has no such line.
- Fix: drop that phrase from the alt text, or capture the shot with damage typed in.

**L6. "A hand-written statblock always says Monster" is not quite true.**
`docs/statblock.md:442`. The label comes from `metadata.scc` (`src/elements/statblock/view.ts:196-206`), so a snapshot of a companion, which keeps a trimmed `metadata:`, still says **Companion**.
- Fix: `- **A statblock you write yourself says "Monster"** in its header label. One from the compendium (or a snapshot of one) says **Companion**, **Retainer** or **Summon** where that fits.`

**L7. Two screenshots carry a clipped fragment of the hover menu at the top right.**
`docs/Media/skills-style-list.png` and `docs/Media/scc-reference.png` (top-right edge). Cosmetic. Re-shoot with the pointer off the card next time docs-shots runs. Optional.

**L8. `_dse_anchor` is explained twice; SC-717 will make both lines stale.**
`docs/gm-trackers.md:273-274` and `:341`. This is correct today (`src/elements/montage/example.yaml` writes `_dse_anchor: 4c19ff`). When SC-717 removes the line, both sentences go stale. For the owner: link SC-717 to these two lines. No change needed now.

## Checked and fine (no finding)

- **Aliases and the first alias `/ds` writes:** all 13 pages match `definition.ts`.
- **Insert command names:** match `authoring/insert.ts:36` and `compendiumInsert.ts:407/423`.
- **Initiative:** Kill/Full Heal/Heal Recovery Value, Reset turns notice, Malice log cap 50 (`EncounterData.ts:563`), conditions, captain, settings label **Appearance → Initiative portraits**.
- **Negotiation:** full result table vs `src/model/ArgumentPowerRolls.ts`, defaults 2/5, "Unnamed Motivation", `Reset negotiation` + notice, placeholder rows.
- **Montage:** outcome rules (`montage/model.ts:472-477`), default 2 rounds, limit 0 = none, all button/menu labels, collapsed line.
- **Stamina bar:** `current_stamina` default 0 (`StaminaBar.ts:73`; the old page's "defaults to max" was wrong and is correctly fixed), groups of 4, Undo notice texts, 400 px rail, `style: sheet` notice, popover setting path, `collapse_default` synonym.
- **Skills:** official list, case-insensitive, error messages, Custom Skills bucket, eye-button labels.
- **Counter, Values row, HR:** collapsed lines, 600 px stack, error text "Expected effects to be an array", HR placeholder `# fill in fields` (`authoring/scaffold.ts:119`).
- **Compendium reference:** every message string (`RefUnwrapView.ts`, `scc/definition.ts`), Ctrl-copy `scc:` + "Copied" notice, `type:` / `source:` filters.
- **Features:** tier aliases `t1` / `critical` (SDK `Effect.js:16-19`), indent 1-6, Signature wording, villain actions.
- **Dropped-fact check against `origin/develop`:** nothing a user needs was dropped. The old negotiation page's "Interest 2 is the rulebook's Neutral NPC start" aside is the only loss, and it is trivial.

## Artifacts (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r4-x-m3v8/`)

jest-docs.log, jest-probe.log, jest-probe2.log, probe-plus2.log, probe-quoted.log, probe-unknown.log, r4xProbe.test.ts.txt, fold.cjs, clip.cjs, clip.log, mkdocs.log, site/, it-make-one.png, it-tabs.png, features-annotations.png, stamina-setup.png, status-before.txt, status-after.txt.
