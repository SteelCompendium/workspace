# gh249 r1 probe: options menu across a redraw (develop `b16117e2`, real Obsidian 1.14.4, headless)

## Executive summary
1. Bug reproduced, Reading + Live Preview (LP), outside edit of the block: menu stays open; Reset says "reset" AND the dropped-write "not saved" Notice, note unchanged (3/3 each). Reset argument: only the "not saved" Notice.
2. **LP own save with menu open: Reset and Reset argument both WORK today** (3/3 each), although the card was replaced and the menu stayed open.
3. So "close on any unload" or "no-op once unloaded" breaks (2). `m.hide()` on unload closes the menu on the LP own save too (6/6).
4. Pinned sidebar refresh in place: menu stays open, both items work on the new model (3/3 each).
5. **New: sidebar, block vanishes (anchor lost), menu open: Reset shows ONLY the "reset" Notice and writes nothing (3/3).** hide() on unload closes it.
6. `m.hide()` in unload: no throw, no console error, moves no focus; SC-656 hand-off unaffected.
7. Signal: an unconsumed claim ticket on the registry entry separated every measured LP own-save from outside unload; `ownSaveCarried` does not (false when focus is outside).

Base unchanged: `b16117e2c10d50a4079be01f7780d7c247e39caa` (= origin/develop). No commits. Plugin and worktree `git status` clean.

## Matrix (measured; every cell 3 runs, all 3 identical unless stated)
Note: `two-blocks.md`, first block; Patience 3 -> 1 first. Change 1 = outside `initial_interest: 3 -> 2`; 2 = prose "ABOVE" edited outside; 3 = card's own save landing with the menu open (0 writes at the moment the menu opened); 4 = item chosen right after the outside edit (4r = real wdio click, 4s = `vault.process` then a scripted `item.click()` in the same page task). (a) = Reset negotiation, (b) = Reset argument (Coin chip pressed first).
Notices: R = "Negotiation reset to initial state"; D = "Draw Steel Elements: a change to a block in two-blocks was not saved — the block changed on disk first."
Block = note's block 1.5 s after the choice: int/pat = effective interest/patience, arg = motivationsUsed. The second block was untouched in every run; no page errors in any run.

| Surface / change | Old root gone / view replaced | Menu open after redraw | (a) Notices | (a) block; card | (b) Notices | (b) block; card | Focus after choice |
|---|---|---|---|---|---|---|---|
| Reading 1 | yes / yes | yes | R + D | int 2 (outside kept), pat 1: **reset did not land**; card pat 1 int 2 | D | arg [Coin] **not cleared**; chip still pressed | preview-view div (not in card) |
| Reading 2 | no / no | yes (no redraw) | R | int 3 pat 3: landed; prose kept | none | arg [] landed, pat 1 kept | preview-view div |
| Reading 3 | no / no (own write adopted) | yes | R | landed (pat 3) | none | landed | preview-view div |
| Reading 4r (old card already gone at click) | yes / yes | click reached it | R + D | **not landed**; outside kept | D | **not cleared** | preview-view div |
| Reading 4s (old card still loaded at click) | no at click, yes 15-113 ms later | n/a | R + D | **not landed**; outside kept | D | **not cleared** | preview-view div |
| LP 1 | yes / yes | yes | R + D | **not landed**; card pat 1 int 2 | D | **not cleared** | `.cm-content` |
| LP 2 | no / no | yes (no redraw) | R | landed; prose kept | none | landed | `.cm-content` |
| **LP 3** | **yes / yes** | **yes** | **R** | **landed (pat 3, int 3); new card shows it** | **none** | **landed: arg [], pat 1 kept; new card chip unpressed** | `.cm-content` |
| Sidebar 1 | no / same view, card body rebuilt in place | yes | R | landed: pat 3, int 2 (outside kept) | none | landed: arg [], int 2 kept | `body` |
| Sidebar 2 | no / no | yes | R | landed; prose kept | none | landed | `body` |
| Sidebar 3 | no / no (self-echo) | yes | R | landed | none | landed | `body` |

Focus in these cells is with a mouse-opened menu (focus was never in the card). Keyboard-opened: see below.
Timing: vault modify -> old card gone: Reading 15-113 ms, LP 51-101 ms. A real wdio click landed 120-313 ms after modify, so in 4r the old view was already released. The "up to ~700 ms" window was not observed here.

## What a released Reading/LP host does with a write (read + measured)
`ReadingModeBlockHost.replaceSource` (ReadingModeBlockHost.ts:1348-1495) does not check for release. It places by pin / last known body: body still on disk -> writes (LP 3); body changed -> drop + D Notice (Reading/LP 1, 4). `persist()` then resolves false. Sidebar host after anchor loss: `canPersist` false -> `persist()` returns false silently (SidebarBlockHost.ts:321-323; view.ts `persist()`).

## `m.hide()` from the unload callback (temporary patch, reverted)
Patch: keep the Menu on the view, call `hide()` first thing in the negotiation unload callback. Compared with the same build logging only. Each row 3/3. Diff: `gh249-r1-temp-view-patch.diff`.

