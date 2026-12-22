# gh332 r1a: G-S83 `form lp` "the pointer never hits": cause, fail-on-demand lever, prescribed fix

**Executive summary**
1. **Cause: proven locally for the reproduced failure, and very likely the runner red (not proven).** H1 holds, in a narrower form. About 414 ms after the `+` press (`PERSIST_DEBOUNCE_MS` 400 ms plus the write), the preview redraws the section and *moves the same card root* into it (view adoption: `adoptView.ts:118` `el.appendChild(entry.root)`). A moved element loses `:hover`. If the pointer is already above the card's box, resting on the revealed panel, the panel turns `opacity:0; pointer-events:none` again (`styles-source.css:17207`). The hit test at `p` then lands on `div.markdown-preview-sizer`, and 1 px nudges at `p` can never hover the card again. That is stuck for good (still stuck 2 s later with no movement); one move back onto the card recovers it at once. H2 (stale `p`), H3 (something covering the pencil) and H4 (the first move missed the card) are falsified in every reproduced failure.
2. **Margin on the unfixed harness: about 85 ms.** With the default 250 ms sleep, the pointer leaves the card about 500 ms after `+` and the press comes at 661-665 ms (20 idle trials). The card moved at 414-418 ms, with the pointer 7 px inside the card. A redraw that comes 85-250 ms late gives "never hits". One about 250 ms late gives a second symptom: "timed out waiting for ...: the edit form opened". Later than about 300 ms passes.
3. **Harness or product: both.** The red comes from the harness walking its path while the card's own write redraws it. The stuck state is real product behaviour, though: it reproduces on a card in a plain note pane, in Reading view and in Live Preview (6/6 at a 100 ms sleep), and in `form rv` as often as in `form lp`, so `lp` in the red was chance. A user sees the panel vanish under a resting pointer. The pencil is not drawn and not clickable until the pointer goes back onto the card, and a click there goes through (in a preview it turns the preview into a source editor). Recovery is immediate on re-entry. The owner rules.
4. **Lever for the GitHub proof:** `GH332_WRITE_DELAY=150`, harness-only. It wraps `app.vault.process` for the source note, page-side, with a 150 ms delay, the way a slow write on a busy runner would. **Unfixed: 26/26 fail** (20/20 in the final run plus 6/6 in the sweep; fails at 100-250 ms, passes at 0, 50 and 350). **Fixed: 0/26 fail**, and 0/24 at 0, 250 and 350 ms and at 150 ms under 8x CPU throttling.
5. **Prescribed fix (harness, one sentence):** in `gs83FormTrial`, replace the 250 ms sleep after `+` (`obsidian-lifecycle.mjs:1678` at `5eca7d82`) with a wait for the state "the + write landed and the preview moved this card into its redrawn section". In code: the registry's `stats.claims` above its value before the click, no pending write for the source note, entry not `claiming`, root connected. Also make call 2 (`:1703`) wait for the card rebuilt after Save (a root other than the one before Save), not any card with a pencil. Optional product fix: hold the panel revealed across an adoption. A prototype makes the unfixed harness green in the preview, but not on a Live Preview pane, where the card is rebuilt rather than moved.
6. **Not verified:** that the runner red was this mechanism. The red's box `{x:740,y:320}` is not the local `form lp` box `{x:735,y:325}` (local `form rv`: `{735,298}`), and I have no runner green box to compare it with: r1b's probe should record one. Also not verified: which of the three calls threw (the mechanism exposes call 1 with about 85 ms margin, call 2 only if the Save rebuild is more than 400 ms late, call 3 not at all), and any GitHub run (none made).

## Setup and what was run

- Worktree `/home/scott/code/steelCompendium/worktrees/gh332-gs83/draw-steel-elements`, local branch `gh332-r1a-wip` (never pushed), cut from `gh332-gs83` at `5eca7d82`. Commits on it:
  - `cdc116ed` instrumentation (env `GH332_*`; inert when `GH332_DIR` is unset)
  - `72dfda39` write-delay lever + `GH332_FIX=settle` fix candidate
  - `21c02527` plain-pane trial
  - `d3ea7f31` product PROTOTYPE, reverted by `bc52cdae`
  - Final head: `bc52cdae`, clean tree (its diff from `5eca7d82` touches only `visual-harness/obsidian-lifecycle.mjs`).
