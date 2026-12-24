# SC-759 independent review brief

## 1. Context
- Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc759-unified-perks-rewards-chapters/decisions.md. Implementer's brief and report: sc759-brief-r1.md and
  sc759-impl-r1-report.md in the same folder. Treat their claims as unproven.
- Code: W=/home/scott/code/steelCompendium/worktrees/sc759-unified-perks-rewards-chapters. Diffs: `git -C W/steel-etl diff origin/main...HEAD`, `git -C W diff origin/main...HEAD`.
- You did not write this code. Do not edit tracked files or commit; work on copies for mutation checks. Never touch the issue tracker.

## 2. Task
Spec: D1-D6 in the ledger (D6 added after round 1; round 2 report: sc759-impl-r2-report.md). Execute and probe, do not only read:
1. Generate base (steel-etl 941f3e9 or the current merge base) and branch output yourself with `gen --config pipeline.yaml --all` and compare: en/books, all six unified formats, SCC API, scc-to-path.json.
   Every difference must follow from D1. All 5 chapters present in all 6 formats, right content, right `scc`.
2. Links: check every relative link in unified md-linked and md-dse-linked and every `_index` entry against the files on disk, base against branch. Check links inside the moved chapters.
3. Plugin (F2 is my reading; prove or refute it): run the real `SccResolver` from W/draw-steel-elements/src/refs/SccResolver.ts (its jest fakes are in test/) against the new md-dse tree: all five
   codes must resolve to their own book's file, and against the base tree show what they resolved to. Also read CompendiumIndex, CompendiumSyncService and CompendiumMigration
   for anything that breaks when `chapter/perks.md` disappears and two files named `perks.md` sit in different folders. What does a user with an already synced vault get?
4. Edge cases: book order reversed, a code whose book is not in the config, the same code twice, a clash that remains after the rule (gen must fail before it destroys good
   output, or say what state it leaves), `gen` without --all, a second locale.
5. Mutation check: revert parts of the fix in a scratch copy; the new tests must go red for the right reason.
6. Docs and CHANGELOG bullet: true, plain, current state. Anything else in the repo that states the old rule (grep)?
7. Commits: no AI attribution or co-author trailers, pointer matches steel-etl HEAD, nothing generated committed, no other submodule touched.

## 3. Gates
`go build ./...`, `go vet ./...`, `go test ./...` in steel-etl through `devbox run -c W -- bash <script file>`; record exit codes inside the script file (devbox eats `$?` inline). Expected rc 0,
every package ok. Site: `./steel-etl site --config ../v2/site.yaml` (NEVER pipeline.yaml: it can empty the tree), base against branch: 0 differences in v2/docs.
Restore generated dirt afterwards: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`,
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`. End with a clean `git status --short` everywhere.

## 4. Rules
- `git -C <absolute path>` for every git command. Private scratch folder /tmp/claude-1000/s/281410877227/scratchpad/sc759-review/ . Write tool for scratch files. No `rm` with a variable or glob.
  No pkill/killall by pattern.
- Blocking foreground calls only, output to files. No background jobs or monitors. No wait-loop on a scratch filename.
- You cannot message me: for input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## 5. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc759-unified-perks-rewards-chapters/sc759-review-report.md, opening with an executive summary of at most 10 lines; if the write is
blocked, return it inline. Findings by severity (HIGH/MEDIUM/LOW/INFO) with file:line, failure scenario and prescribed fix. Final text: raw facts for the ticket-owner
(verdict, numbers, artifact paths), no prose.
