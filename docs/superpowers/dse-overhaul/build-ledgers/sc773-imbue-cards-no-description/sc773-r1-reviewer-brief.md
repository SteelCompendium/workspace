# SC-773 round 1: reviewer brief

You are reviewing work you did not write. Decide whether it can land on main, which feeds a public site. Find what is wrong by running it, not only by reading.

## Context

- Read first, in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc773-imbue-cards-no-description/`: `sc773-decisions.md` (cause and rulings R1 to R3), then `sc773-r1-implementer-brief.md` (the task and the build commands). Form your own view of the diff before you open `sc773-r1-implementer-report.md`. Workers never call the tracker.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc773-imbue-cards-no-description`. The shas and diff bases are in the message that sent you here. Do not edit, commit, push, land or deploy. Restore generated files as the implementer brief describes; all trees must end clean.
- The "Working rules" section of the implementer brief applies to you too, with your own scratch folder `/tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-review`.

## What to check

1. Build the branch yourself and compare with the base output (`/tmp/claude-1000/s/281410877227/scratchpad/sc773-owner/docs-base` and `data-base`, built from steel-etl 87e1b87; rebuild the base if the branch now sits on a later main). Every changed file has a reason that follows from R1 or R2. The data files do not change.
2. Compare all 20 cards (16 projects, 4 rules) with the book source, using your own script: right text, right goal, roll, prerequisite and source, links that open the right page, no stray markup.
3. Reading the template back: try text with quotes, ampersands, brackets, backticks, backslashes and non-ASCII characters, a page with no template, and a page whose own text contains the word `template`.
4. The rule for which pages are converted whole: Imbue Armor, Implement and Weapon still are; Crafting Projects is not; Imbue Treasure, the Books chapter and the Research Projects page are unchanged. Look for any page the new condition treats wrongly.
5. The Crafting Projects page: no words lost, added or reordered against the base; no project doubled or missing; heading ids that other pages link to still exist. Check links into and out of it over the whole built site.
6. Do the new tests fail when the fix is taken out? Take out each half separately, in a scratch copy.
7. Run the gates in the implementer brief yourself, including the search bench. Open the changed pages in a browser at desktop and phone width and look at them.
8. The CHANGELOG bullet and docs are true and say what a reader sees.

## Return

Your harness may block a report file; if so, return the findings inline. Otherwise write `sc773-r1-reviewer-report.md` in the ledger dir, opening with a summary of 10 lines or fewer.

Your final text goes to the ticket-owner, not to a person: verdict (land, or fix first), then each finding with severity, file:line, how it fails, and the fix you suggest. Report everything you find, small things included, each marked with its severity; the owner decides what is fixed. Then the numbers you measured, what you did not check, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
