# SC-415 implementer report (data-sdk-npm)

## Executive summary
- DONE. Commit `940f281798bc153499b991adada99865421ff735` on `sc415-sdk-organization` (base 058e8fc = origin/v3 after fetch). Not pushed; superproject pointer not committed.
- Reader now knows all nine organizations (added Champion, Companion, Retainer).
- Tests: 428 -> 448 (16 suites both). Build and test exit 0. Before the reader fix: 6 failed / 442 passed.
- Corpus (527 statblocks): organization/role mismatches 40 -> 0, warnings 22 -> 0.
- Writer output identical at base and at the commit (whole corpus and all 27 dto-json fixtures).
- Follow-up found: other fields are still lost on the sc-md round trip (`|` in stamina, empty `ev`).

## Changes
- `src/io/markdown/MarkdownStatblockReader.ts`: the local `organizations` set became a module-level `ORGANIZATIONS` constant with a short comment, plus CHAMPION, COMPANION, RETAINER.
- `src/__tests__/io/markdown/MarkdownStatblockReader.test.ts`: write -> read round trip for nine organizations, each with role `Harrier` and role `""` (18 cases), plus organization `""` with a role (1); each asserts organization, role, and no `console.warn`. One test that two non-organization tokens still warn. The companion round-trip test now uses `organization: "Companion"`.
- `CHANGELOG.md`: one bullet under `## Unreleased`.
- Unchanged: `MarkdownStatblockWriter.ts`, `src/schema`, `package.json` (empty `git diff 058e8fc HEAD` for them).

## Gates
| Run | npm run build | npm test | Suites | Tests |
|---|---|---|---|---|
| Baseline 058e8fc (after `npm install`) | 0 | 0 | 16/16 | 428 passed |
| New tests, reader unfixed | n/a | 1 | 1 failed, 15 passed | 6 failed, 442 passed (448) |
| Commit 940f281 | 0 | 0 | 16/16 | 448 passed |

The 6 red failures were exactly Champion, Companion, Retainer x (with role, without role).

## Corpus probe
Source: `workspace/data/data-unified/en/unified/json`, data-unified HEAD 9638b880c (2026-12-12).
Path: DTO -> Statblock -> sc-md -> Statblock.
Census: `""` 8, Champion 4, Companion 14, Elite 101, Horde 76, Leader 30, Minion 182, Platoon 68, Retainer 22, Solo 22.

| | before (058e8fc dist) | after (940f281 dist) |
|---|---|---|
| records | 527 | 527 |
| errors | 0 | 0 |
| organization/role mismatches | 40 (Champion 4, Companion 14, Retainer 22) | 0 |
| console.warn calls | 22 | 0 |

## Writer hashes (identical before and after)
- Whole corpus: `70b64892f4c41e36dc69a39cf56fa692f11c62f491036576a41e1c76a1fa6e31`
- All 27 dto-json fixtures: `1f620080fb7bfbe71d38aa6f629dfe2331e36ba024b9e91b8c1018cc776793ab`
- Per-fixture hashes also match (listed in both probe outputs).

## Commit message note
`.repo-docs/conventions.md` says no conventional prefixes, but recent history on `v3` uses them (`fix(schema):`, `feat(sc-md):`). I followed recent history. No attribution trailer.

## Drive-by fixes:
- None.

## Follow-ups:
Measured with `sc415-other-fields.js` on the fixed build, over the same 527 records. None is changed here; this change leaves the writer's output as it was.
- `|` is not escaped in sc-md table cells. 46 records have a `|` in `stamina` (example: `monster/minion/summoner/demon/statblock/archer-spittlich.json`, `"5 | 5"`). All 46 lose `stamina` and `free_strike` on the round trip; the 18 with two pipes also lose `stability`. Not checked: whether steel-etl's published markdown has the same shape, or how other consumers read it.
- Empty `ev` does not survive: 85 records have `ev: ""`, the writer emits `EV ` and the reader returns no `ev` key.
- No other difference in name, level, keywords, speed, movement, size, immunities, weaknesses, skills, with_captain, melee/ranged distance or characteristics. `features` and `metadata` were not compared.

## Artifacts (scratch, not committed)
All in `/tmp/claude-1000/s/281410877227/scratchpad/sc415-impl/`:
- Probe: `sc415-corpus-probe.js`; outputs `probe-before.txt`, `probe-after.txt`
- Side checks: `sc415-other-fields.js` -> `other-fields.txt`; `sc415-pipe-count.sh` -> `pipe-count.txt`
- Logs: `baseline-test.log`, `baseline-build.log`, `baseline-exit-codes.txt`, `red-test.log`, `red-exit.txt`, `final-test.log`, `final-build.log`, `final-exit-codes.txt`
- Base build used for "before": `dist-base/`
