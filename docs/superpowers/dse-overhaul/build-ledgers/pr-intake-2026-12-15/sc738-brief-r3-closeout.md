# SC-738 r3 — close-out chore (two file edits, one commit)

You are a chore worker for ticket SC-738. You never call Linear; GitHub is untouched; **no `git push`**, no tags.
Every git command is `git -C <absolute path> …`. Create/modify files with the Edit/Write tools. No `rm`.

Tree: superproject worktree `/home/scott/code/steelCompendium/worktrees/sc738-closeout` (branch `sc738-closeout`,
HEAD should be `d047c599`). Every path you write must start with `/home/scott/code/steelCompendium/worktrees/sc738-closeout/`
— **never write anything under `/home/scott/code/steelCompendium/workspace/`** (you only READ one file from there, step 2).

## Step 1 — date the 7.0.2 CHANGELOG entry

File: `/home/scott/code/steelCompendium/worktrees/sc738-closeout/CHANGELOG.md`.

a. Under `## Unreleased`, find the bullet that starts
   `- **DSE plugin 7.0.2 (prepared, not released): the initiative tracker gets a statblock button,` (around line 24).
   Cut that whole bullet (it is one long line) out of `## Unreleased`, together with one adjacent blank line so the
   section keeps single blank lines between bullets.
b. In the cut text, replace `**DSE plugin 7.0.2 (prepared, not released): ` with `**DSE plugin 7.0.2: `. Change
   nothing else in it.
c. Insert a new section immediately ABOVE the line
   `## 2026-12-14 — Ancestry Quick Build traits are links (steel-etl cb2f05c, v2 86f1b88990)`:

       ## 2026-12-15 — DSE plugin 7.0.2 released (draw-steel-elements 59292597)

       <the edited bullet>

   (heading, blank line, bullet, blank line, then the existing 2026-12-14 heading).

Verify with `git -C <tree> diff` that the diff is exactly: one bullet removed from Unreleased, one 3-line section
added, and the only text change inside the bullet is the `(prepared, not released)` removal.

## Step 2 — re-sync the ledger copy

Copy the content of
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/decisions.md` (read it) to
`/home/scott/code/steelCompendium/worktrees/sc738-closeout/docs/superpowers/dse-overhaul/build-ledgers/pr-intake-2026-12-15/decisions.md`
(overwrite). Also copy `sc738-pr309-comment-draft.md` and `sc738-brief-r3-closeout.md` from the same source dir into
that build-ledgers dir.

## Step 3 — commit

Stage ONLY `CHANGELOG.md` and the files under `docs/superpowers/dse-overhaul/build-ledgers/pr-intake-2026-12-15/`.
Do NOT stage any submodule pointer. Commit message (no trailers of any kind):

    docs(changelog): DSE 7.0.2 released 2026-12-15; SC-738 ledger close-out

## Report

Final text (to the ticket-owner, raw facts): commit sha, `git -C <tree> show --stat HEAD`, the CHANGELOG diff hunk
headers, and `git -C <tree> status --porcelain`. If any step's anchor text is not found exactly, stop and report
`STATUS: NEEDS_CONTEXT` with what you saw. If the report needs a file, return it inline instead.
