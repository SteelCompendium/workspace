# SC-738 r1 — Reviewer B: #308, #309, #301, #305

**Executive summary**

- `#308 VERDICT: MERGE (notes)`: fixes #231 as described. Gates are clean (0/41), and 6 of its 7 new tests fail on develop (the 7th guards the unchanged compare by design). Only LOW docs/follow-up notes.
- `#309 VERDICT: DON'T MERGE — needs contributor change`: (1) BLOCKER: jest goes red. `conditions-modal-matrix.test.ts:497` is `test.failing('SC-257 …')`, and this PR makes it pass. (2) It must be rebased onto develop **after #308** and the change moved into `src/utils/Conditions.ts`. Both merge orders conflict, and a naive conflict resolution silently drops the fix. (3) MEDIUM: it splits Indic, Thai, Arabic and Hebrew names at their combining marks (`हिन्दी` → `ह-न-द`). The fix is to add `\p{M}` to the kept class.
- `#301 VERDICT: MERGE (notes)`: the quoted score renders correctly in a Characteristics block and in a statblock. LOW: the new `yaml-basics.md` sentence is wrong for `ds-hero`, whose schema still refuses a quoted score.
- `#305 VERDICT: MERGE (notes)`: across 33 roll shapes and 7 ds-roll models, only "characteristic + trailing +N" lines change. None of the 5960 characteristic roll lines in the compendium has a trailing +N.
- **Order: 308 then 309.** #309 needs a contributor rebase either way: its base is `main`, and #308 moves `slugConditionKey`. After a correct port, #308's compare path does **not** drop non-Latin letters. A non-ASCII key falls back to the case-insensitive compare.
- Sequential squash onto develop: 300, 301, 305 and 308 apply cleanly. 309 then conflicts (`src/elements/conditionDisplay.ts`).

Heads verified against the ledger: 301 `cb63558d`, 305 `7f4afca7`, 308 `6a2c5b02`, 309 `223809f8`; develop `bd07269a`; main `1c7300bd`.
I used one scratch worktree, removed with `worktree remove --force` at the end. The main checkout is unchanged: its only dirt is Scott's expected `demo-vault` changes.

---

## #308 — `High Ground` matches `high-ground` (#231)

**Claims checked.** `conditionKeysEqual` (`src/utils/Conditions.ts`) now compares two "plain-word" keys by an uncapped slug. A plain-word key is ASCII after the accent fold, made of letters and digits with `\s . _ -` between them. Any other key keeps the SC-583 case-insensitive compare. `slugConditionKey` moved to `Conditions.ts` with the same output (the existing slug tests pass). The SC-592 exact-spelling maps in `initiative/model.ts` changed only in a comment.

The only consumers of `conditionKeysEqual` are the registry lookups (`getConditionByKey` and `getPseudoConditionByKey`, through `getAnyConditionByKey` in `conditionIcons.ts:117`, `conditions/panel.ts:83`, `ConditionsModal.ts:294/396` and `MinionStaminaPoolModal.ts:676`) and the duplicate check in `ConditionsModal.pickMatch` (`:824`). Removal, duration edits and the other per-row actions are index/identity based. So a note that already holds both `High Ground` and `high-ground` (the old bug) does not cross-talk.

I found no literal `key === '<condition>'` comparisons elsewhere in `src/`. No fixture in visual-harness, e2e or demo-vault uses a name-form key, so no shot moves.

**Gates** (tree at `6a2c5b02`): tsc clean, lint clean, lint:review `0 errors, 41 warnings`. I ran 12 condition/initiative suites: **784/784 passed**.

**Non-vacuity.** I applied the PR's `Conditions.test.ts` and `conditions-modal.test.ts` onto develop source: **6 failed / 111 passed**. All 6 failures are the new #231 tests. The 7th new test ("a key that is not plain words keeps the case-insensitive compare") passes on both trees by design, because it is a guard.

