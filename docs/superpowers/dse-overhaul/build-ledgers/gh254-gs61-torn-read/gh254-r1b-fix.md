# gh254 r1b - the recorder fix, the probe patch, the local controls (implementer report)

**Executive summary**
- Status DONE_WITH_CONCERNS. Head `fffad4714b990fca234e772cb95c43fc1daffb30` on branch `gh254-gs61` (one commit on `5eca7d82` = origin/develop, unchanged at the end; not pushed). One file, G-S61 block only: `visual-harness/obsidian-lifecycle.mjs`, +98 -18.
- Bundle byte-identical to develop: main.js `9485a85e...d5d61`, styles.css `0e8d6e3c...ed536` (sha256 of a build of HEAD = a build of `5eca7d82`).
- Matches: X1 PASS (36 fr / 600 ms), X2 FAIL 9 by cap (90-91 fr), X5 FAIL 8 by counted-stale (same as old harness), X6 FAIL 9 by read failure, W0 old harness FAIL 9 by torn-run (N=24 each), W1 PASS (24 torn frames per cell, all explained), W2 FAIL 8 counted-stale inside the tear, W3 FAIL 9 missed write, installed (1.16.1) PASS writes seen 2-3, green x3 PASS (+ part 4/7 gate PASS).
- **One deviation (T)**: all 9 phases FAIL as documented, but only 4 by the torn-run text (a, b, e, j3). The other 5 (c, d, f, i, j1) fail by the counted-stale check: a write was in flight in 1-3 torn frames, the check ran in them, saw the injected wrong card, and the run then continued. Old harness T: 9/9 torn-run. T without the injection (T0): 9/9 torn-run, N=123-175. Nothing tuned.
- W1b (1000 ms write): only the 1000 ms cap fires (5 phases; the card shows the written value for the whole write, the document takes it only when the write ends); 0 counted-stale, no wrong disk value, no wrong card in the judge. W1c (700 ms): only (b) fails by the cap (two queued writes = 1400 ms).
- Gates: tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42; `--check-parts` ok (7 parts, 64 scenarios); `--part=4/7` `4/4 ok, 0 failed`. Load 0.8-6 at nearly every run, 15-18 at W1b/W1c/oldX5 (another agent).
- Natural data on the mechanism: in plain runs the new counters show real tears with a write in flight (part 4 cell (c): 1 torn frame, explained, write 15 ms; X2 cells (c), (j1): 1 explained frame each).

## 1. What was changed (all in the G-S61 block)
`git -C .../draw-steel-elements diff 5eca7d82 --stat`: `visual-harness/obsidian-lifecycle.mjs | 116 +++++---` (98 insertions, 18 deletions); hunks at old lines 7351-7352 (header comment), 7371-7383 (`staleStats`, `wrongCards`), 7444-7600 (recorder), 7705 (outer `finally`).
- `P.recStart`: wraps `app.vault.adapter.fsPromises.writeFile` (pass-through; bookkeeping in try/catch; sync at the call; returns the ORIGINAL promise; settlement followed on a side chain `pr.then(done, done)`; a sync throw of the original still decrements and rethrows). Keeps for the recorded note only (path `=== app.vault.adapter.getFullPath(leaf.view.file.path)`): `writes`, `inFlight`, `last` (the `current_value` list of the newest write's data), `wMaxMs` (issue to settle). `P.recUnwrap()` is called first in `recStart` (no stacking) and restores only if `fsp.writeFile === wrapped`.
- Per frame: whole read = reference as before (and `firstWhole` is kept). Torn read with `inFlight > 0` and `last.length === dv.length` = EXPLAINED: `ref = last`, the unchanged cu/dd/x rule runs, `tornExpl++`, and the frame neither adds to nor resets `tornRun`/`tornLongest`. Any other torn frame = today's rule (adds to `tornRun`, run of 3 fails with today's text). `tornAnyRun`/`tornAnyLongest` = the old rule's number (torn frames of any kind). Samples / `odd` strings say `/write6` instead of `/disk6` for explained frames; `since` unchanged.
- 3a: a whole read with `inFlight === 0` and `last !== null` that differs from `last` = missed write (`rec.missed`, up to 3 samples). 3b: `R.finish()` in `recStop`: with no write in flight one final disk read must equal `last`; with 0 writes seen the final read must equal `firstWhole` (else `rec.noWrite`); a throwing final read counts into `readErr`. `recStop` is idempotent (cached result), also restores the wrapper; the outer `finally` also calls `P.recUnwrap()` (covers the (e) block, which has no recStop in a finally).
- `wrongCards`: two new texts, placed directly after the `readErr` text (so BEFORE "wrong cards on screen" and the torn-run text; reason: a missed write makes the reference, hence any counted-stale verdict, untrustworthy, so the instrument failure is reported first, like readErr): "the recorder missed a write of the note: ..." and "the recorder saw no write of the note, but the note's values changed on disk during the recording (...)". Existing texts and their relative order unchanged. No threshold, cap, sleep, retry, `settle`, `judge` or click helper touched.
- Outcome line (`staleStats`): `disk reads: torn in N frame(s) (E explained by a write in flight; longest run of the others U; longest run of torn frames of any kind, what the old rule judged: A), failed in R; writes of the note seen W (longest M ms), missed X`.
- Comments: scenario header (new `#254:` paragraph) and the recorder's block comment (the "A disk read can land inside Obsidian's write" paragraph rewritten as a bullet list); no backticks/`${` in page-side comments (the page code sits in a node template literal).

