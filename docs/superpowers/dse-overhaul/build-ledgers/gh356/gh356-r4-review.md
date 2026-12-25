# gh356 round 4: re-review and final battery

## Executive summary
VERDICT: APPROVE. 0 HIGH, 0 MEDIUM, 0 LOW, 3 INFO (no code change asked).
Head for landing: `2ed07425712ff9dcb333d6445b528276dd90d4c2` on develop `22a84995` (rebased on the owner's instruction; range-diff: all 5 commits `=`).
F1 to F4 are fixed. 768 states swept from 200 to 700 px in 1 px steps: the only 4 + 1 rows are the ones the ledger accepts.
Rows above the fold are pixel-identical to develop (306/306), print too (432/432), and `ds-char`, hero, feature and featureblock too (72/72).
Chromium 106 folds correctly with the new rules. Real Obsidian: hover preview and 300 px sidebar are right.
Battery on `2ed07425`, all green on the first run: jest 16421/1, shots 656 strict OK, freeze 320/320, parity 0/0/24, e2e 1049/1056 with 0 failed, lifecycle 66/66.
`styles.css` sha256 is `663a73e9...cedd37`, as expected. develop was still `22a84995` at the end.

## Findings (INFO only)
- **I1. Rows of 2 + 2 + 1 are not in the ledger's accepted list.** They also leave one cell alone under a fuller line. They appear only where three cells do not fit side by side, and nothing is cut off. Card widths:

  | row | 16 px font | 15 px font (sidebar) |
  |---|---|---|
  | ordinary stats | 200-229 | 200-216 |
  | companion stats | 200-275 | 200-266 |
  | default characteristics | 200-217 | 200-208 |
  | "one line" + "Letter and word" | 285-394 | 277-385 |

  At Obsidian's narrowest sidebar (300 px, card 276 px) the default settings give 3 + 2, for companions too. Only the opt-in "one line" + "Letter and word" pair shows it in a sidebar. Prescribed: one line in the ledger's leftovers; no code change.
- **I2. The "SPECIAL" number is a worst case.** `styles-source.css:3532` and the ledger say up to a 426 px card. That needs a wide size value such as "1M". The four champions in the books are size "2" and show 4 + 1 at 394-411 px (16 px font) and 379-388 px (15 px). The comment is not wrong; use 411 if you quote the real champions.
- **I3. A ledger word can break 1 to 3 px before it would touch the cell edge**, because the text reaches the cell padding first. At a 16 px font with default values no word breaks. With the longest corpus value it breaks at 200-201 px. With Small text 120% "Corruption" breaks at 200-204 and 380-385 px, where it was cut off by up to 3.3 px without the rule. Accept.

## Probes (on `55718df9`; `styles.css` is the same on `2ed07425`)
1. **F1.** 16 size states (fonts 12, 15, 16, 24; Text size 80/120% at 15 and 16; Small and Large text 80/120%; compact), 6 value sets, all 6 characteristics pairs.
   - 4 + 1 left: companion stats at 332 px (12 px font, and 15 px with Text size 80%); Large text 120%: companion stats 394-410, boxes on two lines 411-424; "SPECIAL".
   - Cut off: only at a 24 px font: "one line" + "Letter and word" 200-208 px (9.1 px), "SPECIAL" 200-227 px (27.6 px). Both are in the ledger.
   - Corpus: 58 stat rows from the books (every one with a non-numeric value, plus the 40 longest) at 15 and 16 px: only the four "SPECIAL" champions show 4 + 1; nothing cut off.
2. **New property.** Present only on the two rows and their cells. Absent on `ds-char`, hero, feature, featureblock, the print twin and print media. Legacy theme, no theme attribute, and `--dse-fs-small-scale` removed: valid `flex`, same shapes as Steel. If the two characteristics attributes were missing while the cells are drawn on two lines, 420 px would show 4 + 1; I forced that by hand and did not find a path to it.
3. **Pixels against develop `5c15674e`** (500/700/900 px; 700/900 for "one line" + "Letter and word"): 306 same, 0 differ. Print twin and real print media at 276, 380, 400, 700 px: 432 same, 0 differ. Other elements at 276, 380, 660 px: 72 same, 0 differ. An earlier print run showed 143 differences; the cause was my script switching the print medium off after load, which makes the plugin drop its print mark. It is not a defect.
4. **F2.** Ledger at 24 px font, 200-500 px: nothing cut off (up to 61.9 px without the rule, 71.9 px with the longest values).
5. **F3.** Branch 4/4. On the round 1 stylesheet only N04 fails (4 + 1 instead of 3 + 2). On develop's stylesheet N01 fails (Stability 11, Free Strike 67, Presence 43 px past the row), N03 (Immunity 32 px), N04 (`1 + M` 9 px); N02 passes, as it should.
6. **F4.** Every CHANGELOG sentence is true.
7. **Real Obsidian 1.14.4.** Hover preview of a companion, dark and light: card 374 px, stats 3 + 2, characteristics 5. Sidebar at 300, 340, 370, 380, 390, 400, 420, 520 px, default and companion: 3 + 2 or 5, nothing past its row. The sidebar cannot be set below 300 px.
8. **Chromium 106.0.5249.199**, 200-700 px in 1 px steps, 11 states: stats fold at 393/394, characteristics at 368/369, 410/411 and 647/648; no 4 + 1, nothing cut off.

## Rebase
- `55718df9` was rebased onto `22a84995` (#368) with no conflict. New commits: `63e7d64a`, `c0ace21f`, `bcb7f101`, `33bfea55`, `2ed07425`. No AI attribution in any message.
- `git range-diff 5c15674e..55718df9 22a84995..gh356`:
```
1:  f1539df8 = 1:  63e7d64a fix(statblock): a narrow statblock folds its stats and characteristics (#356)
2:  1ecb3f74 = 2:  c0ace21f docs: changelog and narrow-shot note for the folded statblock rows (#356)
3:  9ba7e552 = 3:  bcb7f101 fix(statblock): no four-and-one rows above the fold, no cut-off ledger value (#356)
4:  22d9e32c = 4:  33bfea55 test(e2e): open the companion preview with a real hover (#356)
5:  55718df9 = 5:  2ed07425 docs(css): say which four-and-one states are left (#356)
```
- The earlier rebase (`b16117e2..f06726ab` to `5c15674e..1ecb3f74`): the fix commit is `=`, the docs commit differs only in CHANGELOG context, and `styles-source.css` is byte-identical.

## Gates, all on `2ed07425`, one run each, no reruns
| gate | result | rc |
|---|---|---|
| `npm run tsc` | clean | 0 |
| lint | 0 errors, 1 warning | 0 |
| lint:review | 0 errors, 42 warnings | 0 |
| jest | 16421 passed, 1 skipped; 351 suites passed, 1 skipped | 0 |
| shots, strict, private HOME with the 1.15.1 asar | 656 PNGs, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` | 0 |
| freeze | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` | 0 |
| parity | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).` | 0 |
| full e2e (lock) | `OBSIDIAN-E2E done: 1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` | 0 |
| lifecycle 1 to 7 (lock) | 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 5/5 = 66/66, 0 failed; `G-S61 ok`, `G-S342 ok` | 0 each |

- e2e started at load 2.5 with none of my probes running; another session raised the load to 28 near the end.
- The four new e2e tests account for the difference from the base (1045/1052).
- `main.js` sha256 `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978`
- `styles.css` sha256 `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`
- On `55718df9` tsc, lint, lint:review and jest (16348/1) had also passed; I stopped its shots run for the rebase. Those numbers do not count.
- The plugin worktree is clean at the end. `worktrees/gh356` shows the submodule pointer as modified (the branch commits are not yet recorded there).

## Not verified
- A 20 px note font, or a real phone or popout.
- Real Obsidian with a changed font or size setting.
- Third-party themes.
- My probes were not repeated on `2ed07425`.

## Evidence
In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/evidence/`: `gh356-r4-obsidian-hover-companion-dark.png`, `gh356-r4-obsidian-hover-companion-light.png`, `gh356-r4-obsidian-sidebar-300-default.png`, `gh356-r4-obsidian-sidebar-300-companion.png`, `gh356-r4-sweep-summary.txt`, `gh356-r4-range-diff.txt`.
Logs, exit codes and scripts: `/tmp/claude-1000/s/281410877227/scratchpad/gh356-r4-rev-q7w/`.
