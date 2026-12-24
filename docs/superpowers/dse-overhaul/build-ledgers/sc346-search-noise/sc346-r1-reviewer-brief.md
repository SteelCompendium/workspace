# SC-346 round 1: reviewer brief

You are reviewing work you did not write. Decide whether it can land on main, which feeds a public site. Find what is wrong by running it, not only by reading.

## Context

- Read first, in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc346-search-noise/`: `sc346-decisions.md` (cause and rulings R1 to R4), then `sc346-r1-implementer-brief.md` (the task and the build commands). Form your own view of the diff before you open `sc346-r1-implementer-report.md`. Workers never call the tracker.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc346-search-noise`. The shas and diff bases are in the message that sent you here. Do not edit, commit, push, land or deploy. Restore generated files as the implementer brief describes; all trees must end clean.
- The "Working rules" section of the implementer brief applies to you too, with your own scratch folder `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r1-review`.

## What to check

1. Build the branch yourself, run `mkdocs build`, and compare the search index with the base index named in the message that sent you. Exactly the entries opened by headings inside embedded cards are gone, and only the five Read landing entries changed. `sc346-index-diff.py` in the ledger dir does this, but the owner wrote it; check its answer with a method of your own.
2. No text became unfindable. Take text from inside the embedded cards on the three project pages and the first paragraph of every Read chapter, and confirm each is still found from its own page.
3. The heading rewrite: attributes in any order or quoting, headings split over lines, a `>` inside an attribute value, headings inside code samples, uppercase tags, cards nested in cards. Say which of these the site's real content contains.
4. The landing pages: markup, look and behavior are unchanged at desktop and phone width, in both color schemes, including keyboard use and any script that acts on card grids. Card links still work after in-site navigation (`navigation.instant`), not only on a fresh load.
5. Section links into the pages with embedded cards still open at the right spot, and every page's heading ids are unchanged.
6. Is R2 right in practice? Try searches a reader would type for a book, a chapter and a chapter's opening words, on base and new, and report any that got worse.
7. Do the new tests fail when the fix is taken out? Take out each half separately, in a scratch copy.
8. Run the gates in the implementer brief yourself, including the search bench unpatched and with `sc346-v2.patch`, alone and together with `sc345-v2.patch` in both orders.
9. The CHANGELOG bullet, comments and docs are true, and the bullet says what a reader sees.

## Return

Your harness may block a report file; if so, return the findings inline. Otherwise write `sc346-r1-reviewer-report.md` in the ledger dir, opening with a summary of 10 lines or fewer.

Your final text goes to the ticket-owner, not to a person: verdict (land, or fix first), then each finding with severity, file:line, how it fails, and the fix you suggest. Report everything you find, small things included, each marked with its severity; the owner decides what is fixed. Then the numbers you measured, what you did not check, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
