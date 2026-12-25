# GH358 r2 review (independent reviewer, head `d4499ed6`, base `bc8497dd`)

## Executive summary
- Verdict: PASS on code review. No blocking finding; take the LOWs and both follow-ups in the fix round. Not a landing verdict: the battery was stopped by the owner because develop moved to `2a920d51`.
- Gates run on `d4499ed6`: tsc, lint, lint:review, jest, build, shots, freeze, parity all as expected; lifecycle parts 1-4 50/50. NOT run: lifecycle parts 5 (stopped), 6, 7, and e2e.
- Findings: CRITICAL 0, HIGH 0, MEDIUM 0, LOW 3, NIT 3.
- Recorded results: 35 of 35 equal to my own run of the unmodified base parser (model, key order, bytes, messages).
- Mutants: 50 on both trees, none lost by the branch in a way a user can reach (one test-only difference, M49, explained below).
- Bundle: no behaviour difference. Both follow-up rulings: exact lines in "Follow-up rulings".

## Findings

### LOW-1: a comment still says there are two parsers
`test/dom/views/minion-stamina-pool-modal-matrix.test.ts:1148`: "(both parsers turn every plain-text condition into a fresh `{ key }` object)". There is one parser since `b1319bca`. The r1 grep looked for symbol names, so it missed this.
Failure scenario: a reader looks for the second parser. Fix: "(the parser turns every plain-text condition into a fresh `{ key }` object)".
Same kind, a test title: `test/unit/model/initiative-resolve-refs.test.ts:903` "both paths accept ... and both still reject ...". Its body only checks the "missing" half, against the recorded message. Fix: "a hero that is simply missing a maximum is still rejected, with the recorded message". The title is also stored in `test/fixtures/initiative/recorded/resolve-refs.json:590`, so change both.

