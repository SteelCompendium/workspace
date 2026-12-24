# SC-764 round 2: rebase onto SC-766, SC-768 and SC-762, and review fixes if any

Same worktree (W), working rules and return contract as `sc764-r1-implementer-brief.md` in this folder. Any review findings to fix are in the message that sent you here. If the rebase needs more than a mechanical conflict resolution, stop and return the conflict to the owner.

1. `git -C W/steel-etl fetch origin` and rebase the branch (tip 73eea8a, one commit) on `origin/main`, expected 3c507f1. New there: SC-766 (52926cb, echelon Summoner folder cards on the Rivals Browse page) and SC-768 (478caf4, statblock preview cards drop their inner links) and SC-762 (3c507f1, feature cards show an untagged book sidebar as a callout box).
2. Fetch and rebase the one superproject commit (b24374e7) on its `origin/main` (past 8726c4cc), and amend it to pin the new steel-etl tip and name its short sha in the subject. It must end as ONE commit. In `CHANGELOG.md` keep every bullet from both sides. Every submodule pin other than steel-etl must equal `origin/main`'s, with those submodules checked out at their pins.
3. Run gen and site at 3c507f1 without this change (a separate checkout in your scratch folder) and at the rebased tip. Compare docs and data: only `./` added to bare links, no page body with a link the plugin would rewrite, no data difference. Check the links on SC-766's new Rivals cards by name, and any links inside SC-762's callout boxes.
4. Run `mkdocs build` on the rebased tip. Every same-folder link must open the existing page in its own folder (1,931 of 1,931 last time). The missing-page links must be the 1,688 of SC-769 (out of scope), with none new; SC-768 removed the other 15.
5. Run every gate in the round 1 brief on the rebased tip, including the search bench with `--gate`.
6. Restore generated files as in round 1. All trees must end clean, with no co-author or AI attribution lines in any commit. Do not push or land.

Append a "Round 2" section to `sc764-r1-implementer-report.md`. Return the shas, ahead/behind counts against both `origin/main`s after a fresh fetch, the gate numbers, any conflict and how you resolved it, and anything unexpected.

## Review fixes to make in this round

The reviewer found the code correct. All four fixes are text; change no Go code outside comments. After the rebase, commit them in steel-etl as a second commit.

- **F1, `W/CHANGELOG.md`:** replace the SC-764 bullet with this text, exactly:

  > - **Site: links that opened the wrong page now open the right one.** In the Heroes book, "Rewards", "Perks" and similar links opened the Beastheart book's chapters. On the Monsters group pages, names such as "demons", "devils" and "trolls" opened the Monsters book's list of chapters. On the Noble title page, "noble" opened the Noble culture, and on the Defender role page "controllers" and "hexers" opened retainer pages (SC-764)

- **F2, `steel-etl/docs/site-builder.md`:** it says `[demons](index.md)` opened `Read/heroes/`. That was a local build; on the live site it opened `Read/bestiary/`. Say both, since that is the point about walk order. In `internal/site/bare_links.go`, "a Read page" is true of both and can stay.
- **F3, the same two files:** the reason given for running the pass last is overstated, because `.././x/` opens the same page as `../x/`. Say that it runs last so that it covers every page, and that running it earlier would only leave a stray `./` in card URLs.
- **F5, `steel-etl/docs/site-builder.md`:** add one sentence: the pass covers everything under `docs_dir`, so a bare link added to a hand-written page in `v2/docs` (such as `index.md`) is rewritten in that tracked file by the next site build.
- **F6, cleanup:** also run `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`; the checkout alone leaves new untracked API files.

Other steel-etl landings are being held for this ticket, so 3c507f1 should still be `origin/main`. Check again just before you return.
