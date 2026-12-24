# GitHub #288 — decisions ledger (gh288-rolling-help-text)

Worktree: /home/scott/code/steelCompendium/worktrees/gh288-rolling-help-text (branch gh288-rolling-help-text in every submodule)
DSE base: develop e3815d85 (7.0.7). dse-verify CURRENT block describes the same commit.

## State found (2026-12-24)
- Ticket ask 1 (drop the `ds-roll` sentence from Enable rolling's help text) is ALREADY DONE: community PR #304,
  commit 0be07631, shipped in 7.0.2 (CHANGELOG 7.0.2 has the bullet). It also added a catalog test that fails if any
  setting's label/help names a held-back block.
- Ticket ask 2 (restore `rolling-settings.png`) is NOT done: no manifest entry, no file in docs/Media, not in docs/rolling.md.

## Scott rulings
- 2026-12-24 (via dispatcher, session note): he is at work and can answer few design questions; the owner makes the call
  wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never tag or release.
- Workspace-wide: no Co-Authored-By / AI attribution in commits (his global CLAUDE.md).

## Owner rulings
- 2026-12-24: scope = the screenshot only: manifest entry, PNG, image in docs/rolling.md. No src/ change.
- 2026-12-24: image goes in docs/rolling.md (the ticket names it), not also in docs/settings.md.
- 2026-12-24: no CHANGELOG bullet: a docs image is not a plugin change, and the help-text fix already has its bullet.
- 2026-12-24: gates = tsc, lint, lint:review, jest, build with sha256 equal to develop's (proves no plugin change).
  Lifecycle, e2e, shots, freeze, parity CARRY from develop e3815d85 if both build hashes match.

## Round 1 (implementer, 2026-12-24): 76b5d63a on develop e3815d85
Owner checked the PNG, the diff and the gate logs: tsc clean; lint 0/1; lint:review 0/42; jest 15842 passed / 2 skipped;
both build hashes equal develop's. Lifecycle, e2e, shots, freeze, parity NOT run (carry on equal hashes).
Follow-up rulings:
- help text says "The Roll button", docs say "dice button": DROP. Same control; its tooltip label is "Roll <ability>", and the docs describe its icon.
- docs-shots adds showRibbon to demo-vault/.obsidian/appearance.json: already filed as GitHub #233. Nothing new to file.
Review: scoped independent review of 76b5d63a dispatched.
Independent review of 76b5d63a (2026-12-24): APPROVE, no findings. LAND-READY.
Not checked by the reviewer: PNG regeneration, a real MkDocs build, the gates.
SC-742 (Linear) was filed on 2026-12-15 for the same screenshot; see the land-ready report for its state.
Closing comment for #288, to post after landing: gh288-closing-comment.md
