# dse-verify paste for #200

Four exact replacements: three in `.claude/skills/dse-verify/SKILL.md`, one in `docs/superpowers/dse-overhaul/README.md`. Each old text occurs exactly once in the file as it stands now (CURRENT = `fae3f94f`). Replace only the quoted text; the rest of the line stays.

If the branch is rebased again before landing, the sha and the numbers below change.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `fae3f94f` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `ebc24649` (2026-12-26; GitHub #200 on `fae3f94f`; clicking a creature in the initiative roster no longer writes `selectedInstanceKey` into the note, the open creature is session state, `src/elements/initiative/view.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16672 passed / 1 skipped** (355 suites passed + 1 skipped) with the shots cache (+37 and one suite, `test/dom/elements/initiative-selection.test.ts`); expect 16671 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1062/1068 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (+7: `INIT-S02` to `INIT-S08`; no new pair) · lifecycle **67/67** (no new scenario; `G-S2` and the two-pane trials of `G-S342` have a new trigger) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `942b56ca13c94998b7ddfc30d9523a6f3c770458e29d7bc6f3019ed8cee305e6` (**changed**), `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (unchanged). Every gate ran once on this commit, no reruns. **A roster cell click is no longer a save.** A test that needs "some save" of the tracker must press something else (`init.group.turn`, Malice +), and a test that opens the tracker again starts on the creature an earlier test picked unless it empties the session store: `dse.openNote` does that for `Initiative/` notes, `dse.forgetSession()` and the lifecycle's `forgetSession(t)` do it by hand. **One tab keeps a Reading view card and a Live Preview card of the same block alive, one of them hidden.** Card state that is not in the note must be handed to the hidden one (`syncSameLeaf`), or the mode toggle shows an old value. Do not match the two by `blockKey()`: the hidden one can still hold older line numbers. Known and left: the pinned sidebar, a second pane and an embed of part of a note keep their own pick; renaming the group or creature by hand forgets it; with two byte-identical trackers in one note the lower one's pick can be lost on a mode toggle. None of these writes anything or acts on a creature that is not shown. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh200/`.

**PREVIOUS — dse develop @ `fae3f94f` (2026-12-26;
````

## 2. Battery table, row 4b: the e2e count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #379 (+1: `STAM-W01`);
````

New:

````text
(today `1062/1068 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #200 (+7: `INIT-S02` to `INIT-S08`); 1055/1061 since GitHub #379 (+1: `STAM-W01`);
````

## 3. Lifecycle gate paragraph: what G-S2 does now

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
stamina modal survives the selection write at 150/380 ms
````

New:

````text
stamina modal survives a write that lands as it opens, 150/380 ms after a turn toggle; it was the selection write until GitHub #200
````

## 4. The open decision this closes

File: `docs/superpowers/dse-overhaul/README.md`

Old:

````text
| OD-5 | `selectedInstanceKey` | Keep persisting through migration; revisit demotion to session after | F1 |
````

New:

````text
| OD-5 | `selectedInstanceKey` | Keep persisting through migration; revisit demotion to session after. **Done in GitHub #200 (2026-12-26): session state, no longer written; a key already in a note is still read** | F1 |
````
