# SC-738 r2-docs report

## Executive summary

- dse commit `65adb168c6d521977ef7b0296c0c6f306610570d`, tree `82eb217f652af2c9f91914972d3ee1399a70aae5` (parent `9d7073e2`, verified at start: HEAD and tree matched the brief, clean). Message `docs: 7.0.2 changelog for the community PRs; scope two doc claims (SC-738)`, no trailers. 3 files, docs only.
- superproject commit `7d7fc5fba0de39ed4a49350398185b123dc0e0ad`, tree `76d714028e8ae062714f6ee027c6a059be87aa58`. Message `docs(changelog): DSE 7.0.2 takes nine community PRs (SC-738)`, no trailers. Only `CHANGELOG.md` staged; `draw-steel-elements` pointer left unstaged (shows ` M`).
- Gates on 65adb168: tsc rc 0 · lint rc 0 · lint:review 0 errors / 41 warnings · jest 15531 passed / 1 skipped (337 suites passed + 1 skipped) · build rc 0, `require("fs")` 0.
- main.js sha256 `06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82`; styles.css sha256 `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536`; identical to merge build: yes (both).
- No docs-check script exists in package.json (only `docs-shots`, a screenshot generator, not run).
- Both doc claims were wrong as written and are scoped: yaml-basics (ds-hero rejects a quoted score), initiative-tracker (separator rule only for a-z/0-9 keys).
- Facts in the changelog entries were checked against each squash commit's diff; no PR fact in the brief was off. Not run: e2e, lifecycle, shots, freeze, parity (docs-only; build artifacts unchanged).

## Verification of the two doc claims

