# gh367 r7: fixes for r5's findings (steps 1 to 6; battery not yet run)

**Summary**
- READY_FOR_REVIEW. Head `90fa2702` on develop `e79bb5b1`. 7 commits after the rebase, not pushed.
- F1, F2, F3, L-a, L-b fixed; the guard is in. jest 16631 passed / 1 skipped; `G-S367` green here, red on `c2be4421`'s build.
- Real Obsidian: no freeze (36 trials), no dead card and no copied clicks (48), 0 bad slow saves (60). `shape`: 127/128, the other one a press that hit no button.
- **One change of the owner's design:** the guard carries every card that left an element in the chain, not only the last. With only the last, two cards with edits still loop.
- Battery (step 7) not run yet.

## Head and base
- Head `90fa2702049a60758e5c4646bb3155dec28a7b61`; base `e79bb5b18a519abd55ae430a942cdf342ea86283` (origin/develop when this round began and ended).
- Rebase: one conflict, `CHANGELOG.md`, both sides kept. range-diff: only the docs commit `24d02cf1` -> `f63ada8a` differs (CHANGELOG context).
- `CURRENT` at `e79bb5b1` (main checkout dse-verify): tsc clean, lint 0 errors 1 warning, `lint:review` 0 / 42, jest 16559 / 1, e2e 1055/1061 0 failed 6 known-bug 564/564, lifecycle 66/66, shots 656, freeze 320/320. Parity 0/0/24 (ledger). This branch adds 72 jest tests and `G-S367`: expect 16631 / 1 and 67/67.

## Commits
| sha | what |
|---|---|
| `55822c22` | the guard (`leftBehind`) |
| `dc37948d` | F1: `placeOf` returns null for a block `listFences` does not list |
| `a32784e5` | F1: a backtick line with a second backtick opens no fence (`sidebar/anchor.ts`) |
| `60968904` | F2: `continueFrom` |
| `12ef00dd` | F3: `twinBehindLostEdit` |
| `18c073f4` | L-a, L-b: two comments and `.repo-docs/architecture.md` |
| `90fa2702` | `G-S367` `inline` cells and the frozen-page report |

The source lines of F1, F2 and F3 are r5's patch; comments are reworded.

## The guard
- `ReadingModeBlockHost.leftBehind` -> `ViewRegistry.unsavedEdit` skips those entries -> `adoptEdit` passes `[...host.leftBehind, entry]` to `redraw` -> `mount` sets it on the new host. The pipeline is unchanged.
- It covers `takeOverEdit` too: the left element is not built from a copy of the card's edit.
- No counter or timer. It ends every chain because each move adds a card to the list and a listed card is never moved again in that chain.
- **Why a list:** with `[entry]` alone the two-card test still loops (21 redraws, the test's cut-off). With no guard, the same. With the list, 2.

## Finding, test, red proof
Tests are in `test/dom/framework/edit-follows-block.test.ts` unless named.

| Fix | Test | Red without it |
|---|---|---|
| Guard | every block taken for the edited one, two cards | 21 redraws, want <= 2 |
| `placeOf` null | two storm tests (inline code above each block; a lone fence in a `%%` comment) | 1 redraw, want 0 (guard alone ends it). On the rebased head before the guard: 21 |
| Parser line | `anchor.test.ts` two tests; "the block still follows its edit" | 3 red; the card shows 5, want 6 |
| Parser line, tilde half | `anchor.test.ts` tilde test | red when the rule ignores the marker character |
| F2 | two swap tests (save lands in the moved block / is refused) | old condition: [9, ...] resp. 10 in the second block |
| F2, `!lastWriteReported` | the same | both red without it |
| F3 | clicked block removed, identical one added above; also the refused swap test | card shows 9 resp. 10, want 5 |

- Place fix taken out of the source (guard in): both storm tests end in 1.6 s with 1 redraw each.
- **r5's own F2 test only exercised the refused half:** its hand-written swapped block has another key order than a write leaves, so the save is refused. The new "lands" test swaps the block as written, which is what Obsidian shows.

## Behavior to know about (F2)
- The second card shows the moved block's number until the save settles. A click made on it then goes to the moved block, not to the block now at that place: jsdom `[10, 5, 5]`, real Obsidian `lp-three` swap the same. Before this fix that click and the earlier ones were written into the other block (`[9, 10, 5]`).
- r5 described the fixed behavior as "the next click is refused"; that holds when the click comes after the save has settled, or when the save itself is refused.

## `G-S367` `inline`
- F1's note (three counters, such a line above each), Reading view and Live Preview, gates only.
- Time limit: the harness's 30 s per command. On a failed cell it probes the page (5 s); if nothing answers, it ends the script, reloads the window and reports "the page was frozen".
- Ending the script alone was not enough: the page hung again once the held writes were let go, even with `redraw` taken off. Hence the reload.
- On `c2be4421`'s build (`main.js` `e64a4393...`): FAIL, `(inline rv)` and `(inline lp)` frozen, the other 9 cells pass, run ends normally (`gs367-red3.log`). On this build: ok, 11 cells (`gs367-green2.log`).

## Gates so far (on the head's source)
| Gate | Result |
|---|---|
| tsc, `tsc -p e2e` | clean |
| lint / `lint:review` | 0 errors 1 warning / 0 errors 42 warnings |
| jest (with shots cache) | 16631 passed, 1 skipped |
| `G-S367` alone | ok |

## Trials in real Obsidian 1.15.1 (this build)
`main.js` `59db72ccb14f6d37ebaab24369451af542c57c674e66aa9f996086fa441c85f8`, `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (same as develop's).

| Plan | Trials | Result |
|---|---|---|
| `hang` | 12 | 0 bad, no freeze |
| `hang2` | 24 | 0 bad, no freeze |
| `perm` | 48 | 0 dead cards, 0 stale cards (`c2be4421` 14 dead, develop 2); no click of one block copied into another |
| `slowall`, 500 and 700 ms | 60 | 0 bad, 1020 clicks |
| `shape` | 128 | 127 ok, 1 bad |

- **The one `shape` bad** (`lp-inl`, `across`, 150 ms): 6 presses, 5 reached a button; note and cards match those 5. The missing press fell while Live Preview swapped the card's element.
- Repeated to get a rate (the original result stands): this build 0 of 20 on `lp-inl` and 0 of 20 on `lp-three`; develop `53d5ae53` on `lp-inl` 2 of 20 lost a press and 7 of 20 lost clicks. r5's run had `c2be4421` frozen on this trial, so it has no number.

## Not verified
- Step 7: full lifecycle, e2e, shots, freeze, parity, build gate, jest without the shots cache.
- In real Obsidian: the refused-swap variant of F2 and the sidebar with the parser line.
- r3's and r5's fuzz were not rerun on this head.
- The frozen-page path was exercised only by the `inline` cells on `c2be4421`'s build.

Drive-by fixes: none.

Follow-ups:
- `aliasAtLine` (`src/framework/sidebar/registration.ts`) still takes a backtick line with a second backtick for an opening fence. By reading only: below such a line "Send block to sidebar" from the cursor may not find the block. Same on develop.

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r7-fix/`:
- Red runs `red-on-head.log`, `guard-without.log`, `guard-single.log`, `place-without.log`, `parser-without.log`, `tilde-mut.log`, `f2-red.log`, `f2-mutA2.log`, `f3-red.log`.
- `jest-full.log`, `static.rc`, `gs367-*.log`.
- `trials/plans/`, `trials/logs/*.jsonl`, `trials/scripts/` (`r7_tab.py`, `r7_perm.py`), `trials/bundle-r7/`.
