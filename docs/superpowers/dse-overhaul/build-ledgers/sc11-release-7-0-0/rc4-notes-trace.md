# SC-11 rc.4 release notes — traceability

Summary:
1. Span: dse aee83dc1 (= tag 7.0.0-rc.3, verified) .. cc14c530: 212 commits (208 non-merge, 4 merges), 53 fix:/feat: subjects.
2. Changes since rc.3: 23 lines over 16 user-visible SC tickets (5 groups). Known issues: 7. Behind the scenes: 8.
3. Experimental-only, left out: 1 whole ticket (SC-688, Roll value list) + 2 partials (SC-393 Edit-form preview and encounter-builder wording; SC-707 Roll `tiers`).
4. rc.3 known issues: #2 (insert inside a block) FIXED by SC-687, now a Changes line. #1 (list-item save) carried. #3 (mid-word pick doubles) NOT fixed: SC-678 is still open at cc14c530, so it is carried (field names only).
5. FLAG A: the owner-approved 7.0.0 notes' Known issues omit SC-678. The r1 survey said it was "fixed by SC-688"; it is not. SC-688 fixed only the value list (experimental Roll). Evidence: `test/dom/authoring/authoringKnownBugs.test.ts:164` is still `test.failing` at cc14c530; CHANGELOG lines 57 and 126 say SC-678 is not covered. The 7.0.0 notes likely need this line too.
6. FLAG B: the "Getting the final 7.0.0 later" line is carried verbatim from rc.3, as the brief asks. The ledger (2026-12-12) calls "Obsidian's updater won't move an rc to 7.0.0" an unverified claim and removed it from the 7.0.0 notes. A neutral alternative is below.
7. FLAG C: SC-419 docs rewrite is placed in Behind the scenes, per the brief's explicit list. It is a [FEATURE] in the CHANGELOG. Move it to a "Docs" group under Changes if preferred.
8. FLAG D (not added): open known-bug markers at cc14c530 not in the 7.0.0 list: SC-702, SC-703, SC-699. Owner's call.

## Header

