# gh323 r2a: why G-S52 and G-S62 are red on Electron 43 (read and measure only; no repo edits)

**Executive summary**
1. **G-S52: always fails on Electron 43, and the harness check is at fault, not the product.** Results: A (launcher 1.15.1, Electron 43.8.9) **0/3 pass**. B (`/usr/bin/obsidian`, Electron 21) **2/2 pass**. C (e2e-cache 1.14.4, which is Electron 43.7.7 with the same Chrome 150) **0/2 pass**. Every failing run gives the same numbers. Cell (d) requires the scroll change to equal the embed's growth exactly, using rounded heights. The real growth is fractional: **109.546875 px on both engines**. scrollTop is a whole number, and Chrome 106 rounds the change down (7509→7618, Δ109) where Chrome 150 rounds it to the nearest pixel (7510→7620, Δ110). So the reference line ends up 0.45 px higher (rounded 8→7) instead of 0.55 px lower (rounded 9→9).
2. **G-S52, effect on users: none.** The text stays within one pixel on both engines. The product's hold is still needed on Chrome 150: a control bundle with `holdEmbedsOf` disabled fails (a)(b)(c)(f), and (d) scrolls 7510→7551 (Δ41 for a 109.5 px growth) on both A and B.
3. **G-S52 fix (harness only):** `visual-harness/obsidian-lifecycle.mjs:5678,5683` read the heights unrounded. `:5685` checks `Math.abs(m.stEnd - m.st0 - (h1 - h0)) < 1`. `:5689` checks `Math.abs(m.refEnd - m.ref0) <= 1`. `:5691` adds `refEnd: m.ref0`. **Proven on a scratch copy:** A 2/2, B 1/1, C 1/1 pass, and the no-hold control still fails on A and B.
4. **G-S62: flaky on Electron 43, never seen on Electron 21; it is a CDP or inspector artefact, not a product bug.** With the unmodified harness: A **3/8 pass**, B **2/2 pass**, C **3/4 pass**. The failing call, confirmed in both runs where I could see it, is `openLP`'s `(async () => { await G.main.setViewState({…mode:'source'}); … })()` at `:7099`. CDP's `Runtime.evaluate` with `awaitPromise` answers "Promise was collected" 49–53 ms after the call starts. Obsidian's call does complete: the next phases' `setViewState` on the same leaf work, and they could not if its `working` flag were stuck. A forced full GC never reproduces it (0/64 calls). Whenever the setup call survives, every product cell passes on Electron 43.
5. **G-S62 fix (harness only):** in `t.ev`, `visual-harness/obsidian-lifecycle.mjs:1024-1028`, evaluate into a per-call `objectGroup`, which holds the promise strongly. Then `Runtime.awaitPromise` it (or `Runtime.callFunctionOn` to read a non-promise object by value), and release the group in `finally`. This is not a retry. **Proven on a scratch copy:** A **8/8**, including 3 runs interleaved with 3 unmodified runs that went 1/3; B 1/1; C 1/1. Pass-run wall time is unchanged (98–99 s against 97–100 s).
6. **Part runs on A with both fixes:** part 3 **9/9 (376 s)**, part 4 **4/4 (289 s)**. Without the G-S62 fix, part 4 on CI would be red in most runs (5 of the 8 single-scenario runs on A failed).

