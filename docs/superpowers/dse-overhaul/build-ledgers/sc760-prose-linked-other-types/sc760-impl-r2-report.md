# SC-760 implementer report, round 2 (review fixes and rebase)

Status: DONE. steel-etl head 1101c287 on origin/main 9d8e18d; superproject head 909ae2f2 on origin/main eff629f7. No push, no pointer commit, nothing in v2.
R6 holds against origin/main: stripped book byte-identical; 268 links removed (17,730 left), 15 re-pointed, 0 added; 15/15 codes in the registry.
Gates: build/vet/test exit 0, 8/8 packages ok; gen --all exit 0, 0 WARN; site exit 0, 0 WARN. Registry identical, 3,109 codes.
Outputs: file sets identical (48,219); links stripped, only the guide and the 2 API `generated` timestamps differ.
One wording change beyond the brief: the CHANGELOG "animal form" sentence (it was not strictly true).

## Commits over origin/main
steel-etl (origin/main 9d8e18d):
- 1ae598c479a38dcf3770ccc472c38af9bfbbde67 fix(heroes): everyday words no longer link to same-named entries (SC-760) [was 25def946]
- 6bec413bd6922c7956bcce2393176a0ed09873c5 docs(linking): everyday words that match a rule or entry name (SC-760) [was 9ac312b7]
- b3c78c852aeca9ba16be4481a556b79b2badf405 fix(heroes): unlink more everyday words found in review (SC-760)
- 1101c287f03daeb5e5028e82fb952f188a8e553c docs(linking): the everyday-word rule covers classes (SC-760)

superproject (origin/main eff629f7):
- e99750c21d8e24cc1e92ee353b2539f9e096cf6e docs: changelog and SCC log for everyday-word links (SC-760) [was 2b504313]
- 909ae2f2612832c92d2f5ec150cbfeb26d96c90e docs: SC-760 link counts and follower types after review

## Rebase
- Both mains were at the shas in the brief (re-fetched at the end: unmoved).
- steel-etl: clean. Superproject: one conflict at the top of CHANGELOG.md `## Unreleased`; kept both bullets, ours first.
- After the rebase W/steel-etl was on branch sc760-prose-linked-other-types at the rebased head; stash list empty; only ` M steel-etl`.
- The base book is unchanged by SC-759 (cmp equal to the 01c7be5 copy).

## Book
- Round-1 script, input base book, output the worktree book; all 283 rows checked on words and old_code, 259 lines.
- Change from round 1: 30 removed, 2 re-pointed (135 Artisan, 473 Sage to rule.general/follower-types), 1 restored (2668 Prone), 32 lines.

```
old bytes 2843399 new bytes 2831921
stripped old 1985533 stripped new 1985533 byte-identical: True
line counts 29512 29512
links old 17998 new 17730 difference 268
removed 268 re-pointed 15 added 0
new codes:
  1 feature.ability.conduit.level-2/saints-tempest
  1 feature.censor.level-2/saints-vigilance
  1 feature.common.maneuvers/hide
  4 feature.elementalist.level-2/disciple-of-the-green
  6 feature.fury.stormwight-kits/aspect-benefits-and-animal-form
  2 rule.general/follower-types
```

## Docs
- linking-guide.md: "classes" added to the section heading and first sentence.
- scc-log.md: 268 and 15, follower-types target added, heading reference updated, "four groups of targets" now counts animal form, the Saint features, Hide, follower types. "ordinary English" became "ordinary English or a name" (the Iron Saint).
- CHANGELOG.md: "animal form opens the class's own feature instead of the Animal Form complication" was not true of the four mentions inside Disciple of the Green, which are plain text. Now: "no longer opens the Animal Form complication: it opens the class's own feature, or is plain text inside Disciple of the Green itself."

## Output comparison (origin/main 9d8e18d against 1101c287)
Files 48,219 on both sides (48,199 before SC-759), none added or removed; 2,479 differ.

| format | books/heroes | unified |
|---|---|---|
| clean | 1 | - |
| json | 180 | 180 |
| yaml | 180 | 180 |
| md | 174 | 174 |
| md-dse | 174 | 174 |
| md-dse-linked | 174 | 174 |
| md-linked | 236 | 236 |

v2/docs/Browse 223, v2/docs/Read 15, SCC API 2 (timestamp only), steel-etl sources 2 (book stripped-identical, guide). classification.json and scc-to-path.json identical.

## Site passages (rebased build)
The 2nd-Level Order Features table (Browse/class/censor.md:668), the Furious Change effect (Browse/class/fury.md:228) and the Level/XP header (Read/heroes/making-a-hero.md:224) are as in the round-1 report. The Artisan and Sage glossary entries link `../../Browse/rule/general/follower-types.md`.

## Drive-by fixes
None.

## Follow-ups
None.

## Evidence (scratch; may be cleared by a reboot), under /tmp/claude-1000/s/281410877227/scratchpad/sc760-impl-r2/
- sc760r2_apply.py, sc760r2-r6-proof.txt, sc760r2-r1-to-r2.txt, sc760_tsvdiff.py
- sc760r2_diff_outputs.py, sc760r2-output-diff.txt, sc760r2-changed-files.txt
- sc760r2_gates.sh, sc760r2-gates.out, sc760r2-go-{build,vet,test}.log
- sc760r2_build.sh, sc760r2-build.out, sc760r2-gen-{old,new}.log, sc760r2-site-{old,new}.log
- build-old/ (origin/main), build-new/ (branch), sc760r2-book-{base,r1,new}.md
