# SC-783 decisions ledger

Ticket: on the ability cards of Edict of Perfect Order (Censor), Muse of Fire (Elementalist), Counterstrategy (Tactician) and Doubt (Talent), the text reads "(see \*Draw Steel: Monsters\*)" with an asterisk at each end. Expected (ticket): "It should be in italics without asterisks." The same cards appear on the four class pages, on one class feature page each, and in the Classes chapter under Books: 16 places on 13 pages. Found during SC-779.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc783-monsters-title-asterisks`, branch `sc783-monsters-title-asterisks` in every submodule. Bases: steel-etl 88c43e9, workspace 100b0db4.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code at the bases)

- `richInline` in `steel-etl/internal/site/ability_cards.go` escapes text and renders bold and links, not single-asterisk italics. Ability cards and featureblock cards (`featureblock_page.go`) both use it.
- `traitInline` in `trait_cards.go` does render italics, as `<em>`, with `traitItalicRe` (`\*([^*\n]+)\*`), after bold and before links. Its comment says richInline "deliberately omits italics".
- Source lines in `input/heroes/Draw Steel Heroes.md`: 5406 (Edict of Perfect Order), 9356 (Muse of Fire, inside a power roll tier), 14785 (Counterstrategy), 16177 (Doubt). The book text is correct; the fault is only in the site renderer.

## Owner rulings

- R1: fix `richInline`, not the four texts. It renders `*text*` as `<em>text</em>`, after bold and before links, as `traitInline` does. Both use one shared pattern.
- R2: the pattern asks for a non-space character just inside each asterisk, so a lone or spaced asterisk ("2 * 3 * 4") stays as it is. This also applies to trait cards, where the output for the current books must not change.
- R3: `richSb` (stat block cards) stays without italics. SC-779's ruling R2 gives the reason: nothing on the site needs it, and it is a port locked by a golden test.
- R4: no v2 change is expected.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc783-r1-implementer-brief.md.
- SC-782 is in progress in steel-etl at the same time and also edits `ability_cards.go` (`actionInfo`) and CHANGELOG.md. Whichever lands second rebases.
- 2026-12-24: round 1 done, steel-etl 88f8b99 on 88c43e9, superproject f033663e on 100b0db4. The author reports: data identical, exactly the 16 expected places in 13 docs files changed, 8 search entries changed (asterisks gone only), all gates pass, bench 98.4%.
- R5: an asterisk pair inside a link's target would now be turned into a tag inside the `href`. Trait cards already did this for italics, and both helpers do it for bold. No text in the books, data or site has an asterisk in a link target. DROPPED, no live case.
- Independent review dispatched on this tip, brief sc783-r1-reviewer-brief.md.
- 2026-12-24 (dispatcher): SC-782 landed. New bases: steel-etl 222024e, workspace current origin/main (CHANGELOG touched). These supersede 88c43e9 / 100b0db4. "Rebase both onto current origin/main and re-run gates before reporting land-ready."
- R6: the rebase is round 2, by the implementer, after the round 1 review returns, together with any findings. The review continues on 88f8b99 / f033663e undisturbed. Round 2 builds base and tip on the new bases and repeats the full comparison, since SC-782 also changes ability cards. A scoped re-review of the delta follows.

## Rulings on the review findings (2026-12-24)

Independent review of 88f8b99 / f033663e: verdict land, one Low (sc783-r1-reviewer-report.md). The reviewer built base and tip itself: data identical, exactly the 16 places in 13 files, all gates pass, bench 98.4%, title italic in light and dark at desktop width and 390px.

- R7 (L1): where the Muse of Fire card sits inside a trait card (3 of the 16 places), the title is a slightly lighter gray than its sentence, because `.sc-trait__body em` in v2 `steel-traits.css` colors all italics in trait cards that way. DROPPED: the text is italic and readable, and a fix would need a v2 patch for a shade. Mentioned in the ticket comment so Scott can ask for it.
- R8: an italic pair that crosses a link's edge gives misnested tags, as it already did on trait cards. DROPPED, no live case (same as R5).
- The reviewer's note on uncommitted changes in the main checkout's draw-steel-elements: expected, Scott's live vault (adapter section 5).
- No code fixes come out of the review. Round 2 (rebase only, R6) sent to the implementer, brief sc783-r2-rebase-brief.md.

## Round 2

- 2026-12-24: rebase done, steel-etl cb77815 on 222024e, superproject 07c1c07d on 9b52f071. The author rebuilt base and tip: data identical, the same 16 places in 13 files, the same 8 search entries, all gates pass, bench 98.4%. Scoped re-review sent to the round 1 reviewer.
- 2026-12-24: re-review of round 2 passed, verdict land, no findings. The reviewer rebuilt base and tip itself; mkdocs, the search comparison and the bench on this tip are the author's runs.
- LAND-READY: steel-etl cb77815 on 222024e, superproject 07c1c07d on 9b52f071. No v2 change, no patch. Ticket comment posted: sc783-comment-1.md. State stays Awaiting until landing.
