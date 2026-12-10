# SC-387 R1b — DSE branches outside the worktrees (read-only inventory)

**Exec summary** (survey 2026-11-27; base origin/develop `44bab481`, origin/main `e38d4de4`)
1. Main-checkout dse local branches: **83 / 83 LANDED by test 1** (every tip is an ancestor of origin/develop; 81 sit on develop's first-parent line, `hotfix/6.0.2` arrived through merge `b69ec1ab` (SC-328)). 0 ORPHAN-WORK, 0 SUPERSEDED, 0 EMPTY, 0 UNKNOWN.
2. origin remote branches: **31** (plus `origin/HEAD` -> `origin/main`). **28 LANDED** (test 1), **2 ORPHAN-WORK** under the strict rule, both de-facto superseded, **1 EXCLUDED** (`gh-pages`, generated docs deploy, unrelated root).
3. ORPHAN-WORK: `origin/linked-compendium` (`01761516`, 2026-03-27, Scott, "linked compendium" download option, 4 files +55/-11, conflicts with develop, approach replaced by the 6.0 data-unified + scc.v1 sync); `origin/schema-update` (`b1b35b9b`, 2025-06-14, Scott, statblock-schema 2.4.0 draft, 10 src/doc files +141/-91 plus package-lock, conflicts, the 2.4.0 release shipped the npm SDK instead). Neither is named in any ledger or handoff, so Scott has to rule on them.
4. Long-lived lines: origin/main = origin/hotfix/6.0.2 = local hotfix/6.0.2 = `e38d4de4` (tag 6.0.2). main has 0 commits that develop lacks. develop is 2052 ahead of main and 45 ahead of `7.0.0-rc.3`. Local `main` is stale at `0645aca4` (tags 5.1.1, 6.0.1): 3 behind origin/main, 0 ahead.
5. Stashes: **none**. dse git-worktree registrations besides the main checkout: **1**, `/home/scott/code/steelCompendium/worktrees/dse-hotfix-6.0.2` on `hotfix/6.0.2` @ `e38d4de4`. Not locked, not prunable, gitdir present, no in-progress merge or rebase markers.
6. Other refs: nothing outside heads/remotes/tags (no refs/stash, refs/original, or tool refs). 49 local tags match the 49 on origin, and all are reachable. `1.1.0-initiative-1` is off-branch but LANDED by test 2 (19/19 commits are patch-equivalent).
7. Reflogs: HEAD (920 entries), develop (236), all 83 per-branch reflogs (555 old/new shas) and the hotfix worktree HEAD (4): **0 commits unreachable** from origin/develop or origin/main. ORIG_HEAD values are on develop or main.
8. Uncommitted dirt in the main-checkout dse: `M demo-vault/.obsidian/appearance.json`, `M demo-vault/Welcome.md`, `?? compendium-manifest.json`, `?? "demo-vault/montage 1.md"`. All of it is expected (Scott's vault). `appearance.json` is not on the brief's list but is a vault file. This file set is unchanged from before to after the survey.
9. Name overlap with ../worktrees/: only `hotfix/6.0.2` (the `dse-hotfix-6.0.2` worktree is a linked worktree of this same repo, so it is the same ref, not a copy; R1a covers its contents). None of the other 19 worktree branches exists as a main-checkout local branch or on origin, so R1a's clones are their only copy.

Method note: the system git is 2.34.1, which has no `merge-tree --write-tree`. Test 3 was therefore run with legacy `git merge-tree <base> origin/develop <tip>` (conflict markers and "changed in both" / "removed in local" counts) plus grep of develop for distinctive strings. Test 3 was needed only for the two non-ancestor branches. Scratch evidence: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc387-r1b/` (local.txt, remote.txt, landing.txt, reflog-*.txt, mt-old-*.txt, *.diff). Refs fetched into my clone: `refs/sc387/main-local/*` (83).

## 1. Main-checkout dse local branches (83)

Source: `/home/scott/code/steelCompendium/workspace/draw-steel-elements` `refs/heads/*`, fetched as `refs/sc387/main-local/*`. Every row: own commits vs origin/develop = 0, cherry = 0/0.
Worktree name overlap: `hotfix/6.0.2` only (see R1a for `worktrees/dse-hotfix-6.0.2`, which is the same ref). Branches also on origin with the same sha: `develop`, `hotfix/6.0.2`, `sc639-negotiation-reset-focus`. Local `main` (`0645aca4`) differs from origin/main (`e38d4de4`) because it is stale, not diverged.
Ticket mapping for the scNNN branches comes from the branch name. The evidence column cites the HANDOFF.md row that names the branch in backticks, when there is one.

| branch | tip sha | last commit date | ticket | bucket + test | fate evidence (path:line) |
|---|---|---|---|---|---|
| `develop` | `44bab481` | 2026-11-27 | SC-391 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line |
| `hotfix/6.0.2` | `e38d4de4` | 2026-09-18 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge b69ec1ab 2026-09-23 merge: SC-328 — merge 6.0.2 hotfix (main e38d4de) forward  |
| `main` | `0645aca4` | 2026-01-25 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `sc349-skills-print-clip` | `69b5c0d4` | 2026-11-04 | SC-349 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:105 |
| `sc435-e2e-minion-pool` | `2ee2e405` | 2026-11-10 | SC-435 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:162 |
| `sc436-e2e-conditions-modal` | `97a9c93b` | 2026-11-10 | SC-436 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:163 |
| `sc437-e2e-initiative-tracker` | `32441332` | 2026-11-10 | SC-437 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:164 |
| `sc438-e2e-montage` | `f6e504c7` | 2026-11-13 | SC-438 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:212 |
| `sc439-e2e-negotiation` | `8a81c5a7` | 2026-11-14 | SC-439 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:198 |
| `sc440-e2e-settings-tab` | `941b814f` | 2026-11-14 | SC-440 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:235 |
| `sc480-twin-save-after-note-change` | `eeed5182` | 2026-11-10 | SC-480 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:167 |
| `sc490-montage-pin-hero-column` | `248e202b` | 2026-11-04 | SC-490 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:157 |
| `sc520-lp-callout-menu-click` | `7bd8040b` | 2026-11-04 | SC-520 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:248 |
| `sc526-recoveries-popover-hostleak` | `6270e84a` | 2026-11-06 | SC-526 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:247 |
| `sc556-outside-edit-open-form` | `f69b8fd6` | 2026-11-10 | SC-556 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:165 |
| `sc558-left-stripes` | `10db67e3` | 2026-11-10 | SC-558 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:146 |
| `sc561-gs59-timeout` | `6153acfe` | 2026-11-10 | SC-561 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:161 |
| `sc563-crest-fill-eyebrow-tint` | `1516f894` | 2026-11-13 | SC-563 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:245 |
| `sc566-pool-modal-overkill` | `b4e7b4f4` | 2026-11-11 | SC-566 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:171 |
| `sc567-pool-modal-overticked-apply` | `f2889351` | 2026-11-11 | SC-567 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:173 |
| `sc568-jest-load-timeouts` | `b1e4f027` | 2026-11-13 | SC-568 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:195 |
| `sc569-minion-pool-modal-title` | `6785fa06` | 2026-11-13 | SC-569 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:197 |
| `sc570-recov-r07-double-write` | `ce4937ef` | 2026-11-11 | SC-570 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:183 |
| `sc572-pool-modal-condition-keyboard` | `a339e7b3` | 2026-11-11 | SC-572 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:169 |
| `sc573-pool-zero-apply` | `6c7216e8` | 2026-11-11 | SC-573 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:174 |
| `sc574-pool-modal-custom-conditions` | `ec26b709` | 2026-11-11 | SC-574 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:177 |
| `sc575-reset-squad-pips` | `734d7745` | 2026-11-11 | SC-575 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:168 |
| `sc576-reset-encounter-display` | `fbaba3da` | 2026-11-10 | SC-576 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:166 |
| `sc577-malice-negative` | `93b3a382` | 2026-11-11 | SC-577 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:172 |
| `sc578-malice-clamped-log` | `c3fd8323` | 2026-11-11 | SC-578 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:175 |
| `sc580-conditions-type-to-search` | `93e8e48c` | 2026-11-12 | SC-580 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:192 |
| `sc581-condition-colour-clear` | `2074a152` | 2026-11-13 | SC-581 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:208 |
| `sc582-swatch-colour-names` | `dcc53f0f` | 2026-11-12 | SC-582 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:238 |
| `sc583-condition-key-case` | `d0561a68` | 2026-11-12 | SC-583 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:240 |
| `sc584-embed-form-save-refusals` | `eaa8742a` | 2026-11-11 | SC-584 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:170 |
| `sc585-conditions-last-remove-focus` | `3a5986d3` | 2026-11-13 | SC-585 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:209 |
| `sc586-conditions-yaml-display` | `14521bf0` | 2026-11-13 | SC-586 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:231 |
| `sc588-initiative-focus-after-rebuild` | `e0e49d4d` | 2026-11-11 | SC-588 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:181 |
| `sc589-malice-quickadd-lost-on-rebuild` | `b5d18f79` | 2026-11-11 | SC-589 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:243 |
| `sc592-pool-modal-condition-rewrite` | `79da77f8` | 2026-11-11 | SC-592 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:179 |
| `sc593-census07-load-timeout` | `4f0c87f2` | 2026-11-11 | SC-593 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:178 |
| `sc594-hover-heading-card-write` | `da2bdbc6` | 2026-11-11 | SC-594 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:185 |
| `sc595-hover-form-click-closes` | `94133a5a` | 2026-11-11 | SC-595 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:176 |
| `sc596-hover-embed-form-wrong-block` | `c6077860` | 2026-11-12 | SC-596 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:188 |
| `sc597-hover-modal-keyboard-closes` | `e5b6f9f2` | 2026-11-11 | SC-597 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:180 |
| `sc598-hover-modal-fast-second-click` | `8b84b635` | 2026-11-11 | SC-598 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:184 |
| `sc600-group-amount-mismatch-conditions` | `d984b115` | 2026-11-12 | SC-600 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:182 |
| `sc601-compendium-search-hover` | `231f2a3b` | 2026-11-12 | SC-601 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:189 |
| `sc602-live-preview-focus-on-save` | `711844f3` | 2026-11-12 | SC-602 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:237 |
| `sc603-focus-after-pool-apply` | `5f7c5336` | 2026-11-11 | SC-603 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:186 |
| `sc605-lp-quickadd-draft-on-save` | `63e00d7e` | 2026-11-13 | SC-605 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:239 |
| `sc606-montage-edit-no-skills` | `7866426e` | 2026-11-11 | SC-606 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:187 |
| `sc607-open-preview-stale-card-write` | `c329ff35` | 2026-11-12 | SC-607 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:191 |
| `sc608-outside-edit-tracker-window` | `c0995beb` | 2026-11-13 | SC-608 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:193 |
| `sc609-roster-click-focus` | `622b0904` | 2026-11-12 | SC-609 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:241 |
| `sc610-montage-nameless-hero` | `3ad68185` | 2026-11-12 | SC-610 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:190 |
| `sc612-twin-deleted-wholenote-pin` | `1f1ae442` | 2026-11-13 | SC-612 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:246 |
| `sc613-conditions-type-to-search-focus` | `9b94baf2` | 2026-11-13 | SC-613 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:232 |
| `sc614-conditions-mouse-remove-focus` | `506786cb` | 2026-11-13 | SC-614 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:233 |
| `sc615-initiative-quickadd-focus` | `a5313f9d` | 2026-11-14 | SC-615 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:234 |
| `sc616-gs91-hover-flake` | `1cc54eac` | 2026-11-13 | SC-616 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:194 |
| `sc619-crlf-hover-refusal` | `df92a3f6` | 2026-11-13 | SC-619 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:210 |
| `sc621-part-pin-one-sided-edit` | `27120710` | 2026-11-13 | SC-621 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:211 |
| `sc625-montage-unknown-yaml-keys` | `76520b1f` | 2026-11-14 | SC-625 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:214 |
| `sc626-montage-focus-after-write` | `11fbded6` | 2026-11-14 | SC-626 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:213 |
| `sc627-montage-duplicate-hero` | `afd1436c` | 2026-11-14 | SC-627 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:201 |
| `sc628-montage-wrong-type-values` | `10c271fe` | 2026-11-14 | SC-628 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:202 |
| `sc629-montage-final-result` | `3e88b3f5` | 2026-11-14 | SC-629 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:203 |
| `sc631-montage-skill-casing` | `2777484c` | 2026-11-14 | SC-631 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:204 |
| `sc637-negotiation-unknown-yaml-keys` | `620d5774` | 2026-11-14 | SC-637 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:215 |
| `sc638-negotiation-wrong-type-values` | `12aaf5b5` | 2026-11-14 | SC-638 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:216 |
| `sc639-negotiation-reset-focus` | `a9f0af1d` | 2026-11-14 | SC-639 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:226 |
| `sc640-negotiation-motivation-names` | `cefa9ca8` | 2026-11-15 | SC-640 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:220 |
| `sc642-negotiation-complete-focus` | `09c879f2` | 2026-11-14 | SC-642 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:218 |
| `sc643-sync-empty-destination` | `7b9e82cf` | 2026-11-14 | SC-643 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:199 |
| `sc646-sync-uncaught-promise` | `ad21dc87` | 2026-11-15 | SC-646 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:227 |
| `sc648-negotiation-menu-position` | `e1be1775` | 2026-11-14 | SC-648 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:225 |
| `sc649-negotiation-roll-counts` | `5f962390` | 2026-11-14 | SC-649 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:219 |
| `sc650-montage-outside-edit-window` | `42c26272` | 2026-11-15 | SC-650 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:205 |
| `sc651-preset-custom` | `fcc7278e` | 2026-11-15 | SC-651 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:221 |
| `sc652-wrapper-keys-kept` | `bab0dbb2` | 2026-11-15 | SC-652 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:228 |
| `sc656-negotiation-outside-edit-focus` | `d62f0b26` | 2026-11-15 | SC-656 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:223 |
| `sc662-sidebar-pending-saves` | `129beb18` | 2026-11-15 | SC-662 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:206 |

Note on the HANDOFF rows: most rows read "`<branch>` (removed) | preserved: build-ledgers/<branch>* | **landed <date>** dse develop `<tip>`". Example, docs/handoffs/HANDOFF.md:162: "`sc435-e2e-minion-pool` (removed) | preserved: `build-ledgers/sc435-e2e-minion-pool*` | **landed 2026-11-10** dse develop `2ee2e405`". The worktree was removed, but the local branch ref stays in the main checkout. These 80 sc* refs are cosmetic leftovers, and their content is on develop.

## 2. origin remote branches (31 + origin/HEAD)

Source: my clone after `git fetch origin --prune` (no change since the dispatch fetch). The main checkout's own `refs/remotes/origin/*` match this set except one stale ref, `origin/gh-pages` (`0dd71dde`, now `d41d2826`). No branch deleted on origin lingers there.
Stale-but-landed origin branches are already recorded as deletable at docs/handoffs/HANDOFF.md:867-869: "The stale **origin** branches (`f2` …, plus `sc10-steel`, `sc4-init-fix`, `d4-prefs`, `d5-rolling`, `d9-authoring`, `dse-framework`) can all be deleted — everything is on main. Not done yet; purely cosmetic." `main-7.0-backup` is recorded at docs/handoffs/HANDOFF.md:1063: "main-7.0-backup (221acc9) kept as belt-and-braces". The 2024–2025 branches (`ability-refactor` … `v2-sdk`) are Scott-authored pre-ticket feature branches, and every one is an ancestor of origin/main.

| branch | tip sha | last commit date | ticket | bucket + test | fate evidence (path:line) |
|---|---|---|---|---|---|
| `ability-refactor` | `3d7691ee` | 2024-10-17 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `character-sheet-ele` | `77e71127` | 2024-10-28 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `compendium-data-ref` | `16c992bc` | 2026-01-25 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `condition-customizaton` | `e64b956a` | 2024-09-28 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `d4-prefs` | `0a00cb56` | 2026-07-10 | — | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:868 |
| `d5-rolling` | `6b4a5329` | 2026-07-11 | — | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:868 |
| `d9-authoring` | `4d09614d` | 2026-07-12 | — | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:868 |
| `data-dl` | `21f54f2e` | 2024-10-17 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge 015d40ac 2024-10-17 Merge branch 'data-dl' into ability-refactor |
| `data-sdk-npm` | `0df1ec34` | 2025-08-19 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `develop` | `44bab481` | 2026-11-27 | SC-391 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line |
| `dse-framework` | `ace65d17` | 2026-07-10 | — | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:667 |
| `f2` | `40d341e7` | 2026-07-19 | SC-10 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line |
| `featureblocks` | `836907a7` | 2026-01-19 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `gh-pages` | `d41d2826` | 2026-11-27 | (SC-164 docs CI) | EXCLUDED — generated deploy branch (unrelated root, 75 bot commits) | `github-actions[bot]` "Deployed 44bab48 to dev with MkDocs 1.6.1 and mike 2.2.0"; origin/develop:.github/workflows/ci.yml:3-5 |
| `hotfix/6.0.2` | `e38d4de4` | 2026-09-18 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge b69ec1ab 2026-09-23 merge: SC-328 — merge 6.0.2 hotfix (main e38d4de) forward  |
| `initiative` | `cf652169` | 2024-09-26 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `linked-compendium` | `01761516` | 2026-03-27 | none (pre-ticket, Scott-authored) | ORPHAN-WORK (strict; de-facto superseded) — tests 1/2/3 fail (2 own commits, cherry +2, merge conflicts) | no ledger names it; approach replaced by origin/develop:.repo-docs/decisions/2026-07-01-data-unified-and-scc-resolution.md:8-27 (see detail) |
| `main` | `e38d4de4` | 2026-09-18 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge b69ec1ab 2026-09-23 merge: SC-328 — merge 6.0.2 hotfix (main e38d4de) forward into develop |
| `main-7.0-backup` | `221acc93` | 2026-08-12 | SC-123 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line |
| `negotiation` | `37a13059` | 2024-09-30 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge 26989323 2024-10-02 Merge branch 'negotiation2' |
| `negotiation2` | `a07f6c98` | 2024-10-02 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | reached develop via merge 26989323 2024-10-02 Merge branch 'negotiation2' |
| `sample-design` | `68dc76b6` | 2024-09-02 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `sc10-steel` | `a9d4ec75` | 2026-07-10 | SC-10 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:867 |
| `sc4-init-fix` | `76df29f0` | 2026-07-10 | SC-4 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:868 |
| `sc434-ci-e2e` | `f42546b8` | 2026-11-22 | SC-434 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:28 |
| `sc639-negotiation-reset-focus` | `a9f0af1d` | 2026-11-14 | SC-639 | LANDED — test 1 (ancestor of origin/develop) | tip is on develop's first-parent line; docs/handoffs/HANDOFF.md:226 |
| `schema-update` | `b1b35b9b` | 2025-06-14 | none (pre-ticket, Scott-authored) | ORPHAN-WORK (strict; de-facto superseded) — tests 1/2/3 fail (11 own commits, cherry +11, conflicts) | no ledger names it; 2.4.0 shipped from `data-sdk-npm` (tag 2.4.0 = 0df1ec34) instead (see detail) |
| `squads` | `0f74eb3c` | 2024-09-29 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `statblocks` | `c0365ac4` | 2024-10-06 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `tierValues` | `9c17f449` | 2024-09-05 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |
| `v2-sdk` | `da193380` | 2025-09-26 | — | LANDED — test 1 (ancestor of origin/develop and origin/main) | tip is on develop's first-parent line |

## 3. Long-lived lines relationship

| pair | left-only / right-only commits | note |
|---|---|---|
| origin/main vs origin/develop | 0 / 2052 | main (`e38d4de4`, tag 6.0.2) is an ancestor of develop. The 6.0.2 hotfix reached develop via merge `b69ec1ab` 2026-09-23 "merge: SC-328 — merge 6.0.2 hotfix (main e38d4de) forward into develop" |
| origin/hotfix/6.0.2 vs origin/main | 0 / 0 | same commit `e38d4de4` |
| local hotfix/6.0.2 vs origin/hotfix/6.0.2 | 0 / 0 | same commit. Checked out in the `worktrees/dse-hotfix-6.0.2` linked worktree |
| local main vs origin/main | 0 / 3 | local main is stale at `0645aca4` (tags 5.1.1 + 6.0.1, the force-reset point at docs/handoffs/HANDOFF.md:1061-1062). Not diverged |
| 7.0.0-rc.3 (`aee83dc1`) / rc.2 (`758a8956`) vs origin/develop | develop +45 / +59 | both tags are on develop |
| origin/HEAD | -> origin/main | |

So everything on hotfix/6.0.2 is also on main and on develop. Recorded at docs/git-workflow.md:77-78: "`main` holds released content only. It sits at the last released tag (`6.0.2`/`e38d4de`, a hotfix cut from `main` — not from `develop` — so `develop` must port it: SC-328 …)".

## 4. Stashes, worktree registrations, other refs, working-tree dirt

| item | finding |
|---|---|
| `git stash list` (main-checkout dse) | empty. No `logs/refs/stash`, no `refs/stash` |
| `git worktree list --porcelain` | (1) main checkout `/home/scott/code/steelCompendium/workspace/draw-steel-elements` @ `44bab481` branch develop. (2) `/home/scott/code/steelCompendium/worktrees/dse-hotfix-6.0.2` @ `e38d4de4` branch `refs/heads/hotfix/6.0.2`. No `locked` or `prunable` lines. The admin dir `.git/worktrees/dse-hotfix-6.0.2/` has gitdir -> `/home/scott/code/steelCompendium/worktrees/dse-hotfix-6.0.2/.git` (exists), no `locked` file, no MERGE_HEAD / REBASE_HEAD / rebase-* / CHERRY_PICK_HEAD / AUTO_MERGE. Its ORIG_HEAD `f860156c` is on main and develop. Its contents: see R1a |
| non-branch refs (`for-each-ref refs/` minus heads/remotes/tags) | none |
| tags | 49 local = 49 on origin (same names). All reachable from origin/develop or origin/main, except `1.1.0-initiative-1` (`adbf6396`, 2024-09-24, 19 commits "checkpoint" … "Adds conditions support") = **LANDED by test 2** (`git cherry origin/develop`: 19 `-`, 0 `+`) |
| in-progress op markers in main dse `.git/` | none (no rebase-merge/apply, MERGE_HEAD, CHERRY_PICK_HEAD, REVERT_HEAD, BISECT_LOG, AUTO_MERGE). ORIG_HEAD `4b233886` (SC-688 test) is on develop |
| uncommitted dirt (main-checkout dse) | `M demo-vault/.obsidian/appearance.json`, `M demo-vault/Welcome.md`, `?? compendium-manifest.json`, `?? "demo-vault/montage 1.md"`. All expected (Scott's vault). `appearance.json` is an Obsidian vault setting, not on the brief's list. The set is identical before and after the survey |

Aside (out of my scope, for R1a/owner): the workspace superproject's admin dir `/home/scott/code/steelCompendium/workspace/.git/worktrees/sc667-lp-callout-montage-focus/` has a `REBASE_HEAD` file (possibly an interrupted rebase in that worktree's superproject), and `.git/worktrees/sc471-sidebar-hotkey-fence/` has `AUTO_MERGE`. I saw these by accident and did not inspect them.

## 5. Reflog candidates

Scope: main-checkout dse HEAD reflog (920 entries, back to 2026-08-26), develop reflog (236), all 83 `logs/refs/heads/*` (555 old+new sha entries, 239 unique), and the hotfix worktree's HEAD log (4). I went past the -n 200 cap because there were only 237 unique shas for HEAD+develop.

**Result: 0 entries whose commit is unreachable from origin/develop or origin/main.** There are 208 `reset:`/rebase entries in the HEAD reflog, and every pre- and post-state sha is on develop. No dangling-work candidates.

## ORPHAN-WORK detail

### `origin/linked-compendium` — `01761516`, 2026-03-27, Scott Tomaszewski
- Ticket: none (pre-ticket era. No mention of `linked-compendium`, `data-md-dse-linked` or `compendiumVariant` in HANDOFF.md, build-ledgers, `.superpowers/sdd/`, CHANGELOG or develop).
- Commits (2): `725d46d0` "Adds support for optionally downloading the linked compendium", `01761516` "Fixing links". Base `2e81b5f3` (2026-01-30, on develop).
- Files: `main.ts`, `src/model/Settings.ts`, `src/utils/CompendiumDownloader.ts`, `src/views/SettingsTab.ts`. **4 files, +55 / -11.**
- Meaning: a "Compendium Variant" setting (unlinked/linked). Picking linked downloads `data-md-dse-linked` instead of `data-md-dse` and rewrites `REL_PATH_PREFIX`/`REL_PATH_SUFFIX` tokens in the extracted .md files into vault-relative links.
- Applies cleanly to develop: **no**. Legacy merge-tree shows 3 "changed in both" (main.ts, Settings.ts, SettingsTab.ts) with 9 conflict hunks, plus modify/delete on `src/utils/CompendiumDownloader.ts`, which develop deleted in `1dc8f654` 2026-07-16 "feat!: data-unified release sync replaces the destructive CompendiumDownloader".
- De-facto superseded: origin/develop:.repo-docs/decisions/2026-07-01-data-unified-and-scc-resolution.md:8 "The plugin downloaded compendium data from `SteelCompendium/data-md-dse`, whose last release predates the pipeline's move to the consolidated `data-unified` repo". Lines 17-27: the new source is `data-unified` `md-dse-unified-{locale}.zip` "with raw `scc.v1:` links — location-independent", resolved by `SccResolver`. Cross-entry links are now delivered by scc.v1 resolution, not by a linked repo variant. The ADR does not name this branch, so the strict bucket is ORPHAN-WORK. Suggested ruling for Scott: SUPERSEDED.

### `origin/schema-update` — `b1b35b9b`, 2025-06-14, Scott Tomaszewski
- Ticket: none (pre-ticket era. Branch name and subjects not found in HANDOFF.md, build-ledgers or `.superpowers/sdd/`).
- Commits (11, all 2025-06-14): `c579cd8d` "Cleaning up ability" … `b1b35b9b` "Cleanup". Base `0240cfa0` (2024-11-02, on main and develop).
- Files: CHANGELOG.md, docs/statblock.md, package-lock.json (+5546, a new lockfile), src/drawSteelAdmonition/ability/MundaneEffectView.ts, src/drawSteelAdmonition/statblock/{AbilitiesView,StatblockProcessor,TraitsView}.ts, src/model/{Ability,Effect,StatblockData}.ts, new src/model/Trait.ts. **11 files, +5687 / -91 (excluding package-lock: 10 files, +141 / -91).**
- Meaning: a draft "2.4.0" statblock schema change. Trait `effect` string becomes an `effects` array, `speed` becomes a string, and a new `withCaptain` field is added, all in the hand-written models.
- Applies cleanly to develop: **no**. Legacy merge-tree shows "changed in both" on CHANGELOG.md and docs/statblock.md (5 conflict hunks), "added in both" on package-lock.json, and modify/delete on all 7 src files. develop removed them: `f1ebc9b4` 2025-06-19 "Model replacements" (src/model/StatblockData.ts) and `440e1f9e` 2026-07-03 Framework v2 statblock migration (StatblockProcessor.ts).
- De-facto superseded: the 2.4.0 release was cut from `data-sdk-npm`, not from this branch. Tag `2.4.0` = `0df1ec34` "Preparing for release" (tip of origin/data-sdk-npm, on main). Its CHANGELOG `## 2.4.0` reads only "- Uses the npm steel-compendium-sdk for parsing", and develop's CHANGELOG goes `## 2.3.0` -> `## 3.0.0` ("Uses the npm steel-compendium-sdk for parsing — Supports latest yaml format for statblocks and abilities"). The SDK (data-sdk-npm, branched from the same base 5 days later) replaced the models this branch edits. `with_captain` exists on develop in another shape (src/drawSteelAdmonition/EncounterData.ts:74). No ledger names this branch, so the strict bucket is ORPHAN-WORK. Suggested ruling for Scott: SUPERSEDED.

## Read-only attestation
- Writes: this report; scratch `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc387-r1b/`; `refs/sc387/main-local/*` plus `git fetch origin --prune` in `/home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans/draw-steel-elements`.
- Main-checkout dse `git --no-optional-locks status --porcelain`: identical before and after (4 vault entries above).
