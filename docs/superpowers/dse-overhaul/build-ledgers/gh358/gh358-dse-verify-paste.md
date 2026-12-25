# dse-verify paste for #358

One exact replacement, in `.claude/skills/dse-verify/SKILL.md`. The old text occurs exactly once in the file as it stands at workspace `72419f7d`. Replace only the quoted text; the rest of the line stays.

Nothing else in the skill or in `.claude/orchestrate/PROJECT.md` needs a change: no gate, scenario count, freeze line or flake rule moved, and neither file names the deleted code.

The Plugin CI result for `fa4dc3e2` (run 51798971741) is not in the entry: it was still running when this was written. Add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `29829577` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `fa4dc3e2` (2026-12-25; GitHub #358 on `29829577`; the leftover pre-framework code is deleted (`registerElements`, `LivePreviewBlockHost`, `parseEncounterData`, the `ReferenceResolver` class, the models' static `parseYaml`, `JsonSchemaValidator.ts`), no user-visible change; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16274 passed / 2 skipped** (350 suites passed + 1 skipped) in a worktree without the shots cache (-16 and two suites on `29829577`'s 16290 / 2: 21 tests of deleted code out, 5 in) · e2e **`OBSIDIAN-E2E done: 1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (one run, no reruns; no new scenario) · lifecycle **66/66** (21/21 · 16/16 · 9/9 · 4/4 · 7/7 · 4/4 · 5/5, no reruns; `G-S61` and `G-S342` green) · shots **656** (strict OK), freeze **320/320**, parity **0 / 0 / 24** · `main.js` sha256 `224c58978a00afa67cd910cb0ce382652118ae8197e03a141d730ab7db0571f2`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged). All gates ran on this commit. **The initiative tests no longer have an old parser to compare with:** they compare with its recorded results in `test/fixtures/initiative/recorded/` (see the README there). Those files are not regenerated: a new case gets a hand-written expectation, and a red against them is a finding, not a stale fixture. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh358/`.

**PREVIOUS — dse develop @ `29829577` (2026-12-25;
````
