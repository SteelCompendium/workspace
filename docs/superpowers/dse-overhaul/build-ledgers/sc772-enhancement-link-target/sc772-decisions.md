# SC-772 decisions ledger

Ticket: 62 links on "enhancement" in the Heroes book open the Imbue Armor page. Worktree `/home/scott/code/steelCompendium/worktrees/sc772-enhancement-link-target`, branch `sc772-enhancement-link-target` in every submodule. Bases: steel-etl f5297a4, workspace f81760fe.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so flag any v2 change.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the source at f5297a4)

- 62 links use `rule.treasure/enhancement`, all in `Draw Steel Heroes.md`. The code sits on `##### Imbue Armor` (line 23036).
- The general rules on enhancements (levels, kit requirement, Roman numerals, item types) are the text of `#### Imbue Treasure` (23023), which already has the code `project/imbue-treasure`. Its page also shows Imbue Armor, Imbue Implement and Imbue Weapon in full.
- `rule.treasure/implement` sits on Imbue Implement, whose first sentence defines implements.
- Imbue Weapon (23340) has no code, so no page.
- `rule.treasure/enhancement` is also the `granted_by` of Dragon's Fire, an armor enhancement's ability (SC-323).
- An alias (`@scc-alias`) works in the link resolver and the API, but the site builder writes no `/scc/<alias>/` page, and no code uses one today.

## Owner rulings

- R1: "enhancement" opens **Imbue Treasure** (`mcdm.heroes.v1/project/imbue-treasure`). This is the existing convention in `rule-term-mapping.md`: a term links to the section that defines it, and when that section already has a code, the term reuses it. The glossary sentence has no page of its own.
- R2: in Imbue Treasure's own text (between its heading and the Imbue Armor annotation) "enhancement" becomes plain text, because the link would open the page it is on. Sections almost never link their own term (10 such links in the whole book, by the owner's count over rule and project sections), and SC-760 did the same for Disciple of the Green. Links in the nested sections (Imbue Armor, Implement, Weapon) and everywhere else, the glossary headword included, are re-pointed, per the linking guide's "nested child sections" rule.
- R3: no existing code moves. `rule.treasure/enhancement` stays on Imbue Armor and `rule.treasure/implement` on Imbue Implement. Codes are permanent links; moving one would change what a saved link opens and would break its `/scc/` page unless the site builder learned aliases. Cost: the code for Imbue Armor keeps an odd name, which readers do not see.
- R4: Imbue Weapon gets its own code, `rule.treasure/imbue-weapon`, so all three item types have a page. Additive: registry 3,109 to 3,110, heroes 1,975 to 1,976.
- R5: line 29352, "the Imbue Treasure project": link the name too, per the guide's "link when a project is named in prose outside its own section".

## Progress
- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc772-r1-implementer-brief.md.
- 2026-12-24: round 1 done. steel-etl 516546f + 61b572b on f5297a4, superproject bbadd7a9 on f81760fe. The author reports: 48 links re-pointed, 14 now plain text, source otherwise identical; one code added; 0 broken links; the search check passes with no regression (the author's 98.2% to 98.4% is a different sample, see F3); all gates pass. Both screenshots checked by the owner: the Imbue Weapon page and the treasure rules list look right.
- Side effect accepted: in the data files the weapon rules move from the `project/imbue-treasure` entry to the new `rule/treasure/imbue-weapon` entry. Armor and implement already work this way, and the CHANGELOG says so.

## Rulings on the round 1 follow-ups

- Line 4285, "described in Imbue Treasure in Chapter 12", names the project without a link: FIX NOW, before the review (same rule as R5).
- The treasure rules list is ordered by code, so it reads Armor, Weapon, Implement: DROPPED. Changing it means a list-order rule for one page.
- The three Imbue cards on that list have no description: FILED as SC-773 (Backlog, related). It is older, has its own cause in the list builder, and also affects Crafting Projects.
- Stale line numbers in rule-term-mapping.md: DROPPED. That table is a dated record of where the codes were first placed.
- 2026-12-24: the line 4285 link is in. steel-etl cafb199 on f5297a4, superproject 0fde3cbb on f81760fe. Tests pass. Review dispatched on this tip.

## Rulings on the review findings (2026-12-24)

Review of cafb199 / 0fde3cbb: approve with one small fix. Returned inline (its harness blocked the report file). It rebuilt base and branch itself: 0 broken links or anchors, the three `/scc/` pages open what they should, no unexplained change, all gates pass.

- F1, four plain "enhancement" mentions in Imbue Armor's opening paragraph (line 23038), which the matching Implement and Weapon paragraphs link: FIX NOW. They were plain because the word's code sat on that section.
- F2, 42 links on the Imbue Treasure page reopen that page, from the armor, implement and weapon sections shown on it: DROPPED. The separate pages need them, the base had 56 to Imbue Armor there, and other pages do the same (Tests has 79).
- F3, the search figure 98.2% to 98.4% comes from a different sample, not a better result: ACCEPTED. The claim is "passes, no regression". Correcting the round 1 progress line above.
- F4, the corpus tests skip if the book sources are missing: DROPPED, same as the neighboring lint; the sources are in the same repo.
- F5, small doc errors (md-dse-linked missing from the format list, "each is a rule code", row order): FIX NOW. The CHANGELOG's "in the data files" gets the md-linked exception.
- F6a, five Monsters "Project Sources" lines name enhancements, and the treasures beside them, without links: FILED as SC-774 (Backlog, related).
- F6b, "Stop Right There" and "Nova" have no codes: DROPPED. Uncoded quoted abilities are common in the treasure and title sections, not specific to Imbue Weapon.
- R2 stands as a choice for this section. The reviewer counts 213 own-term links when subsections are included, so it is not to be cited as a general convention.
- 2026-12-24: round 2 done. steel-etl 87e1b87 on f5297a4, superproject d70b7bab on f81760fe. F1 and F5 in; all gates pass. Scoped re-review of the delta sent to the round 1 reviewer, who wrote none of it.
- 2026-12-24: re-review of the round 2 delta passed, no findings (returned inline). The final mkdocs build, link check and search check on this tip are the author's runs; the reviewer ran its own on cafb199, four links earlier.
- LAND-READY: steel-etl 87e1b87 on f5297a4, superproject d70b7bab on f81760fe. No v2 change, no patch. Ticket comment: sc772-comment-1.md.
