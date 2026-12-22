# gh237 decisions ledger (GitHub draw-steel-elements#237)

Effort: `gh237-gs115g`. Worktree: `/home/scott/code/steelCompendium/worktrees/gh237-gs115g`
(dse submodule branch `gh237-gs115g`, cut at develop `5eca7d82`).
Issue: https://github.com/SteelCompendium/draw-steel-elements/issues/237 (lifecycle G-S115 cell (g) flake).
Tracker for this effort is GitHub issues (posted with `gh`, by the owner only), not Linear.
Sibling efforts running at the same time, each in its own worktree, all editing
`visual-harness/obsidian-lifecycle.mjs`: #331 (G-S7a), #254 (G-S61), #332 (G-S83 `form lp`).

## Rulings (verbatim, dated)

### 2026-12-20 — task from the dispatcher (not a Scott comment on the issue)

> You own GitHub issue #237 on SteelCompendium/draw-steel-elements [...]. It is a flaky real-Obsidian lifecycle
> scenario, G-S115 cell (g) (a counter in a hover preview / embed of part of a note while one outside write edits
> the note; cell (g) is the control where only TOP is edited and + must save into the hovered counter, [6,5]; added
> by SC-621), that went red once in about 28 Plugin CI lifecycle runs on GitHub runners, has been seen before (the
> issue predates the CI work), and does not reproduce on Scott's machine.