**Modal-path probe** (throwaway jest; develop vs #308):

| start | typed | develop | #308 |
|---|---|---|---|
| `High Ground` | pick known High Ground | adds `high-ground` (2 rows) | no change |
| `High Ground` | custom "High-Ground" | adds `high-ground` | no change |
| `Hex Mark` | custom "hex mark" | adds `hex-mark` | no change |
| `Ärger` | custom "ärger" | adds `arger` | no change (also fixed) |
| `Огонь` / `ОГОНЬ` | "огонь" / "Огонь" | no-op (slug is empty) | no-op |

**Findings**

- **LOW, docs.** `docs/initiative-tracker.md:680-682` says "a space, hyphen, underscore or dot between words counts the same". That holds only for plain-word keys. In `Straße X` or `불꽃 저주` a space still matters, because those keys fall back to the case-insensitive compare.
  - Scenario: a user hand-writes `불꽃 저주` and later adds "불꽃 저주" through the window (once #309 lands, that writes `불꽃-저주`). The result is two rows.
  - Fix: add "(for keys written in a–z letters and digits)". Follow-up, not blocking.
- **LOW, pre-existing, follow-up.** The fallback compare in `conditionKeysEqual` (`a.toLowerCase() === b.toLowerCase()`) does not NFC-normalize.
  - Scenario: a hand-written NFD key (for example macOS-composed Hangul `불꽃`) plus a typed `불꽃` gives two rows. Probed on the combined tree.
  - Fix: `.normalize('NFC')` both sides in the fallback.
- **INFO.** The third bullet of issue #231 (`Straße` plus a typed "STRASSE") is deliberately left as two conditions, and the PR documents this. The issue said "to decide", so this is acceptable.
- **INFO.** Obsidian guidelines are not applicable: no DOM, CSS or UI-text change.

`#308 VERDICT: MERGE (notes)`

---

## #309 — keep non-Latin letters in custom condition keys (#114)

Author: hunkyukang. **Base `main` (`1c7300bd`)**. I reviewed it as a squash onto develop. It applies cleanly onto develop alone (squash sha `b2c202c6`, local only). `main` and `develop` do not differ for the two files it touches.

**Gates** (squashed onto develop): tsc clean, lint clean, lint:review `0 errors, 41 warnings`. Of the same 12 suites, **1 failed**, with 782 passed.

**Non-vacuity.** The PR's `conditionDisplay.test.ts` run on develop source: **6 failed / 7 passed**, matching the PR body. The NFC test is genuinely load-bearing: without `.normalize('NFC')`, Hangul would stay as jamo. The supplementary-plane test is also load-bearing: the old `.slice` splits the surrogate pair.

### Findings

- **BLOCKER: jest goes red.** `test/dom/views/conditions-modal-matrix.test.ts:497` is `test.failing('SC-257: a custom condition named in a non-Latin script is added (it slugs to nothing today)')`. This PR makes the body pass, and Jest reports "Failing test passed even though it was supposed to fail". The pin exists on `main` too. The contributor ran only `--selectProjects unit`, so the DOM project never ran.
  - Fix: change it to `test(` and update the title and the `// SC-257 (open)` comment (it no longer "slugs to nothing today").
- **BLOCKER: wrong base, and a textual conflict with #308 in both orders.**
  - 308 then 309: content conflict in `src/elements/conditionDisplay.ts`. #308 deleted `slugConditionKey` there; #309 modifies it.
  - 309 then 308: the same conflict, mirrored. In both orders `test/unit/model/conditionDisplay.test.ts` auto-merges.
  - **Silent-drop trap:** a resolution that keeps #309's function in `conditionDisplay.ts` leaves a dead export. `ConditionsModal` imports `slugConditionKey` from `@utils/Conditions` after #308, so it would still write ASCII slugs. I tested this resolution: #309's own tests then fail 6/13, because #308's auto-merged import change points them at `src/utils/Conditions`. A merge that "takes ours" is therefore caught by jest, not shipped silently.
  - Fix (contributor): retarget the PR to `develop` and rebase after #308. Apply the change to `slugConditionKey` in `src/utils/Conditions.ts`: NFC after `foldAccents`, the Unicode class, and the code-point clamp. Leave the shared `slugWords` and `comparableSlug` alone; `comparableSlug` stays ASCII-guarded, which is safe.
- **MEDIUM: the fix is incomplete for scripts that use combining marks.** `[^\p{L}\p{N}]+` treats `\p{M}` (vowel signs, viramas, tone marks, harakat, niqqud) as separators. Probe on the combined tree:

  | input | written key | shown as |
  |---|---|---|
  | `हिन्दी` | `ह-न-द` | "ह न द" |
  | `नमस्ते` | `नमस-त` | |
  | `ไฟไหม้` | `ไฟไหม` | (the tone mark is dropped, so it collides with `ไฟไหม`) |
  | `عَين` | `ع-ين` | |
  | `שָׁלוֹם` | `ש-לו-ם` | |

  - Failure: a Hindi or Thai GM's custom condition is written into the note as a garbled key, permanently. Fixing it later would produce a different key, and the old one would not match.
  - Fix: `.replace(/[^\p{L}\p{M}\p{N}]+/gu, '-')`. I probed this in node: `हिन्दी`, `नमस्ते`, `ไฟไหม้`, `عَين` and `שָׁלוֹם` all survive intact, and `Ärger`/`Ünholy`/`Café Fear`/`한글 저주`/`日本語` are unchanged (`markfix.out`). This blocks together with the two BLOCKERs, since the PR needs a contributor revision anyway.
- **LOW.** The `U+0300–036F` strip folds non-Latin letters too. Cyrillic `й` becomes `и`, so `бой` and `бои` collide and `Мой` becomes `мои`. Ukrainian `ї` becomes `і`, and Greek accents are dropped.
  - Fix option: fold only after an ASCII base, `.replace(/([A-Za-z])[̀-ͯ]+/g, '$1')`. Probed: `Мой` → `мой`, while `Ärger` still gives `arger`. Optional in the rebase; otherwise a follow-up.
- **INFO.** The PR says "Existing ASCII keys are byte-identical". That holds for ASCII input, but Latin input with a non-decomposing letter changes its slug: `Straße` was `stra-e` and is now `straße`; `æther` was `ther` and is now `æther`; `火傷 2` was `2` and is now `火傷-2`. A note that already stores the old key and then gets the same name re-typed ends up with a second condition. Probed: stored `stra-e` plus typed "Straße" gives 2 rows. The PR body discloses the mixed-language case. Acceptable.
- **INFO, the 308×309 question.** After #308, the compare path does **not** drop non-Latin letters. `comparableSlug` returns `undefined` for any key that is not ASCII after the accent fold, so the compare falls back to `a.toLowerCase() === b.toLowerCase()`. Combined-tree probe (#308, plus #309 ported into `Conditions.ts`, plus the SC-257 pin flipped):
  - typed `불꽃` writes `불꽃`
  - typed `Огонь` writes `огонь`
  - hand-written `Огонь` or `ОГОНЬ`, then re-typed: deduped
  - hand-written `Ärger` plus typed `ärger`: deduped
  - stored `火傷-2` plus typed `毒 2`: two distinct keys (correct; on develop and #308 alone `毒 2` writes `2`)

  Residual: hand-written `불꽃 저주` plus typed "불꽃 저주" gives two rows (`불꽃 저주` and `불꽃-저주`). This is #231 for non-Latin keys. It is not a regression: on develop and #308 alone, that pick is a silent no-op. Follow-up below.

  Combined-tree gates: tsc and lint clean, lint:review 0/41, the same 12 suites **790/790 passed**.
- **INFO.** Obsidian guidelines are not applicable (no DOM/CSS). `\p{…}/u` needs ES2018; tsc passes.

**Order and rebase:** 308 then 309. #309 needs a contributor rebase either way, because of the base and the conflict. #308 is the cleaner first merge: it applies cleanly after 300, 301 and 305.

`#309 VERDICT: DON'T MERGE — needs contributor change: retarget to develop and rebase after #308, moving the change into src/utils/Conditions.ts slugConditionKey; flip the SC-257 test.failing pin (conditions-modal-matrix.test.ts:497) to test(); keep \p{M} in the slug class ([^\p{L}\p{M}\p{N}]+)`

---

## #301 — quoted characteristic `"+2"` (#289)

**Claims checked.** `formatCharacteristic` (`src/framework/kit/CharacteristicsGrid.ts:47`) now takes `number | string` and reads a string through the `PLAIN_NUMBER` regex. It is the only formatter, shared by the statblock (`statblock/view.ts:260-264`), `ds-char` and the hero sheet through `renderCharacteristicsRow`. `onScoreClick` has no consumers, so the raw string value goes nowhere numeric.

Statblock probe through the real pipeline, with `might "+2"`, `agility "-1"`, `reason "0"`, `intuition "1.5"`, `presence "abc"`: the cells read `M+2`, `A-1`, `R+0`, `I+1.5`, `PN/A`. So the statblock docs claim is true. Edge cases: `"-0"` gives `+0`; `.inf`, `0x10`, `Infinity` and blank give `N/A` (previously `+Infinity`, `+0x10` and `+`). No fixture or shot has a quoted characteristic, so no shot moves.

**Gates** (`cb63558d`): tsc and lint clean, lint:review `0/41`. Six suites (characteristicsGrid, characteristics, statblock, statblockSticky, heroSheet, kit-index): **222/222 passed**.

**Non-vacuity.** Both new tests fail on develop (**2 failed / 26 passed**).

**Findings**

- **LOW, docs now partly false.** `docs/yaml-basics.md:110-112` reads: "A quoted characteristic score, such as `"+2"`, is fine: it is read as the number." That is true for `ds-char` and `ds-sb`, which have no schema. It is false for `ds-hero`: `src/elements/hero/schema.yaml:48-52` declares `might`…`presence` as `type: integer`, and the Ajv instance has no `coerceTypes` (`src/framework/validation.ts:50`). So `characteristics: {might: "+2"}` in a hero block fails validation and shows an error. This is evidence from the schema; I did not render it.
  - Fix: "A quoted characteristic score in a Characteristics block or a statblock…" (or coerce numeric strings in the hero schema). Follow-up, not blocking.
- The `yaml-basics` claim about Stamina ("a quoted Stamina number … the block shows an error") is verified: `StaminaBarSchema.yaml` declares `max_stamina` and `current_stamina` as `type: integer`.

`#301 VERDICT: MERGE (notes)`

---

## #305 — `Power Roll + Reason + 2` adds the 2 (#286)

**Change.** `parse.ts` drops the `if (!out.characteristic)` guard around the trailing `/\+\s*(\d+)\s*$/` match. There are two consumers:
- the feature roller (`rollController.ts:146`, `flatBonus: parsed.flatBonus`), which is summed in `engine.ts:53` and shown as `+N bonus` (`engine.ts:102`)
- `ds-roll` (`roll/model.ts:75`, `raw.bonus + parsed.flatBonus`; flat-mode `dice:` at `:71`)

**Regression probe** (develop vs PR, 33 roll shapes plus 7 `parseRollModel` inputs; `probe-rolldev.json` / `probe-roll305.json`). Every output that changed is "characteristic keyword plus trailing `+ N`". Examples:
- `Power Roll + Reason + 2`, `+2`, `Might test + 1`, `Opposed Power Roll + Might + 1`, `2d10 + Might + 3`, the linked `[Reason](scc…) + 2`
- the `ds-roll` model with `bonus: 1` goes from 1 to 3
- flat `dice: 1d6 + Might + 2` goes from bonus 0 to 2

Unchanged: `Power Roll + 2`, `Power Roll + Might`, `Power Roll + 2 + Agility` (no bonus), `2d10 + 5`, `1d6 + 2`, `Power Roll + Reason + 2d6`, `… + 2 (skill)`, `… + 2.5`, `… - 2`, `highest characteristic`, empty and garbage input.

**Compendium survey.** Of 5960 characteristic-bearing `roll:` lines in `data/data-unified/en/**/*.md`, **0** end in `+ N`. No compendium card changes its numbers.

**Gates** (`7f4afca7`): tsc and lint clean, lint:review `0/41`. Nine suites (roll-parse, roll-engine, feature-roll, roll, roll-service, rollResultCard, feature, featureblock, heroSheet): **235/235 passed**.

**Non-vacuity.** All 3 new tests fail on develop (**3 failed / 44 passed**). The renamed keyword test is a guard and passes on both.

**Findings**

- **INFO, user-visible behavior change.** Users who followed the old docs and added the 2 to the stepper, ticked "Skill applies", or added `bonus: 2` to a `ds-roll` with this line now count the 2 twice. The contributor's CHANGELOG text covers the stepper and Skill. Suggest it also mention `ds-roll`'s `bonus:`.
- **INFO, pre-existing and not changed by this PR:**
  - `Power Roll + Reason + 2 + 1` keeps only the last number (1).
  - `- 2` is never a malus.
  - Very large digit strings parse to huge bonuses.
  - `… + 1d6 + 2` parses dice 1d6, which the feature roller ignores.
- Docs: `rolling.md:101-103` and `known-limitations.md` are accurate after the change, and no stale "wins over a number" text remains.

`#305 VERDICT: MERGE (notes)`

---

## Merge order / sequencing facts

- `cherry-pick --no-commit` onto develop in sequence: 300 rc=0, 301 rc=0, 305 rc=0, 308 rc=0, then 309 rc=1 (content conflict in `src/elements/conditionDisplay.ts`).
- #309 alone onto develop: clean (squash `b2c202c6`, local).
- None of my four PRs touches `styles-source.css`, `package.json` or `CHANGELOG.md`.

**Drive-by fixes:** none.

**Follow-ups:**
1. Once #309 has landed in its rebased form, extend #308's `comparableSlug` to Unicode letters, numbers and marks with the same separators. With Unicode slugs, the `火傷 2`/`毒 2` collision rationale no longer holds, and a hand-written `불꽃 저주` should match typed "불꽃 저주".
2. NFC-normalize both sides of the `conditionKeysEqual` fallback compare.
3. `docs/yaml-basics.md:110-112` should scope the "quoted score is fine" sentence to `ds-char`/`ds-sb`, or the hero schema should accept numeric strings.
4. `docs/initiative-tracker.md:680-682` should scope "space/hyphen/underscore/dot count the same" to a–z/0-9 keys.
5. If #309 does not adopt the Latin-only fold, open a ticket for the Cyrillic `й`→`и` (U+0306 strip) collision.
6. Roll parser: `+ 2 + 1` keeps only the last number, and `- N` is ignored. Low priority.

## Evidence (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-r1-B/`)

- Gates: `g-{p308,p309,p301,p305,comb}-{tsc,lint,review}.{log,rc}`
- Suites: `j-p308.log`, `j-p309.log` (the SC-257 failure), `j-p301.log`, `j-p305.log`, `j-comb.log`
- Non-vacuity: `j-nv308.log`, `j-nv309.log`, `j-nv301.log`, `j-nv305.log`; silent-drop resolution: `j-naive308-309.log`
- Probes:
  - conditions: `probe-combined.json`, `probe-refs_pr_308.json`, `probe-origin_develop.json` (source `zzProbeB.test.ts.txt`)
  - statblock: `probe-sb301.json` (`zzSbProbeB.test.ts.txt`)
  - roll: `probe-rolldev.json` and `probe-roll305.json` (`zzRollProbeB.test.ts.txt`)
  - mark fix: `markfix.js`, `markfix.out`
- Local-only shas: #309 squashed onto develop `b2c202c6`; combined tree (308 + ported 309 + SC-257 pin flipped) `a41f811e` (`combined.sha`). Neither was pushed, and the worktree has been removed.
