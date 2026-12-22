# gh237 r3: independent review of 0b0f5f7f (G-S115 wait)

## Executive summary
- **Verdict: LAND** the commit (after a rebase: develop is 3 commits ahead, none touches this file). No Critical / Important finding against the diff.
- Diagnosis confirmed in Obsidian 1.15.1 code and by trace. 'changed' fires after the store for every write that changes the text, cached hash included.
- Old card is still what is clicked: 16/16 traced clicks with the new wait (8 of them at throttle 20x) on the original connected button, 0 redraws before, cache present.
- Mutants with the final code: base green; m1 red (a)-(f); m2 red (a)-(f),(i); m3 ((g)'s save impossible) red on (g) only, with the save assertion.
- **D2 (harness) stands. D3's REASON does not stand; its outcome is an owner call.** "0.4-12 ms, no person can aim at it" holds only for tiny notes. The null window
  grows with note size: 100 KB 20 ms, 1 MB 208 ms, 5 MB 1138 ms (idle desktop, medians). Refusals are safe and heal on the next click.
- **Separate, pre-existing product bug (Important, needs its own issue; not this diff):** two different counters in one embedded / hovered part: + on one,
  then + on the other is refused on EVERY click until reopened. Small note, no outside writer, real mouse. The card shows 3, disk has 1.

## Findings on the diff
**Critical / Important: none.**

**Minor 1. `visual-harness/obsidian-lifecycle.mjs` 9236: `run {tCache...}` is printed only for the "saved" cells.** A refused cell that fails (a)-(f),(i) does not say when it was
clicked, and a click that met an empty cache is not visible anywhere. Fix (optional): push `run` for every failing cell.

**Minor 2. (g) no longer clicks about 250 ms after the write.** It clicked at 252 ms (old, traced) and now at 3-7 ms, right after 'changed'. That is the stated contract and the
same moment as the other cells, so nothing is weakened; but no G-S115 cell now covers a click well after the write. Optional, no change required.

**Doc correction needed with D3** (skill "Still refused" text and the issue comment): do not write "0.4-12 ms". State that the window grows with note size (numbers below).

## Q1. Diagnosis
Obsidian 1.15.1 `app.js`, `computeFileMetadataAsync`: read text -> `n.hash = d; saveFileCache` -> `h = metadataCache[d]`; if cached: 'changed' in the same task, return; else
`await this.work(l)` (worker) -> `saveMetaCache(d, h)` -> `trigger("changed", e, text, h)`. `getCache` returns `metadataCache[hash] || null`, so it is null exactly between those two points.
- Same content written again (hash cached): measured 'changed' fired, entry never null (2/2). A write of byte-identical text: no event (1/1). Every G-S115 edit changes the text and size, so no
  cell can hit that; if an edit ever stopped matching, the cell fails "not clicked" (the old code would have clicked anyway).
- The work queue is sequential: while other notes are ahead, this note's entry is the OLD one (stale), not null.

## Q2. Which card is clicked (click ms after the write; every one: same button, connected, 0 redraws, cache present)
| run | a | b | c | d | e | f | g | i |
|---|---|---|---|---|---|---|---|---|
| old wait | 7.5 | 6.7 | 8.5 | 9.7 | 6.9 | 7.0 | 252.1 | 6.5 |
| new wait | 6.1 | 5.7 | 4.7 | 3.7 | 2.9 | 4.3 | 3.3 | 4.2 |
| new, throttle 20x | 92 | 104 | 147 | 88 | 81 | 72 | 81 | 95 |

New wait: click 0.3-1.4 ms after 'changed' (3-36 ms at 20x). Obsidian's embed handler on the same event re-sets the part; unchanged text is not redrawn.

## Q3. Mutants, final code (one run each)
- base (clean build of 0b0f5f7f, same md5 as `bundle-base`): ok, 9/9 cells. m1: red (a)-(f), "a counter was written". m2: red (a)-(f),(i).
- m3 (`cardLinkLine` null when the note differs from the drawn text): red on (g) only: `values [5,5], want [6,5]; unexpected Notice [...]; run {"tCache":6,"clicked":true,...}`.

## Q4. Weakening, timeout, cleanup
- With 'changed' swallowed for the note: all 8 written cells red, each named, `the OLD card was not clicked ({"tCache":null,"clicked":false,...})`; (h) passes. 5 s is far under the 30 s eval cap.
- Listener count before = after in each traced cell (`finally` + `offref`). No global state added, so nothing new is left for G-S56 (read, not run together).
- No assertion removed or loosened. The wait is stricter than before.

## Q5. D2 and D3
Null window (`saveFileCache` -> 'changed'), unthrottled, load 1.5-2; 12 writes each (5 with 200 notes):
| note | null ms min / med / max | write -> 'changed' med |
|---|---|---|
| 189 B | 0.3 / 0.4 / 0.5 | 1.0 |
| 100 KB | 18.6 / 20.1 / 40.2 | 21 |
| 1 MB | 200.7 / 208.1 / 267.7 | 213 |
| 5 MB | 1080 / 1138 / 1212 | 1162 |
| 189 B, 200 other notes written with it | 0.3 / 0.4 / 0.6 | 289 (entry stale for 288 of it) |
| 1 MB, 200 other notes | 201 / 203.5 / 264.5 | 456 (stale 251, then null) |

- One + inside the null window after an outside write that moves no line, card without an own write: **refused 5 of 5 when the cache was still null at the product's check** (1 MB 3/3, 100 KB 2/2; the 1 MB window was
  about 450-500 ms at load 9). One Notice, nothing written, the next click saved BOTH clicks (1 -> 3), 5/5. With an own write on record: saved 3/3.
