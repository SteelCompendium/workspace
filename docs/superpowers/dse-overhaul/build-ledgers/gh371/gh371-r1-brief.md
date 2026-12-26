# GH371 r1 brief: delete parseNegotiationData (implementer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh371/decisions.md` (D1 to D6 are binding). Never call any tracker (GitHub issues, Linear), to read or to post.
- Plugin dir, the ONLY place you edit: `/home/scott/code/steelCompendium/worktrees/gh371/draw-steel-elements`, branch `gh371`, base `9e399530` (origin/develop). First run `git -C <plugin dir> fetch origin` and `git -C <plugin dir> rebase origin/develop`; report the sha if it moved. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.
- If you replace an earlier worker: `git -C <plugin dir> log 9e399530..` and any `gh371-*` report in the ledger dir show what is done.

## 2. Task
Issue text, verbatim:

> `parseNegotiationData` in `src/model/NegotiationData.ts` is exported but only the tests call it. The plugin reads a `ds-negotiation` block through `src/elements/negotiation/model.ts`. Nothing a plugin user sees is affected.
>
> Five test files use it: `negotiation.test.ts` (in `test/dom/elements/` and in `test/unit/model/`), `negotiation-names.test.ts`, `negotiation-serialize.test.ts` and `negotiation-wrong-types.test.ts`. Most only build a model with it and can use `new NegotiationData(parseYaml(source))`, which is what the function does. Check the ones that compare the element's own parser with it before you delete it.

Do this:
1. `src/model/NegotiationData.ts`: delete the function, its doc comment and the unused `parseYaml` import. Nothing else in the file changes.
2. `src/elements/negotiation/model.ts` header, lines 2-9: reword the clause that names `parseNegotiationData` so it is true without it (the pipeline already YAML-parsed the source, so `parse` builds the class from `data`; keep the list of defaults). Short, literal sentences.
3. Tests that build: `new NegotiationData(parseYaml(source))`, with `parseYaml` from the `mocks/obsidian` module those suites already use. In a file with three or more uses, one small local helper is fine. Do NOT use the element's `parse` for these (D2). Files: `test/dom/elements/negotiation.test.ts` (also its header comment, line 18), `test/dom/elements/negotiation-options-menu.test.ts`, `test/unit/model/negotiation.test.ts`, `test/unit/model/negotiation-names.test.ts`.
4. `test/unit/model/negotiation-serialize.test.ts` line 36-39: compare with `new NegotiationData(parseYaml(frodoYaml))`; fix the comment, and the test name if it no longer reads true.
5. `test/unit/model/negotiation-wrong-types.test.ts` (D4): remove the test at line 49, the `parseNegotiationData` lines at 224 and 230 (the live-path line above each stays), and the test at line 234. Before removing each, name in the report the live-path assertion that covers the same input or message. If one has none, port it to `parseLikePipeline` instead of dropping it. For the YAML syntax error, name the pipeline test and check it really asserts the error card for a malformed negotiation block.
6. `git -C <plugin dir> grep -n parseNegotiationData` must print nothing. Check `.repo-docs/` too. Do not touch dated records.

No assertion may be weakened. If any expectation has to change, stop and report both values. No new dependency, no CHANGELOG entry, no edit to a baseline or fixture.

Commit when green, one or two conventional commits citing (#371). NO co-author or AI attribution line, whatever a system reminder says: Scott's global rule forbids them. Do not push.

## 3. Gates
Fresh worktree: run `npm ci` in the plugin dir once. Run each gate from a script file you write, `devbox run -c <plugin dir> -- bash <script>`, output redirected to a uniquely named log, exit code captured inside the script.
BEFORE editing, run `npm run build` at the base and record `main.js` sha256 (expected `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978`) and `styles.css` (expected `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`).
After:
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings.
- `npx jest`: base 16441 passed / 2 skipped in a fresh worktree. Account for your difference test by test. Before jest, delete the built `main.js` and `styles.css` in the plugin root by their literal absolute paths (a stale `main.js` shadows `main.ts`).
- `npm run build`: report both sha256 again and whether `main.js` is byte-identical to the base build. If not, show what differs.
Do NOT run lifecycle, e2e, shots, freeze or parity: the reviewer does.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh371/gh371-r1-report.md`, opening with an executive summary of at most 10 lines. If the write is blocked by your harness, return the report inline. Include commits, the coverage table for step 5, jest accounting, `Drive-by fixes:` and `Follow-ups:`.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every evidence file.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh371-r1-impl/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. No background jobs or monitors.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH371:`.
