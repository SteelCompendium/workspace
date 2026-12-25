# gh366 r7: tests, CHANGELOG sentence, rebase, final gates

## Executive summary
- DONE. Base `bc8497dd` (unchanged through the last gate). Final head `2a920d51`, two commits (`5cb91fca`, `2a920d51`). Not pushed, not tagged.
- Four tests added (6 cases), green on head, each red under its mutation. CHANGELOG sentence replaced. No product code changed.
- tsc, tsc e2e clean; lint 0/1; lint:review 0/42; jest 16202 passed / 2 skipped.
- Full e2e `1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
- Lifecycle 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 4/4. No red anywhere, no reruns (`G-S61` passed first time).
- `styles.css` sha256 equals the old baseline: #334's change to `styles-source.css` is comment text only.

## Commits
- `5cb91fca8b589767f40a6a34ca269a972dc06f53` fix + tests. tsc and tsc e2e run on it alone: clean.
- `2a920d51524e9822152e8f98c7ec93e4c7387c91` docs + CHANGELOG. Tree `4072fbce6c16a2f2ffa1c0cf300c645b3795f9c4`.
- Squash before the rebase: tree of `e9ad1ce5` (four commits) and of `0d16e5d5` (two) are both `16e081e70d7aeebb46eceac05a77b7c644c66d60`.
- Rebase: one conflict, `CHANGELOG.md` only; both sides kept, #366 above #334.
- `gh366-r7-range-diff.log`: commit (a) identical across the rebase; commit (b) differs only in CHANGELOG context (#334's entry). Against reviewed `5c132d86`: the tests and the one sentence.
- `package-lock.json` unchanged (no `npm ci`). `git diff origin/develop..gh366 -- styles-source.css` is empty. No attribution lines.

## Tests (`test/dom/framework/syncCompendiumFolderCase.test.ts`)
Mutations of `src/data/CompendiumMigration.ts`, run in a scratch clone on the pre-rebase tree (`dee9775b`); #334 does not touch that file or this test file. Log `gh366-r7-mutation.log`, script `gh366-r7-mutation.py`, green run `gh366-r7-green.log` (199/199).

| Line | Test | Mutation | Red |
|---|---|---|---|
| :910 | any old path of the page speaks against the claim | only the first old path checked | 1 of 199 |
| :817 | existing "back by the time of its move" test, now over both spellings | save removed | 2 (both spellings) |
| :817 | same | save only when a landing is noted | 1 (exact path) |
| :815 | death just before the late move, then a user note (both spellings) | no `pending` entry | 2 |
| :924 | dropped claim stays dropped, old page renamed by hand (both spellings) | not saved for older records | 2 |

## Gates on `2a920d51`
| Gate | Result | 1-min load before | Log |
|---|---|---|---|
| tsc | clean | 4.26 | `gh366-r7-tsc.log` |
| `tsc -p e2e` | clean | 3.93 | `gh366-r7-tsc-e2e.log` |
| lint | 0 errors, 1 warning | 3.93 | `gh366-r7-lint.log` |
| lint:review | 0 errors, 42 warnings | 3.90 | `gh366-r7-lintreview.log` |
| jest | 16202 passed, 2 skipped; 351 suites passed, 1 skipped | 4.59 | `gh366-r7-jest.log` |
| build | ok | 15.59 (not waited) | `gh366-r7-build.log` |
| full e2e | `1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; 111/111 spec files; `SYNC-M38` ok | 9.26 (29.80 at the end) | `gh366-r7-e2e-full.log` |
| lifecycle 1/7 | 21/21 | 14.84 (31.24 at the end) | `gh366-r7-lifecycle-part1.log` |
| lifecycle 2/7 | 16/16 | 3.78 | `-part2.log` |
| lifecycle 3/7 | 9/9 | 5.58 | `-part3.log` |
| lifecycle 4/7 | 4/4 | 2.74 | `-part4.log` |
| lifecycle 5/7 | 7/7 | 3.30 | `-part5.log` |
| lifecycle 6/7 | 4/4 | 1.25 | `-part6.log` |
| lifecycle 7/7 | 4/4 | 0.57 | `-part7.log` |

- jest: 16202 = 15997 at `bc8497dd` + 199 new before this round + 6 cases added now (16196 + 6).
- `main.js` sha256 `8c9f2dbe57a6ee9e0490cbeaf1abfe7d0600ee68853155f15a669e3b5085e465` (same after the last lifecycle build).
- `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`.
- Host lock: one acquisition for the e2e, one per lifecycle part. Part 1 got the lock at load 29.80; the script held it 300 s until load fell below 15.
- `origin/develop` checked before every gate and at the end: `bc8497dd` each time (`gh366-r7-driver.log`).
- Built `main.js` and `styles.css` removed from the plugin root; tree clean.

## Drive-by fixes:
None.

## Follow-ups:
None.

## Not verified
- Shots, freeze, parity (D10).
- A real case-insensitive disk; mobile.
- A real 7.0.7 plugin in Obsidian.
- The four new tests against the reviewer's `zzR6b.test.ts` probes (the probes were read, not rerun).
