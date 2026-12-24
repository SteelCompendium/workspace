# SC-772 round 1: implementer report

**Summary**
- DONE. steel-etl `516546f`, `61b572b`; superproject `bbadd7a9`. Not pushed, landed or deployed. No v2 change.
- Source: 62 links = 48 re-pointed to `project/imbue-treasure`, 14 made plain; 1 link added (R5). Stripped source identical to base.
- Registry 3,109 to 3,110 (heroes 1,975 to 1,976): only `rule.treasure/imbue-weapon` added.
- One side effect to know: in the data files (not the site), the weapon rules move out of the `project/imbue-treasure` entry into the new entry.
- Gates: build, vet, gofmt, test (8/8 packages), validate pass; search bench 98.2% to 98.4%, PASS; built site 0 broken links; 0 mkdocs warnings.

## Commits
- steel-etl `516546f` source + corpus test; `61b572b` linking docs + one code comment.
- superproject `bbadd7a9` `chore: bump steel-etl to 61b572b (...)`: pointer, AGENTS.md, CHANGELOG.md, docs/scc-log.md, docs/scc-reference.md.
- No attribution lines. origin/main of both had not moved at the end (f5297a4, f81760fe).

## Test
`steel-etl/internal/content/enhancement_link_lint_test.go`
- `TestArmorEnhancementLinks` (matcher) and `_RealCorpusIsClean`: fail on any link to `rule.treasure/enhancement` whose text holds the word "enhancement(s)".
- `TestImbueItemTypeCodes_RealCorpus`: the three item-type codes are collected.
- On the base source: corpus test fails with 62 findings, code test fails on `imbue-weapon` (test-on-base.log).

## Gates
| gate | result |
|---|---|
| go build ./..., go vet ./... | exit 0 |
| gofmt -l internal cmd | 9 files, same list as base; none touched |
| go test -count=1 ./... | exit 0, 8 packages ok |
| validate --scc-stable | pass; 2980 sections before and after (annotated 2095 to 2096) |
| validate --scc-stable against the BASE registry | pass (nothing removed or renamed) |
| gen warnings | 0 before, 0 after |
| mkdocs build | 0 WARNING/ERROR lines both; logs differ only in path and time |
| bench.cjs --gate | base #1 98.2% (491/500), new 98.4% (492/500); all named and absent queries ok |
| search index | 9950 to 9955 docs: 5 added (Imbue Weapon page + 4 anchors), 0 removed, 2 changed (Browse/rule/ and Browse/rule/treasure/ listings) |
| built site links | base 382,190, new 382,328 internal links; 0 broken in both (anchors not checked) |

## Changed output
Every changed file was compared with links and `data-scc` stamps stripped.

**Data (`data-unified`): 81 changed, 12 new**
- New (12): `rule/treasure/imbue-weapon` in md, md-dse, md-dse-linked, md-linked, json, yaml, under books/heroes and unified.
- 10 `project/imbue-treasure` files (md, md-dse, md-dse-linked, json, yaml x books, unified): lose the Imbue Weapon text. Proved: new body is a prefix of the old one, and the removed tail equals the new entry's body; no other key changed. Link-stripped body 15,040 to 1,724 chars. This is how Armor and Implement already behave.
- 2 lists: `unified/md/_index/README.md` (163 to 164 rules, 3109 to 3110), `_index/rule.md` (+Imbue Weapon).
- 6 md-linked files with links + a `data-scc` stamp on the Imbue Weapon heading: imbue-treasure, chapter/downtime-projects, rule/downtime/crafting-project (books, unified).
- 63 files with link changes only: clean book; chapter/for-the-director, introduction, rewards (md-linked); rule/treasure/enhancement and implement; title/master-crafter.

**Docs (v2): 12 changed, 2 new**
- New: `Browse/rule/treasure/imbue-weapon.md`, `scc/mcdm.heroes.v1/rule.treasure/imbue-weapon/`.
- Links only: Browse title/index, title/master-crafter, rule/treasure/enhancement, implement, project/imbue-treasure, rule/downtime/crafting-project; Read heroes for-the-director, introduction, rewards, downtime-projects (also the stamp). The copy-as-markdown source on those pages is identical after decoding and stripping links.
- Lists: rule/index (Treasures 5 to 6), rule/treasure/index (+1 card).

**API: 3 changed, 1 new** resolve file for the new code; index.json, scc.json (+1 entry, timestamp), types.json (+1). `scc-to-path.json` +1 entry.

In the 79 data and docs files checked link by link (lists and the data imbue-treasure entries excluded), every removed link targeted `rule/treasure/enhancement` and every added one `project/imbue-treasure` (0 exceptions).

