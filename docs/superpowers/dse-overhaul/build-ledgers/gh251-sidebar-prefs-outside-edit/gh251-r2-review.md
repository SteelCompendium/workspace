# gh251 r2 review of `4b91cae2` (base `76b5d63a`)

**Verdict: FIX** (one MEDIUM behaviour bug, one LOW test gap; both small).
- **F1 (MEDIUM):** with a montage or initiative window open, an outside `collapsed:` edit does not fold the pinned card; the card then folds later, at an unrelated moment. Confirmed in real Obsidian. A working patch is attached.
- **F2 (LOW):** 4 of 20 mutants survive every sidebar, prefs, print and chrome jest test. All 4 are real bugs; three proposed tests kill them.
- **`printMedia.ts`: keep.** Needed for the print race, inert on the Reading-view and Live Preview paths.
- D1, D2, D3 and D4 hold in randomized sweeps everywhere except F1. No data loss, double write or cross-talk found.
- All gates re-run on this commit and green, lifecycle 65/65 included. r1's logs match my own build's `main.js` hash.
- Branch untouched: HEAD `4b91cae2`, `git status` clean.

Paths below: `$B` = `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r2-opus-review`.

## Findings

### F1 (MEDIUM): montage and initiative ignore a collapse-key edit while their own window is open, then fold late

**Where.** `src/elements/montage/view.ts:201` and `src/elements/initiative/view.ts:293` return early from `update()` when the serialized model is unchanged. A `collapsed:` / `collapsible:` edit never changes the model. `src/framework/pipeline.ts:856` has already dropped `chromeHandle` by then, and `src/framework/sidebar/SidebarPanel.ts:351` assumes the refresh always rebuilds the chrome.

**Scenario, real Obsidian 1.14.4** (`$B/logs/real-probe-1.jsonl`, `$B/logs/real-probe-2-unpatched.jsonl`):

| Step | Montage, Log window open | Initiative, condition window open |
|---|---|---|
| Outside `collapsed: true` | card in the note folds, pinned card stays open | same |
| Next step | the user's own Log is saved, and the pinned card folds on that save | window closed: still open; then an unrelated outside edit (`malice` 3 -> 4) folds it |

This breaks D2 (the fold is not resolved on the edit) and D3 (an edit to another line moves the fold). `collapsible: false` has the same fault: the Collapse control stays. `prefs:` attributes do update, and no data is lost: the Log was written and the `collapsed:` line kept.

**Fix.** `$B/gh251-r2-f1-fix.patch` (`pipeline.ts`, `SidebarPanel.ts`). `applyReservedKeys` returns a finisher; the panel calls it after `refreshFromOutside`, and it rebuilds the chrome only if the keys changed and nothing rebuilt it. The window stays open and still writes.

Checked with the patch: `tsc --noEmit` clean; 22 jest suites / 499 tests green (sidebar and chrome suites plus my sweeps); in real Obsidian both cards fold at once, stay folded, and `SIDE-OE13..16` pass (`$B/logs/real-probe-fixed.jsonl`). Not run with the patch: full jest, full e2e, lifecycle.

Do not rebuild the chrome inside `applyReservedKeys` instead. By reading, not measured: folding hides the body before `update()` records focus, and a view still mounting may have no anchor yet.

Add RX1 (below), and an e2e case for the montage window.

### F2 (LOW): four mutants survive, each a real bug

Location: `test/dom/framework/sidebarReservedKeys.test.ts`. Tests to add: `$B/gh251-r2-proposed-tests.test.ts` (RX1..RX4, same harness as the RK file). On `4b91cae2` RX1 fails (that is F1) and RX2..RX4 pass; with the F1 patch all 4 pass.

