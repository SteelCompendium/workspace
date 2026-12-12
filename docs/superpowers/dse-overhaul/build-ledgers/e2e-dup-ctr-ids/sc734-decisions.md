# SC-734 decisions ledger — duplicate e2e ids CTR-U01 / CTR-W01 / CTR-W02

Ticket: SC-734 (team SC, project DSE 7.0.0). Worktree: /home/scott/code/steelCompendium/worktrees/e2e-dup-ctr-ids
Base: dse develop 294372be; workspace origin/main c70665fa (worktree cut there).

## Scott's rulings (verbatim, dated)

- 2026-12-12 (relayed verbatim by the dispatcher). Dispatcher asked: "Duplicate test IDs: `CTR-U01`, `CTR-W01` and `CTR-W02` are each used twice on develop. Should I file a ticket?" Scott: "please just fix this now"

## Owner findings / rulings

- 2026-12-12 diagnosis (owner, on origin/develop 294372be): every `it('[CTR-…]` test title is unique. The
  three "duplicates" are header-comment mentions in `e2e/specs/counter/counter-bugs.e2e.ts` lines 1-2
  (`[CTR-U01]`, `[CTR-W01] / [CTR-W02]`), written in the same bracketed form as test titles, so SC-693's
  `uniq -d` over `[ID]` tokens counted them twice. Nothing in e2e/run.mjs, the driver, or jest parses ids
  from spec text (checked by grep).
- Fix scope (owner ruling): comment-only rewording of that header so bracketed `[ID]` tokens appear only in
  test titles. No test renamed, no runtime change. No new guard script (release prep is waiting; scope tight).
- Gate scope (owner ruling): tsc, `tsc -p e2e`, lint, built main.js + styles.css byte-identical to a clean
  294372be build (proves lifecycle/shots/parity/jest inputs unchanged — none read e2e spec comments), the
  counter e2e subset, and a FULL e2e under `flock /tmp/dse-full-gate.lock` (SC-408 rule). Lifecycle and
  jest skipped on the byte-identical-bundle proof. Expected full e2e = CURRENT: `1006/1022 ok, 0 failed,
  16 known-bug, coverage: 558/558 pairs`.

## Round results

- r1 (implementer, Sonnet): plugin `3a6b97e5` (2 comment lines in counter-bugs.e2e.ts lose their brackets),
  superproject `f99b65f4` (pointer bump only). tsc, tsc -p e2e, lint clean; main.js / styles.css byte-identical
  to a clean 294372be build (sha256 4604d97c… / cd9f2a2b…); counter subset 46/50 ok, 0 failed, 4 known-bug;
  FULL e2e under the gate lock `1006/1022 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs` (= CURRENT).
- 2026-12-12 owner ruling on review: no separate reviewer round. The diff is two comment lines with the
  bundle proven byte-identical; the owner re-ran the strictly-stronger check (no bracketed [ID] token appears
  twice anywhere in e2e/specs on HEAD, 985 tokens) and read the diff. Release prep (SC-11) is blocked on this.
  The prepared brief sc734-brief-r2-review.md stays unused. Follow-ups: none. Status: LAND-READY.

## Close-out (2026-12-12)

- Landed by the dispatcher: dse develop `3a6b97e5`; workspace merge `7ba39788`; bookkeeping `cb5f035f`
  (ledger preserved at docs/superpowers/dse-overhaul/build-ledgers/e2e-dup-ctr-ids/; dse-verify CURRENT
  records the a6dc9321 warning as a double count). Worktree removed.
- Owner posted the landed note on SC-734 and set it to Done. No follow-ups, no tickets filed.
