# gh246 r1: implement (implementer)

Read `gh246-brief-common.md` in this directory first, then the ledger. Decisions D1 to D6 in the ledger are the spec; implement them as written. If one turns out to be wrong or impossible, stop with NEEDS_CONTEXT.

## Where
- `src/elements/montage/model.ts`: `readNumber`, `parseModel`, `typedNumber`, `setNumber`, `addMontageRound`, `endMontageRound`, `montagePreviousRound`, `montageReopenable`.
- Consumers that should need no change once the model is right (check each): `OutcomeBandView.buildTop`, `HeadView`, `BoardView`, `LogActionModal`, `view.ts`, `definition.ts` (folded summary).
- Note the parse order: `current_round` depends on `rounds`. Key order in the model and in the written block stays as it is.

## Traps
1. **The write-back (D3).** `typedNumber` writes the raw value while the model still holds the number it was read as. With `rounds: 2`, `current_round: 99` the model holds 3. Reopen makes `rounds` 3 and leaves `current_round` at 3, so an unchanged `typedNumber` writes 99 and the next read is complete again: the bug is back after the save. Required invariant, for every mutation in `model.ts`: `parse(serialize(m))` has the same `rounds` and `current_round` as `m`. When the typed value still reads the same, it must be written back as typed (e.g. `current_round: "2"` on 2 rounds after Add a round stays `"2"`; `rounds: 2.5` after End round stays `2.5`; `current_round: 99` after a logged Undo stays `99`).
2. SC-482 (`undeclaredDefaults.ts`): a key absent from the source must stay absent unless its value changed.
3. A native in-range number, absent and `null` behave exactly as today, byte for byte.
4. A user who lowers `rounds` in the note below a normal `current_round` (5 rounds, round 4, then `rounds: 2`) is the realistic way into case 1. Cover it.

## Tests (follow the neighbours' style)
- `test/unit/model/montage-wrong-types.test.ts`: a table of read values for `rounds` and `current_round` (negatives, fractions, 0, `-0`, quoted, `.inf`, `-.inf`, `.nan`, past the end); the write-back both ways; the D3 invariant over a grid of typed pairs times every mutator (Add a round, End round, Back, Reset, log, undo, remove hero, set limits); Reopen always live over the grid whenever `montageReopenable` is true.
- `test/dom/elements/montage-wrong-types.test.ts`: the three cases of the issue through the real view: Reopen on 99 gives a live round 3 of 3 and the note holds `rounds: 3` / `current_round: 3`; "0 rounds used" and "2 rounds used"; `rounds: 0` / `current_round: 0` is Complete, never "Round 0 / 0", and Reopen gives Round 1 / 1.
- `e2e/specs/montage/wrong-values.e2e.ts`: `[MONT-W12]` Reopen on `rounds: 2` / `current_round: 99`, in the same shape as its neighbours (fixture note, README row where they have one). Check the board is still live after the note is saved and redrawn from disk.
- Existing tests that pin the old out-of-range behaviour may change; list each one you changed and why.
- Red proof: run the new tests against `29829577`'s `model.ts` and give the failing counts.

## Docs
- `CHANGELOG.md`, `## Unreleased`: one `[FIX]` bullet with `(#246)`, in the Before / Now shape of its neighbours. Plain words, no code names a player would not know.
- `docs/gm-trackers.md`, the field table: say in the `rounds` and `current_round` rows how an out-of-range value is read. One short sentence each.

## Gates for this round
tsc (incl. `tsc -p e2e`), lint, `lint:review`, full jest, build, and the e2e montage specs filtered (see `e2e/README.md` for the filter flag). Do NOT run the full e2e, lifecycle, shots or parity: they run once, after review.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh246/gh246-r1-report.md`.
