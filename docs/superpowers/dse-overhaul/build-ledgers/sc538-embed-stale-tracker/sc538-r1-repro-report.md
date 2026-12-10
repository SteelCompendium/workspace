# SC-538 r1: reproduce and root-cause (no fix code)

## Executive summary
- **Reproduced: yes.** Real Obsidian 1.15.0 on dse `88cb7db9`. The ticket's sequences go stale and refuse the click **8/8**: A in Live Preview -> B changes -> Reading -> Live Preview (4/4), and A switched to Reading -> B changes -> Live Preview (4/4). Both in-app and on-disk writes do it.
- **The mode switch is not the trigger.** A that stays in Live Preview the whole time goes stale **4/4**. A in Reading the whole time goes stale **3/3** (plus 1 run where the probe could not find the embed).
- **The trigger is a revert.** B goes back to the exact text that A's embed loaded when it was created. G-S52 and the ticket both do this with a reset. "Edit in another pane, then Undo" does it too: **4/4** (LP and Reading).
  - If B gets a text the embed never showed, the embed stays fresh **16/16**.
  - If A is closed while B changes, it stays fresh **4/4**, because reopening A builds a new embed.
- **Stale layer: Obsidian's embed, not a DSE view.**
  - Obsidian's markdown-embed component (`kE`, app.js 1.15.0 @2355203) reloads only when the new text `!== this.data`. `this.data` is set once, on first load (@2355397), and the reload path never updates it (@2356156).
  - Deciding log: after the reverting `modify` and `metadataCache changed` (25 heroes), there are **0 code-block processor calls and 0 reads**. The embed component then holds `data=25`, `lastSavedData=26` and renderer text 26.
  - Counterfactual: setting that one field (`data = lastSavedData`) before the revert makes every case fresh, and the click lands, **16/16**.
