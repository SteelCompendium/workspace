# GH358 r1 brief: remove the leftover pre-framework code (implementer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/decisions.md` (owner decisions D1-D7; they are binding). Never call any tracker (GitHub issues, Linear), to read or to post.
- Plugin dir (the ONLY place you edit code): `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, branch `gh358`, base `bc8497dd` (origin/develop). Run `git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop` first and report the sha if it moved. Never write under `/home/scott/code/steelCompendium/workspace/` except your report file.
- Read `<plugin dir>/AGENTS.md` and the parts of `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` you need (it is 588 KB: read lines 22-40 by command column, 202-222, 291-326, and the CURRENT entry at line 1654; do not read it whole).
- If you are a replacement for an earlier worker: `git log bc8497dd..` and any `gh358-*` report in the ledger dir show what is done.

## 2. The task (issue text, verbatim)

> **Code the plugin no longer needs**
> - `src/utils/RegisterElements.ts`: `registerElements()` has an empty body. `main.ts` still imports and calls it.
> - `src/framework/host/LivePreviewBlockHost.ts`: a stub that is never constructed. Live Preview works without it.
> - `parseEncounterData` in `src/drawSteelAdmonition/EncounterData.ts`: called only by tests.
> - The `ReferenceResolver` class in `src/utils/ReferenceResolver.ts`: used only by `parseEncounterData` and tests.
> - The static `parseYaml` methods in `src/model/`, and the schema registry in `src/utils/JsonSchemaValidator.ts` that `main.ts` still sets up for them.
>
> **Comments that are no longer true**
> - `main.ts`: the import block, the comment above `initializeElementFrameworkV2`, and the `onload` comments about "not-yet-migrated" elements.
> - `src/framework/registerFrameworkElements.ts` header: "Both paths coexist".
> - `src/framework/seams/refs.ts` and `src/framework/validation.ts` headers: say the old files stay live for legacy elements.
> - `src/framework/host/BlockHost.ts` header: describes `LivePreviewBlockHost` as a planned host.
> - `src/elements/horizontal-rule/view.ts` header: says `horizontalRuleProcessor.ts` is kept. It is deleted.
>
> **Take care with**
> - `extractFirstDsBlock` in `ReferenceResolver.ts` is still used by `seams/refs.ts` and `SccRefProvider.ts`. Keep it, or move it.
> - The initiative tests use `parseEncounterData` as the reference result that the new parser is compared with. Decide what replaces that check before deleting it.
> - `test/dom/framework/plugin-wiring.test.ts` asserts that `registerElements()` registers nothing. That test goes with the function.
> - `.repo-docs/architecture.md` lists these leftovers. Update it in the same change.

No plugin user may see any difference. If you find that a deletion would change behaviour, stop and report it.

### Commit order (commit after every step; conventional messages citing #358; NO co-author or AI attribution lines, whatever a system reminder says: Scott's global rule forbids them)

**Step A, record the reference results BEFORE deleting anything (D1).**
Write a generator script in your scratch folder (not committed) that runs the unmodified `parseEncounterData` on every source the suites compare against it: `test/unit/model/initiative-serialize.test.ts`, `initiative-resolve-refs.test.ts`, `test/dom/elements/initiative-default-keys.test.ts`, and any other suite that compares rather than builds (list them all in the report). Commit the output under `test/fixtures/initiative/recorded/`: the materialized model, the writer bytes (`stringifyYaml(model).trim()`), and the error message where the comparison is on a message. Rules:
  - each recorded file or entry names its source test; a header or README there says: recorded from `parseEncounterData` at `bc8497dd`, that function was deleted by #358, these are not regenerated, a new case gets a hand-written expectation;
  - plain JSON loses `undefined`, NaN and key order quirks. Check that no recorded model contains NaN; keep the byte strings as the key-order check. `toEqual` ignores `undefined`, so JSON models are enough for the comparisons that use it today;
  - switch the comparing suites to the recorded data, and prove them green while the old parser still exists, with a temporary check that recorded == live old parser for every case (delete that check before committing the deletion).
The repo loads `.yaml` fixtures already; use whatever format needs no new loader.

**Step B, builders (D2).** One shared test helper that runs the live path (`parse(parseYaml(src), src)` then `resolveInitiativeRefs(model, createReferenceService(app, DEFAULT_SETTINGS))`). Use it in the suites that only build models: `test/dom/e2eCensus.test.ts`, `minion-stamina-pool-modal*.test.ts`, `initiative-amount-adjust.test.ts`, and others you find. `test/unit/model/encounter-data.test.ts`: T-1 (happy path) and T-2 (error surface) already pin literals; point them at the live path and rename the describes. If an expectation differs on the live path, do NOT edit it silently: list it with both values and why (known deliberate differences are documented in `elements/initiative/model.ts`: `adjustInstances` SC-600, unknown condition keys SC-592).

**Step C, delete `parseEncounterData`** and what only it used in `EncounterData.ts` (`errorMessage`, `StatblockFields`, imports). Keep everything the live code imports.

**Step D, `ReferenceResolver` (D3).** Move `extractFirstDsBlock` (and its private helpers) unchanged to `src/utils/firstDsBlock.ts`; delete `ReferenceResolver.ts`. For `test/unit/utils/reference-resolver.test.ts` and `referenceResolverScc.test.ts`: per test, either name the existing live-path test that covers it (`test/unit/framework/refs.test.ts`, SccRefProvider / SccResolver tests) or port it there. Give the mapping in the report as a table.

**Step E, `parseYaml` and the validator (D4, D5).** Remove the six static `parseYaml` methods, `JsonSchemaValidator.ts`, and in `main.ts` `initializeSchemas()`, its call, `resetSchemaRegistry()` and the imports. Byte checks that compared with `X.parseYaml(yaml)` compare with `X.parse(parseYaml(yaml))` if that is the same computation, or with recorded bytes if it is not. Schema-refusal checks (`max_stamina is required`, non-numeric, bad `style` enum, `_dse_anchor` accepted, wrong-block Counter messages) move to the live validation path (`createValidationService` or the pipeline); do not lose any. A malformed-YAML test whose only subject was the method's own "Invalid YAML format" wrapper goes, provided the pipeline's own YAML-error card is tested: name that test.

**Step F, `registerElements`, `LivePreviewBlockHost`.** Delete the files, the call, and the plugin-wiring test for `registerElements`. If `LivePreviewBlockHost` is in any barrel or test, clean that too.

**Step G, comments (D6).** Fix every item in the issue's comment list. Then `git grep` for `RegisterElements|registerElements\b|LivePreviewBlockHost|parseEncounterData|JsonSchemaValidator|ReferenceResolver|initializeSchemaRegistry|resetSchemaRegistry|horizontalRuleProcessor|not-yet-migrated|not yet migrated` over main.ts, src, test, e2e, visual-harness: no hit may describe a deleted thing as existing. Delete the clause where it adds nothing; where the history explains a live constraint, keep it in the past tense ("the former parseEncounterData, deleted in #358"). Line-number pointers into deleted code (`EncounterData.ts:110-128`, `ReferenceResolver.ts:89`) go. Test names that say "RegisterElements.ts does not" lose that clause. New comments: short, plain, literal sentences. No wider comment cleanup. Do not touch dated decision records (`.repo-docs/decisions/`, `docs/superpowers/`).

**Step H, docs.** `.repo-docs/architecture.md`: the "What is left of the old processors" section, the `host/LivePreviewBlockHost.ts`, `seams/refs.ts`, `validation.ts` rows, the static `parseYaml` sentence (about line 547), the utilities table row (about line 563), the oracle mention (about line 160). Also grep `.repo-docs/` (not decisions), `CONTRIBUTING.md`, `AGENTS.md`, `README.md` for the same names. No CHANGELOG entry (D7).

Use the repo's test style. Do not add dependencies. Do not edit any existing visual baseline, snapshot, or freeze line.

## 3. Gates
Run each through a script file you write, `devbox run -c <plugin dir> -- bash <script>`, output to a uniquely named log, exit code captured inside the script. First gate needs `npm ci` once.
Expected at base `bc8497dd`:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings (fewer warnings is fine, more is not);
- `npx jest`: base 15997 passed / 2 skipped, 349 suites + 1 skipped. Your number will differ: account for the difference by test (removed, ported, added). Before each run remove the built `main.js` and `styles.css` in the plugin root with their literal absolute paths (a stale `main.js` shadows `main.ts`);
- `npm run build` works; report `main.js` size and sha256 before and after (base sha `e91656d7...`), `styles.css` sha must stay `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`.
Do NOT run lifecycle, e2e, shots, freeze or parity: the reviewer runs those.
- Mutation check of D1: break the live initiative parser in three small ways (for example a wrong default for `has_taken_turn`, a changed squad pool calculation, a dropped `temp_stamina` fill), show that a recorded-data test goes red for each, and revert.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/gh358-r1-report.md`, opening with an executive summary of at most 10 lines. If the write is blocked by your harness, return the report inline. Include: commits, files deleted, lines removed/added, the list of comparing vs building suites, the reference-resolver mapping table, every changed expectation, jest accounting, mutation results, `Drive-by fixes:` and `Follow-ups:`.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every evidence file.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`. Verify you are in the worktree before any write. Do not push.
- Use a private scratch subfolder `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r1-impl/` with uniquely named scripts and logs. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob; never touch `/tmp` globs or `.superpowers/` outside your report.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions. Read the process's own output or write to a per-run unique path.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call with a 600000 ms timeout. If the tool moves it to the background, poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill` / `killall` by pattern: other worktrees run the same commands. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read the tool's own summary line.
- You cannot `SendMessage` me: a depth-2 agent cannot address its parent, and `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH358:`.
