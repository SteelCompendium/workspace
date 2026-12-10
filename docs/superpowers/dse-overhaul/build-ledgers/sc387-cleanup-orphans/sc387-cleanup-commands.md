# SC-387 cleanup — ordered command list for the dispatcher

Rulings (decisions.md, verbatim): "sc-387: go with recommended for each" and "The deferred tickets
will be worked on after 7.0.0 - do not delete them". This removes ONLY the leftovers of finished tickets.
It never touches: the deferred envs (sc367, sc368, sc471, sc486, sc571, sc663, sc667), the live envs (sc393,
sc419, sc441*, sc538, sc691, sc693, sc694, sc711), origin `linked-compendium` / `schema-update` (KEPT: no ruling), or tags.

Run from the main checkout, one step at a time, never chained. git is on the system PATH: plain `bash` and
`git`, with no devbox needed, except where `just` is used. Each step ends with a check. Stop on any mismatch.
Shas were verified 2026-12-10 against the live worktrees.

## Step 0: preconditions
```bash
git -C /home/scott/code/steelCompendium/workspace status --porcelain              # only " M draw-steel-elements" (Scott's vault dirt) is expected
git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements status --porcelain   # only demo-vault/* + compendium-manifest.json
```

## Step 1: back up the four unmerged DSE tips (and two superproject CHANGELOG commits) to GitHub
Pinned by full sha, so a later move of the env branch can't change what gets pushed. Nothing merges, and no branch is force-pushed.
```bash
git -C /home/scott/code/steelCompendium/worktrees/sc471-sidebar-hotkey-fence/draw-steel-elements   push origin d7c3ad5600410c414b61b331d5eecf1d615299b7:refs/heads/wip/sc471-sidebar-hotkey-fence
git -C /home/scott/code/steelCompendium/worktrees/sc663-sidebar-add-hero-width/draw-steel-elements push origin 0fe92037704b627f288b6bf9e6f597bfbbd80448:refs/heads/wip/sc663-sidebar-add-hero-width
git -C /home/scott/code/steelCompendium/worktrees/sc667-lp-callout-montage-focus/draw-steel-elements push origin f8f54362e3ab4a3d6c7b0d5d71bc98f64dd4bfeb:refs/heads/wip/sc667-lp-callout-montage-focus
git -C /home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements push origin 34308f704207c2abeef8d667b7640dc88ce84d81:refs/heads/wip/sc691-montage-difficulty-by-heroes
git -C /home/scott/code/steelCompendium/workspace push origin 2dc6d8b6c00179723dc659eac6acd9817a83df61:refs/heads/wip/sc471-sidebar-hotkey-fence
git -C /home/scott/code/steelCompendium/workspace push origin 3ae5a6019c6a41768183df719f2dcab9463f74b3:refs/heads/wip/sc667-lp-callout-montage-focus
```
Verify (expect exactly these 4 + 2 lines, shas matching):
```bash
git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements ls-remote origin 'refs/heads/wip/*'
#   d7c3ad56… wip/sc471-…  0fe92037… wip/sc663-…  f8f54362… wip/sc667-…  34308f70… wip/sc691-…
git -C /home/scott/code/steelCompendium/workspace ls-remote origin 'refs/heads/wip/*'
#   2dc6d8b6… wip/sc471-…  3ae5a601… wip/sc667-…
```
(If SC-691's owner has moved its branch since, push its current tip as well; the pinned sha is the surveyed one.)
**Once these six verify, the `refs/sc387/*` copies in the sc387 clone are redundant**, and step 7 may remove that env.

## Step 2: archive the six finished envs into the main checkout's repos (local refs, nothing on GitHub)
`wt-rm` deletes each env's submodule git dirs, and some hold commits that exist nowhere else
(e.g. sc201-project-cards steel-etl `614026ca`, v2 `94d0d585`; sc-201 v2 `733a8be9`). The script writes only
`refs/archive/sc387/<env>/…` refs. It changes no working tree and no branch.
```bash
bash /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans/sc387-archive.sh
```
Verify: the last line is `ARCHIVE OK`, and these resolve:
```bash
git -C /home/scott/code/steelCompendium/workspace/steel-etl cat-file -t 614026ca   # commit
git -C /home/scott/code/steelCompendium/workspace/v2        cat-file -t 94d0d585   # commit
git -C /home/scott/code/steelCompendium/workspace/v2        cat-file -t 733a8be9   # commit
git -C /home/scott/code/steelCompendium/workspace for-each-ref refs/archive/sc387 | wc -l   # 6 (one superproject ref per env)
```

## Step 3: remove the dse-hotfix-6.0.2 worktree (a git worktree of the main dse repo, not a wt-new env)
Its tip `e38d4de4` = origin/main = origin/hotfix/6.0.2 = tag 6.0.2, all on develop.
```bash
git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements worktree remove /home/scott/code/steelCompendium/worktrees/dse-hotfix-6.0.2
git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements worktree list   # only the main checkout line
```

## Step 4: remove the six finished envs
4a. These three are clean, so the recipe works. Run each alone, then check that the dir is gone (devbox eats exit codes):
```bash
devbox run -- just wt-rm sc201-finish
devbox run -- just wt-rm sc-277
devbox run -- just wt-rm sc-300
ls /home/scott/code/steelCompendium/worktrees/   # none of the three listed
```
4b. These three carry only stale pointer drift (and sc-201 has 482 regenerated v2 pages plus old review screenshots
in `.superpowers/sc201/`, discarded per ruling), so `wt-rm` refuses them. First confirm the porcelain is EXACTLY:
```bash
git -C /home/scott/code/steelCompendium/worktrees/sc191-montage-design --no-optional-locks status --porcelain   # " M draw-steel-elements"
git -C /home/scott/code/steelCompendium/worktrees/sc-201 --no-optional-locks status --porcelain                 # " M v2"
git -C /home/scott/code/steelCompendium/worktrees/sc201-project-cards --no-optional-locks status --porcelain    # " M steel-etl", " M v2"
```
If anything else shows up, stop and send it to SC-387. Otherwise run wt-rm's own three lines with literal paths, only after step 2 printed ARCHIVE OK:
```bash
rm -rf /home/scott/code/steelCompendium/worktrees/sc191-montage-design
rm -rf /home/scott/code/steelCompendium/worktrees/sc-201
rm -rf /home/scott/code/steelCompendium/worktrees/sc201-project-cards
git -C /home/scott/code/steelCompendium/workspace worktree prune
git -C /home/scott/code/steelCompendium/workspace branch -D sc191-montage-design sc-201 sc201-project-cards
```
Verify:
```bash
git -C /home/scott/code/steelCompendium/workspace worktree list          # none of the six, nor dse-hotfix-6.0.2
git -C /home/scott/code/steelCompendium/workspace for-each-ref refs/archive/sc387 | wc -l   # still 6
```

## Step 5: delete the stale local dse branches in the main checkout (81 at 2026-12-10: 80 sc* + hotfix/6.0.2)
All are already on origin/develop. The script keeps develop, main and every name matching an env still on disk.
It records name+sha to `sc387-deleted-local-branches.txt` first and deletes with `branch -d`, which refuses anything unmerged.
```bash
bash /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans/sc387-prune-local-branches.sh        # dry run: "candidates: 81", "unmerged (never deleted): " empty
bash /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans/sc387-prune-local-branches.sh --go   # last line PRUNE OK
git -C /home/scott/code/steelCompendium/workspace/draw-steel-elements for-each-ref --format='%(refname:short)' refs/heads   # develop, main
```
(hotfix/6.0.2 is only deletable after step 3. If the dry-run count differs from 81 because new landings left branches, that's fine provided "unmerged" is empty.)

## Step 6: final check
```bash
ls /home/scott/code/steelCompendium/worktrees/
# expected left: sc367, sc368, sc387, sc393, sc419, sc471, sc486, sc538, sc571, sc653, sc663, sc667, sc691, sc693, sc694, sc711 (+ any new)
```

## Step 7: the sc387 env itself (no code; nothing to wt-finish)
Its superproject and dse branches carry 0 commits. Only the ledger is worth keeping.
```bash
cp -r /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans /home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/
devbox run -- just wt-rm sc387-cleanup-orphans
```
(The `refs/sc387/*` refs in its dse clone are only copies. Steps 1 and 2 hold the durable backups.)

## Step 8: doc bookkeeping (dispatcher-permitted)
Add to `docs/worktrees-and-submodules.md` → `## Gotchas` (a fact future agents need to find the archived tips):
> - **Archived env tips live under `refs/archive/<effort>/<env>/…`** in the main checkout's repos (SC-387,
>   2026-12-10: the six finished envs removed then: sc191-montage-design, sc-201, sc201-finish,
>   sc201-project-cards, sc-277, sc-300). They are hidden from `git branch`; list them with
>   `git -C <repo> for-each-ref refs/archive/`. Unmerged work parked for later sits on GitHub as `wip/<env>`
>   branches (dse: sc471, sc663, sc667, sc691; workspace: sc471, sc667).

Then commit it with the ledger copy and the HANDOFF row update, and tell SC-387 that the steps are done. The owner posts the closing comment.