## 2. Verified against the real Obsidian
Asar `app.js` of 1.15.1 (`~/.config/obsidian/obsidian-1.15.1.asar`, 3 365 654 bytes) and 1.16.1 (the machine's installed one, 3 742 037 bytes), extracted with a scratch script; both read identically:
```
this.fsPromises=t.promises           (constructor: the shared require('fs').promises object)
write(t,e,i){return this.queue(async()=>{let r=this.getFullPath(t);try{await this.fsPromises.writeFile(r,e,"utf8"),await this.applyWriteOptions(r,i)}finally{await this.reconcileInternalFile(t)}})}
writeBinary(t,e,i){... n=Ms(e); await this.fsPromises.writeFile(r,n) ...}
process(t,e,i){... await this.fsPromises.writeFile(r,a,"utf8") ...}      append(...) uses fsPromises.appendFile (not wrapped; a note appended to would be a missed write)
getFullPath(t){... this.path.join(this.basePath,t)}                   (the same string write() uses as `r`)
```
- The property is read at call time (`this.fsPromises.writeFile(...)`), and `fsPromises` is the shared `fs.promises` object, so reassigning `writeFile` on it is honoured. `adapter.queue` serialises adapter operations, so two writes of one note never overlap.
- Real runs: writes seen per cell 2-3 on pinned 1.15.1 and 2-3 on installed 1.16.1 (path strings equal, else `writes` would be 0 and the recorder would fail "saw no write"/"missed a write"); `wfn writeFile` after every recStop in all 9 cells (`gh254-r1b-restore.log`: the original function is back, no stacked wrapper).

## 3. Results (pinned Obsidian 1.15.1, `--only=G-S61`, one run each; bundle = build of HEAD unless "old")
Cell lines: frames / counted(run) / torn frames (explained) / longest unexplained run / longest run of any kind / writes (longest ms) / missed.
| id | env | harness | verdict | log |
|---|---|---|---|---|
| green2 | none | new | PASS, load 2.5 | `gh254-r1b-green2.log` |
| green3 | none | new | PASS, load 1.1 | `gh254-r1b-green3.log` |
| green4 | none | new | PASS, load 4.3 | `gh254-r1b-green4.log` |
| (green1) | none | new, before a wording-only edit of the outcome line | PASS, load 0.4 | `gh254-r1b-green1.log` |
| X1 | `SC557_DOC_DELAY_MS=600` | new | PASS: 36 frames / 600 ms catching up in all 9 cells, counted 0; load 3.3 | `gh254-r1b-X1.log` |
| X2 | `SC557_DOC_DELAY_MS=1500` | new | FAIL in all 9 LP phases by the cap: 90-91 frames / 1500-1517 ms; load 3.0 | `gh254-r1b-X2.log` |
| X5 | `SC557_INJ=2:7:400` | new | FAIL in 8 phases (a)-(f),(i),(j1) by counted-stale (8-25 in a row; (j3) has no block 2, passes); load 5.8 | `gh254-r1b-X5.log` |
| X5 old | same | OLD `5eca7d82` + SC-557 r5 patch | the same 8 phases, counted-stale (reference run); load 17.9 | `gh254-r1b-oldX5.log` |
| X6 | `SC557_BADREAD=1 SC557_INJ=2:7:400` | new | FAIL in 9 phases (the 8 + (j3)) by "could not read the note from disk" (123-178 frames); load 3.8 | `gh254-r1b-X6.log` |
| T | `SC557_BADREAD=torn SC557_INJ=2:7:400` | new | FAIL in all 9; **torn-run text in (a) N=148, (b) 180, (e) 126, (j3) 149; counted-stale in (c) 25, (d) 24, (f) 25, (i) 25, (j1) 25** (see below); load 5.2 | `gh254-r1b-T.log` |
| T old | same | OLD + SC-557 r5 patch | FAIL 9/9 by torn-run, N=124-370 (reference run); load 4.6 | `gh254-r1b-oldT.log` |
| T0 | `SC557_BADREAD=torn` (no injection) | new | FAIL 9/9 by torn-run, N=123-175 (supplementary; load 3.1) | `gh254-r1b-T0.log` |
| W0 | `GH254_WRITE_GAP_MS=200` | OLD `5eca7d82` + gap patch | FAIL in all 9 recorded phases by the torn-run rule, N=24 in every cell (the on-demand red); load 0.7 | `gh254-r1b-W0.log` |
| W1 | `GH254_WRITE_GAP_MS=200` | new | PASS (incl. the Notice and page-error checks): every cell torn 24-36 frames, ALL explained, unexplained run 0, any-kind longest run 24 (the old rule would fail), writes 2-3 (longest 201-202 ms), missed 0, counted 0, catching up 12 fr / 200 ms; load 0.8 | `gh254-r1b-W1.log` |
| W1b | `GH254_WRITE_GAP_MS=1000` | new | FAIL in (b)-(f) by the 1000 ms cap only (62-121 frames / 1017-2017 ms; (a), (i), (j1), (j3) at exactly 1000 ms = pass); torn 120-181 frames per cell, all explained; counted 0, missed 0, no wrong disk value or card in `judge`; load 15.3 at start (another agent) | `gh254-r1b-W1b.log` |
| W1c | `GH254_WRITE_GAP_MS=700` | new | only (b) fails by the cap (84 fr / 1400 ms: its 2 queued writes), 8 other cells pass; all torn frames explained | `gh254-r1b-W1c.log` |
| W2 | `GH254_WRITE_GAP_MS=200 SC557_INJ=2:7:400` | new | FAIL in 8 phases (a)-(f),(i),(j1) by counted-stale (9-25 frames), samples read `dd b2=7/doc5/write5`, i.e. judged against the write in flight INSIDE the tear (24 torn frames, all explained); load 1.9 | `gh254-r1b-W2.log` |
| W3 | `GH254_BYPASS=1` | new | FAIL in all 9 phases as "the recorder missed a write of the note" (101 frames per cell; (b) 20 because the third write overwrote it), bypass fired 1x per recording, `bypassLate 0`; the `judge` also reports the disk values (`other`) since the bypass really changes the note; load 2.4 | `gh254-r1b-W3.log` |
| installed | none, `--obsidian=installed` | new | PASS on Obsidian 1.16.1 (`/usr/bin/obsidian`), writes 2-3 per cell, torn 0; load 3.3 | `gh254-r1b-installed.log` |
| restore | none, probe harness | new | PASS, `wfn writeFile` in all 9 cells | `gh254-r1b-restore.log` |

Why T differs (not tuned): T drops the last value of every per-frame read, so every frame is torn. In the new recorder a torn frame with a write in flight is judged against the write, so in the 1-3 frames per cell where a write was in flight (writes 4-44 ms) the stale check ran, found the injected card (7 vs 5) and counted it; after that the unexplained torn frames continue a counted run ("adds to a counted run that is already going", unchanged rule), so the run reaches 24-25 and "wrong cards on screen" (earlier in the precedence than the torn-run text) fires. That is the design working (a wrong card inside a torn frame is now seen), but it means the T row no longer demonstrates the torn-run text in every phase; T0 (the same without the injection) does, 9/9. The owner decides whether the standing T control should drop the injection.

Counters of the three green runs (frames / counted / torn(explained) / writes(longest ms) / missed), all 9 recorded cells:
- green2: (a) 146/0/0/2(1) (b) 176/0/0/3(1) (c) 148/0/0/2(1) (d) 148/0/0/2(0) (e) 123/0/0/2(1) (f) 146/0/0/2(1) (i) 146/0/0/2(1) (j1) 146/0/0/2(1) (j3) 147/0/0/2(1); missed 0 everywhere.
- green3: same shape: 146-177 frames, counted 0, torn 0, writes 2-3 (1 ms), missed 0.
- green4: 124-176 frames, counted 0, torn 0, writes 2-3 (0-2 ms), missed 0.
- part 4/7 gate run: counted 0 everywhere, missed 0; torn 1 explained in cell (c) (write 15 ms), cell (e) catching-up 1 frame / 17 ms; the other cells torn 0.
(`python3 -I gh254-r1b-sum.py <log>` prints these per cell from any log.)

## 4. Gates (final head `fffad471`)
| gate | result | log |
|---|---|---|
| `npx tsc --noEmit` | rc 0, clean | `gh254-r1b-gate-tsc.log` |
| `npm run lint` | rc 0, 0 errors, 1 warning | `gh254-r1b-gate-lint.log` |
| `npm run lint:review` | rc 0, 0 errors, 42 warnings | `gh254-r1b-gate-lintreview.log` |
| `node visual-harness/obsidian-lifecycle.mjs --check-parts` | `parts ok: 7 parts, 64 scenarios` | `gh254-r1b-gate-parts.log` |
| `npm run obsidian-lifecycle -- --part=4/7` | `done: 4/4 ok, 0 failed` (G-S57, G-S62, G-S61, G-S56), load 1.5 to 1.0, 289 s | `gh254-r1b-part4.log` |

## 5. Probe patch (not committed to the plugin repo)
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-tool-probe-patch.py`: one script, detects the recorder (`R.inFlight`). On the #254 recorder: `SC557_DOC_DELAY_MS`, `SC557_INJ`, `SC557_BADREAD=1|alt|torn` (same semantics, re-anchored; the final read at recStop is not faulted), `GH254_WRITE_GAP_MS`, `GH254_BYPASS`. On the UNCHANGED develop recorder: only `GH254_WRITE_GAP_MS` (for the SC557 knobs on develop use `sc557-r5-tool-probe-patch.py`, which I ran for oldX5/oldT). Outcome line gets `probe{... gapWrites, bypassed, bypassLate, wfn, err}`.
- Gap mechanics: wrapper on `adapter.fsPromises.writeFile` installed at PAGE SETUP (before any recorder, so the recorder's wrapper sits outside and its in-flight window covers the gap); for a path containing `/Lifecycle/` it `fs.writeFileSync(path, '')`, awaits D ms, then calls the original. With the gap the `SC557_INJ` window starts when the first slow write is issued (not at the first `modify`, which only fires after the write), so W2's wrong card sits inside the tear.
- Bypass mechanics: the page-setup `modify` handler arms once per recording on the first `modify` of a `Lifecycle/` note while recording; 200 ms later, if the recording still runs, it reads the note from disk and writes it back with the first `current_value` +1 via `fs.writeFileSync` (not the adapter). `settle()` records for at least 600 ms after the last modify, so it lands inside (`bypassLate 0`, `bypassed` 1 per cell).
- Probes were run from `git archive` copies in the scratch folder (`.../gh254-r1b-impl/trees/{b-base,b-head,p-new,p-old,p-old557}`), the worktree never carries a probe file. The wrapper `wfn` field was added after W0-W3/X*/T runs (the earlier logs lack `wfn`; nothing else changed in the patch).
- Helper scripts copied next to the report: `gh254-r1b-tool-mk.sh` (builds the two bundles and the probe trees + sha256), `gh254-r1b-tool-probe.sh <new|old|old557> <id> K=V...`, `gh254-r1b-sum.py`.

## 6. Notes
Drive-by fixes: none.
Follow-ups:
1. The standing T control (dse-verify / SC-557 proposal §3) now fails in 5 of 9 phases by counted-stale instead of the torn-run text when run with the injection; `SC557_BADREAD=torn` without `SC557_INJ=2:7:400` (T0) gives 9/9 torn-run. Suggest updating the documented verdict (owner's call).
2. `adapter.append` uses `fsPromises.appendFile`, which the wrapper does not see; a note changed through it during a recording would show as a missed write (loud, not silent). Nothing in the plugin uses it for these notes today (G-S61 runs show 0 missed).
3. W1b/W1c: the cap (1000 ms) is the only thing that fails under a 700-1000 ms write; the card is ahead of the document for exactly the write's duration (the editor document takes the value when the write ends). It is by design, and no wrong value, Notice or lost write was seen in the cells that finish; a Notice/page-error check could only be read on W1 (200 ms), W1c hides it behind the (b) failure.
4. Part-4 cell (c) showed a natural 1-frame tear with a write of 15 ms in flight, and X2 cells (c)/(j1) 1 each (write 5 and 19 ms): evidence for Q1 (a real write in flight at a torn frame) from ordinary runs.
5. Left alone: line 146 of the harness header still describes G-S61 as of SC-544 (not this scenario's comment block).

Evidence folder: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/` (`gh254-r1b-<id>.log`, `gh254-r1b-part4.log`, `gh254-r1b-gate-*.log`, `gh254-tool-probe-patch.py`, `gh254-r1b-sum.py`, `gh254-r1b-tool-*.sh`). Scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1b-impl/`.