| Mutant | What breaks | Why it survives today | Killed by |
|---|---|---|---|
| M5: keys and serializer applied before the pending save settles | a press is written with `prefs:` / `collapsed:` lines the user has already reverted | RK13's write is refused, so its serializer output never lands | RX2 |
| M8: pins owned as a view child | the override is lost on the next global change, on cards using the default `update()` | the pin tests use `ds-statblock`, whose `onUpdate` does not unload them | RX3 |
| M9: pins not unloaded with the view | subscriptions outlive a closed panel | nothing counts subscribers | RX4 |
| M18: refreshed pins never loaded | old pins cannot be unloaded; a stale value returns after change-then-remove, and pins pile up | RK04 changes twice but never removes afterwards | RX4 |

### Notes, no change requested

- **N1:** reader folds the card; outside `collapsible: false` is added; "Collapsible by default" is switched off; the line is removed; the preference is switched on. By reading, the card then folds from the remembered toggle. That follows the ruling that the saved fold is not cleared.
- **N2:** the sentence at `.repo-docs/integration.md:236` ("if one changed, the fold is resolved again") is untrue until F1 is fixed.

## `src/framework/printMedia.ts`: KEEP

**Needed.**
- With the restamp bypassed (M7), RK06 goes red. A refresh that removes a `printPreview` override during a print strips the print scheme, and `afterprint` then restores the stale value.
- With the print medium held in real Obsidian and the override removed from outside: `on` before, `on` after the refresh, `off` once print ended, the same as the card in the note.
- The benefit is narrow. A real `printToPDF` lasted about 30 ms, and an edit started at `beforeprint` landed after `afterprint`. The sidebar is not on paper at all (0 client rects), so what it protects is the on-screen state afterwards.

**Safe on the note paths.**
- The listeners and the enter / leave code are unchanged. The returned function runs only from the reserved-keys callback, whose one caller is `SidebarPanel.ts:349`.
- Base against head render dump: all 22 elements that ship an `example.yaml`, reading and live-preview modes, 4 key headers, print events, 7 preference flips, `update()`, writes, unload, subscriber counts. Byte-identical, 30,081,393 bytes each (`$B/logs/dump-base.txt`, `$B/logs/dump-head.txt`). jsdom with a stubbed host.

## Focus when an outside `collapsed: true` folds the card

Focus goes to `<body>`. The card in the note does the same.

- Measured from the counter input, the + button and the Collapse button, pinned and in the note: `<body>` in all 6 cases.
- An outside value edit, with no fold, also ends on `<body>` in all 6. The fold adds nothing new here.
- Stamina window opened from a focused bar, then `collapsed: true`: the window closes and focus ends on `<body>`, pinned and in the note. The pinned card shows the one Notice.

## Probe results

1. **D1 sweep** (8 seeds x up to 60 steps; statblock and counter; all 13 per-block prefs; malformed maps; global changes): `data-dse-*` equal to a fresh draw after every step. Subscribers 47 at mount, 47 after 100 refreshes, 1 after closing (the baseline).
2. **D2-D4 sweep** (12 seeds x up to 150 steps; counter, stamina, statblock; toggles, both collapse preferences, unreadable values): matched an independent model of the rules at every step. One panel always, never folded without its bar. No window was open in this sweep; F1 came from a separate probe.
3. **Every element kind** (22, including hero, negotiation, party, `ds-scc`): attributes equal to a fresh draw. Two test failures are my over-strict asserts, not bugs: `ds-encounter` writes its own `_computed`, and `ds-roll` has no chrome so `collapsible: false` remounts it.
4. **Save races:** pending press then a revert, three quick edits, block deleted while the refresh waits, broken YAML then recovery. No line lost or doubled; text above and below survives. Two same-kind blocks with a window open (stamina, conditions): no cross-talk.
5. **Screenshots viewed** (`$B/shots/`): `sb-1-before.png`, `sb-2-prefs.png`, `sb-3-collapsed.png` show the pinned card matching the note card at each step. `mont-2-after-outside-collapsed.png` shows F1: note card folded, pinned card open.

## Mutants (new RK file; survivors then run against all sidebar / pref / print / chrome suites, 563 tests)