**Built HTML**
- Links whose text has "enhancement(s)": base 211 open Imbue Armor; new 179 open Imbue Treasure and 0 open Imbue Armor (the only remaining hit is the `/scc/.../enhancement/` redirect stub, whose link text is its own URL).
- Brave: `/scc/.../rule.treasure/enhancement|implement|imbue-weapon/` land on IMBUE ARMOR, IMBUE IMPLEMENT, IMBUE WEAPON. An "enhancement" click on Imbue Weapon lands on Imbue Treasure. No page errors.
- Imbue Weapon page: 3 project cards, 2 ability cards (same renderer as Armor and Implement; no new codes for Stop Right There or Nova).

## Docs updated
rule-term-mapping (row + summary counts), linking-reference (row, new Imbue Weapon row, note, totals 582 to 583, 108 to 109, treasure 5 to 6), scc-log, scc-reference, AGENTS.md counts, CHANGELOG, site-builder.md and a `project_cards.go` comment (now name Imbue Weapon).
The CHANGELOG bullet has one sentence beyond the brief: the data-file move.

## Artifacts
- Ledger dir: `sc772-imbue-weapon-top.png`, `sc772-treasure-rules-index.png`, this report.
- Scratch `/tmp/claude-1000/s/281410877227/scratchpad/sc772-r1-impl/`: base-data, new-data, base-docs, new-docs, base-api, new-api, site-base, site-new, analysis.txt, linkcheck-*.txt, bench-*.log, g-test.log, test-on-base.log, mkdocs-*.log.
- The base mkdocs build ran in a scratch copy (mkdocs.yml, overrides, base docs); the new one in W/v2. Generated files were restored; all trees are clean.

## Drive-by fixes
- `rule-term-mapping.md` summary said new-rule 123 / reuse 46; the table held 110 / 59 at the base. Now the measured 109 / 60. Named in the 61b572b commit message.

## Follow-ups
- Heroes source line 4285, "described in Imbue Treasure in Chapter 12", names the project without a link; R5 covered only line 29352.
- The treasure rules list is ordered by code, so it reads Armor, Weapon, Implement; the three Imbue cards have no description (Armor and Implement already had none).
- Line numbers in `rule-term-mapping.md` are stale (e.g. Implement 23075, now 23208).

## Addendum: the link at source line 4285 (owner request, ruling R5)

- steel-etl `cafb199`; superproject `0fde3cbb` (pointer and scc-log). HEADs are now these two. CHANGELOG unchanged.
- "described in Imbue Treasure in Chapter 12" now links `project/imbue-treasure`, so the source gains 2 links in all (48 re-pointed, 14 plain).
- Source identical to base with links and annotation comments stripped. `go test -count=1 ./...` 8 packages ok; gen, site and validate exit 0; gen and site warnings 0; registry and scc-to-path unchanged.
- Against the previous build: 20 data and docs files changed, only by this link (17 data, 3 docs); it opens Imbue Treasure in all 20. API index.json and scc.json differ only in their timestamp. No new mkdocs build. Output in scratch `new2-data`, `new2-docs`, `new2-api`; list in `cmp2.txt`.
- This closes the first follow-up above.

## Round 2: review fixes F1 and F5

- steel-etl `87e1b87`; superproject `d70b7bab` (pointer, CHANGELOG, scc-log). These are now the HEADs; both origin/main unmoved.
- F1: the four "enhancement" mentions in Imbue Armor's opening paragraph link `project/imbue-treasure`. The source now holds 54 links to it: 48 re-pointed, 2 on the project's name, 4 here.
- F5: scc-log names md-dse-linked and the md-linked exception; CHANGELOG has the md-linked exception; linking-reference excepts Enhancement from "each is a rule code" and lists Imbue Weapon before Implement.
- Source identical to base with links and annotation comments stripped. go build, vet, test (8 packages ok) exit 0; gofmt list unchanged; validate --scc-stable passes, also against the base registry (2980 sections); gen and site 0 warnings; registry and scc-to-path unchanged.
- Against the previous build: 23 data and docs files changed (19 data, 4 docs), exactly the files holding the paragraph, differing only by these links. Every added link opens Imbue Treasure (in built HTML: 4 on each of the 4 site pages). API index.json and scc.json differ only in timestamp.
- Final tip, mkdocs build: exit 0, 0 WARNING/ERROR lines; 6705 pages, 382,347 internal links, 0 broken (anchors not checked). "enhancement" links: 195 open Imbue Treasure, 0 open Imbue Armor (bar the /scc/ redirect stub). Search bench PASS, #1 98.4% (no regression).
- Scratch: new3-data, new3-docs, new3-api, site-new3, cmp3.txt, linkcheck-new3.txt, mkdocs-new3.log, bench-new3.log.
