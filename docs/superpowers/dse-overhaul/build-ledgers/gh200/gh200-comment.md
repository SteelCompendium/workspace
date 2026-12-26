Clicking a creature in the initiative roster no longer changes the note. The tracker remembers which creature is open until Obsidian restarts. The work is finished and tested, but not on `develop` yet.

**The decision: it is view state, so it is no longer saved.** The redesign plan of 2026-07-05 already said to move the selected creature out of the note after the framework migration, as was done for the negotiation tab. This is that step.

**Choices you may want to veto**

- **The open creature is forgotten when Obsidian restarts or the plugin is turned off, and does not follow the note to another device.** Before, the key in the note carried it. To keep that, say so here and this change is undone.
- **A `selectedInstanceKey` already in a note is left alone.** It still decides which creature is shown first, saves keep the line as it is, and Reset encounter removes it.
- **The pinned sidebar, a second pane, and an embed of part of a note each keep their own choice.** Two panes agree again after the next save.
- **Renaming a group or creature by hand forgets the choice** for that group.

One small gap is left. With two exactly identical trackers in one note, switching between Reading view and Live Preview can lose the choice in the lower one.

In every case the tracker acts on the creature it shows, so no Stamina or condition goes to the wrong one.

Pull request #329 adds tests that expect a click to write `selectedInstanceKey`. Those lines need a small change once this lands.

An independent review found one real problem (Reading view and Live Preview of the same tab could show different creatures). It is fixed and was reviewed again. On `ebc24649` (branch `gh200`, based on `develop` `fae3f94f`):

- jest: 16672 passed, 1 skipped (37 new)
- real-Obsidian lifecycle: 67/67
- e2e: 0 failed, 564/564 pairs covered (seven new scenarios)
- print screenshots: 320/320 unchanged
