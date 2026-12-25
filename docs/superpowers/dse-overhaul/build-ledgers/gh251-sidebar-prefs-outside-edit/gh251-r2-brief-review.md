# gh251 r2 — independent adversarial review

Read `gh251-brief-common.md`, `gh251-decisions.md`, then the r1 report `gh251-r1-implement.md` (all in this dir). You did not write this code. Execute and probe; do not only read. You change no product code: probes live in your own scratch clone or are reverted, and the branch is left as you found it.

Review `git -C <plugin dir> diff origin/develop...HEAD`.

## Probe at least
1. **D1**: for every per-block-legal attribute pref, the pinned card after an outside edit has the same `data-dse-*` attributes as a fresh draw of the same block. Sweep it: random sequences of add / change / remove / malformed `prefs:` edits, mixed with global preference changes, compared after each step with a freshly mounted card. No leaked subscriptions after 100 refreshes (count subscribers).
2. **D2-D4**: the same sweep for `collapsed:` / `collapsible:` / `collapse_default:` mixed with reader toggles, "Start collapsed" and "Collapsible by default" flips. The invariant: never collapsed without a one-line bar; never a second panel; an edit that changes no collapse key never moves the fold.
3. **SC-662 / SC-652 regressions**: pending debounce write + reserved-key edit; an open window (stamina bar, conditions, montage, initiative) over the card + a `collapsed: true` edit; two quick outside edits; the block deleted while the refresh waits; a refresh whose `prepareModel` throws and then recovers. No outside line may be lost or written twice; text above and below the block survives; two same-kind blocks do not cross-talk.
4. Views that own their refresh or re-render through a child (initiative, montage, negotiation, `ds-scc` / whole-block references): the reserved keys land there too.
5. **Reading view and Live Preview unchanged**: the diff in `pipeline.ts` is on their render path.
6. Print: an override of `printPreview` added or removed from outside, and the interplay with `watchPrintMedia`.
7. Keyboard focus inside the card when an outside `collapsed: true` folds it: say where focus goes, and what the in-note block does.
8. Mutation-check the new tests: break each part of the change once (old pins not removed, no re-stamp to global, always carry, always re-resolve, serializer set before the settle) and name the test that goes red. A surviving mutant is a finding.
9. In real Obsidian (e2e `--only`), run the new `SIDE-*` ids and look at the before / after screenshots yourself.

## Gates to re-run yourself
tsc, lint, `lint:review`, jest, build, full e2e, lifecycle (seven parts). Shots, freeze and parity: re-run only if the r1 logs do not name the commit under review.

## Report
`gh251-r2-review.md` in this dir. At most 10 lines of executive summary first with the verdict (LAND / FIX), then findings by severity with file:line, a concrete failure scenario and a prescribed fix, the probe results, the mutant table, exact gate lines, and what you did not verify.
