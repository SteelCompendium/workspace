# Open PR triage — 2026-12-12

By a Fable 5.2 subagent, read-only (nothing posted, merged, closed, labelled or pushed). Saved verbatim by the dispatcher because the subagent's Write was refused.

## Summary

| PR | Title | Recommendation | Why |
|---|---|---|---|
| steel-etl #14 | link every entry in the complication tables | **Merge** | Source-only, 10 table cells. All five targets exist and resolve. |
| steel-etl #15 | link the four unlinked career Quick Build perks | **Merge** | Source-only, 4 lines. All 18 Quick Build perk lines are now linked. |
| steel-etl #16 | repair the italics on two montage challenges | **Merge** | Source-only, 2 lines. The section's labels are now uniform. |
| steel-etl #17 | repair PDF-extraction damage and typos in Monsters | **Merge** | Source-only, 10 obvious typos, none remain. I could not check the printed PDF. |
| steel-etl #18 | annotate every perk with its perk group | **Merge** | Fills the already-supported `perk_group` on all 55 perks. Only perk files change. |
| steel-etl #20 | give Time Raider's Unstoppable Mind its own record | **Merge** | One annotation line, adds exactly one SCC code. The workspace SCC docs then need a count bump. |
| steel-etl #21 | leave out empty list fields instead of writing null | **Merge**, with data-sdk-npm #16 | Schema-invalid records drop from 264 to 13, which I reproduced. Has tests. |
| data-sdk-npm #16 | declare the feature's embedded `ability` | **Merge**, with steel-etl #21 | Schema is byte-identical to steel-etl #21's copy. 428 tests pass. Additive only. |
| draw-steel-elements #83 | a creature without `amount` counts as one creature (#27) | **Merge**, after e2e | Your issue #27. Merges clean onto `develop`; type check, lint, build and jest pass. |
| draw-steel-elements #84 | add Reset argument to the negotiation menu (#21) | **Merge**, after e2e; 7.0.0 or later is your call | Merges clean and checks pass, but it is a new feature on a release-ready `develop`. |
| draw-steel-elements #77 | Port vue counter to admonitions | **Close** | Feb 2026 draft against old `main`. Vue is gone and the counter is already a framework element. |
| data-sdk-npm #12 | Update package.json | **Close** | The same one-character fix is already on `main` and `v3` (your commit 494dda6). |
| data-gen #93 | docs: add .repo-docs directory | **Close** (or merge after changes) | Documents a deprecated, frozen pipeline as active, and targets `main` instead of `v3`. |

No fix has already landed under a Linear ticket; I searched team SC per topic and found none. Every LegendaryGatz PR (the ten I recommend merging) works an issue you filed yourself, except #20, which closes a downstream user's issue (steel-etl#19).

## Suggested merge order

1. **steel-etl #14, #15, #16, #17**, in any order.
2. **steel-etl #18**, then **#20**.
3. **data-sdk-npm #16** (into `v3`), then **steel-etl #21**. Land these together, because the schema lives in two hand-synced copies.
4. Run one `just deploy` after all seven steel-etl PRs are in. All seven merged together build, test, validate and generate clean.
5. **draw-steel-elements #83**, then **#84**, each after an e2e run. Decide first whether #84 goes into 7.0.0.
6. Close **draw-steel-elements #77**, **data-sdk-npm #12** and **data-gen #93** at any time.

Follow-ups only you can do:
- **SCC docs for #20:** add a `docs/scc-log.md` entry and update `docs/scc-reference.md` and the AGENTS.md summary (3,096 → 3,097 codes; heroes 1,962 → 1,963).
- **Changelog:** add `## Unreleased` bullets for #18, #20 and #21.
- **SDK release:** data-sdk-npm #16 only reaches consumers once a version after 3.1.0 is published.
- **Issues:** `Fixes #27` and `Fixes #21` will not auto-close, because `develop` is not the default branch. Close #27 by hand. Leave #21 open, since #84 does only its first bullet.
- **dse PR CI:** the Plugin CI runs for #83 and #84 are at "action required" and need your approval to start. Neither PR touches `.github/`.
- **Commit trailers:** every LegendaryGatz commit ends with `Co-Authored-By: Claude Opus 5.5`, and each PR body has a "Generated with Claude Code" line. Squash-merge and edit the message if you want those out of history.

## How the checks were run