| Mutant | Result |
|---|---|
| M1 old pins not unloaded | red: RK03 |
| M2 removed override not re-stamped to global | red: RK02 RK03 RK05 RK06 |
| M3 always carry | red: RK07 RK08 RK09 RK11 RK12 RK13 RK14 |
| M4 always re-resolve | red: RK10 |
| M5 keys and serializer before the settle | **survives** |
| M6 serializer not rewired | red: RK13 |
| M7 no print restamp | red: RK06 |
| M8 pins as a view child | **survives** |
| M9 pins not unloaded with the view | **survives** |
| M10 `collapsible:` not compared | red: RK08 RK11 |
| M11 `collapse_default:` not compared | red: RK09 |
| M12 `collapsed:` not compared | red: RK07 RK12 RK13 RK14 |
| M13 new overrides not stamped | red: RK01 RK02 RK04 RK05 RK14 |
| M14 new overrides stamped, not pinned | red: RK04 |
| M15 applied after the refresh | red: RK07 RK08 RK09 RK11 RK12 RK13 RK14 |
| M16 restamp does not re-enter print | red: RK06 |
| M17 restamp does not leave print first | red: RK06 |
| M18 refreshed pins not loaded | **survives** |
| M19 O1 clear also on a keys change | red: RK11 |
| M20 chrome keeps the first read's keys | red: RK07 RK08 RK09 RK11 RK12 RK13 RK14 |

## Gates (private clone at `4b91cae2`)

- tsc: exit 0
- lint: `✖ 1 problem (0 errors, 1 warning)`
- lint:review: `✖ 42 problems (0 errors, 42 warnings)`
- jest: `Test Suites: 1 skipped, 346 passed, 346 of 347 total` / `Tests:       4 skipped, 15854 passed, 15858 total`. r1 had 15856 / 2; same total. The dse-verify skill records 4 skips for a bare clone. The migrationCensus, token-coverage and printTwinDelta suites run in the real worktree: 35 passed, 1 skipped.
- build: exit 0, `main.js` sha256 `f68c5bab1da335953b207dd262330cecee7b6483ec83552e1428c4da036a82dd`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`
- e2e: `OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`
- e2e `--only`: `SIDE-OE13..OE16` ok
- lifecycle parts 1-7: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 4/4 = 65/65, 0 failed (every part exit 0)

**r1's logs hold up.** `head.txt` names `4b91cae2`, `build-sha.txt` has the same two hashes as my build, and its status file after the run is empty. The lifecycle, e2e, shots, freeze and parity logs do not print a sha themselves; the link is that the run started after the last commit on a clean tree. Shots, freeze and parity were therefore not repeated.

## Not verified

- Shots, freeze and parity: r1's logs only.
- Full jest, full e2e, lifecycle, lint, shots and freeze with the F1 patch applied.
- Popout windows, mobile, a print through Obsidian's own export dialog.
- A whole-block reference resolved through a real compendium.
- Real pointer presses: my real-Obsidian probes used in-page `.click()` and `.focus()`.

## Artifacts

- Patch: `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r2-opus-review/gh251-r2-f1-fix.patch`
- Proposed tests: `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r2-opus-review/gh251-r2-proposed-tests.test.ts`
- Mutants: `$B/mutants.py`, `$B/logs/mutants.log`, `$B/logs/mutants2.log`, `$B/logs/rx-head.log`, `$B/logs/rx-mutants.log`, `$B/logs/rx-fixed.log`
- Sweeps: `$B/logs/probe-sweep.log`, `$B/logs/probe-two.log`, `$B/logs/probe-f.log`, `$B/logs/probe-fix.log`
- Real-Obsidian probe spec: `$B/probe/e2e/specs/sidebar/gh251-r2-probe.e2e.ts`; logs `$B/logs/e2e-probe-1.log`, `$B/logs/e2e-probe-2-unpatched.log`, `$B/logs/e2e-probe-fixed.log`
- Gate logs and exit files: `$B/logs/`
