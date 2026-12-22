# gh254 r1a — G-S61 torn read: mechanism and product exposure (reviewer; scratch copies only, nothing committed)

**Executive summary**
1. **Q1, what a torn frame holds:** an EMPTY note (0 bytes) while a write of that note is in flight, every time. Across 17 natural runs (153 recorded cells) there were 34 torn frames: all 0 bytes, all with a write in flight, 0 with no write in flight. The main thread answered pings within 0-5 ms at every torn frame and the rAF gap was 17 ms.
2. **Why the file is empty, and for how long:** the main thread is not the main cause, the kernel is. G-S61 writes the note twice back to back (the flushed sibling, then the clicked block, ~1 ms apart). The second `open(O_TRUNC)` sets the size to 0, then waits in ext4 for the write-back that the first write's close started. Measured on plain Node: open(O_TRUNC) 1.47 ms p50 right after a write, 0.059 ms 150 ms later, no effect on tmpfs. Under I/O pressure the note stays empty for up to 15 ms with an idle main thread. A busy main thread adds whole frames on top (rAF burn: writes of 15/32 ms, runs of 2). The runner's 5-12 frames = 85-200 ms fits a disk-latency spike on the runner (fits "rare and long, normal frame rate"). Inferred, not measured on a runner.
3. **Natural repro of the tear: yes, under every condition, even on a quiet host (2/27 cells). Natural repro of the RED (a run of 3 or more torn frames): no.** Longest run 1 frame (quiet, I/O, CPU, 1-2 pinned CPUs), 2 frames (rAF burn of 14 ms).
4. **Forced repro (empty the file, wait D, then the real write; recorder unchanged):** FAIL in 9/9 recorded cells at every D. Longest torn run N: D=50 → 6, D=100 → 12, D=200 → 24-25, D=500 → 60, D=1000 → 120-180. N is about 2·D/16.7, because both chained writes are slowed. No other problem in any of the 5 runs.
5. **Q2, product exposure: none found (harness-only).** Every Obsidian read and write goes through FileSystemAdapter's single promise queue. While a write is in flight, `cachedRead` returns the old text. The plugin has 0 `require("fs")` (a build check). Under forced slow writes (D=200 and D=1000), cells (a)-(j4) gave the same disk values, cards and names as on a quiet host, with 0 Notices, 0 page errors, 0 pending-on-another-block frames, 0 counted stale frames and no text changed outside the blocks.
6. **Nothing contradicts the chosen fix design:** the writeFile wrapper is honoured (looked up at call time; measured `wrapped true`, every write captured), and the empty window always lies inside the writeFile promise. Four cautions are in §5: W1 needs D ≤ ~400 ms or (b) trips the 1000 ms cap; restore the wrapper in the scenario's outer `finally`; define what recStop does if a write is still in flight; correct the "write needs this thread" comment.

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1a-reviewer/` (written `$R` below). Tree: `git archive 5eca7d82`, main.js `9485a85e…5d61`. Pinned Obsidian 1.15.1. 22 harness runs plus 3 micro-probes. Worktree untouched (`git status --porcelain` empty before and after).

---

## 1. Q1.1 — Obsidian's code (1.15.1 asar `~/.cache/dse-e2e-obsidian/obsidian-app/obsidian-1.15.1.asar`, `app.js` character offsets; byte-identical to `~/.config/obsidian/obsidian-1.15.1.asar`)

| what | offset | minified source (abridged) |
|---|---|---|
| FileSystemAdapter built on **original-fs** | 3365292 | `let i=ji("original-fs"),r=ji("path"),…;let l=new ai(i,r,n,a,s,S.resourcePathPrefix,t)` |
| ctor | 387954 | `this.fs=t,this.fsPromises=t.promises,…,this.promise=Promise.resolve()` |
| ONE queue for every op on every file | 398497 | `queue(t){let e=()=>{let r=new Promise((n,a)=>this.killLastAction=a);return this.thingsHappening(),Promise.race([r,t()])},i=this.promise.then(e,e);return this.promise=i,i}` (60 s kill timer at 387847: `this.thingsHappening=K(this.kill.bind(this),60*1e3,!0)`) |
| `read` | 390026 | `read(t){return this.queue(async()=>{let e=this.getFullPath(t);try{return this.fsPromises.readFile(e,"utf8")}…` |
| `write` | 390391 | `write(t,e,i){return this.queue(async()=>{let r=this.getFullPath(t);try{await this.fsPromises.writeFile(r,e,"utf8"),await this.applyWriteOptions(r,i)}finally{await this.reconcileInternalFile(t)}})}` |
| `append` | 390790 | same shape with `this.fsPromises.appendFile` |
| `process` | 391193 | `process(t,e,i){return this.queue(async()=>{let r=this.getFullPath(t),n=await this.fsPromises.readFile(r,"utf8"),a=e(n);if(a===n)return n;try{await this.fsPromises.writeFile(r,a,"utf8"),await this.applyWriteOptions(r,i)}finally{await this.reconcileInternalFile(t)}return a})}` |
| `applyWriteOptions` | 391467 | `…n&&n()` (calls `immediate` AFTER writeFile resolved) |
| watcher change → queued | 395555 | `onFileChange(t){…setTimeout(()=>{…this.queue(()=>this.reconcileFile(t,e,!1))},0)}` |
| `Vault.read` / `cachedRead` | 1254046 / 1254162 | `async read(e){let i=await this.adapter.read(e.path);…e.cache(i),i}async cachedRead(e){return Dp.has(e)?Dp.get(e):this.read(e)}` |
| `Vault.modify` | 1254953 | `e.saving++;try{r=r||{},r.immediate=()=>e.cache(i),await this.adapter.write(e.path,i,r)}…` |
| `Vault.process` | 1255527 | `e.saving++;try{r=r||{},r.immediate=()=>e.cache(null);let n=await this.adapter.process(e.path,i,r);return e.cache(n),n}finally{e.saving--}` |
| vault "modified" | 1252197 | `s.stat=n,s.saving||s.cache(null)),this.trigger("modify",s)` |
| editor reload on modify | 2443136 | `onModify(e){this.saving||e===this.file&&this.loadFileInternal(e,!1)}async loadFileInternal(e,i){let r;e.saving?r=await this.app.vault.cachedRead(e):r=await this.app.vault.read(e);…` |

Answers:
- **Is the write a plain `fsPromises.writeFile`?** Yes: `this.fsPromises.writeFile(r, data, "utf8")`. Node's promise `writeFile` does open(`'w'` = O_TRUNC), then write, then close. Each step is a libuv job whose continuation runs on the renderer main thread. The file is empty from the truncate inside `open` until the `write` syscall.
- **Looked up at call time?** Yes. `this.fsPromises` is an instance property holding `require('original-fs').promises`, and `.writeFile` is read on every call. A wrapper assigned to `app.vault.adapter.fsPromises.writeFile` is honoured (measured: `wrapped true`, and in every run the wrapper counted 2-3 writes per cell, matching the modify events). Note: it is `original-fs`, not `fs`. Wrap `app.vault.adapter.fsPromises`, never `require('fs').promises`.
- **Serialized?** Yes, by one queue for the whole adapter: every read, write, append, process, remove and watcher reconcile, for every file. Each writes's `applyWriteOptions` and `reconcileInternalFile` also run inside its queue item. `Vault.read`, `modify` and `process` go through the queue. `Vault.cachedRead` returns the in-memory copy when there is one. During a write, that copy is the OLD text: `modify` replaces it in `immediate`, `process` clears it in `immediate` and sets it after. Otherwise `cachedRead` falls through to the queue. Only a reader outside the queue, the recorder's synchronous `fs.readFileSync`, can see the emptied file.
- **Installed Obsidian** (`/opt/Obsidian`, newest asar 1.16.1, `~/.config/obsidian/obsidian-1.16.1.asar`): the same code (write @395032, process @395834, queue @403132, `this.fsPromises=t.promises` @392335, `Vault.process` @1271804, `onModify` @2480867).

## 2. Q1.2-Q1.3 — diagnostic harness and natural tears

Diagnostic copy: `$R/gh254-r1a-diag-patch.py` → `$R/tree/visual-harness/obsidian-lifecycle-diag.mjs`. It changes no verdict. It adds a pass-through writeFile wrapper per recorder (writes issued/settled, times, value count of the data), and per frame a MessageChannel ping, a setTimeout(0) ping, an `fs.stat` (libuv) ping and the rAF gap. It logs every torn frame (size in bytes, values read, document count, writes in flight, age of the open write, the pings, the gap, the run). A ` diag{…}` summary goes on each cell's outcome line, and Notices and page errors are added to the outcomes. Run: `devbox run -c <plugin> -- bash $R/r1a-run.sh <label> [VAR=v…]`.

| condition | runs | load (1-min) | torn frames | longest run | torn with no write in flight | torn byte size | longest write | at torn frames: max ping mc/to/uv, rAF gap |
|---|---|---|---|---|---|---|---|---|
| (a) quiet | 3 | 0.7-1.8 | 2 (2 of 27 cells) | 1 | 0 | 0 | 10 ms | 0/0/1 ms, 17 ms |
| (d) I/O: fsync'd 4 KiB loop + 2 GiB `dd conv=fsync` loop on the vault's ext4 | 4 | 2.8-4.9 | 4 | 1 | 0 | 0 | 14 ms | 0/0/0, 17 |
| (b) 14 busy loops / 12 cores | 4 | 15.4-20.3 | 11 | 1 | 0 | 0 | 20 ms | 3/3/4, 17 |
| (c) harness pinned to CPUs 10,11 + 2 loops there (2 runs); to CPU 11 + 2 loops (1 run) | 3 | 3.2-4.2 | 5 | 1 | 0 | 0 | 24 ms | 5/5/5, 17 |
| (e) in-page rAF burn 12 ms (1) / 14 ms (2) | 3 | 0.9-3.5 | 12 | **2** | 0 | 0 | 32 ms | 1/1/1, 17 |

Per-cell max pings over a whole cell are normal: 15-16 ms on a quiet host, 30-50 ms under burn or CPU load, once 96 ms. Frames per cell: 123-181 (normal). Where it can be told which write was open, the torn frame fell in the **second** write of the back-to-back pair in 20 cases and in the first in 1 (13 ambiguous). Typical durations: first write 0-2 ms, second 9-24 ms under load.

**The kernel step, measured without Obsidian** (`$R/gh254-r1a-micro.mjs`, `$R/gh254-r1a-micro2.mjs`):
- micro2: `openSync(file,'w')` alone, 200 times. Right after a write+close of the same file (ext4): p50 **1.471 ms**, max 3.0 ms. The same 150 ms later: p50 **0.059 ms**. On tmpfs (/dev/shm), right after a write: 0.007 ms. This is ext4's replace-via-truncate behaviour (`auto_da_alloc`, default mount here: `/ ext4 rw,relatime`). The close of a file that was truncated and rewritten starts write-back at once. The next truncate sets the size to 0, then waits for that write-back I/O.
- micro (a worker thread polls the size every 0.2 ms; 300 pairs of back-to-back `fs.promises.writeFile`, main thread idle). Quiet: the second write of a pair took p50 1.64 ms vs 0.41 ms for the first; the note was empty up to 3.35 ms. Under the (d) I/O load: empty up to **14.9 ms** (writes up to 25 ms), with nothing running on the main thread.

**What this says about the runner's 5-12 frames.** The empty window = the second truncate's wait for write-back of the first write (one device-write latency), plus 2 main-thread hops (open → write → close). Locally the device is NVMe: ~1.5 ms, ≤ ~25 ms under load, so at most 1 frame (2 when the main thread burns 14 ms a frame). For 5-12 frames (85-200 ms) you need either a device-latency spike (a GitHub runner's network-attached disk under throttling or host contention), or the main thread starving libuv completions for 5-12 frames. My pings never showed the second locally; it would also make tears frequent and short, which is not the runner's pattern. The runner's "rare and long, frame rate normal" fits the disk spike. **Not proven on a runner.** The probe branch can settle it if its outcome line logs, per torn frame, the open write's age, which write of the pair it is, and one ping (§5.5).

**Correction to the cause on record** (r10 §2, and the recorder comment at `obsidian-lifecycle.mjs:7430-7434`, "the file is opened (emptied) and written only when the main thread gets to it … the write needs this thread"): the emptiness happens mainly inside the `open(O_TRUNC)` syscall, off the main thread. Main-thread delay adds frame-sized hops on top but is not needed for a tear (34 of 34 natural torn frames had a responsive main thread).

## 3. Q1.4 — forced tear (scratch copy; develop's recorder unchanged)

Snippet: `$R/gh254-r1a-forced-tear-snippet.js` (in the diag patch as `GH254_FORCE_D`). It is installed once in the G-S61 setup eval, before any recorder, and restored in the scenario's outer `finally`. For a write of one of the five G-S61 notes it runs `fs.writeFileSync(path,'')`, waits D ms, then calls the original `app.vault.adapter.fsPromises.writeFile`:

```js
ffp.writeFile = async function (p, data, ...rest) {
	if (typeof p === 'string' && fpaths.has(p)) { P.gh.forced++; ffs.writeFileSync(p, ''); await new Promise((r) => setTimeout(r, P.gh.force)); }
	return forig.call(this, p, data, ...rest);
};
```

| D | failing cells (torn-run rule) | N per cell | writes | logs |
|---|---|---|---|---|
| 50 | (a) (b) (c) (d) (e) (f) (i) (j1) (j3) = 9/9 | 6 each | 51 ms each | `$R/logs/r1a-f-force50.log` |
| 100 | 9/9 | 12 each | 101 ms | `…force100.log` |
| 200 | 9/9 | (a) 25, others 24 | 201 ms | `…force200.log` |
| 500 | 9/9 | 60 each | 501 ms | `…force500.log` |
| 1000 | 9/9 | (b) 180, (a)/(e) 121, others 120 | 1001 ms | `…force1000.log` |

Every torn frame: size 0, write in flight, pings 0-1 ms. Every problem in all 5 FAIL lines is the torn-run message; no other kind appears. Catching-up runs (cards ahead of the document), which develop's recorder counts under the 1000 ms cap: D=50 → 50 ms, 100 → 100 ms, 200 → 200-217 ms, 500 → 500 ms, **1000 → 1000 ms, and 2000 ms in (b)** (3 writes, the third click lands during the first write). At D=1000, (b) is over the cap; today that is masked only because the torn-run check comes first in `wrongCards`.

## 4. Q2 — product exposure

**Code (plugin `src/`, tree at 5eca7d82).** The bundle has 0 `require("fs")` (esbuild `check-no-fs-eval OK`), so the plugin has no reader outside Obsidian's queue.

| path | call | can it see an emptied file? |
|---|---|---|
| card write, Reading view AND Live Preview (`LivePreviewBlockHost` is an unimplemented stub; LP blocks use `ReadingModeBlockHost`) — `src/framework/host/ReadingModeBlockHost.ts:1351` | `vault.process` | **No.** The callback's text is `fsPromises.readFile` inside the adapter queue, which runs only after any earlier write's writeFile, close and reconcile. Two chained writes (flush + own, `:1327`) each read the other's finished result. |
| sidebar write `src/framework/host/SidebarBlockHost.ts:328`; `src/framework/sidebar/registration.ts:259`; `src/elements/encounter/view.ts:464` | `vault.process` | No (same reason). |
| re-bind / pin rebase reads `ReadingModeBlockHost.ts:666` (`snapshotDrawn`), `:997`, `:1013` (`rebaseCardPin`); `SidebarBlockHost.ts:218`, `:423`; `main.ts:574` | `vault.cachedRead` | No. During a write the cache holds the pre-write text (`modify` and `process` change the cache only in `immediate`, after writeFile resolved). With no cache, `read` queues behind the write and returns the new text. The worst case is old-but-whole text, which the pin code already re-checks inside the `process` callback. Only embed/hover partial pins use `:666`/`:997`/`:1013`, and none of G-S61's cells. |
| `src/utils/ReferenceResolver.ts:25`, `src/services/typeAdapters.ts:25,261`, `src/services/CompendiumIndex.ts:118` | `vault.read` | No (queued). |
| the LP card's source = the editor document | Obsidian `onModify` → `loadFileInternal` → `cachedRead`/`read` (2443136) | No. It runs from the `modify` that `reconcileInternalFile` fires after the write, and the read is queued. The watcher's change event from the truncate is queued behind the write too (395555). |

**Empirical test (forced tear D=200 and D=1000, recorder verdict ignored).** Every judge line matches the quiet run exactly:
- (a) `[6,6,5]` then `[6,6,6]` · (b) `[6,6,6]` · (c) `[5,6,6,5]` then `[5,6,6,6]` · (d) `[6,3,5,4,5,3]` · (e) `[5,6,5]`, names Edited/Twin/Twin · (f) `[6,6,5]` then `[6,6,6]` · (g) RV `[6,6,5]` then `[6,6,6]` · (h) RV `[6,6,5]` · (i) LP+RV panes `[6,6,5]` then `[6,6,6]` · (j1) `[5,6,6]` · (j2) `[6,6,5]` · (j3) `[6,6]` · (j4) `[6,5,5]`, `[6,6,5]`, `[6,6,6]`.
- Every pane draws one card per block with its block's value and name.
- 0 pending-on-another-block frames and 0 counted stale frames (`dd`/`x` = 0) in every cell.
- No "text outside the blocks changed" and no anti-vacuity failure.
- `Notices []`, `page errors []` (the diag outcome; the stock harness never reaches those expects once `problems` is non-empty).
- D=50/100/500 show the same.

**Verdict: harness-only.** A slow or synced disk makes the editor document (and so the recorder's "catching up") lag the card by about the write time. It never shows a card or writes a block from an empty note.

Two theoretical edges, Obsidian-wide and not tested:
1. If one fs op hangs for more than 60 s, the queue's kill timer rejects it and moves on while the write is still in flight, so a later `process` could read the emptied note. By code reading the plugin's callback then finds no block and returns the text unchanged, which is a no-op plus a dropped-write Notice.
2. A non-atomic writer outside Obsidian (a sync tool) can make Obsidian's watcher reload an empty file into the editor. That is not this plugin.

## 5. Opinion on the fix design (ledger "Fix design chosen by the owner")

1. **Sound for the mechanism measured.** The empty window is always inside the writeFile promise (34/34 natural, all forced), so "torn and a write in flight" covers natural tears completely. A torn read with no write in flight never happened, so keeping it a failure costs nothing and keeps T / TU honest. Judging an explained frame against `last` adds checking where today's recorder is blind. A wrong value written to disk and shown on the card is still caught by the final `judge`, exactly as with a whole read today.
2. **False failure from the cap if W1's D is large.** Explained frames become `cu`, bounded by `CATCH_UP_CAP_MS` = 1000. Measured catching-up time is D for one write, but **2000 ms in (b) at D=1000**. So W1/W2 should use D ≤ ~400 (D=200 gives 217 ms max and matches the runner's 5-12-frame scale). Otherwise the new recorder fails W1 by the cap, which is not a tear failure.
3. **The wrapper's lifetime.** Cell (e) calls `recStop` with no `finally`. If `formSave` throws, the wrapper stays installed and the next `recStart` stacks on it. Restore it in the scenario's outer `finally` as well (the diag patch does).
4. **Rule 3(b).** Define what happens if a write is still in flight at `recStop`: wait for `inFlight === 0` with a bound, then compare, or fail with its own message. A silent skip would reopen the blind spot. Around (b)'s third write, settle leaves ~1.8 s after the last modify, so this is reachable only with large injected D.
5. **Make a runner red diagnostic.** Besides the counters in item 5 of the design, print per torn frame (capped): the open write's age, whether it is the 1st or 2nd write of the pair, and one MessageChannel ping. That turns the probe branch's next near-miss into evidence for disk versus main thread.
6. **Wording.** Fix the recorder comment (`:7430-7434`) and the r10 cause in the docs: the note is empty while `open(O_TRUNC)` waits for ext4 write-back of the previous write. It is not mainly "until the main thread gets to it".

## 6. Commands (all through `devbox run -c /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements -- bash <script>`)

- Tree: `git -C <plugin> archive 5eca7d82 | tar -x -C $R/tree`, `ln -s <plugin>/node_modules $R/tree/node_modules`, build `$R/r1a-build.sh` (rc 0).
- Patch: `python3 -I $R/gh254-r1a-diag-patch.py $R/tree/visual-harness/obsidian-lifecycle.mjs $R/tree/visual-harness/obsidian-lifecycle-diag.mjs`; `node --check` rc 0 (`$R/r1a-check.sh`).
- Runs: `$R/r1a-run.sh a-quiet-N`; `d-io-N` with `$R/r1a-iostart.sh 2048` … `$R/r1a-iostop.sh`; `b-cpu14-N` with `$R/r1a-loadstart.sh 14` … `$R/r1a-loadstop.sh`; `c-pin2-N R1A_TASKSET=10,11` with `r1a-loadstart.sh 2 10,11`; `c-pin1-3 R1A_TASKSET=11` with `r1a-loadstart.sh 2 11`; `e-burn12-1 GH254_RAF_BURN=12`; `e-burn14-N GH254_RAF_BURN=14`; `f-forceD GH254_FORCE_D=D`. Every loop and I/O pid was killed by literal PID after its command line was checked.
- Micro: `$R/r1a-micro.sh quiet1 300`, `$R/r1a-micro.sh io1 300` (under the I/O load), `$R/r1a-micro2.sh quiet 200`.
- Summaries: `python3 -I $R/r1a-sum.py <logs>` → `$R/logs/r1a-summary-all.txt`.

Cleanup: the five FAIL temp dirs my forced runs left (`/tmp/dse-obsidian-lifecycle-{tNE1ql,RcBsDx,VNUB1M,6LrMrW,37iWsk}`, each named in its own log) and `$R/iodir/{big,small}.bin` were removed by literal path. No process of mine is left.

Drive-by fixes: none.
Follow-ups:
- (a) The recorder comment `:7430-7434` and the r10 cause text should describe the kernel truncate wait (§5.6).
- (b) The stock G-S61 never reports Notices or page errors once `problems` is non-empty, because the first `t.expect` throws. A FAIL line can therefore hide them. This is minor and harness-only; it could go in the outcome line.
