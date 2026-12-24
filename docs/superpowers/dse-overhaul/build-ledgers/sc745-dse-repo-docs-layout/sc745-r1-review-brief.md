# SC-745 review brief: are the corrected developer docs true?

You are independent: you did not write this change. You report findings; you fix nothing, commit nothing, push nothing, and never
touch the tracker (Linear or GitHub).

## Context

- Ledger with the scope rulings: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc745-dse-repo-docs-layout/sc745-decisions.md`
- Implementer's brief and report, same folder: `sc745-r1-brief.md`, `sc745-r1-report.md`. Treat the report as claims to test.
- Repo under review: `/home/scott/code/steelCompendium/worktrees/sc745-dse-repo-docs-layout/draw-steel-elements`, branch
  `sc745-dse-repo-docs-layout`. The change is `git -C <repo> diff origin/develop...HEAD`.

Ticket ask, verbatim: "Fix: rewrite the stack line and file tree from the current tree, and drop or update the Vue glossary
entries." The owner widened it to every current-state page in `.repo-docs/`, because `CONTRIBUTING.md` sends contributors there.

## What to check

1. **Truth.** Take every sentence, table row, tree entry and diagram box that the diff adds or changes, and check it against the
   code. Open the file it names. A wrong new statement is worse than an old stale one.
2. **What was missed.** Read the pages in full as they now stand (`index.md`, `project.md`, `architecture.md`, `conventions.md`,
   `development.md`, `integration.md`, `ci-cd.md`, `troubleshooting.md`, `font-sizes.md`, `decisions/README.md`, `AGENTS.md`) and
   list statements that are still false at HEAD, with the code that disproves them.
3. **What was lost.** Read the removed lines. Name any true and useful fact that is now in no document.
4. **Follow the "add an element" steps** in `development.md` and `architecture.md` on paper against `src/elements/counter/` and
   `main.ts`. Would a contributor who follows them end up with a registered, working element? Do the two pages agree?
5. **Links.** Check every relative link and `#anchor` in `.repo-docs/`, `AGENTS.md`, `CONTRIBUTING.md` and `README.md` with your
   own script, not the implementer's. Check that headings cited from code still exist (`git -C <repo> grep -n "repo-docs"`).
6. **Scope.** Only `.md` files changed; no ADR body in `.repo-docs/decisions/` changed; features behind the `experimental` switch
   are marked as held back; the commit has no Co-Authored-By line and no AI attribution.
7. **Gates.** Read the implementer's logs and confirm the summary lines and that the two pairs of build hashes match. Re-run only
   what the logs leave in doubt. Do not run lifecycle, e2e, shots, freeze or parity.

## Rules

- Never write under `/home/scott/code/steelCompendium/workspace/` except your report. Use `git -C <absolute path>`; never
  `cd X; git ...`. Leave the worktree as you found it.
- Go, node and python run only through `devbox run -c <repo absolute path> -- bash <script file>`; no `cd` inside a compound command.
- Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-review/`, file names starting `sc745-rev-`. Use the Write tool for
  scratch files. The parent folder is shared: do not read or delete anything else there, and never key a wait on a scratch file.
- Foreground calls only, long output redirected to a file. No background jobs or monitors. No `rm` with a variable or glob.
  No `pkill`/`killall`.
- You cannot SendMessage the owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question.

## Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc745-dse-repo-docs-layout/sc745-r1-review.md` (return it inline
if the write is blocked). Open with an executive summary of at most 10 lines: the verdict (APPROVE or CHANGES) and the count by
severity. Then the findings, each with severity, doc file:line, the code that disproves it, and the exact replacement text.
Severity: HIGH = would send a contributor to wrong code or a wrong procedure; MEDIUM = false but low cost; LOW = wording. Say
what you did not check.

Your final text goes to the ticket-owner, not a human: verdict, counts, HIGH and MEDIUM findings in one line each, report path.

## Base (2026-12-24)

The branch sits on develop 480d0381 (GitHub #266). Expected gates there: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors /
42 warnings; jest 15886 passed / 2 skipped; `main.js` sha256 40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9.
Confirm that #266's edit to `.repo-docs/integration.md` survived the rebase, and that gate logs date from after it.
