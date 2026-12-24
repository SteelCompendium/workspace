# gh352 decisions ledger

Ticket: GitHub SteelCompendium/draw-steel-elements#352 (labels `bug`, `DS Statblock`, `priority: low`; no comments at 2026-12-24).
Worktree: /home/scott/code/steelCompendium/worktrees/gh352-statblock-roles-organization, plugin branch `gh352-statblock-roles-organization`, cut from origin/develop `ceb80e08`.

## The ticket, verbatim
> Statblocks written before 7.0.0 with the old `roles:` key lose the organization when it is Retainer, Companion or Champion.
>
> - `roles: [Retainer, Harrier]` becomes role Harrier with no organization, so "Retainer" is gone.
> - `roles: [Champion]` becomes the role "Champion" with no organization.
>
> Blocks using the current `organization:` and `role:` keys are not affected.
>
> **Cause:** `src/model/StatblockConfig.ts` has its own list of organizations (Minion, Horde, Platoon, Elite, Solo, Leader), copied from the SDK's markdown statblock reader. The SDK reader was missing the same three values and is being fixed under SC-415.
>
> **Fix:** add `CHAMPION`, `COMPANION` and `RETAINER` to `ORGANIZATIONS` in that file, with a unit test for each. This does not need the new SDK version.
>
> Found by reading the code during the SC-415 review; not reproduced in Obsidian.

## Session note from Scott (2026-12-24, relayed by the dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and conventions allow. Land-ready goes to the dispatcher; never tag or release.

## Facts checked by the owner (2026-12-24)
- The SDK reader on data-sdk-npm origin/v3 now has nine: CHAMPION COMPANION ELITE HORDE LEADER MINION PLATOON RETAINER SOLO. The plugin's copy has six. The installed SDK 3.1.0 predates that fix.
- What a reader sees: the card header prints organization then role. `[Retainer, Harrier]` prints "Harrier" today and should print "Retainer Harrier". `[Champion]` alone prints "Champion" before and after (the word only sits in the wrong field), and its tint text falls back to the organization. The changelog must not claim more than this.
- The old published compendium (data-md-dse, data-bestiary-yaml HEAD) wrote ONE combined entry: `- Minion Harrier`, `- Harrier Retainer`. The shim puts that whole string in `role`. The header still prints every word and `roleOf` still finds the combat role.

## Owner decisions
- D1. Do exactly the ticket's fix: three names added to the set, nothing else in the classification.
- D2. Combined entries (`- Harrier Retainer`): not split, no ticket. No word is lost on the card; the only code that reads `organization` alone is the encounter builder, which loads creatures from the synced compendium by code, never from an old hand-written block; the shim goes away in 8.0.0.
- D3. Lifecycle and e2e are required locally. No stylesheet or fixture change, so shots, freeze and parity are not run locally (precedent #339, #340); CI's `shots-freeze` covers them.
- D4. No attribution trailers in commits (Scott's global CLAUDE.md).

## Round log
- 2026-12-24 r1 (implementer) dispatched; issue labelled `in progress`. r2 review brief written, to be dispatched once r1 has committed.
- r1 committed `03aa82d8` on `ceb80e08`: red 7 then green 26/26 in the touched files; tsc/lint/lint:review ok, jest 15920/2, `styles.css` hash unchanged, `main.js` `de5ec5f6...`. Lifecycle 1-7 + full e2e queued on the host lock (script PID 2351133, logs in scratchpad/gh352-r1-impl-k7q2/). r2 review dispatched.
- r2 (independent review of `03aa82d8`, inline report, no file) LAND, no HIGH/MEDIUM. Set identical to SDK origin/v3 and covers all 3,094 unified JSON files. Removing each new name turns only its own tests red. 29 inputs base vs head through the rendered card: only intended changes, plus L2. tsc/lint/lint:review/jest green in its own clone.
- Ruling L1 (changelog wrong for the order `[Harrier, Retainer]`, where the ROLE was lost and "Retainer" shown): FOLD.
- Ruling L2 (two organizations in one list, one of them a new name, e.g. `[Minion, Champion]`: card showed both words, now only the last): ACCEPTED. It is the documented last-wins rule, same as `[Horde, Elite]` today and the SDK reader; no statblock in the data has two; mentioned in the closing comment.
- Ruling I1 (`docs/statblock.md:122`, `:385` list only the six old organizations): FOLD, two lines.
- Ruling I2 (comment in encounter/view.ts:600 lists six): DROP, a comment about minion detection, nothing depends on it.
- Ruling I3 (no test fails if LEADER or PLATOON leaves the set): FOLD, run the "alone" case over all nine names.
- r3 = text, docs and test only, no `src/` change: the lifecycle and e2e runs started on `03aa82d8` carry if the built `main.js`/`styles.css` hashes are identical on the r3 head.
- r3 sent to the r1 implementer (resumed). Closing comment draft updated for L1 and L2.
- r3 committed `4cf683b2` (changelog, docs, test only; 32/32 in the two files). Owner read the delta: matches the rulings. Waiting for the lifecycle parts and e2e (part 1 started 15:12:59); then on the final head: rebase if develop moved, full static gates, build hash compare, report.
- 2026-12-24 17:22, dispatcher: develop moved `ceb80e08..24f96596` (SC-740, roll parsing, flat-roll text, docs, changelog). CURRENT at `24f96596`: jest 15923/2 (347 suites + 1 skipped), e2e 1031/1038 ok 0 failed 7 known-bug 564/564, lifecycle 65/65. Rebase required, keep both changelog entries.
- Owner read the logs: lifecycle parts 1-6 all exit 0, 57/57 (21, 16, 9, 4, 7, 4), part 1 on `03aa82d8`, parts 2-6 on `4cf683b2`. Part 7 is queued on the lock, e2e after it.
- Ruling: rebase NOW, while part 7 waits, so part 7 and the FULL e2e run on the rebased head. Parts 1-6 are not repeated: SC-740 and this change share no `src/` file, and 65/65 was measured on SC-740's own head. Say so in the land-ready report (precedent #339 / #266).
- r4 DONE: rebased head `bb88d9b0` on `24f96596`, range-diff identical. Static gates in a scratch clone: jest 15936/2, tsc/lint/lint:review ok, `main.js` `c5e59598...`, `styles.css` unchanged. Lifecycle part 7 4/4 on `bb88d9b0`, so 65/65 in total (parts 1-6 on `ceb80e08`). Full e2e pending on `bb88d9b0`.
- Full e2e on `bb88d9b0`: 1031/1038 ok, 0 failed, 7 known-bug, 564/564, exit 0, first run; built files match the scratch-clone build. origin/develop still `24f96596`.
- LAND-READY reported to the dispatcher 2026-12-24. Landing text and closing comment draft are in this folder.
