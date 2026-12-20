# gh323 r10 — the unplanted lifecycle reds on GitHub runners (read + measure; nothing in the branch changed)

**Executive summary**
1. **G-S7a "no Increase button on counter #1"**: cause **likely, not proven**. The counters were briefly missing at the moment of the click: the FAIL screenshot, taken right after the failed query, shows both counters with their + buttons drawn. **I could not reproduce it locally: 0 of 30** single-scenario runs on the default pin failed (quiet 10/10, the whole tree pinned to one CPU 10/10, one CPU shared with 3 busy loops 10/10). **This branch did not introduce it.** b2905b84..90442d73 changes only the wording of the start-up exit message, and the wait before the first scenario is the same code in pinned and installed mode. The branch is what first runs G-S7a on Chrome 150 runners. The head almost certainly does not matter: 0/9 before it versus 2/20 at it would happen by chance 47% of the time. **Fix (not proven, no repro):** `obsidian-lifecycle.mjs:1109-1112`. `clickIncrease` first waits, up to 5 s, for its target button to exist, then clicks once. If the button never appears, the failure is the same as today. Validated only that it breaks nothing: part 1 21/21 in 178 s.
2. **G-S61 torn read (#254)**: cause **proven by reading the code**. It is **a harness instrument outage, not a product failure**. Obsidian writes a note with a non-atomic `fsPromises.writeFile` (truncate, then write). Each step resumes on the renderer main thread, and the recorder reads the file synchronously on that same thread every frame. So it can see the half-written file for as long as the main thread is busy. **Not introduced here**: the recorder is identical on develop. **Fix (prescribed, not proven):** at `:7456-7480`, take the disk reference from the write itself (wrap `app.vault.adapter.fsPromises.writeFile` for the note), and cross-check it against a final disk read at `recStop`. The stale-card rule stays exactly as it is.
3. **G-S115 (g)** (once) is a timing assumption: the outside TOP edit had not reached the hovered card before the click (existing #237). **G-S83 `form lp`** (once) is a timing assumption too: the hover chrome had not settled at the hit-test point. Both are plausibly the same family as G-S7a (a redraw not finished when a fixed delay ends). Neither is a torn read.
4. **Q4 — the runners were NOT measurably slower after 01:00 UTC.**
   - G-S61's frame count per cell (rAF throughput, the direct speed gauge) has a median of 146–148 and a minimum of 121–124 in every one of 31 part-4 cell-runs, including both red ones.
   - Part totals: median early (before 01:00) vs late (after) is within 0.5 s for each of the 7 parts. The four red cells' totals are inside the green range (part 1: 174.6 and 177.4 s, against 175.4–177.1 s green).
   - npm ci median: 48 s early, 44.5 s late. Launch time median 2.5 s in both.
   - **Quote the rate as 6/28 whole runs (~6/202 cell-runs), all at an ordinary runner speed. There is no fast/slow split to quote.**

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r5b-review/r10/` (written `$X` below). Clone at 90442d73, clean.

---

## 1. G-S7a

**What the harness waits for before the first scenario** (`obsidian-lifecycle.mjs:9628-9661`, the same code in both modes; only
`ob.bin`/`ob.env`/`--no-sandbox` differ):
1. a CDP page target
2. `document.body`
3. the trust-dialog auto-dismiss
4. `app.workspace.layoutReady === true`
5. the plugin enabled and loaded
6. then a fixed `sleep(800)`.

It does not wait for any first render. G-S7a (`:2645-2660`) then does: `open` (it waits for the file path, then 700 ms), `reset`
(modify, then 1000 ms), `edit` (`vault.process` inserts 4 lines above), `sleep(1200)`, and finally `clickIncrease(1)`.
`clickIncrease` (`:1109-1112`) queries the reading view ONCE and fails immediately if the second counter has no button.

**Runner evidence** (`$X/logs/`, 217 cell-runs from 18 runs; `$X/rows.json`; parser `$X/parse.py`):
- Every green G-S7a takes **4.4–4.5 s** from `start:` to `ok` (31 green part-1 runs).
- Attempt 6 failed at **3.25 s**. The click comes at about 2.99 s on the normal schedule (my local timings, below), so the failure
  came at the normal moment, with the button absent.
- Attempt 8 failed at **6.05 s**. About 3 s more than normal passed before the click (attempt 8 also had a slow launch: 5.5 s
  from asar to `start:`).
- The attempt-8 FAIL screenshot (`$X/art-8/lifecycle/dse-obsidian-lifecycle-iIxMXN/shots/G-S7a-FAIL.png`) was taken a few
  hundred ms after the failed query. It shows `twins` in Reading view with `shift 1`/`shift 2` drawn and **both counters with
  their + buttons**. So the absence was transient: something was redrawing or remounting the counters at the click.
- (Attempt 6's artifact was not downloadable: "no artifact matches".)
- G-S7b, the same note and the same shape, passes in both red runs right after.
- Only the first scenario of the part is affected, which points to post-start work overlapping it. The candidates are Obsidian's
  initial index and the plugin's `onLayoutReady` redraw pass (`registerFrameworkElements.ts:93`, `replug.run()`). I did not
  identify which.

**Local reproduction** (`$X/repro.sh`; the scratch harness copy `$X/obsidian-lifecycle.diag.mjs` logs the step timings and, on a
miss, the DOM state plus how long until the button appears; logs `$X/repro-{quiet,pin1,busy}.log`):

| condition | runs | red | G-S7a timings open/reset/edit/sleep end (ms) | run wall |
|---|---|---|---|---|
| quiet (load < 0.6) | 10 | **0** | 775–801 / 1779–1805 / 1781–1807 / 2982–3008 | 8.6 s |
| `taskset -c 0` whole tree | 10 | **0** | 806–819 / 1811–1824 / 1823–1840 / 3025–3042 | 10.0 s |
| `taskset -c 0` + 3 busy loops on CPU 0 | 10 | **0** | 997–1076 / 2019–2107 / 2021–2109 / 3222–3310 | 13.9 s |

CPU starvation slows start-up and the steps, but the counters were always redrawn within the 1200 ms. So the runner miss is not
plain CPU shortage, which agrees with Q4.

**Did the branch or the head cause it?**
- `git diff b2905b84..90442d73 -- visual-harness/obsidian-lifecycle.mjs visual-harness/lifecycle-parts.mjs` changes only the
  start-up exit message (`startHint`) and makes a repeated flag a usage error. Neither touches the order of start-up.
- Pinned mode and installed mode run the identical readiness sequence.
- Part 1 results: 9 green / 0 red before 90442d73, 18 green / 2 red at it. Fisher exact (both reds landing in the 20 runs at the
  head): C(20,2)/C(29,2) = 0.47.
- What the branch does change is the environment: Electron 43 / Chrome 150, a fresh private profile on a GitHub VM. The scenario
  itself is unchanged from develop.

**Prescribed fix** (`$X/obsidian-lifecycle.fix.mjs`, diff against `:1109-1112`):
```js
async clickIncrease(index, leafExpr = 'app.workspace.getMostRecentLeaf()') {
	// the click needs its target; a redraw still replacing the counters must not read as "no button" (bounded, then the same failure as before).
	await t.waitFor(`(() => { const roots = Array.from(${t.readingScope(leafExpr)}.querySelectorAll('[data-dse-element="counter"]')).filter((r) => r.isConnected); return !!roots[${index}]?.querySelector('button[aria-label^="Increase"]'); })()`, `an Increase button on counter #${index}`, 5000).catch(() => {});
	const ok = await t.ev(/* unchanged: query + click once */);
	t.expect(ok, `no Increase button on counter #${index}`);
},
```
- This is a precondition wait on the click's own target, not a sleep and not a scenario retry.
- The click still happens once.
- Nothing after the click moves. The 30 ms navigate-away races in G-S7b and G-S6a are timed from the click.
- It changes an outcome only where today's code fails on a missing button.
- If the product never draws the counter, the run still fails, after 5 s, with the same message.
- 15 call sites use `clickIncrease`.
- Validation: part 1 with the patched copy, quiet, **21/21 in 178 s** (`$X/fixp1.log`). I could not test it under the failing
  condition, because I could not reproduce that condition.
- Optional, cheaper to reason about: also wait at start-up, after "plugin loaded", for the plugin's `onLayoutReady` work to finish.
  It needs a product-side "ready" signal, so it is not the smallest fix.

## 2. G-S61 torn read (#254)

**The recorder** (`:7436-7522`) reads the note synchronously every frame: `fs.readFileSync(diskFile)` in the page. A read whose
count of values differs from the editor document is TORN. A torn frame is not judged against the disk. Three torn frames in a row
fail the phase with `the recorder's disk read was torn in N frames in a row, so its stale-frame check did not run` (`:7382`).

**Why it tears**:
- Obsidian 1.15.1 writes vault text with `this.fsPromises.writeFile(r, e, "utf8")` (read from the asar). That opens with
  O_TRUNC, writes, then closes.
- With the promises API, each of those steps resumes in JS on the renderer main thread, which is the thread the recorder's `rAF`
  tick runs on.
- Between the truncate and the write's completion, the file is empty or partial. That window lasts as many frames as the main
  thread takes to get back to the write's continuation, and Chromium favours rendering work under frame pressure.
- So the torn run length measures main-thread scheduling, not the product.
- On the runner: 5 and 12 frames (attempt 4, cells (d) and (j1)) and 5 frames (attempt 5, cell (i)).
- One green cell-run also tore 4 times, with runs of up to 2 (PR run 50555484638 attempt 1, 23:46). That is under the threshold
  of 3, so it passed.
- This is **harness-only**: the check is blind for those frames, and no card was judged wrong.

**Prescribed fix (keeps the check, removes the blind spot)**, in `P.recStart`:
- When the recorder starts, wrap the adapter's write for this file:
  `const fp = app.vault.adapter.fsPromises; const orig = fp.writeFile; fp.writeFile = function (p, data, ...rest) { if (p === diskFile) R.lastWritten = { values: valuesOf(String(data)), t: performance.now() }; return orig.call(this, p, data, ...rest); }`.
  Restore it in `recStop`.
- Per frame: `ref = R.lastWritten?.values ?? <the disk read as today>`. These are the bytes the disk holds as soon as the
  in-flight write completes, captured synchronously when the write is issued, so they can never be torn.
- In `recStop`, after the write settles: `readFileSync` the note once. If its values differ from `R.lastWritten.values`, fail with
  "the recorder missed a write". This keeps the instrument honest, for example against a write that does not go through that
  function.
- The torn-run failure becomes unreachable. `readErr` stays.
- The judgement is unchanged: a card with nothing pending that differs from a document already holding the disk value is still
  STALE, counted, and a run of 3 fails.
- Not proven. I did not reproduce torn runs locally. An I/O-starvation repro was not attempted within the budget.
- (An alternative is to make the torn-run limit a time cap, like `CATCH_UP_CAP_MS`. That is weaker: a stale card arriving during
  torn frames goes uncounted for the length of the cap.)

## 3. G-S115 (g) and G-S83 `form lp` (one each; logs `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/logs/`)

- **G-S115 (g)** `hover rv card top: values [5,5], want [6,5]; unexpected Notice [... changed on disk first.]`. This is the control
  cell: an outside edit of TOP only, so the hovered card's save must land. The product refused it as "changed on disk first",
  meaning the card saved against a base older than the outside edit. The outside edit had not yet reached the hover card's base
  when the click came. That is a timing assumption (a fixed wait after the outside edit), the existing #237. It is in the same
  family as G-S7a (a redraw not finished when the delay ends). It is not a torn read.
- **G-S83 `form lp`** `the pointer never hits … .dse-chrome button[data-dse-chrome-item="edit"] … at {x:740,y:320,w:25.5,h:24.2}`.
  The real-mouse hit test found something else at the pencil's box. The hover chrome or the popover had not settled (moving or
  still fading in) when the harness moved the pointer. Timing assumption: the hover UI is stable after a fixed wait. Plausibly
  the same family as G-S7a. Not torn reads.

## 4. Was the runner slower after 01:00 UTC? No. (`$X/rows.json`, 217 lifecycle-part cell-runs, 21:28–02:30 UTC)

| measure | before 01:00 (91 cells) | after 01:00 (126 cells) |
|---|---|---|
| G-S61 frames per recorded cell (rAF throughput), per part-4 run | median 146–148, min 121–124 | median 146–148, min 121–124 (the red attempts 4/5: 147/122 and 147/122) |
| part totals, median (s), parts 1..7 | 175.9 / 297.1 / 372.9 / 285.5 / 369.2 / 286.7 / 198.6 | 175.8 / 297.5 / 372.0 / 286.0 / 368.9 / 287.0 / 199.0 |
| npm ci (s) | median 48, p90 67, max 71 | median 44.5, p90 69, max 72 |
| Obsidian launch, asar line → `start:` (s) | median 2.5, max 6.7 | median 2.5, max 6.8 |
| G-S7a when green (s) | 4.4–4.5 | 4.4–4.5 |

Red cells against those numbers:
- part 4: attempt 4 total 285.9 s, launch 3.8; attempt 5 total 285.6 s, launch 3.1.
- part 1: attempt 6 total 174.6 s, launch 2.6; attempt 8 total 177.4 s, launch 5.5.
- part 7 (the PR #315 probe): total 199.3 s.
- part 5 (the PR #327 probe): total 368.4 s.

All are inside the green ranges. The part totals are mostly fixed sleeps, so they are blunt. The frame count is the sensitive
gauge, and it is flat. The clustering is real (four of the six reds are attempts 4, 5, 6 and 8 of one PR run, 01:43–02:30), but it
is not explained by runner speed. **Quote 6/28 whole runs, about 3% of cell-runs (6/202 first attempts), on runners of normal
speed.**

## Not done
- No GitHub runs (no pushes this round).
- G-S61 torn reads were not reproduced locally. Neither fix is proven against the failure itself; the G-S7a fix is shown only not
  to break part 1.
- The precise source of the transient counter redraw in G-S7a (initial index vs the plugin's `onLayoutReady` redraw) was not
  identified. A diag run that catches a miss on a runner would show it: `$X/obsidian-lifecycle.diag.mjs` prints the DOM state and
  the time until the button reappears.
