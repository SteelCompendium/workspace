# SC-755 implementer report, round 1

- Status: DONE. Branch `sc755-link-audit-scripts` in W/steel-etl, rebased onto origin/main 941f3e9; not pushed; superproject untouched.
- Commits: 2977e15 (script + tests + two deletions), 564c39e (guide + README), def08a2 (--type short names, common-word list).
- Gates at def08a2: gen --all exit 0, 0 WARN; go build 0, vet 0, test 0 (8 ok, 0 FAIL, 1 package with no tests); unittest 7/7.
- Old vs new on Heroes: 0 unexplained differences. R5 cases: each one line on stderr, exit 1.
- Candidates, unjudged: heroes 3378 occurrences, monsters 2516, beastheart 742, summoner 808.

## What changed
`diff origin/main --stat`: README.md, docs/linking-guide.md, scripts/link_audit.py (rewritten), scripts/test_link_audit.py (new),
scripts/link_audit_category.py and link_audit_sectioned.py (deleted). No book source, no links, no CHANGELOG.

Choices the brief did not dictate:
- The match pattern is a prefix tree. A flat alternation ran past 120 s over the four books; the tree takes about 1 s a book,
  and its output was byte-identical to the flat version on all four.
- Headings are any number of `#` (link_apply.py stops at 6). Blockquoted headings do not end a section.
- `--skip-section` is repeatable. It leaves out what is grouped under that id, so `classes` does not cover the class sections.
- `--type` and `--term` exclude each other; `--term` rejects `--data` / `--terms-from` and needs no data.
- The default report covers all `feature.*` (the old "trait" list predates the narrowing of trait), monster, dynamic-terrain, religion.
- Short names keep each old rule: default matches any form of 4+ characters; `--type` drops names under 4.
- A summary line was added at the top, and the truncated-link count to its banner.
- Tests: scripts/test_link_audit.py, stdlib unittest (`python3 -m unittest discover -s scripts`).

## Old versus new (Heroes; old copies fixed only in paths and link pattern)
The old scripts read only `mcdm.heroes.v1`, so the other books have no old counterpart.

Default report: old 1778 occurrences, new 3378, shared 1284.
- Old only, 494: 488 are in blockquoted headings, now skipped; 6 sit inside a longer name of a newly covered type.
- New only, 2094: 1953 plain features, 140 religion, 1 monster. All are types the old list did not cover.
- 185 shared occurrences now list more codes. Truncated links: the same single one (L20485, Test / Test Difficulty).

`--type` against link_audit_category.py (old/new): condition 28/27, religion.god 61/61, kit 80/78, movement 193/192,
career 153/153, feature.fury 2707/2667. Every difference is an occurrence in a heading.

`--term` against link_audit_sectioned.py: identical occurrences for wrath 43, piety 67, ferocity 72, clarity 49, drama 67,
Triggered Action 15, Catch Breath 0. Section labels differ because the old line ranges are stale (piety: old conduit 62 +
elementalist 5; new conduit 67. Triggered Action: old "no class" 15; new combat 14 + introduction 1).

## Occurrences checked at the source line
24, six per book (seed 755), all unlinked, none in a heading or comment.
- heroes: L27255 Illwyv li Orchiax, L8676 Animal Forms, L27894 One's, L26037 Familiar, L837 Mundane, L20006 Pirates
- monsters: L7187 Omen Dragon's, L28190 Shade, L25556 Archer's Stakes, L1791 Angulotls, L6707 Brambles, L3830 Chimera's
- beastheart: L23 Companion, L380 Stoned, L628 Drake, L380 Basilisk's, L457 Boar, L623 Drake's
- summoner: L4016 Zombie Lumberer, L846 Razor, L1237 Husk, L2962 Memento Mori, L4235 Summoners, L1271 Shrieker

"Unlinked" is confirmed; several are ordinary words, not game references.

## Planted cases (scratch copy of the Heroes book)
| Case | Result |
|---|---|
| unlinked term | reported |
| same term linked with `scc.v1:` | not reported |
| truncated link `[Null](…class/null) Field` | reported as truncated (SHOULD BE Null Field) |
| plural | reported |
| term in a comment | not reported |
| heading, H7 heading | not reported |
| blockquote H2 and H8 headings | not reported |
| control: blockquote body text | reported |

## R5 cases (from W/steel-etl)
All exit 1 with no stdout and one stderr line, prefixed `link_audit.py: error:`.

| Command (`link_audit.py` ...) | Message |
|---|---|
| (no args; W/data empty), also `--type condition` | no generated data: W/data/data-unified/en/unified/md is not a folder; run `steel-etl gen --config pipeline.yaml --all` or pass --data |
| `--data <empty dir>` | no terms: no heroes codes under <dir>; run ... or pass --data |
| `--data <heroes kit dir> --terms-from monsters` | no terms: no monsters codes under <dir>; run ... or pass --data |
| `--type nonesuch`, also `--type kit --type nonesuch` | unknown category 'nonesuch': no code of heroes contains it |
| book with no links (only one inside a comment), also with `--term` | no scc links recognised in <book>, so linked terms cannot be told from unlinked ones |
| missing book file | no book: <path> is not a file |
| `--skip-section nonesuch` | unknown section 'nonesuch' in the heroes book; known: ... |

`--term ''` and `--book nonesuch` are argparse usage errors: exit 2, usage block plus one error line.

Two working directories (`/` and `scripts/`, default data): heroes (2243 lines) and monsters (2697 lines) identical.
Two hash seeds with `--terms-from all`: identical.

## Candidate counts (information only, not judged)
| Book | Occurrences | Term groups | Flagged common | Truncated |
|---|---|---|---|---|
| heroes | 3378 | 358 | 13 | 1 |
| monsters | 2516 | 423 | 0 | 0 |
| beastheart | 742 | 53 | 0 | 0 |
| summoner | 808 | 88 | 0 | 0 |

Heroes with `--terms-from all` (3106 codes): 3914.

## Notes on the run
`gen` ran only in scratch copies of steel-etl, so W/data is still empty and no generated file in W changed.
The superproject shows ` M steel-etl` (pointer not committed, as instructed).

Drive-by fixes:
- linking-guide.md: `gen --all` in the validation command; `religion.god/*` and `skill.group/<group>` codes; the stale
  claim that the Monsters statblock parser was not hardened.

Follow-ups:
- link_apply.py's heading pattern stops at H6, so it treats H7+ headings as prose (1 in Heroes, L9295; it edits only Heroes).
- Default-report noise: the feature named "One" matches "Ones" (27) and "One's" (10); the features named "Kit" match "Kits" (22).
  The common-word list covers few of the newly included names (0 flagged in monsters).
- linking-guide.md progress-matrix line ranges and the "~4,055 SCC references" figure are stale.
- Nothing runs scripts/test_link_audit.py automatically (not part of `go test`).

## Artifacts
- W/steel-etl/scripts/link_audit.py, W/steel-etl/scripts/test_link_audit.py
- W/steel-etl/docs/linking-guide.md, W/steel-etl/README.md
- S = /tmp/claude-1000/s/281410877227/scratchpad/sc755-impl-r1
  - S/compare.txt (default-report comparison), S/compare-final.txt (`--type` / `--term`), S/compare.py
  - S/final-{heroes,monsters,beastheart,summoner}.txt (final reports), S/plant.py, S/r5.sh, S/test.log

W = /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts
