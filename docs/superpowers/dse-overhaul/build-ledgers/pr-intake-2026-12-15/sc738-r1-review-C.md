# SC-738 r1: Reviewer C (#302, #303, #304, #306, #307)

## Executive summary

- #302 VERDICT: MERGE. The constant equals the registered command name, the card now names that command, and no other copy of the old name is left in src, docs or e2e.
- #303 VERDICT: MERGE (notes). Integrity probes pass: text above and below survives, two counters stay separate, hand edits survive. Once the count changes, a quoted `"5"` is written back as the plain number (`6`). Until then it is written back as typed.
- #304 VERDICT: MERGE (notes). `docs-manifest.mjs` changes only a comment, so no shot moves. Merging auto-closes #288, but the screenshot half is still undone: needs a follow-up.
- #306 VERDICT: MERGE. MONT-S22 fails on develop (47) and passes on the PR. All 22 MONT-S e2e pass. The manifest only adds S22 citations to pairs that already exist (no new coverage pair).
- #307 VERDICT: MERGE. Only the sidebar and the deferred encounter view read `_dse_anchor`. The montage and party scaffolds round-trip byte for byte. Freeze is 280/280, so no shot moves. AUTH-I13 e2e passes.
- No BLOCKER or HIGH findings. Applied in order 302→303→304→306→307, the five squash onto develop `bd07269a` with no conflict (tree `0e0b94d9`). On that stack, tsc and lint are clean, lint:review is 0 errors / 41 warnings, and 59 suites / 3241 tests pass.
- For the merge worker: every one of the five commits ends with a `Co-Authored-By: Claude Opus 5.5` trailer. Scott's global rule bans AI attribution in commit messages, so strip it from any squash message we write.
- Expected change to the e2e totals: #303 turns CTR-Q01 from a known bug into a plain test, so known-bug drops by 1 (16→15) and ok rises. #306 adds MONT-S22 (+1 test, +0 pairs).

## Method (all PRs)

- Scratch tree: `git worktree add --detach` in my scratch dir. Heads verified against the ledger: 302 `5ebe709f`, 303 `bf864c4a`, 304 `2d39cea3`, 306 `1ab7cd1a`, 307 `475b11dd`. All five sit on develop `bd07269a`, and none changes `package*.json`.
- For each PR I ran `npm run tsc`, `npm run lint`, `npm run lint:review` and the jest suites it touches. Each gate ran from a script file and wrote its own rc file.
- Non-vacuity: I checked out `origin/develop`, laid only the PR's test files on top, ran them, then ran `reset --hard`.
- e2e: I ran single specs or elements with `npm run e2e -- --only=…|--element=… --shards=N`. These are partial runs, so the coverage gate is skipped.
- Logs are in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-r1-C/logs/`.

| PR | tsc | lint | lint:review | jest (touched suites) | non-vacuity on develop | e2e (partial) |
|---|---|---|---|---|---|---|
| #302 | 0 | 0 | 0 err / 41 warn | 4 suites, 239 pass | 2 failed, plus the suite that imports the new module fails to compile | AUTH-I12, AUTH-I30, SYNC-E10, SYNC-E11: 4/4 ok |
| #303 | 0 | 0 | 0 / 41 | 6 suites, 265 pass | 10 failed (2 new tests are regression guards that pass on develop by design) | `--element=counter`: 47/50 ok, 0 failed, 3 known-bug; CTR-Q01 ok |
| #304 | 0 | 0 | 0 / 41 | 8 suites, 339 pass | 1 failed (`named: "ds-roll"`) | n/a |
| #306 | 0 | 0 | 0 / 41 | 14 suites, 1170 pass | jest S22 failed; e2e MONT-S22 FAIL `Expected "7" Received "47"` | MONT-S01..S22: 22/22 ok |
| #307 | 0 | 0 | 0 / 41 | 25 suites, 1702 pass | 8 failed | AUTH-I13: 1/1 ok; shots 656, freeze 280/280 OK |

---

## #302: the "Unknown SCC code" card names the real insert command (#290)

**Claim check.**
- `INSERT_COMPENDIUM_REFERENCE = 'Insert Draw Steel: compendium reference'` (`src/authoring/commandNames.ts:6`).
- That constant is the registered command's `name` (`src/authoring/compendiumInsert.ts:408`). The new jest test checks this against the real `registerCompendiumInsertCommands`, and the e2e palette lookups already use that exact name (`e2e/specs/authoring/insert-commands.e2e.ts:226`, `census.e2e.ts:63`, `sync/entry-points.e2e.ts:14`).
- Every docs page already used the right name.
- After the PR, no copy of the old wording ("Draw Steel: Insert compendium reference" or "Try Draw Steel") is left in src, docs, e2e or tests.
- The other command the plugin's messages name, "Sync compendium" (`RefUnwrapView.ts:202`, hero, encounter), matches `main.ts:608`.
- No freeze shot renders this card: `visual-harness/entry.ts:2792` marks a `.dse-ref-notice` in a shot as an error. The docs shot `scc-not-installed.png` renders the web fallback card, not this one.

**Findings.**
- LOW (follow-up, does not block): `commandNames.ts` holds only this one name. "Sync compendium" is still hard-coded in 6 messages (`src/elements/shared/RefUnwrapView.ts:202`, `src/elements/hero/resolve.ts:56`, `src/elements/hero/view.ts:772,795`, `src/elements/encounter/view.ts:131,132`). If that command is ever renamed, they drift the same way. Fix: move it into `commandNames.ts` as well.

`#302 VERDICT: MERGE`