- `docs/yaml-basics.md`: `src/elements/hero/schema.yaml:48` types each characteristic `integer`, and `src/elements/hero/model.ts:117-119` throws `'characteristics.<key>' must be a number.` for `typeof raw !== 'number'`. So `ds-hero` rejects `"+2"`. `ds-char` (test `characteristics.test.ts` #289) and statblocks (`formatCharacteristic` callers in `statblock/view.ts`) accept it. Sentence scoped to those, plus one sentence saying a hero block wants the plain number.
- `docs/initiative-tracker.md`: `src/utils/Conditions.ts` `comparableSlug` returns undefined unless the NFD-folded key matches `/^[A-Za-z0-9\s._-]*$/`; otherwise `conditionKeysEqual` falls back to case-insensitive compare. Sentence scoped in one added clause pair (the brief said "a few words"; it is about 25 words).

## Diff, dse commit 65adb168

```
docs: 7.0.2 changelog for the community PRs; scope two doc claims (SC-738)

 CHANGELOG.md               | 38 ++++++++++++++++++++++++++++++++++++++
 docs/initiative-tracker.md |  3 ++-
 docs/yaml-basics.md        |  4 +++-
 3 files changed, 43 insertions(+), 2 deletions(-)
```

### docs hunks (the two scoped claims)
```diff
diff --git a/docs/initiative-tracker.md b/docs/initiative-tracker.md
index 1bc79faa..8bb5eb2b 100644
--- a/docs/initiative-tracker.md
+++ b/docs/initiative-tracker.md
@@ -709,7 +709,8 @@ conditions:
 
 Capital letters don't matter, and a space, hyphen, underscore or dot between words counts
 the same: `High Ground`, `high_ground` and `high-ground` are the same condition
-(`highground` is not). The note keeps the spelling you wrote.
+(`highground` is not). This is for keys of plain words (a-z, digits, accents); any other key,
+such as `火傷`, only ignores capital letters. The note keeps the spelling you wrote.
 
 The Conditions window may write a longer form for one condition, with these fields:
 
diff --git a/docs/yaml-basics.md b/docs/yaml-basics.md
index 616533db..0f135650 100644
--- a/docs/yaml-basics.md
+++ b/docs/yaml-basics.md
@@ -109,7 +109,9 @@ Most values don't need quotes. Put **double quotes** around a value when:
 When in doubt, quote a **name or a piece of text**. Quotes around an ordinary word never
 hurt: `name: "Aria"` and `name: Aria` are the same. Don't quote a number you want used
 as a number, such as a Stamina bar's numbers: the block shows an error instead. A quoted
-characteristic score, such as `"+2"`, is fine: it is read as the number.
+characteristic score, such as `"+2"`, is fine in a characteristics block and a statblock:
+it is read as the number. A hero block wants the plain number (`might: 2`) and shows an
+error for a quoted one.
 
 ## 5. Text that runs over several lines
 
```

### CHANGELOG.md hunk
```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 26dd40d1..597a2b13 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -2,6 +2,44 @@
 
 ## 7.0.2
 
+The feature and the fixes below come from community contributor LegendaryGatz. Thank you.
+
+- [FEATURE] **The initiative tracker has a button that opens a hero's or creature's statblock** (#300).
+  Before: to look up an ability you had to leave the tracker and find the statblock note yourself.
+  Now: when a hero or creature comes from a `statblock:` line, a small book button after its name opens that statblock's note in a new tab, and the tracker stays open in its own tab. The Stamina windows, and a minion squad's Stamina pool window, have an **Open statblock** button too. Opening a statblock changes nothing in your note. See [Open a statblock](docs/initiative-tracker.md#open-a-statblock).
+
+- [FIX] **"Power Roll + Reason + 2" now adds the 2** (#305).
+  Before: when a roll line named a characteristic and ended in a number, the number was dropped.
+  Now: the number is added as a bonus, the same as `Power Roll + 2`. If you added that bonus by hand (on the stepper, with a skill, or with `bonus:` in `ds-roll`), take it off, or it counts twice.
+
+- [FIX] **A quoted characteristic score such as `"+2"` is drawn as +2** (#301).
+  Before: `might: "+2"` was drawn as ++2.
+  Now: a quoted number is drawn the same as an unquoted one in a characteristics block and in a statblock. A hero block still wants the plain number.
+
+- [FIX] **A counter whose `current_value` is quoted or not a number now steps as a number** (#303).
+  Before: with `current_value: "5"`, the plus button made it `51`, because it added to the text.
+  Now: the counter reads it as a number, so plus makes 6. After a step, the note holds the plain number.
+
+- [FIX] **A condition written by hand as `High Ground` matches the condition `high-ground`** (#308).
+  Before: a hand-written key matched a condition only when the spelling was the same apart from capital letters, so `High Ground` was not recognised as `high-ground`.
+  Now: a space, hyphen, underscore or dot between words counts the same. The note keeps the spelling you wrote.
+
+- [FIX] **In a montage, typing as soon as "Set limits" opens replaces the Success limit** (#306).
+  Before: the number in the Success limit field was not selected, so typing 7 over a 4 gave 47.
+  Now: the number is selected when the window opens, so typing replaces it.
+
+- [FIX] **Inserting a Montage Test, Party or Project block no longer writes an `_dse_anchor:` line** (#307).
+  Before: the new block started with a line like `_dse_anchor: 4c19ff` that you were told to ignore.
+  Now: the block is written without it.
+
+- [FIX] **The "Unknown SCC code" card names the real insert command** (#302).
+  Before: the card said to try "Draw Steel: Insert compendium reference", which is not a command.
+  Now: it names "Insert Draw Steel: compendium reference", the command in the command palette.
+
+- [FIX] **The "Enable rolling" setting's help text no longer names `ds-roll`** (#304).
+  Before: the help text ended with a sentence about the `ds-roll` element.
+  Now: the help text only describes what the setting does to ability cards.
+
 - [INTERNAL] **Maintenance release: a bundled library that could read files outside your vault is removed, and a dependency with a security advisory is updated** (SC-737).
   Obsidian's review of 7.0.1 passed with a warning about "Direct Filesystem Access". It came from a Markdown front-matter library that the plugin bundled but never used. The plugin no longer bundles it, and the build now fails if a file-system `require` or `eval` ever comes back into the plugin. `fast-uri`, a library the plugin's schema checker uses, is updated to a version without the advisory. Nothing you use changes: no feature, setting or note format is different.
 
```

## Diff, superproject commit 7d7fc5fb
```

 CHANGELOG.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```
```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 272414b7..d09d3aae 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -21,7 +21,7 @@ go under an *Internal* sub-heading.
 
 - **Display headers: the outline now scales with size (SC-315).** The Forum display role painted a fixed 2px stroke on every header, from the page title down to 32px card heads, so card names and the goal numeral looked bloated. The stroke is now 0.02em, unchanged on the page title and a hairline on card heads and stat values.
 
-- **DSE plugin 7.0.2 (prepared, not released): no feature changes; the plugin no longer bundles an unused library that could read files outside the vault, and a dependency with a security advisory is updated (SC-737).** Obsidian's review of 7.0.1 passed with warnings. The "Direct Filesystem Access" one came from a Markdown front-matter library the plugin never calls; the build now leaves it out and fails if a file-system `require` or `eval` ever returns. `fast-uri` (used by the schema checker) is updated to a version with no advisory.
+- **DSE plugin 7.0.2 (prepared, not released): the initiative tracker gets a statblock button, eight community bug fixes, and a maintenance clean-up (SC-737, SC-738).** The tracker shows a small book button after the name of a hero or creature that comes from a `statblock:` line; it opens that statblock's note in a new tab, and the Stamina windows have an **Open statblock** button too (#300). Eight bug fixes, all from community contributor LegendaryGatz: "Power Roll + Reason + 2" now adds the 2, so anyone who added it by hand should remove it (#305); a quoted characteristic score `"+2"` is drawn as +2, not ++2 (#301); a counter whose `current_value` is quoted or not a number steps as a number (#303); a condition written `High Ground` matches `high-ground` (#308); in a montage, typing as soon as "Set limits" opens replaces the Success limit (#306); inserting a Montage Test, Party or Project block no longer writes an `_dse_anchor:` line (#307); the "Unknown SCC code" card names the real insert command (#302); the "Enable rolling" help text no longer names `ds-roll` (#304). Maintenance (SC-737): the plugin no longer bundles an unused library that could read files outside the vault, and a dependency with a security advisory is updated. Obsidian's review of 7.0.1 passed with warnings. The "Direct Filesystem Access" one came from a Markdown front-matter library the plugin never calls; the build now leaves it out and fails if a file-system `require` or `eval` ever returns. `fast-uri` (used by the schema checker) is updated to a version with no advisory.
 
 ### Internal
 
```

## Gate evidence

Scratch dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-r2-docs`: `log-<gate>.txt` and `rc-<gate>.txt` for tsc, lint, jest, build, lintreview; `gate.sh`.

## Drive-by fixes

None.

## Follow-ups

1. The superproject worktree shows `M draw-steel-elements`: the pointer must be bumped to 65adb168 by the dispatcher at landing (deliberately not staged).
2. No docs link/build check exists for the plugin's `docs/` (only screenshot tooling); doc anchors I wrote or relied on (`docs/initiative-tracker.md#open-a-statblock` in the changelog) were checked by eye against the heading added by #300, not by a tool.
3. Entry titles in the 7.0.2 section cite PR numbers `(#NNN)`; earlier entries cite SC tickets. Deliberate per the brief; the release-notes file may want the same.
