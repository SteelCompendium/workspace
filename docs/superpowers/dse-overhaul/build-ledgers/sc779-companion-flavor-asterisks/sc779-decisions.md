# SC-779 decisions ledger

Ticket: on the 14 Beastheart companion pages, the flavor line of the companion's ability shows its Markdown asterisks. Expected (ticket): "the line in italics without asterisks, as on the class ability pages." Worktree `/home/scott/code/steelCompendium/worktrees/sc779-companion-flavor-asterisks`, branch `sc779-companion-flavor-asterisks` in every submodule. Bases: steel-etl 74bea46, workspace 83ad7b1f.

## Scott

- 2026-12-24 (via the dispatcher's launch message): unavailable this session. The owner makes sensible calls, records them here and on the ticket, and flags anything he may want to veto. Never deploy, tag, release or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner, read at 74bea46)

- The companion page is built from the ability's Markdown section by `parseStatblockIslandFeature` (`internal/site/statblock_page.go`). An unlabeled paragraph becomes a nameless entry in `Effects`, and `renderStatblockFeature` (`statblock_card.go`) prints it as `<p class="sb__feat-trailing">` through `richSb`, which handles links and bold but not single asterisks.
- The class ability page (`ability_cards.go`) treats a paragraph that is wholly italic (`isItalicPara`) as the flavor line and prints `<p class="sc-ability__flavor">` right under the head, above the keywords. The CSS for that class (`steel-ability-cards.css`) is already loaded on every page and sets italics.
- In the book the flavor line stands directly under the ability's name, before the keyword table. The stat block card prints it below the keyword and distance rows.
- Same fault, same code, on two more pages: `Browse/class/beastheart` and the Beastheart class chapter under Books hold all 14 cards. 42 lines in 16 files in the last deployed build.
- Those 42 are the only lines with literal single asterisks around text in the site's card markup (regex scan, last deployed build; the implementer repeats it on a fresh build).

## Owner rulings

- R1: the parser gives a feature its own flavor field, filled from a wholly italic paragraph that comes before the feature's keyword table and before any effect. The renderer prints it as `<p class="sc-ability__flavor">` directly under the head, above the keywords, as the class ability page and the book do. This moves the line up; Scott may veto the move.
- R2: `richSb` does not learn general italics. Nothing else on the site needs it, and it is a port locked by a golden test.
- R3: no v2 change is expected.
- R4: two flavor lines that the source has without italics belong to SC-780 (Backlog). Bullet lists flattened to one line in stat blocks belong to SC-314 (Backlog). Both are out of scope.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc779-r1-implementer-brief.md.
- 2026-12-24: round 1 done, steel-etl 117c426 on 74bea46, superproject 6c3156a9 on 83ad7b1f. The author reports: data identical, 42 lines in 16 docs files changed as expected, 14 search entries changed (asterisks gone, line above the keywords), all gates pass, bench 98.4%. Owner read the diff and looked at the Petrify card at desktop width and at 390px: correct.
- Correction to the facts: 58 literal-asterisk lines on the base, not 42. The other 16 are `*Draw Steel: Monsters*` in ability effect and tier text, printed by `richInline` on the ability cards, on 13 pages.
- R5: those 16 are a different renderer and fault. FILED as SC-783 (Backlog, related).
- R6: at 390px the text beside a "Spend" cost is squeezed into a narrow column (v2 CSS, `.sc-ability__enh`; older fault, seen by the owner in the tip screenshot). FILED as SC-784 (Backlog, related).
- Independent review dispatched on this tip, brief sc779-r1-reviewer-brief.md.
- 2026-12-24 (dispatcher): SC-781 landed. New bases: steel-etl ad20ef7, workspace current origin/main (CHANGELOG touched). These supersede 74bea46 / 83ad7b1f. "Rebase both onto current origin/main and re-run gates before reporting land-ready."
- R7: the rebase is round 2, by the implementer, after the round 1 review returns, together with any findings. The review continues on 117c426 / 6c3156a9 undisturbed. Round 2 rebuilds base and tip on ad20ef7 and repeats the full comparison, since SC-781 also changes cards. A scoped re-review of the delta follows.

## Rulings on the review findings (2026-12-24)

Independent review of 117c426 / 6c3156a9: verdict land, two Low test gaps (returned inline). The reviewer built base and tip itself: data identical, the same 42 lines in 16 docs files and nothing else, all 14 texts match the book, all gates pass, bench 98.4%, same look and spacing as the ability page in light, dark, 390px and every stat block preference.

- R8 (L1, L2): test cases for the four untested guards of the flavor rule. FIX in round 2, tests only.
- R9: an italic line directly followed by a tier list with no blank line loses its text, on the base too. No text in the books has this shape. DROPPED, no live case.
- Round 2 sent to the implementer: rebase onto steel-etl ad20ef7 and workspace origin/main (165a2c4b when fetched), R8, then the full comparison and gates again. SC-781 touches only `cards.go` and two test files, none of them in this branch; the superproject may conflict in CHANGELOG.md.

## Round 2

- 2026-12-24: done. steel-etl 88c43e9 (tests) on e29f64e (round 1 rebased) on ad20ef7, superproject 11ee7c88 on 165a2c4b. The author reports the same 42 lines in 16 files, data identical, all gates pass again on the new tip, bench 98.4%. Scoped re-review sent to the round 1 reviewer.
- 2026-12-24: re-review of round 2 passed, verdict land, no findings (returned inline). The reviewer rebuilt base and tip itself; mkdocs and the bench on this tip are the author's runs.
- LAND-READY: steel-etl 88c43e9 on ad20ef7, superproject 11ee7c88 on 165a2c4b. No v2 change, no patch. Ticket comment posted: sc779-comment-1.md. State stays Awaiting until landing.
- For the landing: workspace main has moved past 136a4449 (gh251; f5247797 when last fetched), which bumps draw-steel-elements to 484c31e4. This branch still pins cd331874, unchanged by its own commit. No path changes on both sides. Check after landing that draw-steel-elements still points to 484c31e4.
