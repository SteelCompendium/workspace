# gh254 r5 - comments fold, rebase, landing gates, docs (implementer)

**Executive summary**
1. DONE_WITH_CONCERNS. Plugin head `202e6ff2` on develop `0cbf6d4a`; superproject branch on `origin/main` `389a6a50` (two commits). Not pushed.
2. All gates green at `202e6ff2`: tsc, lint 0/1, lint:review 0/42, jest 15771/2 skipped, parts ok, lifecycle 64/64, e2e 1026/1033, 0 failed, 564/564. No red, no re-run.
3. `main.js` and `styles.css` are byte-identical to a build of `0cbf6d4a`: shots, freeze and parity carry.
4. `origin/develop` moved twice during the round (7.0.4, then #332 with product code). Both rebased; the full gate chain was run again on the second.
5. G-S61 block unchanged by every rebase (463 lines, sha256 `15a5575f...`; range-diff `=` for the three test commits).
6. CONCERN: the dictated "60 to 301 ms" is wrong at the low end. The TSV has two 3-frame tears at 53 ms (copy 35 j1, copy 38 b). I wrote "53 to 301 ms ... for tears of 3 frames or more" everywhere.
7. Beyond the two named places, I also corrected the `#254` part of `.repo-docs/troubleshooting.md` and `.repo-docs/ci-cd.md`.

## Commits

Plugin (`draw-steel-elements`, branch `gh254-gs61`, on develop `0cbf6d4a`):
- `2eea94aa` recorder fix (was `dd4b8135`/`fffad471`)
- `c5a76da9` unsettled / wrapper-error fold (was `fb0b3ed5`/`4ecad2ad`)
- `78b7e224` review fold M1, N1, N2: comment lines only (0 changed non-comment lines)
- `202e6ff2` docs: README, troubleshooting, ci-cd, `plugin-ci.yml` comment (no job added)

Superproject (branch `gh254-gs61`): the docs commit, then the gitlink bump. Shas: end of this file (the ledger copy has none).

## Gates at `202e6ff2` on `0cbf6d4a`

| gate | result | load (1 min) |
|---|---|---|
| tsc (incl. e2e) | clean, rc 0 | 3.4 |
| lint | 0 errors, 1 warning | 3.4 |
| lint:review | 0 errors, 42 warnings | 3.3 |
| jest | 15771 passed, 2 skipped; 344 suites passed, 1 skipped (no shots cache) | 3 to 14 |
| `--check-parts` | 7 parts, 64 scenarios, each in exactly one part | 13.6 |
| part 1/7 | 21/21, 179 s | 13.6 -> 1.5 |
| part 2/7 | 16/16, 303 s | 1.5 -> 0.3 |
| part 3/7 | 9/9, 376 s | 0.3 -> 0.4 |
| part 4/7 | 4/4, 293 s; G-S61: 9 cells, 0 torn, 0 missed | 0.4 -> 0.3 |
| part 5/7 | 7/7, 376 s | 0.3 -> 0.7 |
| part 6/7 | 4/4, 289 s | 0.7 -> 0.7 |
| part 7/7 | 3/3, 200 s | 0.7 -> 0.4 |
| e2e | `1026/1033 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, 502 s | 0.4 -> 3.4 |

sha256 (head build = base build):

| file | build of `202e6ff2` | build of `0cbf6d4a` |
|---|---|---|
| `main.js` | `8e92066c3af2b029e49fdc15f33782d2c563f54d4b982a3bedab71a20448b21c` | same |
| `styles.css` | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` | same |

## Earlier gate passes (superseded heads, all green)

- `cdd5c980` on `13b7cb06`: tsc, lint 0/1, lint:review 0/42, jest 15763/2; lifecycle 64/64 (182/305/375/290/372/289/201 s; load at part start 6.2, 4.4, 2.5, 0.7, 1.8, 2.3, 1.0); e2e 1026/1033, 0 failed, 564/564 (573 s). Builds identical to `13b7cb06`: `main.js` `f74031350e3f2929eace42e2aac92a75a00f031597520ce6f24c444f544c131e`, `styles.css` `fd31a86630fa38d6329d10a5855d65ef0e0b4b86f081da8f3f9f132303cc4a83`.
- `ca539647` on `16d204f3` (7.0.4): static gates the same, part 4 4/4 (293 s); builds identical to `16d204f3` (same two hashes as above).

## Docs touched

Plugin: `visual-harness/obsidian-lifecycle.mjs` (comments), `visual-harness/README.md`, `.repo-docs/troubleshooting.md`, `.repo-docs/ci-cd.md`, `.github/workflows/plugin-ci.yml` (one comment). `CONTRIBUTING.md` and `AGENTS.md` do not name #254 or G-S61.

Superproject:
- `.claude/skills/dse-verify/SKILL.md`: flaky count (one remains, #331); G-S61 bullet (fail rules, torn read cause, outcome line); standing probe controls (new patch, T, T0, W0-W4, residual); CI bullet (#254 fixed, proof); new CURRENT, the `0cbf6d4a` one marked PREVIOUS.
- `docs/handoffs/HANDOFF.md`: new #254 entry; the #323 "neither proven" sentence.
- `docs/superpowers/dse-overhaul/build-ledgers/gh254-gs61-torn-read/`: decisions, common brief, briefs r1a-r5, reports r1a, r1b, r3, r5, probe patch, r1b tool scripts and `sum.py`, r3 parser, TSV, summary, workflow diff, the eleven r3 control logs, and `gh254-r4-{sim.mjs,sim.log,raw.py,nth.mjs}`.
- Dropped from the ledger copy: `gh254-r3-runner-logs.tar.gz`, `gh254-r3-probe-jobs.json`, all `gh254-r1b-*.log`, the five `gh254-r3-gate-*.log`. No r2 or r4 report file exists.
- No CHANGELOG entry.

## Residual

A single write stall over 1000 ms still fails G-S61 by the catch-up cap.

## Drive-by fixes

None outside the task's own files and subject (the two extra `.repo-docs` places are listed above).

## Follow-ups (left alone)

- `.github/workflows/plugin-ci.yml` comment still lists G-S115 and G-S83 among the four flaky scenarios with no "fixed" note; only the #254 part was mine.
- (owner: replaced by `gh254-r4-nth.diff`) `gh254-r4-nth.mjs` is a 780 KB copy of the harness. It was asked for; drop it at landing if not wanted.
- The standing probe controls point at the SC-557 proposal §3 for how to run them; no single script runs the set.
- The wrapper-error failure text has no standing control.
