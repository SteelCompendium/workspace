Plugin CHANGELOG entry is in the branch (`## Unreleased`, #334). No workspace-level file changes in the branch. Stylesheet: one comment only, no rule changed.

For `dse-verify` (dispatcher, after landing):
- New head line under CURRENT with the r5 battery numbers.
- "G-S83 authoring footguns" gets one more: in a Live Preview pane the card is rebuilt, not moved (`form pane lp`, #334): wait for a NEW root, not for a registry claim; Chromium's own `mouseover` for the redraw comes at no fixed moment (before the claim, before the panel, or after it); and a popout's document is in quirks mode, where a bare `:hover` in `matches()` finds links only, so qualify it (`[data-dse-element]:hover`).

After landing: check the two shas in `gh334-closing-comment.md` (they change if the landing rebases), post it on #334 and close it (owner's step; the dispatcher reports the shas).

For Scott to veto: D3 (the panel is kept only across the card's own save, not across an edit from elsewhere). Default if he says nothing: stays as it is, same as Reading view.
