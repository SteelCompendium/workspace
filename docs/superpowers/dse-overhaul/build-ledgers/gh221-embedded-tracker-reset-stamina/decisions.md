# GitHub #221 decisions ledger (embedded tracker reads 0/30 after "Reset encounter state")

Worktree: `/home/scott/code/steelCompendium/worktrees/gh221-embedded-tracker-reset-stamina`, branch `gh221-embedded-tracker-reset-stamina`, base dse develop `ceb80e08`.

## Scott's rulings
- 2026-12-24 (relayed by the dispatcher, not a direct quote): he is at work and can answer few design questions; the owner makes the call where the ticket and conventions allow.

## Owner findings and rulings
- 2026-12-24: the report was made at `d689b719` (2026-11-04). SC-576 (`61a7918e` + `fddfb7b3` + `fbaba3da`, 2026-11-10) later fixed the same symptom at the source: `resetEncounter` drops `current_stamina`, and the view painted `?? 0` from that model. The view now writes, then rebuilds from a fresh parse. So the bug was not embed-specific by cause (inferred from code and the SC-576 changelog).
- Not proven yet: that the fix holds inside an embed. SC-576's ledger never mentions embeds and no e2e or lifecycle test resets an embedded tracker.
- Ruling: do not close on inference. One worker writes an embedded reset e2e regression test, shows it RED at `97a9c93b` (parent of `61a7918e`) and GREEN at `ceb80e08`. If green at head: land the test only. If red at head: fix.

## Workers
- r1 implementer (Sonnet): commit `323512cb`, tests only (INIT-X08 Reading, INIT-X09 Live Preview, fixture `Initiative/rich-embed.md`). GREEN on head on Obsidian 1.14.4 and 1.15.1.
  RED control: a one-line mutant on head (reset callback back to `rebuildAndPersist()`), NOT a build of `97a9c93b`; run on 1.14.4 only; showed 0/30 and 0/40, both Dying, file on disk correct. Owner viewed the red screenshot: matches the ticket.
- 2026-12-24 finding: #221 was already fixed by SC-576. Not embed-specific: SC-576's own e2e (INIT-X05/X06) had the same symptom in a plain note.
- Ruling, follow-up "move the 2 s DOM-quiet wait into e2e/driver/dse.ts": DROPPED. Two uses, test-only, no user effect.
- Ruling, CHANGELOG: no entry. No user-visible change here; SC-576 has its own entry.
- r2: independent reviewer (Opus) reviews the diff and runs full e2e and lifecycle.
- 2026-12-24 (dispatcher): develop moved `ceb80e08` -> `24f96596` (SC-740). Rebase onto it before land-ready. No file overlap with `323512cb` (checked); no CHANGELOG entry on our side.
- Ruling, gates after the rebase: stop the queued old-base lifecycle parts 6 and 7; rebase; require `main.js` = develop's recorded `8a4b4845…` (we ship no src); re-run jest, the full e2e (this commit changes e2e) and lifecycle parts 6 and 7 on the rebased head. Lifecycle parts 1-5 are not repeated: run on the old base with this commit, and SC-740 reports 65/65 on the same bundle bytes. State this split in the land-ready report.
- 2026-12-24 (dispatcher): develop moved again `24f96596` -> `bb88d9b0` (#352: StatblockConfig, statblock docs, CHANGELOG, unit tests). No overlap with our four files. Our commit was `21e405cd` on `24f96596`.
- Ruling, gates on `bb88d9b0`: `main.js` must equal develop's recorded `c5e59598…`; tsc, jest, the e2e file `reset-encounter.e2e.ts` and lifecycle parts 6 and 7. The full e2e is NOT repeated a third time: it passed with this commit on both earlier bases, and #352's owner reports a full 0-failed run on the same bundle bytes. State the split in the land-ready report.
- r2 reviewer (Opus): LAND. Rebased commit `cd331874` on `bb88d9b0`, range-diff equal. Red control on the real `97a9c93b` source on 1.14.4 and 1.15.1. 26 probe scenarios on 1.14.4 all at full stamina. The report came back inline (its harness blocked the file); logs are here as `gh221-r2-*`.
- Ruling LOW-1 (README fixture row placed between the squad rows): DROPPED, cosmetic, every fixture is still listed.
- Ruling INFO-1 (`heroCards` does not require `.internal-embed`): DROPPED, the host note has no tracker of its own and an extra copy fails `toEqual`.
- Ruling INFO-2 (2 s DOM-quiet wait has no limit of its own): DROPPED, mocha's 45 s limit bounds it; slowest case 20.1 s at 12x CPU throttle.
- LAND-READY reported to the dispatcher 2026-12-24: `cd331874`. Closing comment draft and landing text are in this folder.