> Why it matters: Scott wants `lifecycle` to be a REQUIRED CI check for contributor PRs. The lifecycle CI jobs are
> held out of Plugin CI (issue #333; the commit to revert is 26f9e1fa on develop) until this and three sibling
> flakes (#331 G-S7a, #254 G-S61, #332 G-S83 `form lp`) are fixed. Three other agents own those three, working at
> the same time as you, each in its own worktree; all four of you edit the same large file
> (visual-harness/obsidian-lifecycle.mjs), so keep your diff confined to your scenario and its helpers, rebase
> before landing, and do not refactor shared helpers unless your fix needs it (if it does, say so in your report).

> Goal: find the actual cause of the red with evidence, fix it, and show the fix holds on GitHub runners. First
> decide what it is. Cell (g) is a save that should land: a red there means either the scenario clicked before the
> preview had settled after the outside write (harness), or the product REFUSED or MISPLACED a legitimate save in
> a hover after an outside edit, which a user could hit (product). Get the failing run's recorded output and
> screenshot from the CI artifacts/logs referenced in the issue and establish which. If it is a product bug, fix
> the product and keep the scenario honest. Never get green by weakening an assertion, adding a blanket retry, or
> lengthening a sleep without showing what the wait is for; wait on a state.

> Proof standard: since it does not reproduce locally, prove on GitHub. Use a throwaway probe branch on origin with
> the lifecycle jobs restored (revert 26f9e1fa on the probe branch only) and run the affected part repeatedly. The
> base rate is low (about 1 red in 28 runs), so green runs alone prove little: say numerically what your run count
> can and cannot show, and put most effort into making it fail on demand (injected delay between the outside write
> and the click, CPU throttle, forced ordering of the redraw) and then pass with the fix. Delete probe branches
> when done.

> Constraints:
> - develop is at 5eca7d82 or later (fetch). Lifecycle runs on a pinned public Obsidian 1.15.1 by default now. Work
>   only in an isolated worktree (`just wt-new <name>` via devbox); never edit the shared main checkout.
> - The lifecycle harness takes a host lock; other agents are running it on this machine too, so runs queue. Never
>   kill processes by broad pattern (no `pkill -f jest` or similar): only pids you started.
> - A patch release is being cut from develop during your work. Do not touch CHANGELOG.md version headings,
>   manifest.json, versions.json or package.json version; never create a tag or release; do not change repository
>   settings; do not re-add the lifecycle jobs to plugin-ci.yml on develop (that is #333, after all four are fixed).
> - No Claude/AI attribution or co-author trailers in commits, PR text or issue comments.
> - You may land on develop (land-stack flow) once independently reviewed and proven; post the outcome on #237 and
>   close it if fixed. Docs are part of done (dse-verify skill, handoff), in the repo, nothing in machine-local
>   memory.

> Report: cause with evidence, harness vs product, what changed (commits, landed or not, sha), the GitHub proof
> numbers, anything shared you touched, and what is not verified.

The dispatcher assigned the landing to the owner for this effort ("You may land on develop (land-stack flow)").

## Facts established by the owner at start (2026-12-20)

- Two recorded reds, both ONLY cell (g), both the same line: `(g) hover rv card top: values [5,5], want [6,5];
  unexpected Notice ["… gs115-g-src was not saved — the block changed on disk first."]`.
  (1) local, SC-569 r1, part 7, host load 17 (2026-11-14, Electron 21 / Chrome 106, Obsidian 1.16.x asar);
  (2) GitHub runner, Plugin CI run 50562091053 attempt 1, job `lifecycle-part (7)` (2026-12-20 ~01:00 UTC, pinned
  1.15.1 / Electron 43 / Chrome 150, 4-core ubuntu-24.04). Re-run of that job green.
- Runner artifact `lifecycle-out-part7-1` downloaded to
  `/tmp/claude-1000/s/064837149387/scratchpad/gh237-owner/artifact/`: the log has only the FAIL line (no per-cell
  record), and the FAIL screenshot shows `Lifecycle/other.md` (taken after the scenario's cleanup, issue #324), so
  it shows nothing of the hover. **The artifact alone cannot tell harness from product.** What it does establish:
  the product REFUSED (one Notice, nothing written, values [5,5]); it did not misplace the save.
- (g) is the only G-S115 cell that can show a spurious refusal: (a)-(f) and (i) EXPECT a refusal, (h) is an embed
  with no outside write. A spurious refusal in (a)-(f),(i) would pass those cells for the wrong reason.
- In (g) the outside write is `TOP` -> `TOP edited`: no line moves, so the cell's metadata-cache signature
  (`heading@line | block@line | sections.length`) never changes, `tCache` stays null and the scripted click fires
  on the fixed fallback, 250 ms after the write began (`obsidian-lifecycle.mjs` ~:2589-2601). Before the write the
  hover branch waits fixed 400 ms + 300 ms after `K.hover` (~:2566-2569).
- Product refusal paths in `rebaseCardPin` (`src/framework/host/ReadingModeBlockHost.ts` ~:988-1070): `linkLine`
  null with no own write; `from === null` (no drawn-from snapshot: `snapshotDrawn` dropped it because the read was
  not settled or `metaMatchesText` was false); the `hoverDrawnText` check (SC-607 F3: the card's read differs from
  the note the popover was drawn from); `mapLineStrict` / `placedUniquely` verdicts. Which one fired on the runner
  is NOT known yet.
- Candidate causes on the table (none proven): H1 the outside write landed inside the hover mount window (issue
  body; skill "F3", ~104-128 ms normally, harness waits 700 ms fixed); H2 the click came before something the
  product needs after the write had settled (r10's reading; the 250 ms fixed fallback); H3 the mount snapshot was
  never kept (metadata cache not describing the text at mount).

## Owner decisions

(appended as made)

- **D1 (2026-12-20): two parallel first rounds.** r1a (reviewer): mechanism by reading + forced local
  reproduction, per refusal path. r1b (implementer): a GitHub baseline with a diagnostic record on a throwaway
  branch `gh237-probe-base` (own scratch clone), to catch a natural red that names its path. Reason: the base rate
  is low and uncertain (1 event), so the on-demand reproduction is the main proof and the natural red is the
  cross-check that the reproduced path is the one runners hit.

## Round log

(appended as dispatched)
- r1a (reviewer ab215931d4002be72): mechanism by reading + forced local reproduction per refusal path, margins,
  diagnostic set, harness-or-product verdict. Brief `gh237-r1a-brief-mechanism.md`, report `gh237-r1a-mechanism.md`.
  Works in the worktree, read + measure only, commits nothing. Dispatched 2026-12-20.
- r1b (implementer a3fe185ba0c290029): GitHub baseline with a diagnostic record on throwaway branch
  `gh237-probe-base` (own clone `scratchpad/gh237-r1b/dse`); matrix A 14 jobs x 3 part-7 runs, matrix B 10 jobs x 8
  G-S115-only runs, at most 12 runners at once, budget 2 whole runs. Brief `gh237-r1b-brief-runner-baseline.md`,
  report `gh237-r1b-runner-baseline.md`. Dispatched 2026-12-20. OWNER DECISION: pushing a throwaway branch to
  origin is in the task ("Use a throwaway probe branch on origin"); deleted at the end.
- What the run counts can show (owner, before any result): at a true rate of 1/28 per part-7 run, 42 runs catch
  at least one red with probability 78 %, 84 runs 95 %. The 1/28 itself rests on one event (95 % interval roughly
  0.1 % to 18 %), so zero reds in 84 would not show the rate is zero.
- r1b DONE: report `gh237-r1b-runner-baseline.md`. Probe branch `gh237-probe-base` cut from develop `5eca7d82`,
  harness diagnostic `aba359fb`, workflow tip `74305ecf` (left on origin; owner deletes at the end). Run
  **50646342081** attempt 1, 39 min wall, 249.4 runner-minutes. **5 natural reds of (g) in 123 G-S115 runs (4.1 %)**:
  matrix B (G-S115 alone) 5/80, matrix A (part 7) 0/42, prime 0/1. Same FAIL line as run 50562091053 each time; no
  other scenario or cell red. **Signature of all 5 reds and of none of the 118 greens: the scripted click fired
  5-10 ms after the outside write (`tCache` 5, 10, 5, 5, 5), at an instant when
  `metadataCache.getFileCache(file)` was null/empty (`|sections=0|lastEnd=null`); 6 ms later the cache was back
  with the new offsets.** In all 118 greens the click fired at 250-254 ms (the fixed fallback, `tCache` null) with
  the cache already at the new offsets. So the cell's wait `sig() !== before` (~:2595-2596) is satisfied by
  Obsidian's transient EMPTY cache entry, not by a caught-up cache, whenever one of its 0 ms samples lands in that
  few-ms window. At the click of every red: `host.drawn` kept and equal to the note before the write (seq 1, not
  rebound), the popover's own record equal to it, link `gs115-g-src#Tracker`, 1 live card, write 776-792 ms after
  the hover → H1 (mount window) and H3 (no mount snapshot) are OUT; the SC-607 `hoverDrawnText` rule did not fire.
  Consistent, not proven by the record: `cardLinkLine` returns null at `if (!meta) return null` → `rebaseCardPin`
  leaves the pin partial → refused. **Heals:** a second click 1500 ms later on the same open popover saved with no
  Notice, note 5 → 7 (the card kept showing 6 after the refused click, so the next + wrote 7). Owner eyeballed the
  verbatim record of red `B-copy2-run2`: as reported. Evidence: `scratchpad/gh237-r1b/run1/artifacts/`,
  `gh237-r1b-diag-records.txt`, `tab-all.txt`, patch `gh237-r1b-diagnostic.patch`.
  Statistics: A 0/42 vs B 5/80 is not a significant difference (at 4.1 %, 0 in 42 has probability 17 %).
- OWNER READING after r1b (to be confirmed by r1a's forced reproduction): the scenario says it clicks "once the
  metadata cache caught up" but its wait accepts the instant the cache entry is EMPTY, so in about 4 % of runs it
  clicks 5-10 ms after the write, inside a window in which Obsidian has no parsed cache for the note. The same
  wait is used by cells (a)-(f) and (i), which EXPECT a refusal: there the early click passes the cell without
  reaching SC-621's rule (the product refuses for the empty cache instead). So the wait is wrong for every cell,
  and (g) is only the one cell that shows it.

## Takeover 2026-12-22 (second owner; the first was cut off by a usage limit)

- Read: issue, ledger, probe run 50646342081 (finished, already in r1b's report; no other runs on `gh237-probe-base`).
- **r1a was cut off before writing its report, but its data is complete enough** (scratch
  `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r1a/`: `log-*.txt`, `rec-*.jsonl`, `gs115-log-*.txt`, `variant-*.patch`, probe
  `visual-harness/gh237-r1a-probe.mjs` untracked in the worktree). Read by this owner:
  - Unmodified cell, local, load 4-13: 3/20 red. Metadata worker's answer delayed (`workDelay`) 3 ms 5/5, 30 ms 10/10, 400 ms 6/6 red.
    CPU throttle 20x 4/4 red (4x, 8x 0/5 each).
  - Same knobs with the changed wait (`waitFix`): 30 ms 0/30, 3 ms 0/20, 400 ms 0/20, throttle 20x 0/20.
  - Whole G-S115: base+waitFix ok 2/2, throttle 20x ok; base+original wait at throttle 20x RED with the runner's exact line.
  - Mutants m1 (SC-621 rule off) and m2 (drawn-from check off): G-S115 still FAILS on (a)-(d)... with the changed wait, same as with the old.
  - Prototype product change (wait for the cache's 'changed' event while getFileCache is null): original wait at throttle 20x ok 1/1.
  - H1 (write inside the mount window, <= 95 ms after Obsidian's read): 16/16 red, not fixed by the wait, but 105 ms and later 0/16; the
    runner reds had the write 776-792 ms after hover, so it is not what runners hit.
- Trace records re-read by this owner (`rec-*.jsonl`): in all 28 forced reds of the null-cache kind (throttle 20x 4, workDelay 21, natural under load 3)
  `cardLinkLine` was called with `meta === null` and returned null; in every green it was called with a cache entry and returned a line. That
  CONFIRMS the path r1b could only call "consistent": `cardLinkLine` `if (!meta) return null` (ReadingModeBlockHost.ts ~:1111) ->
  `rebaseCardPin` leaves the pin partial -> dropped-write Notice. Window (Obsidian's `saveFileCache` -> `changed` event): 0.4-5.8 ms at load
  4-13, 5-12 ms at throttle 20x. A second click on the same open preview saved 20/20.
- At throttle 20x with the old wait 6 of the 7 cells that EXPECT a refusal were clicked inside the same null window (metaAtClick false), i.e.
  passed without reaching SC-621's rule; also (c) in one unthrottled run. With the changed wait: 0.

### Owner decisions (2026-12-22)
- **D2: HARNESS.** The scenario's own contract is "a scripted + once the metadata cache caught up"; its wait took the empty cache entry in the
  middle of re-indexing for "caught up". Fix the wait: Obsidian's `metadataCache` 'changed' event for the file carrying exactly the text
  the outside write left (bounded; on timeout the cell FAILS as "not clicked"), no fixed 250 ms fallback any more.
- **D3: product NOT changed.** A user click inside that window (about 0.4-12 ms after an outside write) is refused: nothing written, one
  Notice, the next click saves. Same class as the documented refusal "while the metadata cache has not caught up"; safe, and heals. The
  prototype (`variant-fix.patch`, wait for 'changed' in `rebaseCardPin`) works but adds an up-to-2 s wait to the save path for a window
  no person can aim at. Documented in the skill's "Still refused" list and in the issue comment, no ticket.
- **D4: H1 (write inside the ~100 ms hover mount window) stays as is**: already a documented residual (SC-607 F3); the cell writes 774-793 ms
  after the hover on runners; not what the reds were.
- r2 (implementer): the wait, local proof, then probe branch `gh237-probe-fix`. Brief `gh237-r2-brief-fix-and-probe.md`.
- r2 dispatched 2026-12-22 (implementer ac1e345573ff9b259).
- r2 fix commit `0b0f5f7f` on gh237-gs115g (local, unpushed): G-S115 ok x2, part 7 run, lint, check-parts done; probe being built. r3 review dispatched 2026-12-22 in parallel (brief gh237-r3-brief-review.md).
- r2 DONE (report `gh237-r2-fix-and-probe.md`). Fix `0b0f5f7f` (local, unpushed). Probe `gh237-probe-fix` @ `17137e3c` on origin; runs
  **51103127240** (gh237 fix probe) and **51103127127** (Plugin CI with lifecycle restored). Local: old wait + 30 ms delay red, + throttle 20x red
  (8/8 cells clicked with a null entry); new wait green on both. develop moved to `1ff42546` (no harness change): rebase before landing.
  Not forced yet: the 5 s timeout path (r3 asked for it).
- r3 review DONE (`gh237-r3-review.md`): **LAND `0b0f5f7f`**. Diagnosis confirmed in Obsidian 1.15.1 code; mutants red (m1, m2, m3), base green; the
  timeout path forced: all 8 written cells red "the OLD card was not clicked".
- **D3 REVISED (2026-12-22).** ~~the window is about 0.4-12 ms, no person can aim at it, no ticket~~ superseded: the null window grows with the note
  (189 B 0.4 ms, 100 KB 20 ms, 1 MB 208 ms, 5 MB 1138 ms, idle desktop medians), so a user with a large note can hit it. Still one Notice,
  nothing written, next click saves. Product still not changed HERE (not needed for the scenario; it is a save-path change), but filed as its own issue.
- D5: the sibling-counter refusal r3 found (two different counters in one embedded/hovered part: + on one, then + on the other is refused every
  time) is an existing product bug on develop: own issue, not in this fix.
- D6: r3 Minor (print `run` for every failing cell): FOLD. r3 Minor (no cell clicks well after the write): DROP, no timing dependence left to cover.
- Issues filed: **#340** (two different counters in one embedded/hovered section, priority high; D5), **#341** (null-cache window in large notes, priority low; D3 revised). Both out of scope here.
- Probe interim: Plugin CI run 51103127127 done: `lifecycle-part (7)` green; `lifecycle-part (1)` red on G-S7a (#331, not this ticket). Probe run: forced-old
  10/10 red, throttle-old 4/5 red, forced-new 20/20 green, throttle-new 10/10 green. natural-new job 2 run 1 RED, NOT cell (g): cell (a), the first cell of the first
  scenario after launch, `timed out waiting for rv: the link to the previewed note is drawn` (before the outside write and the new wait; (b)-(i) passed). Being looked at.
- The natural-new cell (a) red: thrown by `K.openHost` (link not drawn within 10 s) ~17 s after `start:`, first cell of the first scenario of a fresh launch; not reached by
  this fix's code. In CI's part 7 G-S108 runs first, so G-S115 (a) is not in that position there. Same position as #331 (first scenario after start), cause not
  established as the same. To be reported on #331 with the final count; not fixed here (shared start-up / `gs83Kit`).
- r4 (same implementer): fold r3 Minor 1, rebase, README line, gates. Dispatched 2026-12-22.
- r4 DONE: rebased on develop `e0e7b92d`; fix `8951483e`, README `13b7cb06`. tsc, lint 0/1, jest 15763 passed / 2 skipped, check-parts, part 7 3/3. Owner read the delta
  against the reviewed commit (FAIL text only; no assertion change). Probe so far: natural-new (g) 0/100, forced-new 0/20, throttle-new 0/10; forced-old 10/10, throttle-old 4/5.
- r5: superproject docs (skill, handoff). Then landing.
- **Probe run 51103127240 FINAL** (its conclusion reads "failure" because the forced-old, throttle-old and one natural-new job are red): forced-old (g) 10/10 red, forced-new 0/20,
  throttle-old 4/5, throttle-new 0/10, natural-new (g) **0/120** (119 runs fully green; one run red on cell (a) only, start-up). One-sided Fisher: forced 10/10 vs 0/20 p = 3e-8;
  natural 5/123 vs 0/120 p = 0.03. 0/120 alone: chance 0.7 % at the old rate; 95 % upper bound on the true rate 2.5 % per run.
- Landing by this owner (land-stack): dse `8951483e` + `13b7cb06`; probe branches deleted after.