## #303: a quoted or non-number current_value steps as a number (#258)

**Claim check.**
- `Counter.parse` now goes through `currentValue()` (`src/model/Counter.ts:29-35`). That uses the same `PLAIN_NUMBER` rule as montage. A typed value that is not a plain number is remembered in a WeakMap per parsed instance (`src/elements/counter/model.ts:79-86`). `serialize` writes it back only while the count is still the number it was read as (`model.ts:104-116`).
- The model is changed in place (`view.ts` `onChange`: `this.model.current_value = value`), so the instance the WeakMap is keyed on stays the one that gets written.
- Each `serialize` call site (`pipeline.ts:577`, `SidebarPanel.ts:332`, `FormModal.ts:328`) is a writer wired to a view, so the "first serialize forgets" side effect only fires on an actual write path.

**Integrity probes.** I ran these through a real `ReadingModeBlockHost` and `FakeVault`. The probe file is `…/sc738-r1-C/probes/counter303.probe.test.ts`; 12 of 12 pass.
- The note has a heading and an ABOVE line, block A (`current_value: "5"`, max 20), a middle paragraph, block B (`current_value: abc`, `note_to_self: keep me`), then a BELOW line.
  - **+ on A:** one write. A becomes `max_value: 20 / current_value: 6 / name: A`. B is byte-identical. The heading, middle and BELOW text are intact.
  - **+ then − on B inside one debounce:** B is still written once, but `current_value: abc` and `note_to_self` survive, and A is untouched.
  - **Hand edit:** after a write I changed the text to `current_value: "7"` and re-rendered. The box shows 7, and + writes 8.
- **Round trip with no change** (what a collapse writes):

  | Typed value | Written back |
  |---|---|
  | `""` | `""` |
  | `false` | `false` |
  | `.inf` | `.inf` |
  | `'5'` (single quotes) | `"5"` (double quotes) |
  | `"5.5"` | `"5.5"` |
  | `"-2"` | `"-2"` |
  | flow map `{a: 1}` | the same map in block style |

  After +1, each of these writes a plain number. `"5.5"`+1 gives 6.5; a typed `5.5` behaves the same on develop.
- **Quoted max:** with `max_value: "6"`, two presses of + stop at 6 and the + button is disabled. The note keeps `max_value: "6"`.

