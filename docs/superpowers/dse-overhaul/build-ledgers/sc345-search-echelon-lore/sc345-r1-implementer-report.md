# SC-345 round 1: implementer report

## Summary

- DONE. steel-etl `50b132d` (fix + tests), `5188942` (docs); superproject `7938921a`. Not pushed, landed or deployed.
- Echelon prose of demon, rival, undead and war-dog is on each group's Browse landing, under its echelon heading, above the cards.
- Lost blocks on `Read/bestiary/monsters.md`: 82 (3,855 words) to 0. The other 30 blocks are identical before and after.
- Build diff: 48 data files (4 groups x 6 formats x 2 trees) and 4 Browse landings; 0 Read files; no file added or removed.
- Gates: build, vet, test, `validate --scc-stable` exit 0; bench gate PASS, #1 98.2% (491/500), all named and absent cases ok.
- v2: nothing committed; patch in the ledger dir applies cleanly.

## Commits

| Repo | Sha | Content |
|---|---|---|
| steel-etl | `50b132d` | parser, landing merge, tests |
| steel-etl | `5188942` | `search_coverage.go` header, `docs/site-builder.md`, `docs/statblocks.md` |
| superproject | `7938921a` | pointer, `CHANGELOG.md`, `ARCHITECTURE.md`, 2026-09-23 spec |

No trailers or AI attribution. steel-etl is 2 ahead, 0 behind `origin/main` (base f1db0fd).

## Change

- `internal/content/monster.go`: `monsterGroupBody` = own body, untyped children and `monster-group` children (heading, body, untyped descendants), in document order. `FullBodySource` is untouched.
- `internal/site/bestiary_cards.go`: `splitEchelonLore` cuts at `<Group>-Nth Echelon` headings (part runs to the next echelon heading, R2); `placeEchelonLore` puts each part under `## Nth Echelon`; prose without a card section gets its own section in echelon order.
- `internal/site/build.go`: `mergeGroupLanding` calls both.

## Tests

Four new test functions. Before the change, the parser test and two landing tests (prose placement, unmatched echelons) failed; the flat-group test is a guard and passed. After, all pass.

- `TestMonsterParser_KeepsEchelonProse`
- `TestMergeGroupLanding_EchelonProse` (includes Bonecage/Lithgekh and no repeated heading)
- `TestMergeGroupLanding_UnmatchedEchelons`
- `TestMergeGroupLanding_FlatGroupUnchanged`

## Measured

- Gap (`sc345-gap-measure.py --list`): before 112 blocks / 6,512 words; after 30 / 2,657.
- Data diff per group, added lines per markdown/YAML file: demon 82, rival 58, undead 64, war-dog 64; JSON files 1 changed line each.
- Browse diff: demon +74, rival +50, undead +64 -8 (Bonecage/Lithgekh moved), war-dog +56.
- `scc:` lines changed in the data diff: 0.
- Search coverage: 2,891 covered Read headings excluded, both builds.
- 88 restored paragraphs of 8+ words checked against `search_index.json`: each is in exactly one search entry.
- Relative markdown links on the four landings (5, 12, 9, 7): none broken.
- `mkdocs build`: exit 0, 272 s, no lines starting `WARNING`. Bench index 9,930 docs.
- `go test ./...`: all packages with tests ok.
- `gofmt -l internal cmd` lists 9 files, none touched here: `cli/classify_test.go`, `output/{aggregate,generator,json,yaml}.go`, `pipeline/config.go`, `site/{class_page_test,feature_index,kit_page_test}.go`.
- `validate --scc-stable`: passed, reporting 2,980 sections, which looks like the primary book only. The evidence for all books is the data diff above.

The bench was not run against a base index, since no named case failed. The three new phrases are on no page under the base build's `Browse/`.

## Artifacts (ledger dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc345-search-echelon-lore/`)

- `sc345-v2.patch`
- `sc345-demon-1st-echelon.png`
- `sc345-undead-1st-echelon.png`
- `sc345-undead-4th-echelon.png`
- `sc345-search-vampires-and-sunlight.png`

Screenshots are 1400x1300, light scheme, from W's own build (server PID and port confirmed, then stopped), without the licensed fonts.