- r1a's prototype (`variant-fix.patch`), same probe: 12/12 saved; the click waited at most about 220 ms.
- No outside writer needed: two embeds of one 100 KB note, + on A then + on B 410 ms later, B refused once (1 of 14 trials; healed). That card had own writes; why they did not place it is NOT traced.
- 200 notes pulled plus this one with lines shifted above the card: first click (73-185 ms) refused 6/6, second click 750 ms later saved 6/6. That is the STALE entry (documented), which the prototype would not fix.
- A slow phone was not measured. The parse runs in a worker, so expect the numbers to scale with its CPU.

**D2 stands. D3:** nothing is lost or misplaced, so leaving the product alone in this ticket is defensible, but not for the stated reason. Recommend: land the harness fix, correct the text, file the null-window refusal as its own small issue.

## Pre-existing product bug found while probing D3 (Important; own issue)
**`src/framework/host/ReadingModeBlockHost.ts:1023` (then 1032).** `drawnFrom()` compares the part as it is NOW (`sectionText`) with the note as it was when the card was MOUNTED (`drawn.text`). After + on
sibling Alpha, Obsidian keeps Beta's card mounted but gives it the new part text; the every-line check fails against the old note, `from` is null, refused. It never heals: Beta is not redrawn.
- Repro: `## Tracker` with counters Alpha and Beta, `![[note#Tracker]]` (or a hover). Real mouse: Alpha +, 2.5 s, Beta +, 2.5 s, Beta +. Disk `[2,1]`, Beta shows 3, ONE Notice for two refused clicks
  (the second is rate limited). Embed and hover both. Reopening shows 1 again: those clicks are lost. Order reversed: same. Alpha then Beta 200 ms later (before Alpha's write): saves.
- Cause check: bundle m2 (drawn-from check off) saves all six sequences, so it comes from SC-607's rule. Not in the skill's "Still refused" list or residuals I read.
- Candidate (clone only, not proposed for this commit): keep the part text and card line of the mount with the snapshot and use them in `drawnFrom`. With it embed and hover save every click, jest `reading-mode-host` 4521/4521,
  tsc 0, G-S115 ok (1 run). Needs its own review (a part edited from outside while open).

## Not verified
GitHub runners (r2's job); full 64-scenario run and part 7; Obsidian 1.16.x; mobile; Live Preview for the sibling bug; the r2 report (absent).

## Artifacts (all under `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r3/`)
`log-base1.txt log-m1.txt log-m2.txt log-m3.txt log-noevt2.txt` (gates); `log-cells-old.txt log-cells-new.txt log-cells-new-thr20.txt` (clicks); `log-W1.txt log-Q1.txt log-Q1-fix.txt log-P1.txt log-S2.txt` (D3);
`log-I-s.txt log-I-s-m2.txt log-M1.txt log-M1-sib.txt R3-M-embed.png` (sibling bug); `r3-m3.patch r3-sibling-candidate.patch r3-scen.js r3-mkprobe.py`. Discard `log-U-*.txt` and `log-S1.txt` (probe fixture errors; U-l2 is confounded by the sibling bug).
Worktree unchanged (`git status --porcelain` empty before and after, HEAD 0b0f5f7f). Clone `gh237-r3/dse` holds the probe edits. Nothing committed or pushed.
