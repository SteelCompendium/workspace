A stamina bar or hero sheet with `recoveries_max: .inf` now shows an error card that says "recoveries_max must be a whole, non-negative number" instead of crashing the tab. The work is finished and tested, but not on `develop` yet.

Checked in real Obsidian with both elements: the card shows, and the app keeps answering.

**Choices you may want to veto**

- **A negative number in a hero sheet is now an error card too.** `recoveries_max: -3` used to draw a Recoveries row with no markers. The stamina bar already refused negatives.
- **A homebrew class note with `recoveries: .inf` gives no Recoveries row, not an error card.** It crashed the same way in a hero sheet. The mistake is in the class note, not in the hero's block.
- **A huge ordinary number is not capped.** `recoveries_max: 100000` still draws 100000 markers. This is the same choice as for the montage limits in #377.

Found and left alone: if a hero's maximum Stamina is itself typed as `.inf` or `.nan`, Respite writes that into the note as current Stamina. It does not crash, and it did the same before this change.

An independent review found nothing that blocks this. On `e79bb5b1` (branch `gh379`, based on `develop` `beae1017`):

- jest: 16559 passed, 1 skipped (24 new)
- real-Obsidian lifecycle: 66/66
- e2e: 0 failed, 564/564 pairs covered (one new scenario)
- print screenshots: 320/320 unchanged
