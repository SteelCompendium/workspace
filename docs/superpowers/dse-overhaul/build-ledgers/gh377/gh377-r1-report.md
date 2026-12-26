# GH377 r1 report (implementer)

## Executive summary
- Status: DONE. Head `b184eab012c250df96648f54eb51072735fa534c` on branch `gh377`, two commits on `53d5ae53`, not pushed.
- Fix: `readAs` (montage `model.ts`) gives the key's default for any non-finite number, all six number keys.
- jest 16513 passed / 2 skipped (base 16450 / 2; +63, all new). tsc clean, lint 0/1, lint:review 0/42.
- e2e `wrong-values.e2e.ts` at head: 13/13 ok (MONT-W13 included).
- Base `model.ts` in real Obsidian: froze. MONT-W13 timed out, renderer RSS reached about 10.7 GB, killed at 150 s.
- Set limits window cannot produce a non-finite number; unchanged.
- One addition beyond the brief: a slot cap in `test/dom/e2eCensus.test.ts`, which also draws the new vault note.

## Commits
- `72fdd797` fix(montage): a limit or tally that is not finite reads as 0 (#377): model.ts, jest tests, e2e scenario, vault note, e2e README row
- `b184eab0` docs(montage): a limit typed .inf means no limit (#377): docs/gm-trackers.md, CHANGELOG.md

`git fetch` + `rebase origin/develop`: develop had not moved (`53d5ae53`). Commit messages carry no attribution line.

## Red on base
- The two montage wrong-types files, new tests with the base `model.ts`: **25 failed**, 363 passed, 388 total. Green with the fix: 388 passed.
  - 16 model "reads as 0" cells (.inf, -.inf, .nan, 1e999 x four keys), 1 model tally-becomes-1.
  - 5 drawn-card cases (the three with `.inf` hit the 2000-slot cap and show an error card; `-.inf` shows "0 from Total Success", `.nan` "NaN from Total Success").
  - 3 note cases (keeps `.inf` through a write, Set limits save, tally).
  - Green on base by design: the quoted `".inf"` / `"Infinity"` cells, written-back-as-typed, Set limits model case, unchanged values.
- e2eCensus `-t "SC-438 census"` with the base `model.ts`: 2 failed, 36 passed (115 skipped); both on the slot cap. With the fix: 38 passed.

## Real Obsidian on the base (pinned 1.14.4, only `model.ts` reverted, `--only=MONT-W13`, `timeout -k 10 150`)
- MONT-W13 failed with `Timeout after 44997ms`. No crash and no error card seen.
- Renderer RSS: 0.45 GB at the first sample, 5.5 GB after 16 s more, then about 10.0 to 10.7 GB (max `rss_kb` 10698628) until the kill. CPU (ps %cpu) rose to 301.
- The runner could not take a screenshot; `BASE_RC=124` (killed by `timeout`).
- Precaution I added: the run was in its own `systemd-run --user --scope` with `MemoryMax=12G MemorySwapMax=0`. The cgroup peaked about 11.2e9 bytes, under the cap.
- Leftovers: none (the scope was gone; a `/proc` scan found no Obsidian, chromedriver or Xvfb of this run). Nothing needed killing. `model.ts` restored.
- Only `success_limit: .inf` was run in real Obsidian. `failure_limit: .inf` goes through the same loop and was shown in jsdom.

## Gates at `b184eab0`
| Gate | Result |
|---|---|
| `npm run tsc` | clean |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npx jest` | 352 suites passed, 1 skipped; 16513 tests passed, 2 skipped, 3 snapshots |
| `npm run build` main.js | `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` (changed) |
| `npm run build` styles.css | `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (same as base) |
| e2e `--only=MONT-W01..W13` (that one spec) | 13/13 ok, 0 failed; no leftover processes |

Not run (reviewer's): full e2e, lifecycle, shots, freeze, parity.

## Jest accounting (+63)
- `test/unit/model/montage-wrong-types.test.ts` +54: 24 reads-as-0, 12 written back, 1 Set limits, 1 tally, 16 unchanged.
- `test/dom/elements/montage-wrong-types.test.ts` +8: 5 drawn cards, 3 note cases.
- `test/dom/e2eCensus.test.ts` +1: its per-vault-note `test.each` picked up `inf-limit.md`.
- No existing assertion changed.

## Task 2: can a control put a non-finite number into the model?
No, so nothing changed.
- Set limits saves `savedLimit(Number(input.value) || 0)` from `type="number"` inputs. The browser empties a value that is not a finite double.
- Probe (Playwright Chromium 149, typed and assigned; jsdom assigned): `1e999`, `-1e999`, `Infinity`, `NaN`, `.inf`, 400 nines all give `value === ""`, saved as 0. `1e308` is kept (finite).
- The other writers (tally delta, Add a round, End round, Back, Reset) start from parsed values, now always finite, and add or set small numbers.
- The authoring form writes YAML and goes through `def.parse` (`FormModal.ts:337`), so `readAs` covers it.

## Drive-by fixes:
None.

## Follow-ups:
- A typed `1e999` is written back as `.inf` on the next write, not as `1e999` (the YAML parser has already made it Infinity). Base does the same, for `rounds` too.
- A huge finite limit (`1e9`) still draws that many slots (D4, left alone).
- Loops with the same shape, NOT checked for whether a typed `.inf` reaches them: `src/framework/kit/RecoveriesStrip.ts:145` (`opts.max`), `src/framework/kit/track.ts:92` (`max`), `src/views/MinionStaminaPoolModal.ts:144` (`creature.amount`).

## Evidence
Scratch folder `/tmp/claude-1000/s/281410877227/scratchpad/gh377-r1-impl/`:
- `jest-red-on-base-53d5ae53.log`, `jest-two-green.log`
- `jest-census-red-on-base-model.log`, `jest-census-green.log`
- `jest-full-b184eab0.log`, `build-b184eab0.log`
- `gates-static-final.log`, `tsc-final.log`, `lint-final.log`, `lint-review-final.log`
- `e2e-base-model-reverted.log`, `e2e-base-mem.log`, `e2e-head-b184eab0.log`
- `probe-number-input.js`, `probe-number-input.log`

Base-run bundle: `/home/scott/code/steelCompendium/worktrees/gh377/draw-steel-elements/e2e/.out/20261226-045826-0ed9/MONT-W13/error.txt` (gitignored; only the newest 12 runs are kept). The base e2e ran on an earlier head with the same `model.ts`, spec and vault note as `72fdd797`.
