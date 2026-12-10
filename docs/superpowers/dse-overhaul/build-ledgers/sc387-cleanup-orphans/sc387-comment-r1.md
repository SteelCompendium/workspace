**Ask: six calls below, so I can finish the orphan sweep. Three tickets have finished or nearly finished DSE code that exists only on this computer: SC-471, SC-663 and SC-667.**

I checked every DSE worktree (19) and every DSE branch, local and on GitHub (114). Almost everything is merged. What is left:

### 1. Back up the unmerged work to GitHub?

Four branches have commits that exist only in a worktree on this machine: SC-471, SC-663, SC-667 and SC-691. I would push each one to GitHub as a `wip/<ticket>` branch. Nothing gets merged, but nothing can be lost to a disk wipe or a worktree removal either.

My pick: **yes**. (SC-441 is being worked right now and will be pushed when it lands, so I left it out.)

### 2. SC-471 (the "Send block to sidebar" hotkey does nothing on a block's opening fence line)

The fix was reviewed and land-ready on Oct 21. Since then it has been blocked on a stray test file an agent reviewer left behind. Agents are not allowed to delete it, so it needs you:

```
rm /home/scott/code/steelCompendium/worktrees/sc471-sidebar-hotkey-fence/draw-steel-elements/test/dom/framework/zzSc471RevProbeQ8z.test.ts
git -C /home/scott/code/steelCompendium/worktrees/sc471-sidebar-hotkey-fence/draw-steel-elements worktree prune
```

After that, develop has moved on by 991 commits, and SC-487 changed the same code. It needs one merge round plus a review. The brief for that round is already written.

The ask: after you run those two lines, **queue it now** for 7.0.0, or **leave it deferred** until after the release? It has the `Deferred from 7.0.0` label, and its status says Awaiting, but nobody is working on it.

### 3. SC-667 (a montage write inside a callout sometimes opens the callout as raw source)

The fix is written and passes every gate. Its independent review was started on Nov 15, but the reviewer stopped without writing a report, so the fix was never reviewed. Like SC-471, its status says Awaiting, but nobody is working on it. It applies cleanly to today's develop.

The ask: **queue a fresh owner** to finish the review and land it, or **leave it deferred**? (It also has `Deferred from 7.0.0`. The bug needs two clicks less than 10 ms apart, so real users almost never hit it.)

### 4. SC-663 (the "Add a hero" corner button in the pinned sidebar montage)

Nothing new here. It is already in your Needs Review list: keep a small "HERO +" strip and land the fix, or close it as working as designed (the owner's pick). It is listed so this comment covers every unmerged branch.

### 5. Remove the leftovers of finished tickets?

These worktrees belong to tickets that are Done, and every bit of their DSE code is on develop:

- `dse-hotfix-6.0.2`
- `sc191-montage-design`
- `sc-201`
- `sc201-finish`
- `sc201-project-cards`
- `sc-277`
- `sc-300`

Also in this set: 81 stale local DSE branches in the main checkout, all already merged.

Two of these hold something that would be thrown away:

- `sc-201` has 482 regenerated site pages (generated output, safe to discard) and a folder of old review screenshots (`.superpowers/sc201/`).
- `sc201-project-cards` has two commits that were never pushed: a steel-etl parser probe test and v2 card prototypes from SC-201's design round. SC-201 shipped a different version.

My pick: **remove all of it**. I record every commit sha first, so anything can be brought back.

### 6. Two old GitHub branches of yours

- `linked-compendium` (March 2026): a "Compendium Variant" setting that downloaded linked markdown. The 6.0 data-unified sync replaced this approach.
- `schema-update` (June 2025): a draft 2.4.0 statblock schema. 2.4.0 shipped through the npm SDK instead.

Neither applies to develop any more. **Delete them, or keep them** as history? I have no preference.

### Left alone (no ask)

- Five worktrees for tickets waiting on you have no code of their own: SC-367, SC-368, SC-486, SC-571 and SC-653. They stay until those tickets close.
- Four worktrees belong to live work: SC-393, SC-441, SC-538 and SC-691.

---

<details><summary>Mechanics</summary>

- Bases: dse origin/develop `44bab481`, origin/main = hotfix/6.0.2 = `e38d4de4` (tag 6.0.2). Every hotfix commit is on main and on develop.
- Unmerged tips: SC-471 `d7c3ad56` (7 commits, +456/-15; superproject CHANGELOG `2dc6d8b6`) · SC-663 `0fe92037` (2 commits, +109/-2) · SC-667 `f8f54362` (3 commits, +193/-1; superproject CHANGELOG `3ae5a601`, 1 conflict hunk vs workspace main) · SC-691 `34308f70` (parked mock round).
- Old GitHub branches: `linked-compendium` `01761516` (4 files, +55/-11, 3 files conflict; develop deleted `CompendiumDownloader.ts` in `1dc8f654`) · `schema-update` `b1b35b9b` (10 src files +141/-91 excluding package-lock; all 7 src files it edits are deleted on develop).
- sc201-project-cards unpushed: steel-etl `614026ca` (+70), v2 `94d0d585` (+629). sc-201 v2 `733a8be9` was replaced by `fcf60d51`.
- How "merged" was decided, per branch: reachable from develop/main, then patch-id match (`git cherry`), then content match. 0 stashes anywhere. 0 unreachable reflog commits in the main checkout's dse.
- Survey was read-only: the main checkout's dse status was identical before and after.
</details>
