# gh340 — ledger (GitHub draw-steel-elements#340)

Task (session agent, 2026-12-23): fix #340: "with two different counters in one embedded or hovered section, a + on one stops the other from saving until the note is reopened (clicks lost)". Related, NOT here unless same root cause: #341, #342, #334. Reproduce first (failing jest and/or red lifecycle cell on the current bundle), root cause, then fix; independent Opus review before landing. Gates: tsc, lint, lint:review, jest, e2e, lifecycle 7 parts, build. No tag/release/settings change. No AI attribution anywhere. A 7.0.5 release is being cut in parallel from current develop; this fix is not part of it.

Worktree: `/home/scott/code/steelCompendium/worktrees/gh340-two-counters`, plugin dir `<worktree>/draw-steel-elements`, branch `gh340-two-counters`, base develop `63ec9cfb`.

## Issue, distilled
- Note with `## Tracker` holding counters Alpha and Beta (both 1); another note embeds `![[note#Tracker]]` or hovers a link to it. + on Alpha, wait 2 s, + on Beta twice. Expected 2 / 3 in the note. Actual 2 / 1, Beta's card shows 3, one "was not saved, the block changed on disk first" Notice. Reversed order fails the same way. Beta within ~200 ms of Alpha saves both. Reading view measured; Live Preview not.
- Evidence: `docs/superpowers/dse-overhaul/build-ledgers/gh237-gs115g/gh237-r3-review.md` lines 69-76.

## Root cause (owner, from the code, `src/framework/host/ReadingModeBlockHost.ts`)
`rebaseCardPin` -> `drawnFrom()` finds the block the card was drawn from by laying the section text over the note text as it was at mount (`drawn.text`). It passes the section text and card line of NOW. After Alpha saves, Obsidian keeps Beta's element and gives it the new section text, so the every-line compare in `cardLinkLine` against the old note fails, `from` is null, every write is refused, and Beta is never redrawn so it never heals.

## Decisions
- D1: keep the SC-607 check. Record the part text and the card's own fence line AT MOUNT with the snapshot (`drawn`), and lay THAT over `drawn.text`. The strict line map from there to the note now, the link line, and the uniqueness rule (SC-621) stay as they are and still decide.
- D2: the hover-record guard right below (`hoverDrawnText`, `shown.includes(part)`) must use the part as MOUNTED too. With the part of now, a sibling's save makes `includes` false and silently skips the guard; before this fix the failed compare refused that case.
- D3: `drawn.text === null` (the part was the whole note at mount) returns the part of now too; use the mounted part and line.
- D4: when the part or the card's fence could not be read at mount, fall back to the values of now (behaviour as before).
- D5: lifecycle id `G-S340` (after the issue number), part 7. Outside edits to a sibling while the preview is open are covered as well.

## Round log
- r1 (implementer, 2026-12-23): `ac971e9a` tests, `598a0794` fix, `5a83bfb8` D4 test, `4f78e6aa` docs. Red on unfixed: jest 25 of 33, G-S340 all 6 cells (Live Preview embed and hover too). Green: jest 15805/2 skipped, G-S340 3/3, G-S115 1/1. Concerns A (LF note turned CRLF while hovered: now saved, was refused on the 1.15.1 shape), B1 (section renamed + identical copy under its old name: after a sibling save now written like it already is without one), B2 (whole-note part, twins, upper deleted + section appended: written on base too). Sent to review; ruling after it.
- r2 (reviewer) stopped early without a verdict. Candidate 1, not reproduced yet: the mounted part (read synchronously) can be older than the note text (`cachedRead`, later) when a hover opens while another view's + lands; `metaMatchesText` accepts a note where only a digit changed. Then the mounted part never lines up and every + is refused, where base healed once Obsidian delivered the new part. Proposed: retry with the part of now. Resumed to reproduce and finish.
- r2 verdict (reviewer, on `4f78e6aa`): core fix right; DO NOT LAND until Important 1 and 2 are done. Important 1 reproduced in real Obsidian 1.15.1: hover, Alpha saved 220-285 ms after the hover starts: base saved 4/4, head lost 4/4, patch saved 4/4. Fuzz (48000 / 48000 / 24000 seeds): wrong writes base/head/patch 1262/1442/1468, 544/609/614, 0/0/0 (last = only sibling saves and edits outside the section); correct saves up about 30 %. No write overwrote an outside edit. Mutations: every one of D1-D4 has a red test. Stamina bar beside a counter: same bug on base, saves on head.

## Owner rulings after r2
- D6: apply the reviewer's `w3f9-proto.patch` (retry with the part of now when the mounted part does not line up; hover guard uses the part that lined up). The implementer applies and reviews it: it did not write it, the reviewer did.
- D7: CHANGELOG entry goes under a NEW `## Unreleased` above `## 7.0.5`; wording covers any two cards, not only counters.
- D8: A accepted (right counter written; LF/CRLF now the same on both Obsidian versions). B1, B2, candidate 2 accepted: the documented R2 kind of residual, base writes them too without a sibling save. The cheap rule would refuse 5519 of 8205 regained saves to stop 25 of 35 model cases. Not filed: SC-621 already accepted R2.
- D9: two rare refusals that remain (a second sibling save in the hover-opening window; a hover whose counter is raised and lowered again from another view while the note changed elsewhere) are base behaviour with a different trigger: one low-priority issue, out of scope here.
- Lifecycle parts 1-6 were green on `4f78e6aa`; the full battery is re-run on the final head.
- Filed #350 for D9.
- r3 (implementer): rebased on `c764bc5b`, patch reviewed (no defect) and applied; head `5dd9a6af`; jest 15807 / 2 skipped, G-S340 2/2, G-S92 1/1. Commits `e8dfc2a6`, `19b18394`, `fc56a725`, `0f11b47c`, `5dd9a6af`. Product file byte-identical to the reviewer's patched one, so r2's real-Obsidian race and fuzz results carry.
- Gates: `5dd9a6af` (on 7.0.5) full battery green, lifecycle 65/65, e2e 1026/1033. Rebased on 7.0.6 (`ab65144c`) -> `f0473b5b`: tsc, lint, lint:review 0/42, jest, build green; lifecycle 65/65; e2e 1027/1034, 0 failed, 7 known-bug, 564/564. Rebased on #347 (`e7367bd2`, harness and docs) -> `f657ae67`, `src/` identical to `f0473b5b`; tsc, lint, lint:review, jest, build and part 7 re-run there (a first run started while the rebase had stopped on a README conflict; aborted and discarded).