- **Reduced driver**: `GH332_DIR=<dir> GH332_LOOP=N GH332_MODES=rv,lp[,pane-rv,pane-lp]` makes the G-S83 scenario run only `gs83FormTrial` (or the pane trial) N times per mode in one Obsidian launch, and append one JSON record per trial to `<dir>/trials.jsonl`. About 7 s per green trial, about 15 s per stuck one.
- **Page-side recorder** (per trial): every `mousemove`/`mousedown`/`click` (time, x, y, target); a MutationObserver that logs when a tagged card root is removed from the document (`rm`); a rAF sampler that logs every change of card identity, `:hover`, card / popover / pencil rect, panel opacity, `elementFromPoint(p)`, tooltip count, modal. The rAF sampler forces a style/layout read each frame; the baseline numbers below were taken with it on.
- **At every throw** (`clickRevealed`), it records: a screenshot; `elementFromPoint(p)` and its ancestor chain; the `:hover` chain; `activeElement`; the pencil rect against `p`; the card id at start and now; `card.matches(':hover')`; the panel's computed `pointer-events` / `opacity` / `visibility` and rect; the popover rect and scroll; `.tooltip`s. Then: whether it hits 2 s later with no movement, and whether one move back onto the card and up again hovers and hits.
- Scripts:
  - `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/r1a-run.sh`
  - `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/r1a-sweep.sh`
  - `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/r1a-sweep-f.sh`
  - `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/r1a-plain.sh`
  - analyzer `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/r1a-analyze.py`
