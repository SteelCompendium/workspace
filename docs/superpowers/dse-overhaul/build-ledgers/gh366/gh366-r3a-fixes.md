# gh366 r3a: review fixes

## Executive summary
- DONE_WITH_CONCERNS. Head `93b00453` on `gh366` (3 `fixup!` commits on `ab87d7ce`). Base `e612bbf1`, origin/develop unchanged. Not pushed.
- B1, L2, L3, L5 and the second CHANGELOG entry done. Both owner holes closed and tested.
- tsc, tsc e2e clean; lint 0/1; lint:review 0/42; jest 16105 / 2 skipped; sync e2e 112/115, 0 failed, 3 known-bug.
- Probe rows losing user text: base 26, `ab87d7ce` 31, head 0 (of 48). Fuzz losses left: 4 of 1800.
- Concern: death BEFORE a move, then a hand rename of the old file onto the new path before any Sync, is still adopted.

## Commits
- `b1af7130` fixup of `ca9d4d31`: code and tests.
- `4f35ff91` fixup of `ab87d7ce`: docs and CHANGELOG.
- `93b00453` fixup of `ca9d4d31`: tests for mutants that survived.

No attribution lines.

## B1: what the code does now
- `keepMovedOnly()` is the one rule: the record keeps only paths in a `moved` set (keys of the manifest whose root is `plan.root`, plus this run's renames). Called at run start, before each mid-run `adopt()`, and in the `finally`.
- The backup phase is now inside the `try`, so a throw there is covered. `incomplete` stays `true` when a run throws before its first move (as before).
- `withdraw()` also persists at once for blocked, vanished source, backup failed, and a rename that threw. For process death.
- A rename that threw keeps its claim only if the source is gone AND a file is at the target.
- `pending` (new path to old path, current window). `reconcile` skips such a claim while the old file exists, and also DROPS it from the state (more than the prototype), so a later hand rename cannot revive it.
- `reconcile` adopts from the landing record only; no exact-path fallback when one exists.
- `reconcile(root, rekey, evenIfEmpty)`: a run with moves to make still writes a manifest when no claim is left, as before (e2e `SYNC-M12` expects it).
- `finally` merge: `recorded` holds every claim seen, including those dropped at the start, so none comes back.

## L2, L3, L5
- L2: a test for each row. L5: `shown` does not count a separator when the old root is `/`.
- L3: one sentence in `docs/migrating-to-7.md`.

## Tests
- Red on `ab87d7ce` (head's tests and fakes): 63 failed / 65 passed of 128 (`gh366-r3a-red.log`). Green on head: 128/128.
- No existing test expectation changed; the r1 "stopped run, resumed" test gained one assertion.
- Adoption kept: death right after move 0, 100, 199, 200 and 204 of 205; rename that throws after moving; stopped run then resumed.
- Mutation (`gh366-r3a-mutation.log`; the first block's `B1a b c d l n o` survivors are superseded by the second): all killed except `B1c` (no `keepMovedOnly` before mid-run adoption). It is equivalent: every entry before a window boundary is already moved or withdrawn. Kept, as the brief asks.
- r2's `M4b`/`M4c` (window vs move-time landing write) remain mutually redundant: the folder index does not change between the two.

## Fuzz (`zzFuzz.test.ts`, N=600 per mode, seeds 1-600, head's fakes for all three)
| Mode | Losing trials base / `ab87d7ce` / head | Claimed (user file in manifest) head |
|---|---|---|
| odd | 89 / 60 / 1 | 0 |
| plain | 122 / 76 / 2 | 0 |
| clean | 130 / 88 / 1 | 0 |

- All 4 remaining losses (odd 262, plain 174, plain 420, clean 385; `gh366-r3a-fuzz-losses.log`) are the accepted residual: the run dies after a move, the user edits or the fuzz edits the moved page, then Sync adopts and overwrites (or trashes) it.
- plain 174 and 420 do not lose on base, because base never adopted those pages at all (the ticket's bug).
- `threw`: 2 in odd (`File already exists`), same as `ab87d7ce`: a fuzz release that spells one folder two ways on a letter-case-blind disk.
- Probe (`zzProbe.test.ts`): 48/48 run; losing rows 26 / 31 / 0 (`gh366-r3a-probe-*.json`). Ticket row: 16 of 16 updated, one copy.

## Gates on `93b00453` (load 23-28)
| Gate | Result | Log |
|---|---|---|
| tsc, `tsc -p e2e` | clean | `gh366-r3a-tsc.log`, `-tsc-e2e.log` |
| lint | 0 errors, 1 warning | `gh366-r3a-lint.log` |
| lint:review | 0 errors, 42 warnings | `gh366-r3a-lintreview.log` |
| jest | 16105 passed, 2 skipped; 350 suites passed, 1 skipped | `gh366-r3a-jest.log` |
| e2e `--element=sync` | `112/115 ok, 0 failed, 3 known-bug, coverage: 63/564 pairs` | `gh366-r3a-e2e-sync.log` |
| `main.js` sha256 | `5fcde92e85f0103166fe478292558970679494cf8c2712c00a6dea1011ce3874` | `gh366-r3a-sha256.log` |
| `styles.css` sha256 | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (= baseline) | same |

## Concern (not closed, by reading; no test)
The process dies before a move. Before any Sync or migration run, the user renames the old file by hand to the new path and edits it. The old file is gone, so `pending` no longer protects it, and the Sync adopts and overwrites it. The design cannot tell this from a move that happened (content hashes are ruled out). It is not in the ledger's accepted residual. Running `reconcile` at plugin load would narrow it (renames made inside Obsidian after a restart), not close it; not done.

## Drive-by fixes:
None.

## Follow-ups:
- A run that throws during the move phase (not a stop) clears `incomplete`, so the offer is not owed although moves remain (pre-existing).

## Not verified
- Full e2e and lifecycle. Shots, freeze, parity.
- A real case-insensitive disk; mobile.
- Speed on a full tree was not re-measured (r2's `zzMore` speed probe not rerun).
- Real Obsidian behaviour when `renameFile` throws after moving: modelled in the fake only.