Scratch with both builds, diffs and logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc345-r1-impl/`.

## Judgment calls

- The 2026-09-24 entry in `CHANGELOG.md` still says the introductions are only on the Books tab. It records that release, so I left it; the new Unreleased bullet supersedes it.
- `grep SC-345` also still finds the old `v2/site.yaml` comment (R4; fixed by the patch).
- The echelon split recognizes the book's `<Group>-Nth Echelon` heading form. Another form would stay in the intro with its heading, so no text is lost.

## Cleanup

v2 and `steelCompendium.github.io` are clean. In the latter I also ran `git clean` on `docs/api/v1`, removing untracked files my build generated. `W/data/data-unified` (generated, ignored) is left in place.

## Drive-by fixes

None.

## Follow-ups

- Apply `sc345-v2.patch` with a v2 change no earlier than the deploy that carries this steel-etl change; the three new bench cases depend on it.
- In the search screenshot, the link and pin buttons sit on top of the result snippet text. This change does not touch that UI; I did not check whether it is only a hover state.
- The 9 files `gofmt` lists are unformatted already.

## Round 2 (fixes and rebase)

DONE. Not pushed or landed. The shas in the round 1 sections above are pre-rebase.

| Repo | Sha | Content |
|---|---|---|
| steel-etl | `f26acb1`, `3495968` | round 1 commits, rebased on `8235c7b` |
| steel-etl | `ddbebbd` | F2 test, F4/F5 comments, F6 wording |
| superproject | `a34e66d6` | merge of `origin/main` (`2f5e46de`) |
| superproject | `b1baf00c` | pointer to `ddbebbd` |

- Behind/ahead: steel-etl 0/3 against `8235c7b`; superproject 0/3 against `2f5e46de`.
- Merge conflicts: `CHANGELOG.md` (both bullets kept, SC-345 first) and the steel-etl pointer. `draw-steel-elements` fast-forwarded to main's pin `480d0381`; other pins unchanged.
- F2: with the condition in `monsterGroupBody` set to `if false`, `TestMonsterParser_KeepsEchelonProse` failed (the group featureblock and statblock text appeared in the body); restored, it passed. No non-comment production line changed.
- `go build`, `go vet`, `go test -count=1 ./...`, `validate --scc-stable` (2,980 sections), `gen --all` and `site`: exit 0. `gofmt` lists the same 9 files.
- Gap: 0 blocks on `Read/bestiary/monsters.md`; 30 blocks / 2,657 words elsewhere.
- Against the reviewed build: the four landings are byte-identical; `Read/` identical; 7 files differ, all under `Browse/kit/` (boren, corven, raden, vuken, martial-artist, pugilist, index), which SC-761 changes. No mkdocs build or bench run.
- `sc345-v2.patch` applies to v2 `86f1b889`. All trees are clean.

Unexpected: superproject commit `7938921a` (now part of the branch history, because main was merged in) pins steel-etl `5188942`, which the rebase left on no ref, so `wt-finish` will not push it. The branch tip pins `ddbebbd` and is unaffected, but checking out `7938921a` on another machine could not fetch that submodule commit. The merge also printed `error: Could not read 50b132d...` while trying the submodule merge; resolved by hand. Not changed, since the brief asked for a merge.

## Round 3 (rebase onto SC-757, every gate rerun)

DONE. Not pushed or landed. Shas in the earlier sections are superseded.

| Repo | Sha | Content |
|---|---|---|
| steel-etl | `f8e5123`, `3ff87c0`, `0c6b329` | the three commits on `d677241`; `range-diff` shows each unchanged |
| superproject | `7472fbaf` | one commit on `bcd7645b`, pins `0c6b329` |

- After a fresh fetch, behind/ahead: steel-etl 0/3, superproject 0/1. Every other pin equals `origin/main`'s.
- Conflicts, superproject only: `CHANGELOG.md` (kept every bullet, SC-345 above SC-757) and the steel-etl pointer (set to the new tip). Git also printed `error: Could not read 40094bc...` while trying the submodule merge. steel-etl rebased with no conflict.
- Builds: base from a scratch clone at `d677241` (`r3-base/` in scratch), new from W. `gen` and `site` exit 0; 3,109 items and 2,891 excluded headings in both.
- Data diff: 48 files (4 groups, 6 formats, 2 trees), nothing else. Docs diff: demon, rival, undead, war-dog landings, nothing else; `Read/` unchanged. 0 `scc:` lines changed, 0 files added or removed. The four landings equal the reviewed build.
- SC-757 card text: every listing other than the four landings is byte-identical to the base build, and the landings differ only by the echelon prose.
- Gap: 0 blocks on `Read/bestiary/monsters.md`; 30 blocks / 2,657 words elsewhere.
- 88 restored paragraphs of 8+ words: each in exactly one search entry.
- `go build`, `go vet`, `go test -count=1 ./...`, `validate --scc-stable` (2,980 sections): exit 0. `gofmt` output is identical to `d677241`'s (9 files, none touched here).
- `mkdocs build`: exit 0, no lines starting `WARNING`, 564 s. Bench `--gate` with the patch: PASS, #1 98.2% (491/500), all named and absent cases ok; 9,950 index docs.
- v2 and `steelCompendium.github.io` restored; all trees clean. `sc345-v2.patch` applies to the pin `86f1b889` and to v2 `origin/main` `b890d08a`.

Unexpected: v2 `origin/main` is one commit past the workspace pin (`b890d08a`, a home page banner). It does not touch `site.yaml`, `tests/` or `mkdocs.yml`; the builds here used the pin.