**The brief's YAML-type question.**
- While the count is unchanged, the user's typed value and type are written back. The only difference is that YAML re-quoting turns `'5'` into `"5"`, and flow style becomes block style.
- After the count changes, a quoted number like `"5"` is written as the unquoted YAML number `6`. That is a deliberate change from string to number, and it is what the issue asks for. The e2e test accepts either a number or the text "6".

**Findings.**
- LOW (in the PR body, does not block): the typed value is forgotten on the first serialize of a changed count, even if that write later fails. Example: `"5"` → + (the write fails) → − writes `5`, not `"5"`. The visible result is the same, and the PR documents this.
- INFO: a + and a − inside one debounce still cause one vault write. That write re-orders keys into constructor order (`max_value`, `current_value`, `min_value`, `name`, …). This is old behaviour (SC-482 / `healthSerialized`), not new here.
- INFO: `min_value` and `max_value` are still read without converting them to numbers (`Counter.ts:74`). The PR leaves this alone on purpose, and the probe shows a quoted max still clamps correctly. A word in `current_value` shows 0 even when `min_value` is above 0, the same as an absent key.
- INFO: two new unit tests pass on develop: "collapse gives back what was typed" and "plain/absent/bare written as before". They are regression guards against a naive fix, not vacuous tests.
- e2e: CTR-Q01 is no longer a `knownBug`, so the full-run known-bug count drops by 1.

`#303 VERDICT: MERGE (notes)`

## #304: Enable rolling's help text no longer names ds-roll (#288)

**Claim check.**
- The sentence is gone (`src/prefs/catalog.ts:632`).
- The new test builds the held-back aliases from every definition with `deferred: true`: encounter, roll, resource, conditions, project, surges, hero, tokens and party. It fails on develop with `named: "ds-roll"`.
- No doc, e2e test or jest test quotes the removed sentence. `docs/settings.md` and `docs/rolling.md` never had it.

**`visual-harness/docs-manifest.mjs`.** Only `//` comment lines change: there is no `+`/`-` line that is not a comment, so the `DOCS_SHOTS` entries are identical. **No shot moves.** No freeze shot renders the settings screen. The comment's instruction (`npm run docs-shots -- --only=rolling-settings.png`) matches the `--only` flag that `visual-harness/docs-shots.mjs:6` documents.

**Findings.**
- LOW (follow-up, does not block): the PR body says "Closes #288", so merging auto-closes #288. Its second half is not done: restore the `rolling-settings.png` entry, run docs-shots on the Linux/Xvfb camera, and add the image to `docs/rolling.md`. Fix: file a follow-up ticket, or reopen #288 after the merge.

`#304 VERDICT: MERGE (notes)`

## #306: typing as soon as Set limits… opens replaces the Success limit (#295)

**Claim check.**
- `DseModal.open()` focuses `initialFocus()` synchronously (`src/framework/kit/managedModal.ts:179-184`). So the override in `src/elements/montage/ConfigModals.ts:298-305` runs `select()` after that focus, and only if the field still has focus.
- It reads `input.ownerDocument.activeElement`, which is popout-safe (it does not use the global `document`).
- e2e on the PR: MONT-S22 passes (4 → type 7 gives 7; Tab then 2 gives 2).
- e2e on develop with the PR's spec and manifest: MONT-S22 FAILS with `Expected: "7" Received: "47"`. The jest S22 test also fails on develop.
- Neighbouring behaviour: all 22 MONT-S e2e pass, including S19 (keyboard path, focus order) and S21 (mouse open, a stray Enter changes nothing). `montage-matrix`, `managedModal` and `e2eCensus` pass in jest.

**e2e manifest.** `e2e/manifest/montage-limits-modal.ts` adds `S22` to the `type` rows of `montage.limits.success` and `.failure`. There is no new control or action, so no new coverage pair and the gate stays at 560. The header comment is updated. The `e2eCensus` jest suite is green.

**Findings.**
- INFO: the contributor checked the other number windows that open pre-filled. Stamina and the minion pool hold `0`, so typing 5 gives `05`, which reads as 5. They were left alone, and I agree that is acceptable.

