# GH358 r1 report (implementer)

## Executive summary
- Status DONE. Branch `gh358`, HEAD `d4499ed6`, 9 commits on `bc8497dd` (origin/develop did not move). Not pushed.
- Every item in the brief (steps A to H) is done. No user-visible change found.
- At `d4499ed6`: tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42; jest 15980 passed / 2 skipped, 347 suites + 1 skipped (base 15997 / 2, 349 + 1); build ok.
- `main.js` 1444065 -> 1441527 bytes, sha256 `e91656d7...` -> `642f277c...`; `styles.css` sha256 unchanged `9209e985...`.
- D1: temporary recorded == old-parser check ran green (45 calls, 35 distinct cases) before deletion; 3 of 3 mutations turn recorded comparisons red.
- Not run (reviewer's): lifecycle, e2e, shots, freeze, parity.

## Commits
| sha | subject |
|---|---|
| `b53cda53` | test: compare initiative parsing with recorded results, not the old parser (A) |
| `a4953b4f` | test: build initiative models through the live parse path (B) |
| `b1319bca` | refactor: delete parseEncounterData (C) |
| `91a60303` | refactor: move extractFirstDsBlock, delete ReferenceResolver (D) |
| `22d82c43` | refactor: delete the static parseYaml methods and the old schema validator (E) |
| `af9c98e0` | refactor: delete registerElements and LivePreviewBlockHost (F) |
| `5a074727` | docs: fix comments (G) |
| `aee872a2` | docs: architecture doc (H) |
| `d4499ed6` | docs: drop a stale parser reference in the encounter builder comment |

## Files
Deleted: `src/utils/RegisterElements.ts`, `src/utils/ReferenceResolver.ts`, `src/utils/JsonSchemaValidator.ts`, `src/framework/host/LivePreviewBlockHost.ts`, `test/unit/utils/reference-resolver.test.ts`, `test/unit/utils/referenceResolverScc.test.ts`.

Added: `src/utils/firstDsBlock.ts`, `test/_initiativeLive.ts`, `test/_initiativeRecorded.ts`, `test/fixtures/initiative/recorded/{README.md,serialize.json,resolve-refs.json,default-keys.json,amount-adjust.json}`.

Lines (`bc8497dd..d4499ed6`): 70 files, +1886 / -1620. `src` +142 / -1063; `main.ts` +12 / -58; `test` +1725 / -482 (of which recorded fixtures +1396); `.repo-docs` +7 / -17.

## Suites that used parseEncounterData
- Comparing (now recorded data): `test/unit/model/initiative-serialize.test.ts`, `initiative-resolve-refs.test.ts`, `initiative-amount-adjust.test.ts` (the brief listed it as building; it compares in two tests), `test/dom/elements/initiative-default-keys.test.ts`.
- Building (now `parseLiveEncounter`): `test/dom/e2eCensus.test.ts`, `test/dom/views/minion-stamina-pool-modal.test.ts`, `minion-stamina-pool-modal-matrix.test.ts`, `test/unit/model/encounter-data.test.ts`.

Recorded data: 35 cases (serialize 10, resolve-refs 22 of which 16 errors, default-keys 1, amount-adjust 2). The generator was a scratch jest setup file wrapping the unmodified `parseEncounterData`, so the cases are exactly the calls the four suites made. It threw on NaN/Infinity, non-plain objects and undefined array elements; none occurred. Cases are looked up by source string; each lists its source tests (names refreshed after the renames, data untouched).

One property to know: the two SC-277 cases use the live serializer's output as their source, so a change in those bytes fails the lookup and needs a hand-written expectation.

## ReferenceResolver test mapping
RR = `reference-resolver.test.ts`, SCC = `referenceResolverScc.test.ts`; refs = `test/unit/framework/refs.test.ts`; prov = `test/unit/refs/sccRefProvider.test.ts`.

| old test | covered by |
|---|---|
| RR step 1 exact path | refs "resolves exact root paths (steps 1-2), beating a same-basename decoy elsewhere" |
| RR step 2 `.md` appended | same |
| RR step 3 compendium dir | refs "resolves under the compendium directory (steps 3-4)" |
| RR step 4 compendium `.md` | same |
| RR step 5 metadata cache | refs "resolves a bare name via findFile step 5 ..." |
| RR not found message | refs "missing file rejects naming the searched locations" |
| RR SC-643 empty setting (`""`) | refs "SC-643: an empty Destination folder (%j) ..." |
| RR SC-643 empty setting (`"   "`) | same (`"  "` row) |
| RR SC-643 vault-root setting | refs "SC-643: a vault-root Destination folder ..." (root-step assertion ported) |
| RR FIRST ds block only | refs "extracts the FIRST ds-* block only" |
| RR `~~~` fences | PORTED: refs "~~~ fences are matched too" |
| RR no ds block message | refs "file without a ds-* block rejects with the contract message" |
| RR `@` / `[[ ]]` / plain | refs "strips @ and [[ ]] wrappers ..." and the step 5 test |
| RR non-string passthrough | refs "non-string primitives pass through untouched" |
| SCC `scc.v1:` resolves | prov "resolve returns data + file + bare scc identity" |
| SCC bare `scc:` | PORTED: prov "bare scc: prefix resolves the same file" |
| SCC miss is actionable | prov "non-vault resolutions throw"; initiative-resolve-refs "SC-240 ... hero: unsynced scc.v1: code" asserts the Sync hint |
| SCC no block names frontmatter type | PORTED: prov "target file without a ds-* block names the file and its frontmatter type" |
| SCC `@path` and nested walk | refs "walks nested arrays and objects ..." and "@path resolves via the at-path provider" |

## Changed expectations
`encounter-data.test.ts` T-1 / T-2 on the live path: no expectation changed.

- `unit/model/stamina-bar.test.ts`: missing `max_stamina` no longer asserts `/^Invalid YAML format: /` (the deleted method's wrapper). Bad `style`: `/Schema validation failed/` -> `/^style: /` (the live `ValidationResult` line). Checks run through `prepareModel`. Added: the anchored block passes the schema.
- `unit/model/counter-wrong-block.test.ts`: `Counter.parseYaml(s)` -> `Counter.parse(parseYaml(s))`; the "message is plain" test goes through the element's `parse`. The test "a YAML text that does not parse keeps its own message" is removed (its subject was the wrapper). The live card is tested by `test/dom/elements/counter.test.ts` "malformed YAML renders the framework error card, not the legacy try/catch div" and `test/dom/framework/pipeline.test.ts` 'bad YAML syntax -> ONE error card, stage "parse"'.
- `initiative-resolve-refs.test.ts`, two `captain_of` tests: the check "old parser binds its own captain" -> "live bound captain's name equals the recorded model's bound captain's name".
- `initiative-serialize.test.ts` SC-277: the old parser was the second parser in a loop; now the live result `toEqual` the recorded one, with the same icon / duration checks. Renamed "survive both initiative parsers" -> "survive serialize and parse".
- Byte checks in `counter.test.ts` / `stamina-bar.test.ts`: `X.parse(parseYaml(yaml))`, the same computation as the deleted method on valid input.

## Jest accounting (15997 -> 15980, -17; per test from the two `--json` runs)
| change | tests |
|---|---|
| `reference-resolver.test.ts` removed | -14 |
| `referenceResolverScc.test.ts` removed | -5 |
| plugin-wiring `registerElements()` test removed | -1 |
| counter-wrong-block YAML wrapper test removed | -1 |
| refs `~~~` fences ported | +1 |
| sccRefProvider two tests ported | +2 |
| stamina-bar anchor-passes-schema | +1 |

All other add/remove pairs are renames (net 0). Suites 349 -> 347: the two resolver files.

## Mutation check (four comparing suites, 140 tests, each mutation reverted; tree clean after)
| mutation of the live parser | failed | red recorded comparisons |
|---|---|---|
| hero `has_taken_turn` default `false` -> `true` (`model.ts`) | 16 | quick-start, squad, SC-186, SC-277, ref fixture, `@`/`[[ ]]`, SC-393 |
| squad pool `+ 1` (`initMinionPool`) | 22 | squad, SC-277, ref fixture, SC-393 |
| hero `temp_stamina` fill dropped (`model.ts` parse) | 8 | quick-start, squad, SC-186, SC-277 |

## Notes
- `main.ts` `onload` no longer calls `initializeSchemas()`. That registry was read only by the deleted static `parseYaml` methods.
- The new bundle has 0 occurrences of "Invalid YAML format" and "Schema validation failed" (base 6 and 2).

## Drive-by fixes:
None.

## Follow-ups:
- `src/elements/initiative/view.ts` has comments with `(legacy :31 / :232 / :271 / :321)` line pointers into the older, long-deleted initiative processor. Not one of this ticket's deletions; left.
- `test/dom/elements/initiative.test.ts` `legacyBytes` builds from the live parse/serialize, so its name and header wording are loose. Left.
- The dse-verify skill's CURRENT numbers need the new jest counts and `main.js` size at landing (workspace repo, not mine to edit).

## Evidence (all under `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r1-impl/`)
`gates_final_r1a.log`, `gate_{tsc,lint,lintreview,jest,build}_r1a.log`, `gate_jest_r1a.json`, `base_jest_r1a.json`, `base_build_r1a.log`, `account_r1a.txt`, `mutation_summary_r1a.txt`, `rec_setup_r1a.js`, `rec_assemble_r1a.js`, `rec_calls_r1a.jsonl`, `stepa_tmpcheck_r1a.log`, `stepa_tmp_r1a.log`, `base_main_r1a.js`, `gate_main_r1a.js`.