Everything ran in scratch clones under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/pr-triage/`.

- **steel-etl:** one worktree each for baseline (`origin/main` 1b57338), every PR, and all seven merged.
  - Each ran `go build`, `go vet`, `go test ./...`, `validate`, `validate --scc-stable` and `gen --all`; all passed with no warnings.
  - I diffed each generated tree against baseline; a second baseline run showed the output is deterministic.
  - For #18, #20, #21 and the combined tree I also ran `steel-etl site` and diffed `v2/docs`.
  - All seven PRs are 0 commits behind `main`.
- **data-sdk-npm:** `npm install`, `tsc --noEmit`, `npm run build` and jest on #16 and on `origin/v3`.
- **draw-steel-elements:** trial merges onto `origin/develop` (cc14c530), then `npm run tsc`, eslint, `build-no-check` and jest. I ran no e2e and no lifecycle battery.
- **data-gen:** trial merge only.

## Per-PR detail

**steel-etl #14** (`main`, +10 −10, Heroes source lines 19231–19347)
- Links Gnoll-Mauled, Self-Taught and Sibling's Shield, and fixes two wrong links: "Rogue Talent" pointed at `class/talent`, and "Infernal Contract... But, Like, Bad" pointed at `complication/infernal-contract`.
- All five targets are in the registry, and each resolves twice in the generated `md-linked/chapter/complications.md`.
- 13 generated files differ, all the complications chapter. `scc-to-path.json` is identical.
- Closes data-gen#86.

**steel-etl #15** (`main`, +4 −4, Heroes lines 3723, 3950, 4093, 4122)
- Links the Quick Build perk for Aristocrat, Sailor, Laborer and Soldier. All four perk codes exist.
- 0 of 18 Quick Build perk lines are unlinked afterwards.
- The career `perk` field now carries link markup, the same as the 14 careers already linked.
- Refs data-gen#83, which should stay open.

**steel-etl #16** (`main`, +2 −2, Heroes lines 29096 and 29214)
- Fixes `*Suggested* C*haracteristics:*` on Bucket Brigades and italicises three bare labels on Push Ahead.
- Afterwards every label in the section is italic (39 Characteristic labels, 38 Skills, 6 Special).
- Refs data-gen#84.

**steel-etl #17** (`main`, +10 −10, Monsters source)
- The ten bad strings occur 10 times on baseline and 0 times on the PR.
- The new "difficult terrain" link uses an existing code, written as in the file's two other "ignoring difficult terrain" spots.
- The PR says each fix was checked against the printed Monsters v1.01 PDF; I had no PDF, but each fix is an unambiguous word.
- Refs data-gen#43.

**steel-etl #18** (`main`, 3 files, +15 −14)
- Adds `@perk-group` to the six Heroes perk feature-groups and to each of the 8 Beastheart perks, and documents it in `ANNOTATION-GUIDE.md`.
- The key was already supported: `internal/content/perk.go:39-50`, `schemas/perk.schema.json:26`, `internal/site/cards.go:533`.
- All 55 perks now carry a group: Exploration 14, Interpersonal 13, Lore 8, Intrigue 7, Supernatural 7, Crafting 6. These match the headings they sit under.
- Exactly 660 generated files differ (55 perks × 6 formats × 2 trees) and nothing else. No SCC change.
- Refs data-gen#19.

**steel-etl #20** (`main`, +1 line at Heroes 3307)
- Adds `<!-- @type: feature -->`, as High Elf's identical trait already has at line 2281.
- The registry gains exactly one code, `mcdm.heroes.v1/feature.trait.time-raider/unstoppable-mind`. The record has cost 2 Points and the "can't be made dazed" text.
- The Time Raider Traits container no longer swallows the trait's text.
- `validate --scc-stable` passes. Closes steel-etl#19.

**steel-etl #21** (`main`, 11 files, +228 −29)
- A lone dash ("none") made the parsers store nil, which serialised as JSON `null` (baseline `ability.go:52,448`, `statblock_parse.go:259,262`). The key is now omitted.
- It also declares `ability` on the feature schema.
- 376 JSON files differ, and a script confirmed each equals its baseline with only the `null` keys removed.
- 1,484 other files differ, and every changed line is a removed `keywords: []`, `weaknesses: []` or `immunities: []`. `scc-to-path.json` is identical.
- Running the SDK validator over the unified JSON gave 264 invalid on baseline, 80 with #21 alone, 201 with sdk #16 alone, and 13 with both.
- The 13 left are careers whose `project_points` and `renown` are strings; the PR leaves that decision to you.
- Consumers already tolerate a missing list (`draw-steel-elements/src/elements/statblock/view.ts:240-241`; the SDK DTO fields are optional).
- New tests cover each guard. Refs data-gen#48.

**data-sdk-npm #16** (`v3`, 0 behind, 3 files, +47)
- Type check and build pass. Jest is 428/428 against 426/426 on `v3`; the two new tests are the only difference.
- The PR notes the `Feature` model and DTO still drop `ability` on `toDTO`. That is a follow-up worth a Backlog ticket, not a blocker.

**data-sdk-npm #12** (`main`, draft, 1 line: `"./schema/"` → `"./schema"`)
- Your commit 494dda6 "Corrects typo (2.1.4)", made the same day, did this. Both `main` and `v3` have it.
- Closing note: "Thanks for catching this, and sorry it sat open so long. The same fix went in as 494dda6 (released in 2.1.4) and is on both `main` and `v3`, so I'm closing this as already done. Much appreciated."

**draw-steel-elements #83** (`develop` at 294372be, 5 docs/CI/test commits behind; 8 files, +159 −15)
- `develop` still throws on a missing `amount` (`src/elements/initiative/model.ts:543`, `src/drawSteelAdmonition/EncounterData.ts:844`).
- The PR defaults it to the listed instance count or 1, never writes an absent `amount` back, and still rejects an invalid one.
- It merges clean. On the merge result, type check, lint and build pass, and jest is 15,422 passed with 0 failed (baseline `develop`: 15,411).
- Docs, autocomplete text and the changelog are updated. No code changes requested.
- e2e is the repo's required gate and I did not run it. The contributor reports a green fork CI run at the older base.

**draw-steel-elements #84** (`develop` at 294372be; 11 files, +256 −37)
- Adds "Reset argument" after "Reset negotiation" (`src/elements/negotiation/view.ts:269`), going through the same `CurrentArgument.resetData` path as Complete Argument.
- It merges clean, alone and together with #83. Type check, lint and build pass; jest is 15,419 passed alone and 15,430 with #83, 0 failed.
- It adds the e2e manifest entry, two specs (NEGO-R09, NEGO-R10), jsdom tests, docs and a changelog entry.
- Decisions for you:
  1. **Release timing:** its changelog entry is written into the 7.0.0 section while SC-11 awaits your release.
  2. **Placement:** it is a menu item, issue #21 says "button", and the contributor offers to move it.
  3. **Possible SC-661 overlap:** it may share that Backlog bug (a menu left open across an outside edit); I did not test this.

**draw-steel-elements #77** (`main`, draft, 2,220 commits behind `develop`; 21 files, mostly a re-indent of `styles-source.css`)
- `develop` has no Vue and no legacy processors; `src/drawSteelAdmonition/` holds only `EncounterData.ts` and `negotiation/`.
- The counter lives at `src/elements/counter/`, registered at `main.ts:63`. A trial merge gives 8 conflicts.
- Closing note: "Thank you for this, and for the questions in the description; I'm sorry I never answered them here. The direction you proposed (one generic processor, a shared wrapper, no Vue) is where the plugin ended up: 7.0.0 moves every element, the counter included, onto a single element framework and drops Vue. Because of that this branch no longer applies to `develop`, so I'm closing it. If you'd like to pick something up on the new framework, I'd be glad to point you at a good starting issue."

**data-gen #93** (`main`; tracked `v3` is 74 commits ahead; 14 files, +1,088, docs only)
- `docs/git-workflow.md:32` lists data-gen as "`v3` (deprecated/frozen)".
- The docs say `status: active`, describe the retired per-format `data-*` repos, and use the old colon SCC form.
- Merging onto `v3` conflicts in `CLAUDE.md`. The second commit's title ("Moving to match schema with data-sdk-npm: phase 2") does not match its docs-only content.
- If you would rather keep it (the same author's `.repo-docs` PRs were merged in data-sdk-npm, v2 and dse), it needs three changes:
  1. Retarget to `v3`.
  2. Drop its `CLAUDE.md` and add the pointer to `AGENTS.md` instead.
  3. Set `status: deprecated`, with a first-paragraph note that steel-etl and `data-unified` replaced it.
- Closing note: "Thanks for writing these up. Since this was opened, data-gen has been retired in favour of steel-etl (one pipeline, one `data-unified` output repo), and the repo is frozen on `v3`. These docs describe the old pipeline as the live one, so I'd rather not merge them and risk sending people down the wrong path. Closing for that reason only; the write-up was thorough, and the `.repo-docs` sets you added to the other repos are in use."

## One thing outside the task

The main checkout's `draw-steel-elements` submodule has uncommitted changes that are not mine, all timestamped 11:12 today: `demo-vault/Welcome.md`, `demo-vault/.obsidian/appearance.json`, and untracked `compendium-manifest.json` and `demo-vault/montage 1.md`. Per AGENTS.md, the `deploy*` recipes abort on a dirty tree.