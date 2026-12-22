# gh237 r5 — workspace docs for the G-S115 fix (docs only)

Superproject worktree `/home/scott/code/steelCompendium/worktrees/gh237-gs115g`, branch `gh237-gs115g`. First `git -C <it> fetch origin && git -C <it> rebase origin/main`
(only the gitlink is dirty: leave `draw-steel-elements` unstaged and as it is; use `-c submodule.recurse=false` and `--autostash` if git complains, and afterwards check
that the submodule is still at `13b7cb06` on branch `gh237-gs115g`). Edit only the files below, English as given (fit it to the surrounding line style), one commit
`docs: G-S115 clicks after the cache has parsed the outside write; the null-cache window (dse #237)`. No attribution lines, no push. Never write
under `/home/scott/code/steelCompendium/workspace/`. No tracker.

`.claude/skills/dse-verify/SKILL.md`
1. Next to the bullet that starts `- G-S91 (part 5, SC-616) used to flake` add a bullet:
   > - G-S115 (part 7, GitHub #237) used to flake at cell (g) (`values [5,5], want [6,5]; unexpected Notice`): 5 red in 123 GitHub runs. Fixed in the harness, no product change.
   > Cause: Obsidian's `metadataCache.getFileCache(file)` is NULL while it re-indexes a note (from `saveFileCache` to `saveMetaCache`, then the `changed` event), and the cell's wait "the
   > cache signature differs" took that empty entry for "caught up", so the scripted + landed 5-10 ms after the write and `cardLinkLine` refused it (`if (!meta) return null`). The wait is
   > now the `changed` event for the file carrying exactly the written text, plus a non-null entry; no event in 5 s means no click and a red cell. **For any scenario that waits for
   > the metadata cache after an outside write: wait for that event, never for "the entry changed".** The cells that EXPECT a refusal were hit by the same early click (6 of 7 at CPU
   > throttle 20x) and passed for the wrong reason. To force it: hold `app.metadataCache.work`'s answer 30 ms (red 10/10 on GitHub with the old wait, 0/20 with the new), or throttle 20x (4/5, 0/10).
   > Unforced with the new wait: cell (g) @@G@@ on GitHub. Seen once in those runs and NOT fixed: cell (a), the first cell after launch in an `--only=G-S115` run, timed out waiting for its
   > host note's link (`openHost`; a start-up problem like #331).
2. In the bullet **Still refused (Notice, nothing written) — exactly:** add after item (8), as (9): a + in a preview or embed of part of a note while the metadata cache has NO entry for
   the note (it is being re-indexed after any outside write, even one that moves no line): refused once, the next click saves both; the window grows with the note (189 B 0.4 ms, 100 KB 20 ms, 1 MB
   208 ms, 5 MB 1138 ms, idle desktop medians, 1.15.1), open as #341; and (10) with two DIFFERENT blocks in one such part, a + on the second after a + on the first: refused on every click until reopened, a bug, open as #340.
3. Line ~35 (gate table) and lines ~169-173 (the "Why held" tally): keep the history, add that `G-S115` (g) #237 is fixed (dse `8951483e`), so three remain. Line ~1638 is a dated record: leave it.
   If line ~173 says two of four have a prescribed fix, keep it true for #254 and #331.

`docs/handoffs/HANDOFF.md`: a new entry above the 2026-12-20 #323 one:
   > ### 2026-12-22 — draw-steel-elements#237: lifecycle G-S115 cell (g) no longer flakes (STATE: reviewed, landing by the owner)
   > Goal: one of the four flakes that hold the lifecycle CI jobs (#333). Cause, fix, numbers: dse-verify, the G-S115 bullet. Harness only; no product change.
   > - **Branch:** worktree and dse branch `gh237-gs115g`: `8951483e` (fix), `13b7cb06` (README), on develop `e0e7b92d`. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh237-gs115g/`.
   > - **Proof on GitHub:** run 51103127240 (throwaway branch, deleted): old wait red when forced, new wait green; unforced @@G@@ for cell (g). Unforced green runs alone would be weak evidence: at the old rate (5 in 123) that many greens have a chance of about @@P@@.
   > - **Filed:** #340 (two different counters in one embedded section: the second stops saving), #341 (a + refused once in a large note while Obsidian re-indexes it).
   > - **Still open for #333:** #331, #254, #332.
Also in the #323 entry, "The four flake issues": no change.

Leave `@@G@@` and `@@P@@` as they are; the owner fills them in. Return: commit sha, `git show --stat`, and the submodule sha check.
