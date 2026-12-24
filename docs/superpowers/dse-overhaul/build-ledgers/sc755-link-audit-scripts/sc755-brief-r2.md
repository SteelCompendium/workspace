# SC-755 round 2: fix brief (implementer)

Same worktree W, footguns, scratch rules and return contract as LEDGER/sc755-brief-r1.md. Read the "Review r1" section of
LEDGER/decisions.md for the rulings.

## Step 0
`git -C W/steel-etl fetch origin`, then rebase onto origin/main (01c7be5 or later; SC-756 edited docs/linking-guide.md and the
Heroes source; a trial merge had no conflicts). Keep both sides' guide text. If the guide text that came in uses `scc:` as a
live link format or names a deleted script, correct it.

## Findings to fix (reviewer's words)
M1. Half-generated data or a partly unreadable book exits 0 (`scripts/link_audit.py:108-110`, `:311-314`)
- Half-generated data: with `--data` holding only `kit/`, the Heroes run exits 0 with "25 codes. Unlinked: 23 occurrences".
  The full data gives 3378. The per-book check needs only one code.
- Unreadable links: I changed the links from line 100 on to `scc.v1.1:`. The run exits 0 with "34 scc links" and 11125
  "unlinked", so linked terms count as unlinked again.
- `scc.v2:` works. A book where every link is unreadable does error.
- Fix, data: exit with an error if the book links to codes of a harvested book that have no harvested name. Full fresh data
  misses only `chapter/rewards` and `chapter/perks`, so exempt `chapter/`. The kit-only folder misses 1122 of 1147. The main
  workspace's current data is stale and misses at least 4 more, so it would also be caught.
- Fix, links: exit with an error if any `](scc` target is not matched by `LINKSPAN`.
M2. Names under 4 characters are dropped without a word in the output (`:139`, `:350`)
- `--type religion.god` lists 7 gods and never mentions Val, Ord or Kul. Heroes has 61 unlinked uses of those three. In
  Monsters the default report shows "Hags" (13) and "Hag's" (8) but not "Hag" or "Ram". The rule is only in the docstring and
  `--help`. A reader of the report concludes those names are done.
- Fix: keep the rule, and print one line such as `Not searched (under 4 characters): Kul, Ord, Val; use --term`.
M3. Irregular plurals and inverted names are never matched (`:123-131`)
- Inverted names: `monster.group/elf-high`, `elf-wode` and `elf-shadow` are named "Elves, High" and so on, which prose never
  uses. Unlinked and unreported in Monsters, even with `--terms-from all`: high elves 17, wode elves 18, shadow elves 14,
  liches 10, werewolves 6, wolves 6. In Heroes: shadow elves 3, liches 2, wolves 2.
- Fix: in `variants()`, add f to ves, add "es" after s/x/sh/ch, and turn "X, Y" into "Y X". Add a test for each.
L1. Tests miss parts of the matching rules (`scripts/test_link_audit.py`). Mutants that survived: longest-first order, both
  word boundaries, both possessives, -ies plurals, hyphen to space, `--book` ignored, `--terms-from all` ignored, monster or
  religion dropped from the default types, common-word flag. Fix: add one text-and-expected-matches table test and one
  `--book monsters` test.
L2. `| head` prints a BrokenPipeError traceback (`:258`, `:409`). Fix: handle `BrokenPipeError` in the `__main__` block.
L3. `--type ''` is accepted (`:346`). It matches every code, while `--term ''` is refused. Fix: refuse it the same way.
L4. Source frontmatter is scanned. Heroes L5 `title: Draw Steel Heroes` is reported. Fix: skip the leading `---` block.

## Owner additions
- M1 data message: name the first few missing codes, and say that the data is incomplete or out of date (run gen) or that the
  link's code is wrong. The `chapter/` exemption gets a comment naming SC-759, which fixes the cause.
- M1 also holds with `--terms-from`: check only the books that were harvested. `--term` reads no data, so only the link check
  applies there.
- M2 also covers forms: "Hag" itself is missing while "Hags" is reported, so the line must name such names too.
- scripts/link_apply.py: its heading pattern stops at 6 `#`; make it match any number, as link_audit.py does.
- Out of scope, do not touch: L5, L6 and L7 of the review, SC-759 (chapters in the unified data), any book source.

## Checks (state the numbers)
- Each finding: the reviewer's reproduction before and after. For fresh data, run gen in a scratch copy, not in W.
- New counts for the four books beside the round 1 counts (3378 / 2516 / 742 / 808), with every change explained. The rebase
  alone changes Heroes, so measure that first.
- The terms M3 lists: occurrences now reported.
- link_apply.py, on a scratch copy: a rule that would hit an H7 heading leaves it alone; the same rule still links prose.
- Mutate the script in scratch for each surviving mutant in L1: the tests now fail.
- unittest; `go build ./...`, `go vet ./...`, `go test ./...` on the rebased branch.

## Return
Report: LEDGER/sc755-impl-r2-report.md, summary of at most 10 lines first. Run everything in the foreground; do not end your
turn waiting on a background job. Commit messages carry no AI attribution. Do not push, do not touch the superproject pointer.