| Surface / change / opener | Develop | With hide() |
|---|---|---|
| Reading 1, Enter on button | menu stays; focus handed to new card's button | menu gone; focus at unload already `body`; ends on new card's button (ring) |
| Reading 1, mouse | menu stays | menu gone; focus stays on preview-view div |
| Reading 3, either | no unload; menu stays | same (no unload) |
| LP 1, Enter | menu stays; focus on new card's button | menu gone; at unload focus on OLD button before and after hide(); then `body`; ends on new card's button |
| LP 1, mouse | menu stays | menu gone; focus stays `.cm-content` |
| **LP 3, either** | menu stays, works | **menu gone on the card's own save** (6/6); Enter case ends on new card's button |
| Menu already closed with Escape, then unload | - | hide() again: no throw, no error (Reading + LP) |
| Sidebar, anchor lost, mouse | menu stays over the degrade card; Reset: R only, no write | menu gone; no error |

- `hide()` never changed `document.activeElement` (same element before and after).
- Keyboard Reset (ArrowDown, Enter) from the still-open menu on develop: change 1 gives R + D (both views); change 3 gives R only; focus ends on the new card's button (ring) in all.
- Escape on a menu left open across an LP redraw moves focus from the new button to `.cm-content`. Baseline with no redraw does the same in LP (3/3); Reading keeps the button (3/3). So it is not caused by the redraw.

## Signal at unload: own-save redraw vs outside redraw (candidates, not implemented)
Measured values at the start of the negotiation unload callback (view.ts:93), 3/3 per scenario.

| Scenario (unload) | fresh tickets (body == lastKnownBody) | `MarkdownView.data` contains lastKnownBody | `ownSaveCarried` | lastWriteLineStart | hasPendingWrite |
|---|---|---|---|---|---|
| LP own save, focus in card (Enter opener) | 1 | yes | **true** | 4 | false |
| LP own save, focus outside (mouse / blurred) | 1 | yes | false | 4 | false |
| LP writing card = second block | 1 (that view only unloads) | yes | false | 24 | false |
| LP outside edit (also: after an own save) | 0 | no | false | null | false |
| Reading outside edit | 0 | no | false | null | false |
| Reading outside edit after an own (adopted) save | 0 | no | false | **4** | false |
| Either view, own save pending + outside edit | 0 | no | false | null | **true** |
| Leaf closed | 0 | no markdown view left | false | null | false |

1. **Claim ticket** (`host.entry.tickets`): viewRegistry.ts:35 (field), :144-151 (`noteWrite`), ReadingModeBlockHost.ts:545 (`private entry`), :633 (`attachEntry`), :1403 (noted before `vault.process`), :1487 (dropped when the write changed nothing). `beforeRelease` / release reason do not reach the view; `entry` is private, so the fix would need an accessor. Caveat (inferred, not measured): a ticket lives up to `CLAIM_WINDOW_MS` = 3000 ms (viewRegistry.ts:22) and is only pruned on the next write, so age must be filtered; a write whose redraw never comes would leave one behind.
2. **Note text vs `host.lastKnownBody`** (ReadingModeBlockHost.ts:810): use `MarkdownView.data`; `editor.getValue()` is still the OLD text at release in LP (measured: the opposite answer). Caveats (inferred): identical twin blocks, callout-prefixed blocks and CRLF would defeat a plain `includes`.
3. `ownSaveCarried(root)` (livePreviewFocusCarry.ts:47, set :72): only armed with focus inside the root. Not sufficient: mouse-opened menu reads false on an own save.
4. Not separators: `lastWriteLineStart` (:819, non-null after any earlier adopted save), `atChange` (null whenever focus is outside; set for both kinds when inside), `releasedBy` (`render-child-unload` for both).
5. Sidebar: the only unload measured is anchor loss (`SidebarPanel.handleAnchorLost`, SidebarPanel.ts:397); a normal refresh goes through `update()` with a new model and needs nothing.

Facts bearing on D1/D2 (inference): the only unload where the menu's items still work is the LP own save. A release-independent guard (show R only when `persist()` resolves true) would cover 4s and the sidebar-vanish case, which hide-on-unload-if-outside also covers for the vanish but not for the instant before unload.

## Not verified
Popout windows; identical twin blocks; callouts, embeds, hover previews, canvas; LP Source mode; native OS menus (macOS setting) and whether `hide()` behaves the same there; mobile / touch; CRLF; keyboard-opened menu in the sidebar; the timing window on a slow machine or large note; no gates run (measurement only: no tsc, lint, jest, lifecycle, full e2e).

Harness notes: the 12 failures in the matrix run and 6 in the hide run are the driver's note-integrity invariant firing on the deliberate prose edit (data was recorded first). Load average 2-6 during runs.

Drive-by fixes: none.
Follow-ups: the sidebar anchor-lost false "reset" Notice (item 5) is the same defect class and not named in the issue.

## Artifacts (`/tmp/claude-1000/s/281410877227/scratchpad/gh249-r1-probe-k7m2/`)
- `gh249-r1-matrix.jsonl`, `gh249-r1-matrix-run1.log`, `gh249-r1-probe.e2e.ts`
- `gh249-r1-hide.jsonl`, `gh249-r1-hide-summary.txt`, `gh249-r1-hide-run1.log`, `gh249-r1-hide.e2e.ts`, `gh249-r1-temp-view-patch.diff`
- `gh249-r1-escape.jsonl`, `gh249-r1-escape.e2e.ts`