- Every run directory is `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/runs/<name>/`, holding `run.log`, `trials.jsonl`, `exit` and `stuck-t<trial>-c<call>.png`. Its settings are in `runs/<name>.env`.
- Load: 0.7-3 for most runs; 9.5-17.5 during sweep d (other agents' lifecycle runs), which held the pane, CPU and baseline runs.

## 1. Mechanism map (product side)

- **Reveal rule.** `styles-source.css:17207-17211` (at `5eca7d82`): `[data-dse-chrome]:hover .dse-chrome, [data-dse-chrome]:focus-within .dse-chrome { opacity:1; pointer-events:auto }`. The base rule `:17194-17195` is `opacity:0; pointer-events:none`. The Live Preview widget arm is `:17264` (`.cm-embed-block:hover … .dse-chrome`, which reveals while the pointer is over the CM widget).
- **Where the panel sits.** It is a DOM descendant of the card root (`[data-dse-element]`, appended by `mountChrome.ts`), positioned *outside* the card's box: `position:absolute; bottom:calc(100% + border)`, i.e. on top of whatever sits above the card. So `:hover` on the root covers the panel only while the panel itself is hit-testable, which it is only while the root is already `:hover`. That is the chicken-and-egg loop.
- **Measured in the stuck state** (popover, `form lp`):
  - the panel rect `720.2,311.6,80.5,26.2` lies entirely above the card's top edge (`337.8`);
  - `p` = `735,325` is inside the panel and above the card.
- **What is redrawn, measured (popover, both hosts, 20 idle trials).**

  | after | when | what happens |
  |---|---|---|
  | `+` | 414-418 ms (median 416) | The SAME root (`__gh332id` unchanged) is detached and re-inserted. Cause: the debounced write (`view.ts:27` `PERSIST_DEBOUNCE_MS = 400`, `:306`) makes Obsidian re-render the section; the code block processor `registerFrameworkElements.ts:124` claims the live view, and `adoptView.ts:118` moves the root into the new, still-detached section element, which Obsidian then inserts. |
  | Save | 15-32 ms (`rm`), 29-47 ms (new root drawn) | A NEW root: the card is rebuilt, not adopted. The pointer is on the form's Save button then, far away. |
  | Escape / Cancel | nothing | No redraw at all (the next `rm` is the outside click that closes the preview, about 2 s later). |

  - The popover rect, its scroll offset (0) and the card / pencil rects stay identical through all of it in every trial (`pop` `403.7,217.6,452,275` for `lp`; pencil `722.2,312.6,25.5,24.2`), so the popover does not move, resize or scroll.
  - In a plain Live Preview pane, the `+` *rebuilds* the card (new root at 412-429 ms); in the Reading pane it is adopted (same root, 412-432 ms).
- **Does anything keep the panel revealed across a redraw?**
  - For `:hover`, nothing.
  - `adoptView` restores *focus* (`captureFocus` / `restoreFocusWhenConnected`), which would keep the panel up through `:focus-within`, but after a mouse `+` the focus is not in the card. Measured `activeElement` at the stuck moment: `div.markdown-preview-view` (Reading host) or `div.cm-content` (Live Preview host). So `:focus-within` does not apply.

## 2. Timeline (idle, unfixed harness, default 250 ms)

Run `d-base10` (20 trials, 10 rv + 10 lp) plus `a01-smoke` (4). All times are from the `+` click.

| event | ms after `+` |
|---|---|
| `clickRevealed` starts (call 1) | 252-257 |
| pointer at the card's top edge + 10 px (`from`), then 120 ms sleep | about 260 |
| card root moved (adoption) | **414-418** |
| pointer leaves the card's box (step 4 of 8: y = top - 1.5) | about 500 (measured in the ps50 run: `from` + 240 ms) |
| pointer at `p` (`cr-onpanel`) | about 660 |
| press | **661-665** |

- **Where the pointer is when the card moves:** 7.1-7.2 px *inside* the card's top edge (steps 2-3 of 8), every idle trial.
- **Polls:** `clickRevealed` needs exactly **1 poll** in every green trial, all three calls (the first `elementFromPoint` already hits).
- **Margin:** the card may move up to about 85 ms late and the pointer is still on the card, which then re-hovers. Moving between about +85 and about +250 ms late gives stuck.
- **Under CDP CPU throttling** (`d-cpu4`, `d-cpu8`, 6 trials each, 0 failures), both the move (424-567 ms) and the pointer path slow down. In the worst trial the card moved at +567 ms with the pointer 1.1 px inside the card. So throttling spreads the timing toward the edge but drags the harness with it: it is not a discriminating lever.
- **Boxes.** Local `p` in every green trial: `form lp` `{x:735,y:325,w:25.5,h:24.15625}`, `form rv` `{x:735,y:298,…}` (pencil at `722.2,312.6` / `722.2,285.7`). The red's `p` was `{x:740,y:320}`, the same size but 5 px right and 5 px up. The local popover sits at the host link's left (`403.7`), so a runner font that sets "see [[gs83-src]] here" differently would shift it. Since `p` is re-read at the start of each `clickRevealed` and the popover never moved in any local trial, the red's box is most likely the runner's normal place, not a stale point. **Not verified:** needs a runner green box (r1b).

## 3. Fail on demand: levers, rates, state at failure

All runs are unfixed harness, popover trials 3 rv + 3 lp per setting unless stated otherwise.

| lever | setting | fails | message (call) |
|---|---|---|---|
| sleep after `+` (`GH332_PLUS_SLEEP`) | 0 | 6/6 | `timed out waiting for <mode>: the edit form opened` (call 1 hit at its 1st poll; the card moved 2-4 ms before the press; mousedown landed on `markdown-preview-sizer`; the preview turned into a source editor) |
| | 50 | 6/6 | `the pointer never hits` (after-plus, 36 polls) |
| | 100 | 6/6 | same |
| | 150 | 6/6 | same |
| | 200 | 0/6 | |
| | 250 (default) | 0/24 | (`a01-smoke` 4 + `d-base10` 20) |
| | 300 | 0/6 | |
| delay on the note's `vault.process` (`GH332_WRITE_DELAY`) | 0 | 0/6 | |
| | 50 | 0/6 | |
| | 100 | 6/6 | `never hits` (after-plus); card moved at +515-534 ms, pointer 1.8 px above the card |
| | 150 | 6/6, then **20/20** (`f-unfixed-wd150`) | `never hits` (after-plus); moved at +565, pointer 7.8 px above |
| | 200 | 6/6 | `never hits` (after-plus); moved at +616, pointer 10.8 px above |
| | 250 | 6/6 | `the edit form opened` timeout (the press variant) |
| | 350 | 0/6 | the form opens before the move |
| CDP `Emulation.setCPUThrottlingRate` | 4x | 0/6 | (move at 424-482 ms) |
| | 8x | 0/6 | (move at 437-567 ms) |
| plain note pane, Reading + Live Preview (`pane-rv`, `pane-lp`) | sleep 100 | 6/6 | `never hits` |
| | 250 | 0/6 | |

Not run: host CPU pressure (`taskset` + busy loops), window size, pointer start position, the X pointer on Xvfb. The write delay already moves the redraw within the pointer path with no other change, and pressure that slows the renderer slows the CDP-driven path with it (the CDP throttle shows that). r1b's runner data is the check on the natural lateness.

**State at failure** (the same in all 50+ "never hits" failures; example `runs/c-wd150`, trial 2, `lp`):
- the card id is the same at start and now (the root was moved, not replaced);
- `card.matches(':hover')` = false;
- panel `pointer-events:none`, `opacity:0`, `visibility:visible`, rect `720.2,311.6,80.5,26.2`, unchanged;
- the pencil rect equals the one `p` was read from (`722.2,312.6,25.5,24.2`, `p` = centre);
- `elementFromPoint(p)` = `DIV.markdown-preview-sizer` < `markdown-preview-view` < `markdown-embed-content` < `markdown-embed` < `popover.hover-popover` (Live Preview pane: `DIV.cm-line` < `cm-content`);
- the `:hover` chain ends at `markdown-preview-sizer`;
- popover rect and scroll (0) as at start;
- one `.tooltip` "Edit Counter" at `682.4,344.8,105.3,32.9`, *below* the pencil, left orphaned from the pre-move hover; it does not cover `p` (`y=325`);
- `activeElement` = the preview view / `cm-content`;
- 2 s later with no movement: still no hit (`after2sNoMove: false`);
- after one move back onto the card: `:hover` true and hit true.

What each hypothesis comes to:
- **H1: confirmed** as the cause of every reproduced "never hits", with the narrowing that the "redraw" is the `+` write's adoption (same element), not the Save rebuild.
- **H2: falsified.** The pencil is exactly at `p`, and popover and card never move.
- **H3: falsified.** The only overlay is Obsidian's orphaned tooltip, below the pencil; the hit at `p` is the preview body, because the panel is click-through.
- **H4: falsified.** The first move's target is `dse-chrome-anchor` (the card) in every trial.

Screenshots of the stuck state:
- popover: `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/runs/b-ps50/stuck-t2-c1.png` (`lp` host) and `.../runs/b-ps50/stuck-t1-c1.png` (`rv` host); also every `stuck-*.png` under `runs/b-ps50`, `b-ps100`, `b-ps150`, `c-wd100`, `c-wd150`, `c-wd200`, `f-unfixed-wd150`;
- panes: `.../runs/d-pane-ps100/stuck-t1-c1.png` (Reading pane), `.../runs/d-pane-ps100/stuck-t2-c1.png` (Live Preview pane).

What the screenshot shows: the preview with the counter at 6, no panel above the card, and the "Edit Counter" tooltip pointing at where the pencil was.

## 4. Harness or product: the facts

- **What a user sees.** Press `+`, move straight up onto the panel, and rest. About 400 ms after the last `+` / `-` press the panel disappears under the pointer, and the pencil is neither drawn nor clickable. Obsidian's "Edit Counter" tooltip may stay up, pointing at nothing.
  - It does not recover without pointer movement (still stuck 2 s later), and moving *within* the strip above the card does nothing.
  - Moving back onto the card brings the panel back at once, and the pencil is then clickable.
  - A click on the empty spot goes through: in a hover preview it turns the preview into a source editor (seen in the `ps0` / `wd250` variant: the card is gone and `elementFromPoint` reports `cm-line cm-active`); in a Live Preview pane it lands on the editor line above; in a Reading pane, on the preview body.
  - A human's + then pencil move (30-80 px, about 300-800 ms) often ends near that 400 ms mark, so this is user-reachable, not harness-only.
- **Where it happens.** Hover preview from a Reading host (`form rv`) and from a Live Preview host (`form lp`), equally (6/6 each at every failing setting). Plain note pane, Reading view (adoption) and Live Preview (rebuild), 3/3 each at a 100 ms sleep. `form lp` in the red was chance.
- **What the red is.** The scenario walks its pointer path while the card's own `+` write redraws it. The scenario exists to prove that a real click reaches the pencil and that the SC-595 click guard keeps preview and form open, not that the panel survives a redraw under a resting pointer. A user in this state moves back onto the card.
- **Product prototype (`d3ea7f31`, reverted by `bc52cdae`):**
  - change: `adoptView` reads `root.matches(':hover')` before the move; if true, it sets `data-dse-chrome-hold` on the root after the move, which a CSS arm adds to the reveal rule, and drops it on the next `mousemove` once the root is connected (10 s backstop);
  - result on the unfixed harness: preview `rv`/`lp` 4/4 green at `GH332_WRITE_DELAY=150` (`runs/e-proto-wd150`), 4/4 at sleep 0 (`runs/e-proto-ps0`), 4/4 at sleep 100; Reading pane 2/2 green at sleep 100;
  - not covered: the **Live Preview pane, still 2/2 stuck** (`runs/e-proto-ps100`), because there the card is rebuilt (new root), not adopted; a product fix would also need the hold in the rebuild path (the Live Preview state carry);
  - no jest test was written for it, and it is not a landing candidate as is.

## 5. Prescribed fix

**Harness (sufficient for #332; state-based, no longer sleep, no retry, hit test untouched).** Line numbers are at `5eca7d82`; the tested form is `GH332_FIX=settle` on the wip branch.

1. **`gs83FormTrial`, `visual-harness/obsidian-lifecycle.mjs:1677-1678`.** Read `viewRegistry.stats.claims` before the `+` click. Replace `await t.sleep(250)` with:

   ```js
   await t.waitFor(`(() => { const reg = app.plugins.plugins['draw-steel-elements'].viewRegistry; const e = (${K.E(SRC)})[0];
     return reg.stats.claims > ${claims0} && !reg.pendingWrites().some((x) => x.host.sourcePath === ${J(SRC)}) && !!e && !e.claiming && e.root.isConnected; })()`,
     `${mode}: the + was written and the preview moved the card into its redrawn section`, 8000);
   ```

   - What the wait is for: the `+` is written after the view's 400 ms persist debounce, and the preview then moves this card into its redrawn section. A card moved under a pointer resting on the panel is no longer `:hover`, and its panel is click-through until the pointer comes back onto the card.
   - Measured: the wait ends 2-77 ms after the move in all 50 fixed trials (`runs/c-fix-*`, `runs/f-fix-*`), never before it.
   - `claims` and `pendingWrites()` are existing registry APIs (`viewRegistry.ts:69`, `:93`); `claiming` is set between `claim()` and `finishClaim()` (`adoptView.ts:124`).
   - Why this is honest: a user who presses `+` and then goes for the pencil does it over a card that has finished its write, or moves back onto the card when the panel vanishes. The walk itself (onto the card's top edge, straight up, poll the real `elementFromPoint`, real press) is unchanged, so the scenario still proves that a real pointer reaches the control.
2. **`gs83FormTrial` `:1695` and `:1703`.** Before `K.click(K.SAVE)`, remember `(${K.ENTRY(SRC)}).root`. Before `:1703`, wait for `ENTRY.root !== thatRoot` with its pencil drawn ("Save writes the note and the card is rebuilt"). Today `:1703` accepts the OLD card if the rebuild is late, and call 2 would then walk onto a card about to be replaced. The Save rebuild locally lands 15-150 ms after the press, against about 410 ms before call 2 starts, so this exposure is small but real.
3. **Recommended, diagnostics only (`:1610`).** Make the throw say *which* call and *what* state: label each `clickRevealed` (`after-plus`, `after-save`, `after-escape`) and append `card.matches(':hover')`, whether the card root was moved or replaced since the walk began, and the `elementFromPoint(p)` class. The next red then names itself.

Optional product change, for the owner to rule on (would close the user-visible papercut): hold the chrome panel revealed across a move or rebuild of a hovered card, both in `adoptView` (prototype above) and in the Live Preview rebuild path. Pin it with:
- a jest test: a root that is `:hover` when adopted carries `data-dse-chrome-hold` after the move, and drops it on the first `mousemove` once connected;
- a lifecycle cell: the `GH332_PLUS_SLEEP=100` pane and preview trials, which must be green with no harness wait.

**Other callers and scenarios** (by reading, plus the measurements above):
- `gs83ModalTrial` (`:1765`, stamina `rv`/`lp` and Conditions `rv`/`lp`): no write precedes the walk, so no redraw. Not exposed.
- `G-S112` (`:9136`): `clickRevealed(PENCIL)` comes after an outside `t.edit` plus a fixed 1200 ms sleep. It is exposed only if that redraw is more than about 1.2 s late. Low; the same state wait (a fresh root, or the claim) would close it.
- `G-S87` and `G-S91`: share `gs83Kit` but never call `clickRevealed` (keyboard opener / a press on the bar's text inside the card). Not exposed.
- `G-S92`, `G-S96`, `G-S97`, `G-S99`, `G-S115` (other `gs83Kit` users): press the pencil with a scripted `.click()` or press `+` / `-` inside the card. No hover walk to the panel, so not exposed.

## 6. Lever for the GitHub proof

**`GH332_WRITE_DELAY=150`**, harness-only (probe branch). At trial start, page-side, it wraps `app.vault.process` so that a write to `Lifecycle/gs83-src.md` waits 150 ms first, and restores it in the trial's `finally`. It stands in for a slow write on a busy runner: the redraw comes later while input handling is untouched. It is the exact delay class that makes the stuck state.

| | local result |
|---|---|
| unfixed harness | **26/26 fail** (`c-wd150` 6/6, `f-unfixed-wd150` 20/20), all `the pointer never hits … (after-plus)` |
| with the fix (`GH332_FIX=settle`) | **0/26 fail** (`c-fix-wd150` 6/6 ok, `f-fix-wd150` 20/20 ok) |
| fix + 8x CDP CPU throttle | 0/6 fail (`f-fix-cpu8-wd150`); also fix at 0 ms 0/6 (`c-fix-wd0`) and at 350 ms 0/6 (`c-fix-wd350`) |
| fix at the 250 ms delay that gives the press variant | 0/6 fail (`f-fix-wd250`) |

- Window: 100-200 ms all give "never hits"; 250 gives the press variant; 50 and 350 pass. 150 sits in the middle, which leaves room for a runner's own lateness in either direction.
- For the GitHub proof, port the lever to the probe branch without the other instrumentation. It needs only the wrap (and its removal), gated by its own env var in `gs83FormTrial`.
- Plain runs on the wip branch: `npm run obsidian-lifecycle -- --only=G-S83` with no `GH332_*` ended `OBSIDIAN-LIFECYCLE done: 1/1 ok, 0 failed` (`runs/g-plain/run.log`); with `GH332_FIX=settle` only, also `1/1 ok, 0 failed` (`runs/g-plain-fix/run.log`). `--part=5/7` was not run.

## Evidence index (all under `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r1a-investigate/runs/`)

- `a01-smoke`: instrumented baseline, 4 trials.
- `b-ps{0,50,100,150,200,300}`: the plus-sleep sweep.
- `c-wd{0,50,100,150,200,250,350}`: the write-delay sweep. `c-fix-wd{0,150,350}`: the fix under the lever.
- `d-pane-ps100`, `d-pane-ps250`: the plain-pane trials. `d-cpu4`, `d-cpu8`: CPU throttling. `d-base10`: 20-trial idle baseline.
- `e-proto-wd150`, `e-proto-ps0`, `e-proto-ps100`: the product prototype on the unfixed harness.
- `f-unfixed-wd150` (20), `f-fix-wd150` (20), `f-fix-wd250`, `f-fix-cpu8-wd150`: the final lever numbers.
- `g-plain`, `g-plain-fix`: plain `--only=G-S83`.
- Per run: `run.log`, `trials.jsonl` (full per-trial event timeline), `exit`, `stuck-*.png`, and `../<run>.env`.
