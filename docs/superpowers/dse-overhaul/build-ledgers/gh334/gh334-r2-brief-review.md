# gh334 r2 — independent adversarial review

Read first: `gh334-brief-common.md` (rules; your scratch folder is `gh334-r2-<unique>`), `gh334-decisions.md` (issue, decisions D1-D6), then the diff `git -C <plugin dir> diff origin/develop...gh334`. Read r1's report only AFTER you have formed your own list of risks.

Review by running, not only by reading. Do not commit to `gh334`; probe on a local throwaway branch or in scratch copies, and leave the worktree clean on `gh334`.

Questions to answer with evidence:
1. Does it do what the issue asks in a real Live Preview pane: rest on the pencil, `+` write lands, the panel stays drawn and clickable without pointer movement, a press there opens the form of the RIGHT block? Also with the pointer resting on Collapse and `</>`, and with another element kind that writes (stamina bar or initiative).
2. Can the hold be WRONG? Try to make a panel stay revealed that should not be: identical twins (write from the first, from the second), the same note in two Live Preview panes side by side, a card in a callout, an embed inside a Live Preview pane, pointer moved off between the press and the redraw, wheel scroll with a still pointer after the redraw, note switched or pane closed in the window, an outside edit just after an own write, two quick writes, the edit form's Save, a rebuild that ends in an error card, plugin disabled in the window. Two panels shown at once is a finding.
3. Is a held carry ever left behind (map entries, listeners, timers, the attribute) after an unclaimed redraw or a plugin unload?
4. #332's behaviour (hover preview, Reading pane) unchanged? G-S83's older cells and `view-adoption.test.ts` untouched in strictness?
5. Is the new lifecycle cell honest: red on the unfixed product for the stated reason, and no way to pass by the easy order? Mutate the fix (drop the capture, drop the claim, drop the scope check, drop the ticket check, end the hold on the first mouse event) and say which jest or lifecycle test goes red for each. A mutant nothing catches is a finding.
6. Are comments, changelog and docs true and plain?

Gates you run: tsc, jest (full), G-S83 x5. Not the full e2e or lifecycle.

Findings by severity (HIGH / MEDIUM / LOW / INFO), each with file:line, the failure scenario, whether you reproduced it, and a prescribed fix. Verdict: LAND or FIX FIRST. Report: `gh334-r2-review.md` in the ledger dir, 10-line summary first.

Known already, do not re-find it: `isUnderPointer` uses a bare `:hover`, which does not match in a popout (quirks-mode document), so #332's hold does not work in a Reading view popout. The owner has ruled that `[data-dse-element]:hover` becomes the default there in the fix round. Do say whether that change is safe for the hover preview and the Reading pane, and whether a popout hover preview behaves the same.
Head under review: `f625d935`.
