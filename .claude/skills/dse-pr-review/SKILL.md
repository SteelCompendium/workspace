---
name: dse-pr-review
description: Use when reviewing, merging or holding an outside contributor's pull request on draw-steel-elements (the DSE Obsidian plugin) — "review the open PRs", "can we merge these", a PR that conflicts with develop, a red PR check, or deciding whether a PR fits a patch release
---

# DSE PR Review

## Overview

Contributor PRs on `SteelCompendium/draw-steel-elements` are mostly written with an AI
assistant: tidy, tested, and usually right. The review's job is the part a tidy diff
hides: what the change does to notes that released versions already saved, whether it is a
fix or a feature, and whether its tests would fail without it. Procedure distilled from the
2026-12 batch (#313-#338, 7.0.4): 14 merged, 2 held.

**Background:** `draw-steel-elements/CONTRIBUTING.md` (the rules contributors are held to),
`dse-verify` (the gates), `docs/working-preferences.md` (release and merge standing orders).

## Per PR

1. **Shape.** Targets `develop`, links an issue, does not touch `CHANGELOG.md`,
   `manifest.json`, `versions.json` or the version in `package.json`. The PR body carries a
   `## CHANGELOG entry` section; if it is missing, write the entry yourself at release.
2. **Read the whole diff**, and the code around it, not only the hunks.
3. **Run it.** Check the branch out in a scratch worktree and run the tests it adds, then
   the suites for the area it touches. Then the negative control: revert only the `src/`
   change and confirm the new tests go red. A test that stays green proves nothing.
   PRs that touch the same area are reviewed as a combined tree too (merge them locally in
   the order you would land them, run jest once on the result).
4. **Ask the three questions** below.
5. **Verdict:** merge, hold, or ask for a change. One reviewer subagent can take a group of
   related PRs; give it the PR numbers and the questions, not your conclusion.

## The three questions

| Question | Why | Hold example |
|---|---|---|
| What happens to a note or vault that a RELEASED version wrote? | The diff's tests use fresh fixtures. Saved data in the old shape is the case nobody wrote a test for | #329: a plain `captain_of` on the second of two same-named squads was re-read as squad 1 and saved that way |
| Can it destroy or rewrite user content on a wrong guess? | Sync, migration and trash paths decide by hash or name; a file edited before the baseline existed looks "unchanged" | #337: offered to trash files the user edited before 7.0 |
| Is it a fix or a feature? | New syntax, a new window, a new setting or a new command is a minor. A requested patch release does not take it | #329 (new `(squad N)` syntax), #337 (new window) |

A PR that would turn a requested patch into a minor is **held and reported to Scott, not
merged**. Do not post the findings on the PR until he says so.

## Merging

```bash
gh pr merge <n> -R SteelCompendium/draw-steel-elements --squash \
  --match-head-commit <FULL 40-char sha> \
  --subject "<type>: <what changed> (#<n>)" --body "<plain body, Fixes #<issue>>"
```

- **Full sha.** A truncated one fails the match (harmlessly, but nothing merges).
- **Explicit subject and body.** The default squash body carries the contributor's commit
  trailers; write your own, with no AI attribution of any kind.
- **Close the issue by hand.** `Fixes #N` does not auto-close on a merge to `develop`.
- **Conflict with develop:** if the PR allows maintainer edits, rebase it yourself and
  `git push --force-with-lease` to the contributor's branch. Do it for a small, obvious
  conflict (an import line, a test-file header); ask the contributor for anything that
  needs a decision. Re-run the PR's tests after the rebase, then merge the new head sha.
- **Order:** merge related PRs one at a time and let CI start on each new develop head;
  later PRs in the group usually need a rebase.

## Red checks on a PR

A first-time contributor's run may be waiting for approval, not failing. For a real red,
read the failing job's log before blaming the PR: compare the failing test id with the open
flake issues (there is no label; search the issues for the scenario or test id, e.g.
`G-S61` or `SET-X03`). A known flake is re-run, and the run is added to that issue's count. An e2e or lifecycle red in a test the PR's area touches is the PR's until shown
otherwise.

## After a batch

- Report to Scott: merged (PR, squash sha, issue closed), held (PR, the concrete failure,
  the smallest fix that would unblock it), and any new issues filed from the review.
- Bugs found next to the diff but not caused by it become GitHub issues, not review
  comments.
- Releasing what was merged is a separate step with its own explicit go
  (`docs/working-preferences.md`).

## Common mistakes

- Trusting a green PR check as the review. CI runs the contributor's tests on fresh
  fixtures; it cannot answer the three questions.
- Reviewing each PR of a stack alone and never running the combined tree.
- Merging with the default squash message.
- Leaving the linked issue open after the merge.
- Posting a hold's findings on the PR before Scott has seen them.