`#306 VERDICT: MERGE`

## #307: Montage Test insert no longer writes `_dse_anchor` (#285)

**Does anything read the removed anchors?**
- Neither `4c19ff` nor `a01b22` nor `77aa10` appears anywhere in src, e2e, visual-harness or docs. They are left only in unit tests, which append the line themselves (`withAnchor`, plus older fixtures in the stamina, negotiation and counter tests).
- `_dse_anchor` is read only by:
  - the sidebar: `framework/sidebar/anchor.ts` and `SidebarBlockHost`, which `main.ts:521` loads only when `experimental` is on (SC-406);
  - the deferred encounter view (`encounter/view.ts:554`, which stamps its own anchor);
  - the schema-validation exclusion and the form-strip code (`pipeline.ts:153-175`, `FormModal.ts:363`).
- Nothing keys on the fixed ids from the examples.

**Round trip.**
- Probe `…/sc738-r1-C/probes/scaffold307.probe.test.ts`: the inserted montage and party scaffolds (`buildScaffold`) give `serialize(parse(body)) === body` byte for byte, with no anchor.
- Project is not byte-identical: its quoted strings and flow-map `rolls` get normalized. That happens with or without the anchor, project is deferred, and it is not caused by this PR.
- e2e AUTH-I13 (Montage insert via the command, note file asserted from `example.yaml`) passes.

**Shots.** `visual-harness/entry.ts:50,59,60` single-source these examples as fixtures, so I ran `npm run shots` on the PR: 656 shots, all regenerated. Then `check-freeze.sh` reported `freeze OK (280/280 …)`. **No frozen shot moves**, including `montage--steel-print`, `party--*` and `project--*`.
- Caveat: my `timeout 595` wrapper ended the shots run during its trailing host-leak checks, after all 656 PNGs had been written. So I have no rc from shots itself. The merge worker's full shots run is authoritative.

**Docs.**
- `docs/gm-trackers.md:294` now says "This is the example `/ds` writes", and the fenced example is byte-identical to the new `example.yaml`.
- The `_dse_anchor` sentence moved out of the indented "Logged actions" box to a top-level paragraph under "Fields the tracker writes for you". It says the line "does nothing" and can be left or deleted. That is true for 7.0.x, where the sidebar is held back unless experimental is on, and the sidebar re-stamps a missing anchor.

**Findings.**
- INFO: two of the PR's changed tests ("_dse_anchor round-trips" and the key-order test) also fail on develop. The reason is trivial: on develop the example already has an anchor, so `withAnchor` creates a duplicate key. The scaffold test and the three example-parse tests are the ones that really check the fix.

`#307 VERDICT: MERGE`

---

## Cross-PR

- Applied with `cherry-pick` in order 302→303→304→306→307 onto `bd07269a`, all five go in with no conflict. Result tree: `0e0b94d96abdb350fb45e12c9e802eba167cce9f`. This is my local check only; the merge worker's own sequence covers all ten PRs.
- Fast gates on that stack: tsc 0, lint 0, lint:review 0 errors / 41 warnings, jest 59 suites / 3241 tests passed.
- None of my five PRs touches a file that #300, #301, #305, #308 or #309 touch, going by the ledger's overlap notes and the diffstats.
- No PR changes `styles-source.css`, `package.json` or `CHANGELOG.md`.

## Drive-by fixes

None.

## Follow-ups

1. Restore `rolling-settings.png`: add the manifest entry, run docs-shots on the Linux/Xvfb camera, and reference the image in `docs/rolling.md`. This is the second half of #288, which #304 auto-closes.
2. Move "Sync compendium" into `src/authoring/commandNames.ts`, used by 6 message sites, so it cannot drift the way #290 did.
3. Commit hygiene for the merge: all five PR commits carry a `Co-Authored-By: Claude Opus 5.5` trailer, and the PR bodies end with "Generated with Claude Code". Scott's global rule bans AI attribution in commit messages, so strip both from any squash message we author.