Details below. Every log, script and diff is in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2a-investigate/`, listed at the end.

## 0. Set-up and what I changed

- Bundle: r1a's `gh323-r1a-survey/bundle`, built from develop `230514d0` (`main.js` sha256 `a1ded33f…3af`). Asar: launcher 1.15.1 (`42bf7f34…b2eb`), copied into a private HOME for each run. Run script: `r2a-run.sh <label> <A|B|C> <only> [harness] [bundle]`, following r1a's pattern (private HOME, `DSE_LIFECYCLE_BIN`, `DSE_LIFECYCLE_ASAR=1.15.1`, `DSE_LIFECYCLE_BUNDLE`). Each run was one scenario, and the load average stayed between 0.2 and 2.7 throughout.
- Engines, read with `grep -a` on the binaries:
  - **A** = launcher installer 1.15.1, `Electron/43.8.9 Chrome/150.0.7871.250`.
  - **B** = `/usr/bin/obsidian`, installer 1.1.16, `Electron/21.4.1 Chrome/106.0.5249.199`.
  - **C** = `~/.cache/dse-e2e-obsidian/…/Obsidian-1.14.4/obsidian`, read only, `Electron/43.7.7 Chrome/150.0.7871.250`.
  - **C is not a middle Electron.** It is the same Chrome build as A. So the e2e job has always run on Chrome 150. No genuinely in-between Electron was tested.
- Scratch harness copies are "shadow" repos: symlinks to every worktree entry, plus a copied `visual-harness/obsidian-lifecycle.mjs` (built by `r2a-mkshadow.sh <name>`; the harness resolves `repo` from its own path). The variants are below. Each is fully described by its diff against the worktree file:
  - `shadow-diag` (`r2a-shadow-diag.diff`): changes only `ev`'s error path, adding the expression, caller and elapsed time to the error. The success path is unchanged.
  - `shadow-s52` (`r2a-shadow-s52.diff`): diag, plus G-S52 (d) logs unrounded heights and its environment, and logs the strict check instead of throwing.
  - `shadow-fix52` (`r2a-fix52.diff`): the G-S52 fix candidate, 5 lines.
  - `shadow-strong` (`r2a-strong.diff`): the G-S62 fix candidate, the `ev` rewrite.
  - `shadow-fixall` (`r2a-fixall.diff`): fix52 plus strong.
  - `shadow-probe`: diag, plus a scratch-only `G-PROBE62` scenario (`r2a-probe62-scenario.mjs.txt`).
- Control bundle `bundle-nohold/`: r1a's bundle with `return;` inserted at the start of `holdEmbedsOf(e,t,s,n){` (SC-522's embed hold switched off). `main.js` sha256 `139ca1a3…26ce`.
- Tree state: I made no commits and edited no tracked files. Both `git status --porcelain` checks were empty at the start. During my session **another worker committed to the submodule branch** (`8c79a2c9`, `0458ad70`, `e9a85748`, the shots and freeze work, 14:53–15:11). The superproject now shows ` M draw-steel-elements`; that change is theirs, not mine. Those commits do not touch `visual-harness/obsidian-lifecycle.mjs` (sha256 `40852698…6866`, identical to `230514d0:`), `scripts/` or `demo-vault/`, so every run here exercised `230514d0` harness content.

## 1. G-S52: deterministic, a harness rounding assumption

### Grid (unmodified checks)

| cell | runs | result | the (d) numbers |
|---|---|---|---|
| A | owner `F1151p3`, `A52-1`, `A52-3s` | **0/3** | always `7510 -> 7620, embed 3190 -> 3299` |
| B | `B52-1`, `B52-3s` | **2/2** | `7509 -> 7618`, embed 3190 -> 3299 |
| C | `C52-1`, `C52-3s` | **0/2** | `7510 -> 7620, embed 3190 -> 3299` |

Wall time per run: 42 s on A and C, 48–49 s on B. `A52-2s`, `B52-2s` and `C52-2s` are void: a regex bug in my diagnostic line, fixed, then re-run as `-3s`.

### What the reader sees (from `shadow-s52`'s `DIAG52` line)

| | Chrome 150 (A and C) | Chrome 106 (B) |
|---|---|---|
| embed height, unrounded | 3189.9375 → 3299.484375 (**+109.546875**) | identical |
| host scrollTop | 7510 → 7620 (**+110**) | 7509 → 7618 (**+109**) |
| reference line "L-POST filler 8." (rounded top) | 8 → **7** | 9 → 9 |
| one-frame peak before CodeMirror compensates | 117 (+109) | 118 (+109) |
| `overflow-anchor` of `.cm-scroller`, DPR, zoom | `none`, 1, 1 | same |

- The geometry is identical on both engines. The only difference is how the browser turns a fractional scroll position into a whole number. In the park step, `scrollTop = top + h + 400` with fractional inputs came out as 7509 on Chrome 106 and 7510 on Chrome 150. After compensation, 7509 + 109.547 became 7618 and 7510 + 109.547 became 7620. Both pairs fit "Chrome 106 rounds down, Chrome 150 rounds to nearest". I infer this from these numbers; I did not check it in Chrome's source.
- CodeMirror's compensation is exact, the full 109.55 px, on both engines. The leftover is sub-pixel: −0.45 px on Chrome 150 against +0.55 px on Chrome 106. Neither is visible.
- The one-frame +109 px peak occurs on both engines. The scenario's own comment accepts it as stock CodeMirror behaviour ("CodeMirror compensates a widget growing above the viewport at its next measure, one frame after the growth, on stock too"). It is not new.
- **No product regression.** On Electron 43, cells (a) external `vault.process`, (b) external disk write, (c) another pane, (e) a click in the embedded card and (f) a block deleted all hold exactly: 6800, 6800, 7486, 5420, and new end 5416.
- **The product's compensation is still needed on Chrome 150.** Chrome's scroll anchoring cannot help, because CodeMirror sets `overflow-anchor: none`. With `bundle-nohold` and the fixed scenario, both A (`A52-fnohold`) and B (`B52-fnohold`) fail (a)(b)(c) with `scrollTop 6800 → 3745`, text gone from the screen. They fail (f) with no hold. On A, (d) gives `7510 -> 7551` (Δ41 for a growth of 109.5), which is the stock clamp, and the fix reports it.

### Prescribed fix (harness, `visual-harness/obsidian-lifecycle.mjs` @ `230514d0`; exact diff in `r2a-fix52.diff`)

- `:5678` and `:5683`: `h0` and `h1` become the unrounded `getBoundingClientRect().height` (drop `Math.round`).
- `:5685`: `t.expect(Math.abs(m.stEnd - m.st0 - (h1 - h0)) < 1, …)`. scrollTop is a whole number on both engines and the growth is fractional, so "less than 1 px" is the tightest bound that is true. Print the heights with `toFixed(2)`.
- `:5689`: `t.expect(!m.refLost && Math.abs(m.refEnd - m.ref0) <= 1, …)`. `ref*` values are `Math.round`ed, so a true leftover below 1 px can read as 1.
- `:5691`: add `refEnd: m.ref0` to the `Object.assign`. Otherwise `check()` re-tests the exact `refEnd === ref0` and fails again.
- Also, the comment at `:5686-5688` should say why: the growth is fractional and Chrome 106 and 150 round scrollTop differently.

Why this keeps the scenario's meaning on both engines: the failure it guards against is a 69 px or larger jump (the stock clamp: +69, or +755, or 6800→3745). A 1 px tolerance is 1/69 of the smallest regression it must catch, and the no-hold control still fails it on both engines. The harness already uses ±1 px for the same kind of measurement: G-S52 (f) `:5748` and G-S63 (e). The other G-S52 cells keep exact equality. They involve no movement, so rounding cannot affect them.

**Proven:** `A52-f1` pass (42 s), `A-p3-fixall` (G-S52 inside the full part 3) pass, `B52-f1` pass (49 s), `C52-f1` pass (42 s). Controls `A52-fnohold` and `B52-fnohold` both fail as described above.

## 2. G-S62: flaky on Electron 43; the inspector reports a live promise as collected

### Grid (checks unmodified; `d` = diag harness, which changes only the error message)

| cell | runs (pass = P, fail = F, with the failing phase) | result |
|---|---|---|
| A | owner `F1151p4` F (a)+(c) · `A62-1` F (f) · `A62-2d` F (g) · `A62-3` P · `A62-4` P · `A62-5` F (g) · `A62-6` P · `A62-7` F (f) | **3/8** |
| B | `B62-1d` P · `B62-2` P | **2/2** (plus every earlier local part-4 run in the skill, all on Electron 21) |
| C | `C62-1d` F (g) · `C62-2` P · `C62-3` P · `C62-4` P | **3/4** |

Wall time: pass runs 97–100 s. Fail runs 92 s, because a failed phase skips its remaining steps.

### Which call fails, and why

- **The failing call.** The diag runs (`A62-2d`, `C62-1d`) give: `Runtime.evaluate: Promise was collected [after 49ms / 53ms expr=(async () => { await window.__gs62.main.setViewState({ type: 'markdown', state: { file: "Lifecycle/callout-init.md", mode: 'source', source: false }, active: true }); window.__gs62.main.view.editor.setCursor(...) ; return true; })() @ openLP (:7099) < phase (g)]`.
- **The other failing phases.** Every failing phase, (a), (c), (f) and (g), starts with `openLP`. The only promise-returning `ev` calls in those phases are inside `openLP`. In the unmodified runs I could not see the exact call, so placing it in `openLP` is an inference.
- **Obsidian's call completes.** `WorkspaceLeaf.setViewState` in app.js 1.15.1 (extracted from the asar into `asar-x/app.js`) begins `if(!this.working){this.working=!0;try{…}finally{this.working=!1}}`. If the call had never finished, every later `setViewState` on that leaf would return at once and do nothing. Instead, after every "collected" failure the later phases on the same leaf passed: (g)(h)(i) after (f), and (h)(i) after (g). Their set-up waits for the new file's DSE roots, so the earlier call must have completed. The promise did settle; only the inspector's handle reported it as collected.
- **A real unreachable promise would be collected by a full GC; this one is not.** `G-PROBE62` repeated `openLP`'s steps in isolation (open `other.md` in Reading view, reset the note, then the same `setViewState` IIFE). On A, 0 of 44 calls came back collected, in four groups: 12 plain; 12 with `HeapProfiler.collectGarbage` right after the call; 10 with full GCs in a loop for the whole call; 10 with the loop and a strong hold. On B, 0 of 20 (GC loop, with and without the hold). After each call the view was `callout-init.md`, mode `source`, editor present, 1 DSE root. A truly unreachable pending promise would be collected every time under a looping full GC. So the cause is not an unreachable promise in Obsidian's or DSE's code. It is how the Electron 43 / Chrome 150 inspector's weak promise handle interacts with GC during G-S62's own sequence: real mouse clicks, tooltips, and tabs opened and detached. It never appeared on Chrome 106. I did not pin down the V8 mechanism (inference: a weak-handle or young-generation GC effect not reproducible with a forced full GC).
- **Product behaviour on Electron 43 is correct.** Each phase passes whenever its set-up survives. Unmodified passes `A62-3/4/6` and all 8 strong-hold runs on A show:
  - (a) + in a callout: card, selection 0-0, scrollTop 856.
  - (b) form open and closed: card, 0-0, scrollTop 407.
  - (c) text, title and `</>`: source, 0-0 → 327-208; chevron: collapsed true → false, card.
  - (d) plain click opens `other.md`; Ctrl-click opens a new tab and this tab stays.
  - (e) card text: card, 0-0, scrollTop 856.
  - (f) plain fence: 0-0, scrollTop 1168.
  - (g) Advance round in a callout: card, 0-0, scrollTop 316.
  - (h) LP embed: written, 0-0, scrollTop 530.
  - (i) Reading view: disk [6,5], no `interactive-child`.

  These checks are the scenario's own real CDP mouse and key events. I did not drive the cells by hand separately beyond that.
- **Users are not affected.** `awaitPromise` exists only in the DevTools protocol. Obsidian's own call completes.

### Prescribed fix (harness, `visual-harness/obsidian-lifecycle.mjs:1024-1028` `ev()`; exact diff in `r2a-strong.diff`)

```js
let evSeq = 0;                       // module level, above makeHarness
async ev(expr) {
	const objectGroup = `lc-ev-${++evSeq}`;   // per call: concurrent evs never release each other's objects
	let r;
	try {
		r = await cdp.call('Runtime.evaluate', { expression: expr, objectGroup, returnByValue: false });
		if (!r.exceptionDetails && r.result?.subtype === 'promise') r = await cdp.call('Runtime.awaitPromise', { promiseObjectId: r.result.objectId, returnByValue: true });
		else if (!r.exceptionDetails && r.result?.objectId) r = await cdp.call('Runtime.callFunctionOn', { objectId: r.result.objectId, functionDeclaration: 'function () { return this; }', returnByValue: true });
	} finally {
		cdp.call('Runtime.releaseObjectGroup', { objectGroup }).catch(() => {});
	}
	if (r.exceptionDetails) throw … // unchanged from here
	return r.result?.value;
}
```
(The scratch copy also has a `catch` that logs `EVDIAG`. Drop it in the repo.)

Why it is honest and keeps the meaning on both engines:
- The object group holds the remote promise **strongly** until we release it, so the inspector cannot report it collected.
- A promise that really never settles now hits the existing 30 s `cdp.call` timeout and still fails. Nothing is hidden, and nothing is retried or re-evaluated.
- The result is the same in every case as `awaitPromise: true, returnByValue: true`: primitives come back in `result.value`; objects come back by value through `callFunctionOn`; exceptions and rejections still arrive in `exceptionDetails`.
- It covers all 101 async-IIFE `t.ev` calls in the harness, not only `openLP`. A narrower option (fire `setViewState` at `:7099` and poll the view state, as `t.open` does) would leave the other 100 exposed.

**Proven:**
- `shadow-strong`, G-S62 alone: A `A62-s1`…`s7` **7/7** (98 s each); C `C62-s1` 1/1; B `B62-s1` 1/1 (no regression on Electron 21).
- `A-p4-fixall` (part 4 with both fixes) passes, which makes A **8/8**.
- Interleaved on A (unmodified, strong, unmodified, strong, …): unmodified `A62-5` F, `A62-6` P, `A62-7` F; strong `s5`, `s6`, `s7` all P.
- If the unmodified fail rate on A is 5/8, the chance of 8 straight passes is about 0.04 %.
- Cost: none measurable. Pass runs take 98–99 s with the fix and 97–100 s without.

## 3. Parts 3 and 4 again on A, with both fixes

| run | result | wall | load at end |
|---|---|---|---|
| `A-p3-fixall` (G-S45,44,42,50,53,54,52,63,64) | **9/9** | 376 s (owner unmodified: 377 s, 8/9) | 1.82 |
| `A-p4-fixall` (G-S57,62,61,56) | **4/4** | 289 s (owner unmodified: 259 s, 3/4; the failed G-S62 skipped work) | — |

Nothing else in parts 3 and 4 failed, and no other scenario logged "Promise was collected". None of the owner's seven `F1151p*` logs has one outside G-S62. The `ev` fix removes the same exposure from the 100 other async `ev` calls in all seven parts. One run of each part is still thin; CI's repeated runs will give the real numbers.

## Commands and evidence

All paths are in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2a-investigate/`:
- Scripts: `r2a-run.sh` (one run; `devbox run -c /home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements -- bash <script>`), `r2a-batch1.sh` … `r2a-batch10.sh`, `r2a-mkshadow.sh`.
- Logs and rc files `r2a-<label>.log` / `.rc` for every run named above. Batch outputs: `r2a-batch7.out`, `r2a-batch8.out`, `r2a-batch9.out`.
- Diffs against the worktree file: `r2a-shadow-diag.diff`, `r2a-shadow-s52.diff`, `r2a-fix52.diff`, `r2a-strong.diff`, `r2a-fixall.diff`. Probe source: `r2a-probe62-scenario.mjs.txt`. Probe logs: `r2a-AP62-xgc.log`, `r2a-AP62-gcloop.log`, `r2a-BP62-gcloop.log`.
- Shadow harnesses: `shadow-{diag,s52,fix52,strong,fixall,probe}/`. Control bundle: `bundle-nohold/`. Extracted Obsidian 1.15.1 app.js: `asar-x/app.js`.
- Private HOMEs: `home-<label>/`.
- Lifecycle temp dirs my FAIL runs kept, each about 33 MB, each holding only a G-S52 or G-S62 FAIL screenshot taken at the end of the scenario (it shows `other.md`, so it is useless for diagnosis): `/tmp/dse-obsidian-lifecycle-{uK3TYq,SD9dof,CWrZvj,j3mfII,j7tmIQ,Pn7o6J,PFsddA,23tx1q,N3Y1rx,8wOFCM,NfP4lq,mzvpZr,p0WX0w,U3tObd}`. I left them in place; they can be deleted by these literal paths. The owner's `LB7jUH` and `ptu69m` were read and left alone.

**Drive-by fixes:** none.

**Follow-ups:**
- Land both harness fixes (§1, §2) before making part 3 or part 4 a required check. Without them, part 3 is red on every run on Electron 43 and part 4 on most runs.
- The e2e job's 1.14.4 pin is also Electron 43.7.7 / Chrome 150, so "e2e has run on Chrome 150 all along" is true. The dse-verify skill and `visual-harness/README.md` should say that lifecycle's local history is Chrome 106, while e2e and CI are Chrome 150.
- The FAIL screenshot is taken after a scenario's own clean-up (back on `other.md`), so it never shows the failing state. Worth a small harness change, separate from this one.
- The V8 mechanism behind "Promise was collected" for a live promise is not identified. If it matters, a minimal Electron 43 reproduction could go upstream. The harness fix does not depend on it.
- The superproject's ` M draw-steel-elements` comes from another worker's submodule commits (`e9a85748`), not from this round.
