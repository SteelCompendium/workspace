# gh368 r3 — fix round on `e7cba191`

**Executive summary**
- Head `c6fbec4b` on develop `b16117e2`: the three rulings are in (`pressCarry.ts`, tests).
- Real Obsidian, forced redraw: collapse headers and tab 16/16 counted once (`e7cba191`: 0/16); an open `<details>` closed with Space or mouse ends closed 8/8 (`e7cba191`: open 8/8).
- 7 mutants, all red. jsdom `pressCarry.test.ts` 141 -> 158.
- Full battery on `c6fbec4b`: all green (jest 16403 / 1, lifecycle 66/66, e2e 1040/1047 0 failed, shots 656, freeze 320/320, parity 0/0/24). Nothing pushed.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh368-r1-impl-k9d3`

## Changes (commit `c6fbec4b`)
1. MEDIUM-1: `SIGNATURE` = `/^(aria-(?!controls)|data-dse-|role$|href$)/`, with the reason in the comment.
2. LOW-1: `Pressed.open` = `openOf(control)`: for a pressed `summary`, its own `<details>`' `open`; `find` answers no click when it differs. Not in `signatureOf`, so the `focusin` rule is untouched; not in `draftsOf`.
3. LOW-4: `n === target ||` removed (no wanted case needed it; the whole file stays green). `!n.isConnected` pinned by a new test.

`CHANGELOG.md` and `.repo-docs/architecture.md` unchanged: no sentence became untrue.

## Tests (+17)
- Headers and tab (initiative "Malice log", negotiation "Learn Motivation/Pitfall"; mouse and Space): redrawn with a new `aria-controls`: one click; another control id in its place: none.
- `summary` (mouse and Space): open then closed: none; same state (open, closed): one; + pressed while another `<details>` comes back closed: one.
- Focus restored to the pressed node, card then drawn anew: one click.

| Mutant (`$S/logs/mutants3.txt`) | Red (count; first) |
|---|---|
| `aria-controls` compared again | 4; `... with the mouse the Malice log header: one click` |
| no `aria-*` compared | 2; `the control there now says something else` |
| `data-dse-` not compared | 4; `... another one in its place: no click` |
| `open` not compared | 2; `... open at the press, closed by the redraw` |
| every `<details>` in `draftsOf` (the rejected patch) | 2; `another <details> of the card ... has no say in a press on +` |
| `!n.isConnected` removed | 1; `the focus restored to the pressed node ...` |
| `n === found` removed | 3; `Reading view, the card moved by its own save ...` |

## Real Obsidian 1.15.1, real keys and mouse, redraw forced from outside
Trial helper copied from r2 (`$S/r3/k9d3_r3_scn.mjs`, groups `k9d3_r3_groups.mjs`), bundles `$S/r3/bundle-head` (`main.js` `d9902fc5...`) and `$S/r3/bundle-e7cba191` (`786b508f...`). Logs `$S/r3/probe-{head,e7cba191}.jsonl`; table script `k9d3_r3_tab.py`.

| Cell (2 per mode, rv and lp) | `e7cba191` | head |
|---|---|---|
| Space, Malice log header | 0/4 | 4/4, one click, header opened |
| Space, montage guide | 0/4 | 4/4 |
| Space, negotiation "Learn" tab | 0/4 | 4/4, tab selected |
| Mouse, Malice log header | 0/4 | 4/4 (`detail` 1) |
| Space on the summary of an open `<details>` | 1 click, ends open 4/4 | 0 clicks, ends closed 4/4 |
| The same with the mouse | ends open 4/4 | ends closed 4/4 |

In the mouse header rows the probe's `removed` flag is false because it watches the focused node, not the pressed one; `aria-controls` differs after the redraw, so the card was drawn anew.

## Gates
Final head `c6fbec4bd60fd693ae3a1d5a72ef8af6647e9378` on develop `b16117e2` (`origin/develop` still there after the run; tree clean). One run, `$S/scripts/k9d3-gates4.sh`, logs `$S/gates4/g-<name>.log` and `.rc` (all 0).

| Gate | Result |
|---|---|
| tsc (incl. e2e) | clean |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| jest | 16403 passed, 1 skipped (16333 of the base + 70) |
| lifecycle | 66/66 ok, 0 failed (G-S61 ok) |
| e2e | 1040/1047 ok, 0 failed, 7 known-bug, coverage 564/564 |
| shots (strict) | 656 PNGs, no FAIL line, `shots strict: OK` |
| freeze | 320/320 |
| parity | 0 gaps, 0 undeclared, 24 declared |

`main.js` `d9902fc5650fb5e8674723b04587426a6b7c430071723b472790d3fa7e9787de`; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`, the same bytes as the base's (no CSS change; the same hash as the `29829577` build in `$S/bundle-base`).

Shots ran with a private HOME holding the 1.15.1 asar (`$S/shots-home`), as `dse-verify` describes. Lifecycle and e2e ran under `flock /tmp/dse-full-gate.lock`. 1-minute load at gate start reached 20 (lifecycle, which then waited for the lock); nothing failed.

Earlier runs, superseded: `gates2` (`6d4d7263` on `fa4dc3e2`, complete and green, e2e 1039/1046), `gates3` (`e7cba191` on `b16117e2`: lifecycle 66/66, e2e 1040/1047 0 failed; I stopped my script during shots, on the owner's instruction), `gates` (`54fd6f81` on `29829577`: lifecycle 66/66, e2e 1039/1046; stopped at shots for the rebase).

## Not verified
- A `summary` that the redraw left in the same state, in real Obsidian (jsdom only; r1/r2 measured a closed one on the card's own save).
- A tab panel's `aria-labelledby` is also new at every mount (`kit/tabs.ts:87`). It only enters the signature of a press on something in a panel that has no control of its own. Not measured, not changed.

## Drive-by fixes
None.