### LOW-2: the fixture README says `bytes` is the key order check, but no test checks key order
`test/fixtures/initiative/recorded/README.md:12-13`. `bytes` is only used as an INPUT (`serialize(parse(L)) === L`), which keeps any order. Nothing compares the order of the keys the live parser fills in with the recorded order.
Failure scenario: mutant M22 (hero `temp_stamina` filled before `current_stamina` in `model.ts` `parse`) passes every suite, on the branch AND on the base. So this is not a lost check, only a false claim.
Fix, either: (a) reword the README; or (b) make it true: in `expectRecorded` (`initiative-serialize.test.ts`) add `expect(stringifyYaml(model).trim()).toBe(recordedWriterBytes(source))`. I ran (b) for the 13 ref-free cases: 12 equal; the SC-186 case differs on purpose (SC-592 keeps the author's key order `duration, effect`), so it needs an exception.

### LOW-3: `initiative.test.ts:2566` compares an expression with itself
`expect(serialize(model)).toBe(legacyBytes(squad))`, where `model = parse(parseYaml(squad), squad)` and `legacyBytes(squad)` is `serialize(parse(parseYaml(squad), squad))`. It cannot fail. It was already so on the base. It matters now because the rename (r1 FU2) touches this line.
Fix with the rename: `expect(parseYaml(serialize(model))).toEqual(parseYaml(squad))`.

### NIT-1: `src/drawSteelAdmonition/EncounterData.ts:393`
"the phase-3 pool pass of model.ts and resolveRefs.ts": only resolveRefs.ts has phases. Fix: "(model.ts `parse` and the phase-3 pool pass of resolveRefs.ts)".

### NIT-2: `test/unit/model/stamina-bar.test.ts:76` "a block carrying the sidebar anchor passes the schema"
On the live path the schema never sees the anchor: `dataForSchemaValidation` (`src/framework/pipeline.ts:181`) removes it first. With a schema that refuses unknown keys (M49) the test stays green; the base test went red because the deleted validator did not remove the anchor. A user sees no difference. Fix: title "a block carrying the sidebar anchor is accepted and keeps it".

### NIT-3: leftover of the same kind outside the issue's list
`parseNegotiationData` (`src/model/NegotiationData.ts:531`) is an exported old parser that only tests call (`negotiation-serialize`, `negotiation-names`, `negotiation-wrong-types`, `test/dom/elements/negotiation.test.ts`). The issue does not name it and D4 does not cover it. Not a defect of this change; owner's call whether to file it.

## Follow-up rulings (both "fold": agreed)

**FU1, line pointers into the deleted `initiativeProcessor.ts`** (deleted by `53a40065`). Four, all in `src/elements/initiative/view.ts`; drop the pointer and keep the sentence:
| line | now | change to |
|---|---|---|
| 164 | `/** Same construction site as the legacy processor's constructor (:31). */` | delete the comment (it says nothing else) |
| 1952 | `Determine the selected creature instance (legacy :232 — verbatim, but the creature INDEX is tracked ...)` (runs to 1953) | `Determine the selected creature instance. The creature INDEX is tracked so the detail row knows its data-instance-key.` |
| 1997 | `... no need for a grid (:271).` | drop `(:271)` |
| 2087 | `Double-click: edit STAMINA (legacy :321).` | drop `(legacy :321)` |

The only other pointer into a deleted file in `src`, `main.ts`, `test`, `e2e`: `test/dom/mocks/dom-setup.test.ts:51`, title "global createEl exists (CounterView.ts:107 uses it bare)". `CounterView.ts` is gone. Fix: "global createEl exists". Not of this kind, leave: `montage/GuideView.ts:66` (rulebook line), pointers into `mock6.js`, the site's CSS/JS, and live files.

**FU2, `legacyBytes` in `test/dom/elements/initiative.test.ts`**: rename to `expectedBytes`. Definition line 52; 19 calls: 539, 560, 587, 612, 640, 674, 701, 768, 797, 817, 896, 922, 961, 996, 1298, 1391, 1891, 1938, 2566. Wording that is wrong with it:
- 10-14 header: says the legacy writer wrote `stringifyYaml(<whole model>)`, "so expected bytes are always `serialize(...)`". Those have differed since SC-485. Say: expected bytes are the live `serialize` of a fresh parse plus the same mutation; `initiative-serialize.test.ts` compares parse and serialize with the recorded results.
- 50-51 doc comment ("The exact bytes the LEGACY writer would put back"): "The bytes `serialize` gives for this (ref-free) source after `mutate`."
- 521 title "byte-compatible with the legacy writer", 1247 title "body = legacy writer bytes", 992-994 comment "exactly what legacy wrote (...)": same correction.
- 2566: see LOW-3.

Do NOT rename `legacyBytes` in `test/dom/elements/negotiation.test.ts:56`: it works the legacy bytes out itself, without the live `serialize`, so the name is right. The same holds for `legacyWriterBytes` in `negotiation-serialize.test.ts:31` and the `legacy` constants in `counter.test.ts` / `stamina-bar.test.ts`.

## Probes

**1. Recorded results.** Own script, own copy of the vault notes, unmodified `parseEncounterData` in a `git archive` copy of `bc8497dd`: 35 of 35 cases equal on `JSON.stringify` (so key order too), `toEqual`, writer bytes, and error message. No NaN, infinity, non-plain object or undefined array element. Every test name stored in the four files exists on the branch (0 missing). Log `p1_recorded.log`.

**2. Mutants.** 50 mutants, the same text change in both trees. M01-M04 on the full affected set (2713 / 2696 tests), the rest on the faster set (1763 / 1747: `test/unit/model`, refs, validation, SCC provider, resolver, default-keys, counter, stamina-bar, skills). The four survivors and M49 were repeated on the full affected set.
- Killed by both: 46 (M45 only on the full set). In 12 of them the branch has more red tests, for example a pool without `* amount` (M03): 63 on the base, 146 on the branch, because the builder suites now use the live parser. Two have one fewer red test and are still red: M39 (3 to 2) and M43 (2 to 1).
- Survive on both (gaps older than this change): M22 (fill order, LOW-2), M25 (a statblock image replaces a creature's own image), M26 (a statblock name replaces a creature's own name).
- Base red, branch green: M49 only, not reachable by a user (NIT-2).
Results: `mut_results.txt`, `mut_results_fast.txt`; list: `muts.json`.

**3. Coverage.** Mapping table checked row by row against both versions of the tests: all 19 rows correct. Backed by mutants: steps 1 to 5 of the file lookup dropped one at a time (M32-M36), `~~~` fences (M37), frontmatter type hint (M38), first block only (M39), bare `scc:` (M40): each red on the branch. Schema refusals: required (M41), non-integer (M42), `style` enum (M43, M44), `collapsible` type (M48), counter wrong block (M46, M47): each red. Malformed YAML card: `counter.test.ts:502` and `pipeline.test.ts:828`. Skills never had a `parseYaml` test; its live refusal is `skills.test.ts:510`.

**4. Behaviour.** Compared with comments removed (TypeScript printer): 16 changed source files are comment-only; in the others the only added code is the import from `@utils/firstDsBlock`, everything else is removal. `extractFirstDsBlock` is identical to the base. Unminified bundles with numbered identifiers normalised: the only added code is `SccResolver`, moved to another place in the bundle because the module that imported it first is deleted; its text is identical and it runs nothing at load. My rebuild gives both expected `main.js` sums. Enable, disable, enable on one instance and then on a new one: no `console.error`, no `console.warn`, no Notice; `collapsible` / `collapse_default` accepted and type-checked for stamina bar and skills through the plugin's own validator each time.

**5. Comments and docs.** Every changed comment read against the code; wrong ones are LOW-1, LOW-2, NIT-1. `.repo-docs/architecture.md`: all changed lines true. No deleted name is described as existing in main.ts, src, test, e2e, visual-harness, `.repo-docs` (decisions excluded), CONTRIBUTING, AGENTS, README.

**6. Scope.** Inside D1-D7. No baseline, snapshot, freeze, CHANGELOG or package file touched. 9 commit messages, no AI attribution.

## Gates (branch head `d4499ed6`, worktree build)
| gate | result | expected |
|---|---|---|
| tsc (with `-p e2e`) | clean, rc 0 | clean |
| lint | 0 errors / 1 warning | 0 / 1 |
| lint:review | 0 errors / 42 warnings | 0 / at most 42 |
| jest, no shots cache | 15980 passed / 2 skipped, 347 suites + 1 skipped | 15980 / 2, 347 + 1 |
| build | `main.js` `642f277c41d78e26d0233c77dba1113e170546b8f094c9f65272f75783d91bbb`, 1441527 bytes; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` | same |
| shots, strict | 656 PNGs, `shots strict: OK (0 skipped gates ...)` (second run, see below) | 656 strict OK |
| freeze | `freeze OK (320/320 ...)`, no baseline change | 320/320 |
| parity (after shots) | 0 gaps / 0 undeclared / 24 declared | 0 / 0 / 24 |
| lifecycle | parts 1-4: 21/21, 16/16, 9/9, 4/4 (50/50, 0 failed). Part 5 stopped by request after 1 scenario (G-S59 ok). Parts 6, 7 not run. G-S61 has no result | 65/65 |
| e2e | NOT RUN | 1038/1045, 7 known-bug, 564/564 |

- Jest accounting from my own runs of both trees: -17, per file exactly as in the r1 table. My base copy reads 15995 passed / 4 skipped, not 15997 / 2: same 15999 tests; the 2 extra skips are the token-map tests, which need a workspace file that is not next to my copy.
- Shots, first run: exit 1 on `HOST COPY DRIFTED`, because the Obsidian installed on this machine is 1.16.2. This is the known machine problem in dse-verify (#332), not the branch. Second run used the documented private HOME with the 1.15.1 asar: OK.
- Stop: my processes ended by PID (cwd checked), none left in the worktree, shared lock free. Tree clean on `d4499ed6`. I removed the built `main.js`, `styles.css` and `visual-harness/dist`, so the next jest run is a "no shots cache" run again.

## Logs
All in `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r2-review/`: `gate_{tsc,lint,lintreview,jest,build,shots,freeze,parity,lc1,lc2,lc3,lc4,lc5}.log`, `gate_shots_run1_asar1162.log`, `gate_freeze_run1.log`, `gate_jest.json`, `base_jest.json`, `base_jest.log`, `sums.txt`, `p1_recorded.log`, `muts.json`, `mut_results.txt`, `mut_results_fast.txt`, `bytes.log`, `names_out.txt`, `bundle/strip.log`, `bundle/norm.diff`, `bundle/rt.log`, `bundle/build_base.log`, `bundle/build_branch.log`.