- Carried from the rc.3 body (`gh release view 7.0.0-rc.3`). Updated: version `7.0.0-rc.4`, "Already on rc.1, rc.2 or rc.3?", migration-guide link pinned to full sha `cc14c530dbcbbaac53898318804577476420e176` (file exists there).
- "needs Obsidian 1.13.0": `manifest.json` at cc14c530 has `minAppVersion` 1.13.0. "The store stays on 6.0.2": dse main is still e38d4de4 (ledger, LANDED entry).
- FLAG B neutral alternative, if wanted: `**Getting the final 7.0.0 later:** Update through BRAT, or remove the plugin from BRAT's list and install 7.0.0 from the community store once it ships.` (matches the 7.0.0 notes' BRAT paragraph).
- No wind-down line (Scott, 2026-12-12). No SC keys (the rc.3 body has none).

## Changes → commits

Compendium sync
| Line | SC | Commits |
|---|---|---|
| Sync keeps an edited note, summary counts and names them | SC-694 | 573cd7a7, e8189a5e, 71311314, 42eb674e, 1c7e9c73 |
| Migrated vault: edited note not trashed by later Sync | SC-710 | f9499448, 90921f28 |
| Changed Destination = first sync, asks, never overwrites | SC-706 | 85981444, 74666482, 6bf66547 |
| Moved/renamed folder keeps updating unedited files | SC-706 | 0c366214 |
| Trash offered only at >= 20 compendium files, always `.trash` | SC-653 | 894146ae, 05cfe916 |
| "This folder already has files in it", Cancel / Sync into | SC-653 | 894146ae |
| Empty folder (empty subfolders too) syncs with no window | SC-653 | 894146ae (CHANGELOG SC-653 bullet: "Before: … A folder that held only empty subfolders opened the window too.") |

Compendium blocks
| Line | SC | Commits |
|---|---|---|
| ds-scc nine prose kinds draw a card | SC-391 | b1b5d358, f3f6b161, 44bab481 |
| Chapter card: name, first paragraph, Open chapter | SC-391 | b1b5d358 |

Initiative tracker
| Line | SC | Commits |
|---|---|---|
| Companion/champion under heroes: Stamina not set + Set max Stamina | SC-393 | 5750b103, ffef3932, 5aecd13c |
| Bad max_stamina same row; `"60"` accepted | SC-393 | 7984f9da ("one authored max_stamina rule") |
| `5 \| 5` read per minion | SC-393 | 5750b103, 16720a04, 5561e4c3 |
| Hero-side creature under Enemy groups refused with a message; rest keeps working | SC-393 | 5750b103, 7984f9da, 810d577c, 16720a04 |
| `.nan` repaired on load | SC-393 | 5750b103 (CHANGELOG SC-393 bullet, last paragraph) |
| Initiative block suggests fields, nested too | SC-707 | 5ca17c5e, a4361fb2, 004d2e0e, 110c54ca, b8eb0aaa |

Montage Test
| Line | SC | Commits |
|---|---|---|
| Set limits… Easy/Moderate/Hard | SC-691 | e1792b4a, 1c9a15ce, 8887791b |
| Remove a hero | SC-690 | f6205e58, 2caffad1, 53960ef0, fc027acd |

Writing blocks
| Line | SC | Commits |
|---|---|---|
| Insert inside a block/properties refused with a message (rc.3 KI fixed) | SC-687 | 471e2c0f, 8e36a757, d3a9619f, 6866cbcc, 67e86de5, 136d6615, 1aaa8e70, 0b2b967e |
| Several cursors: own block per cursor, one undo | SC-692 | 77fbd3a3 |
| /ds list closes after a pick | SC-682 | d6d3be74, 3001abb4 |
| Enter right after typing picks what you typed; field names too | SC-693 | 576c3b08, 93e2490e, 4380abfa, a6dc9321 |
| /ds pick safe when note changed elsewhere | SC-693 | 576c3b08 (CHANGELOG SC-693 bullet, paragraph 2) |
| Skills `custom_skills` nested suggestions | SC-707 | a4361fb2 (e2e AUTH-K20 3a09fc95/094ffedc; docs/writing-blocks.md:87) |

## Known issues → source

| Line | Source |
|---|---|
| Embedded tracker stale (SC-538) | 7.0.0 notes (verified at cc14c530 per brief), shortened |
| Plain-quote Live Preview (SC-711) | 7.0.0 notes |
| List-item block can't save | 7.0.0 notes; also rc.3 KI #1 |
| Mid-word field-name pick doubles (SC-678) | rc.3 KI #3, narrowed to field names; still open (FLAG A) |
| Canvas read-only | 7.0.0 notes |
| Summoner minions not trackable | 7.0.0 notes; SC-393 bullet says the same |
| Field suggestions only on 3 elements | 7.0.0 notes |

## Behind the scenes → commits

| Line | Commits |
|---|---|
| Docs rewrite + new pages | SC-419: 67b8ae7a, c3b8a580, 5383d161, f32a6f58, 264db8af, 62db505b, 5cac993b, 53ddbe95, … (57 docs(SC-419) commits) |
| Screenshots/GIFs regenerated | 48bbfbea, 33d10920, c354a291 |
| Docs examples tested to parse | 06a3b39f |
| No polyfill.io | ca4026f1 |
| Docs root redirect once 7.0.0 ships | cc14c530 (runs on main pushes only) |
| e2e covers sync/migration windows + new tests | SC-441: d9b7264a..e783b068 (19 commits); per-ticket e2e commits |
| Flaky sync test fixed | f5888bda (SC-699 test race; SC-699 itself stays open) |
| CHANGELOG 7.0.0 complete, at top | fd4b8ef7 |

## Left out

- Experimental-only: SC-688 (5144855b; its CHANGELOG bullet says the value lists belong to `ds-roll`, behind Experimental). SC-393 partials: 5561e4c3 Edit-form preview; 7984f9da "builder wording" (`src/elements/encounter/view.ts`, encounter builder). SC-707: Roll `tiers` example (1ff0e132).
- Not user-visible: SC-441 `data-dse-control` ids (d9b7264a); SC-687 refactor 5161282e; SC-707 chore aa06a043; SC-734 test comment 3a6b97e5; SC-701/702/703 test markers.
- FLAG D candidates (open `knownBug` markers at cc14c530, not in the 7.0.0 list): SC-702 (`e2e/specs/sync/known-bugs.e2e.ts:182`: with "Automatically update internal links" OFF, the migration preview doesn't name that setting before the run); SC-703 (`:192`: keyboard focus after a migration phase change); SC-699 (after a failed first sync, the next Sync asks the "already has files" question).
