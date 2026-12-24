# SC-777 round 1: reviewer brief

You are reviewing work you did not write. Decide whether it can land on main, which feeds a public site. Find what is wrong by running it, not only by reading. The change is small: two build passes move to a later point, so spend the effort on what else depended on the old order.

## Context

- Read first, in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc777-other-summoners-heading-markup/`: `sc777-decisions.md` (cause and rulings R1 to R4), then `sc777-r1-implementer-brief.md` (the task and the build commands). Form your own view of the diff before you open `sc777-r1-implementer-report.md`. Workers never call the tracker.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc777-other-summoners-heading-markup`. The shas and diff bases are in the message that sent you here. Do not edit, commit, push, land or deploy. Restore generated files as the implementer brief describes; all trees must end clean.
- The "Working rules" section of the implementer brief applies to you too, with your own scratch folder `/tmp/claude-1000/s/281410877227/scratchpad/sc777-r1-review`.

## What to check

1. Build the branch and its base yourself (gen, site, `mkdocs build`) and compare all of `data`, `v2/docs` and `v2/site`. Only the Other Summoners chapter should change, and only by losing the preview sections and "Summoned by" lines.
2. The chapter still holds everything the book does: each summoner's stat block, the Devil Detective's advancement features and all 17 minions. Compare with `W/steel-etl/input/summoner/Draw Steel Summoner.md`. Look at the page in a browser at desktop and phone width, in both color schemes.
3. Scan the built site for literal heading markup in rendered text on any page.
4. Anything that read the augmented leaf pages before embedding: the bestiary search page, the kit tile, index cards, search coverage, the scripts in v2 (`sc-chrome.js`, `sc-encounter.js`, `sc-export.js`) and the tests under `v2/tests` that look for back-links.
5. If the second leaf-card walk was removed: does any pass between the index and `embedItemCards` still change a leaf page? Decide from the code, not only from identical output.
6. Do the new tests fail when either pass is moved back? Try each separately, in a scratch copy.
7. Run the gates in the implementer brief yourself, including the search bench.
8. The CHANGELOG bullet, comments and docs are true, and none still describes the old order.

## Return

Your harness may block a report file; if so, return the findings inline. Otherwise write `sc777-r1-reviewer-report.md` in the ledger dir, opening with a summary of 10 lines or fewer.

Your final text goes to the ticket-owner, not to a person: verdict (land, or fix first), then each finding with severity, file:line, how it fails, and the fix you suggest. Report everything you find, small things included, each marked with its severity; the owner decides what is fixed. Then the numbers you measured, what you did not check, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