- **Stock Obsidian, plain non-DSE embed: same bug.** It goes stale **12/12** on a revert (LP, LP->Reading->LP, Reading), and stays fresh 4/4 when closed and 8/8 for a text it never showed.
- **DSE's refusal is correct for a stale render.** `knownBody` is the 26-hero source Obsidian last gave the processor, and the section text is Obsidian's stale renderer text. `locateByBody` misses on the 25-hero file, so the write is dropped and the Notice shows.
- **Recommended:** **Option A**, a DSE pass at `modify` time. For each live DSE card inside an embed of the written note, it detects a stale embed (the embed's section text differs from the new file text) and redraws the card from the new text. Also file the upstream bug (**Option C**). Option A touches SC-537's area (`remountReused.ts` mount, `registerFrameworkElements.ts`). It does not touch SC-472.

## 1. Repro matrix (dse `88cb7db9`, stock bundle `main.js a37fbb6f2986`, Obsidian 1.15.0, 2 reps x {in-app `vault.process`, disk write via watcher} unless noted)
B = `Lifecycle/lpembtracker.md` (25 heroes), A = `Lifecycle/lpembhosttall.md`. Every case:
1. resets B to 25 heroes;
2. first gets A's embed to show **26** heroes (a hero added in-app);
3. makes "the change" (B back to the 25-hero fixture, the G-S52 / ticket reset);
4. measures the embed after scrolling it into view (embed DOM `.dse-init__name` count; never `.cm-embed-block`);
5. then makes one real CDP mouse click on a visible portrait toggle in the embed.

| cell | sequence | embed shows / file | click | runs |
|---|---|---|---|---|
| lp-r-lp (G-S52 (d)->(e) order) | A LP, B reset, A->Reading->LP | **26 / 25** (LP already 26 right after the change, before any switch; Reading shows 25) | **refused** "…the block changed on disk first." | **4/4** (+1/1 debug) |
| r-lp (ticket wording) | A LP, A->Reading, B reset (Reading updates to 25), A->LP | **26 / 25** | **refused** | **4/4** (+1/1 debug) |
| rfresh-lp | A first opened in Reading (B already 26), B reset, ->LP | 25 / 25 (the LP embed is created at the switch, from 25) | lands | 0/4 stale |
| **closed** (control) | A LP 26, other note in leaf, B reset, A reopened (Reading->LP) | 25 / 25 | lands | 0/4 stale |
| **lp-only** (control) | A in LP throughout, B reset, no switch | **26 / 25** | **refused** | **4/4** (+1/1 diag) |
| **r-only** (control) | A in Reading throughout, B reset | **26 / 25** | **refused** | **3/3** (+1/1 diag); 1 run the probe did not find the embed (measurement miss, no verdict) |

Discriminating rows:

| variant | result |
|---|---|
| **distinct final** (B -> 24 heroes, a text the embed never showed): lp-r-lp, r-lp, lp-only, r-only | **0/16 stale, 16/16 clicks land** |
| **counterfactual** (before the reset, set each live embed component's `data` to its `lastSavedData`): lp-r-lp, r-lp, lp-only, r-only | **0/16 stale, 16/16 clicks land** |
| **edit then Undo** (second pane, B in Source: `Hero 01` -> `Hero 01x` autosaved, `editor.undo()` autosaved = original bytes): A in LP / A in Reading | **4/4 stale** (A shows `Hero 01x`, file `Hero 01`), **4/4 refused**. Screenshots below |
| toggle a turn ON then OFF in a second pane | 0/4 stale. OFF writes `has_taken_turn: false`, so it is not a byte revert |

## 2. Root cause (evidence)
**Obsidian never re-renders the embed; DSE keeps nothing too long.**
- **What draws a markdown embed.** Live Preview (`O1.initDOM`, @2638843, `displayMode:false`) and Reading view both build the markdown-file embed component `kE` (alias `dr`; factory @2348680).
  - Its only reload trigger is `metadataCache.on("changed", this.onFileChanged)`, registered in `onload`:
    `onFileChanged(e,i,r){e===this.file&&i!==this.data&&!this.dirty&&this.loadFileInternal(i,r)}` (@2355203).
  - `this.data` has exactly three writers (@2350043 constructor `""`, @2352946 `save()`, @2355662 `loadFile()` = the initial `cachedRead`).
  - `loadFileInternal`/`loadContents` (@2356156), which is the reload path, never assigns it.
  - So a live embed skips any change whose text equals what it loaded **when it was created**. The `quick-preview` listener (@2355546) has the same guard.
  - Live Preview also reuses the `O1` widget and its child for the same `sourcePath + href` across decoration rebuilds (@2652081), and `toDOM` returns the cached element (@1764915). That is why Reading->LP shows the same stale DOM rather than a new one.
- **Deciding timeline** (`sc538-r1-diag1-timeline.txt`, probex bundle hooks the DSE processor, `vault.cachedRead` and `metadataCache changed`):
  - lp-only: `3755 cachedRead` -> `3790 cachedRead-done heroes 25` (the embed's first load, so `data` = 25-hero text) -> `3804 proc heroes 25`.
  - `5571 modify` -> `5581 mc-changed heroes 26` -> `5592 proc heroes 26` (reloaded: 26 != data).
  - `7096 modify` -> `7106 mc-changed heroes 25` -> **nothing**. There is no `proc`, no `cachedRead` and no new root.
  - `11949 warn "dropped a write to Lifecycle/lpembtracker.md — the block was not found by its last known body."`
  - r-only is identical, in a Reading view (`23617 modify`, `23698 mc-changed 25`, no `proc`).
- **Component state at the click** (every stale row):
  - `kE {loaded:true, data:25, lastSaved:26, dirty:false, rendererText:26}`;
  - the DSE entry `{knownHeroes:26, released:false, viewLoaded:true, renderChildLoaded:true, sec:{heroes:26, lineStart:4, lineEnd:61}}`.
  - Fresh rows show `lastSaved:25, rendererText:25, knownHeroes:25, sec:{heroes:25, lineEnd:59}`.
- **The refusal path, and what it compares against:**
  - `host.setMountedBody(source)` (`registerFrameworkElements.ts:106`) seeds `knownBody` (`ReadingModeBlockHost.ts:347`) with the source Obsidian's last render handed the processor: the 26-hero body.
  - At the click, `replaceSource` (`:631`) reads the section (`:647`). Here that is `kE`'s own renderer `getSectionInfo`, so the stale 26-hero text, lines 4-61.
  - Inside `vault.process`, `resolveWriteTarget` (`:748`) finds the live 25-hero body at those lines `!=` `knownBody` (`:795-797`). It falls back to `locateByBody(knownBody)` (`:807`), which returns null, so `'miss'` (`:809`) -> `dropped` (`:678-680`) -> `notifyDroppedWrite` (`:732`; text `droppedWriteNotice.ts:17-19`).
  - This is the SC-343 guard doing its job: writing the card's 26-hero model would overwrite the reverted file.
- **Why "A closed" is fresh:** opening another note in the leaf destroys the `O1` widget and its `kE`. Reopening A creates a new `kE` whose `loadFile` reads the current text (diag `closed`: `46707 cachedRead` -> `25`).

## 3. Stock Obsidian with a non-DSE embed
B = `S538/plainb.md` (`PLAIN-OLD marker one.`), host `S538/plainhost.md` (80 paragraphs, `![[plainb]]`, 80 paragraphs). B -> `MARK-MID` (embed shows it) -> back to the original:

| cell | result |
|---|---|
| lp-only | **4/4 stale** (embed `MARK-MID`, file `PLAIN-OLD`) |
| lp-r-lp | **4/4 stale** (embed `MARK-MID`, file `PLAIN-OLD`) |
| r-only | **4/4 stale** (embed `MARK-MID`, file `PLAIN-OLD`) |
| closed | 0/4 stale |
| distinct (`MARK-FINAL`), lp-only and r-only | 0/8 stale |

Component state is the same as for the tracker: `data` = `PLAIN-OLD`, `lastSaved`/renderer = `MARK-MID`. **This is Obsidian's embed reload bug.** DSE's part is narrower: detect the stale card and redraw it, or fail gracefully. A DSE fix can refresh DSE cards only. The prose around them in that embed stays stale until Obsidian fixes `kE`.

## 4. Fix options (ranked; none implemented)

| # | option | where | risk | overlap |
|---|---|---|---|---|
| **A (recommended)** | **Redraw stale embedded cards at `modify` time.** On `metadataCache 'changed'` / `vault 'modify'` for path P, one tick after Obsidian's own handler, check each live registry entry with `host.sourcePath === P` whose element is inside an Obsidian embed (`containerEl.closest('.internal-embed')`, not P's own view). Read `ctx.getSectionInfo(el).text`, which is the embed renderer's text (measured: it is the stale 26-hero text when stale and the file text when fresh). If it is not the new file text (a substring of it, for a `#heading` embed), the embed was not redrawn. Then redraw the card in place from the new file text: the same-language fence at the same ordinal as the card's fence in the stale text, built like `ReusedElementRemounter.mount`, releasing the old entry first. If the fence counts differ, do not guess (leave the refusal). | new small module under `src/framework/host/`, wired in `registerFrameworkElements.ts:58-73` next to the existing `modify` listeners; redraw shared with `remountReused.ts:56-67` (`mount`) | medium: fence identity by ordinal; a timing check (Obsidian's reload runs about 10 ms after `changed`; check after it); Reading and LP embeds both covered; prose around the card stays stale (Obsidian's bug) | **SC-537**: yes (it edits `remountReused.ts` `reconcile` and adds an editor listener in `registerFrameworkElements.ts`). Coordinate or land after it. `reconcile` itself cannot catch this: it judges the element by its own (stale) section, which equals `knownBody`. **SC-472**: no. **SC-522 holds**: a redraw is an ordinary remount (the embed hold applies as for any write) |
| B | **Refuse more gracefully** (backstop or cheaper alternative). On a `'miss'` for a host inside an Obsidian embed whose section text is not the file text, redraw the card from the file (the same ordinal rule as A) instead of only refusing. Use an embed-specific Notice ("This embedded card was out of date and has been redrawn — make the change again"). The click itself is not replayed onto a different state. | `ReadingModeBlockHost.ts:678-680` / `:732`, `droppedWriteNotice.ts:17-19` (new message), redraw through the same `mount` path | low-medium: the stale card still shows until the click, and the click is lost (redo needed) | SC-537 only if it reuses `remountReused.ts` `mount`; SC-472 no |
| C | **Upstream bug report** to Obsidian: `kE.onFileChanged` compares against `this.data`, which only `loadFile`/`save` set. Proposed fix: assign `this.data` in `loadFileInternal`, or compare with `lastSavedData`. The counterfactual shows that this one field fixes it 16/16. Repro without DSE: embed a note, change it, change it back. File regardless of A/B. A lifecycle scenario pinning stock behaviour (`knownBug`-style) would tell us when Obsidian ships the fix. | none in DSE | none | none |
| D (rejected) | Reach Obsidian's private `kE` (e.g. via `view.editMode._children`) to reset `data` or call `loadFileInternal`. It works (the counterfactual), but it is private API; SC-537 rejected the same kind (its Option D). Forcing a host redraw (`previewMode.rerender(true)` / `leaf.rebuildView()`) is heavy and jumps scroll. | n/a | high | the rerender variant collides with SC-522 holds and **SC-472** pins |
| E | Notice wording only (say the embedded card is out of date and to reopen the note) | `droppedWriteNotice.ts:17-19`, `ReadingModeBlockHost.ts:732` | trivial | none |

## 5. Notes for the owner
- Correct the ticket framing: the trigger is "B goes back to the text the embed first loaded while A's embed is alive", in LP or Reading. "Reading -> Live Preview" is incidental. G-S52 (e)'s comment ("an embed left over from the phase before would hold the old body") is accurate. Its pre-write is exactly the distinct-text escape.
- Everyday trigger measured: edit in another pane, then Undo (4/4). Sync, git checkout or file-recovery restores that return a note to the bytes an open embed first loaded should do the same (not measured).
- A new gate (G-S60) for A should use the revert trigger without a mode switch (lp-only and r-only), plus the edit-then-Undo case. On `88cb7db9` it should FAIL with "embed 26 / file 25" and the refused click.

## Method
- **Bundles** (`sc538-r1-bundles-summary.log`): `git archive 88cb7db9` into scratch, built there with the worktree's `node_modules` symlinked.
  - **stock** `main.js a37fbb6f2986`.
  - **probex** `35b705a34e52` = stock plus one probe-only line in `registerFrameworkElements.ts` (`(window as any).__dse538?.(source, el, ctx)` before `registry.claim`) that logs processor calls.
  - `styles.css ae45354b6369` in both.
- **Harness:** a scratch copy of the in-tree `visual-harness/obsidian-lifecycle.mjs` with `sc538-r1-probe-s538.mjs.txt` injected (`sc538-r1-mkharness.cjs.txt`, `sc538-r1-run.sh.txt`), port 9538, own Xvfb `:160-:162`. The tree was never edited.
- **Page hooks:** `vault.cachedRead`, `metadataCache changed`, `vault modify`, `console.warn`; a MutationObserver tags every tracker root on arrival. The embed component is found through `view._children` (read-only, probe only).
- **Obsidian source:** `app.js` extracted read-only from `~/.config/obsidian/obsidian-1.15.0.asar` (sha256 prefix `0e6383301078a798`) by `sc538-r1-asarx.cjs.txt`. The excerpts are in `sc538-r1-SRC-obsidian-embed-reload.txt`, offsets in `sc538-r1-appjs-offsets.txt`.

## Evidence (all in this dir, prefix `sc538-r1-`)
- **Logs:**
  - `probe-mx1-stock.log` (lp-r-lp, r-lp, rfresh-lp);
  - `probe-mx2-stock.log` (closed, lp-only, r-only);
  - `probe-mx3-stock-distinct.log`;
  - `probe-mx4-stock-patchke.log` (counterfactual);
  - `probe-mx5-plain-reset.log`, `probe-mx6-plain-distinct.log` (non-DSE);
  - `probe-u2-stock.log` (edit then Undo; `probe-u1-stock.log` is the same run without screenshots);
  - `probe-p1-stock.log` (toggle on/off, not a revert);
  - `probe-diag1-probex.log` + `diag1-timeline.txt` (deciding timeline);
  - `probe-dbg1.log`.
- **Rows with full per-run event logs:** `*.json` (`mx1` … `mx6`, `diag1`, `u1`, `u2`, `p1`, `dbg1`).
- **Screenshots:** `u2-stock-undo-lp-stale.png`, `u2-stock-undo-reading-stale.png`. A shows "Hero 01x", the file has "Hero 01".
- **Scripts:** `probe-s538.mjs.txt`, `mkharness.cjs.txt`, `run.sh.txt`, `mkbundle.sh.txt`, `asarx.cjs.txt`; source excerpts `SRC-obsidian-embed-reload.txt`, `appjs-offsets.txt`.

## Tree hygiene
- dse worktree HEAD `88cb7db9` (= `origin/develop`); `git status --porcelain` is empty before and after, and for the superproject worktree too.
- `npm ci` created the ignored `node_modules/` (left in place for later rounds).
- Every run exited rc 0 with no FAIL screenshot, so the harness deleted its own `/tmp/dse-obsidian-lifecycle-*` dirs. No process of mine is running.
