# SC-738 r1 — Reviewer A — PR #300 (open a statblock from the initiative tracker, GH #78)

**Executive summary**

- **#300 VERDICT: MERGE (notes)**. Head `7087d45426c06daba8c72ddfeff19493162565a9`, base develop `bd07269a`. No BLOCKER, no HIGH, no MEDIUM.
- Gates on the PR alone: tsc clean, lint clean, lint:review **0 errors / 41 warnings** (none in PR files), 101 related jest suites **3704 passed / 3 skipped / 0 failed**, `npm run shots` rc 0 (656 PNGs, every in-run gate OK), **freeze 280/280**, e2e INIT-SB01..04 4/4, `--element=initiative` **129/129**, `--element=minion-pool` **43/43**, CENSUS-01..19,42 **20/20**. The manifest declares 564 pairs (560 + 4 new), and the PR's spec drives all 4 new pairs.
- Non-vacuity: on develop source, 20 of the PR's tests FAIL (15 of the 18 new statblock-link tests, 4 census tests, 1 stamina-state test) and all pass on the PR. The 3 that pass on both are negative guards ("no link"/"byte-identical"), which is acceptable.
- Writes to user notes: none. A link click, the windows' Open statblock and a read-only host all write nothing (PR tests plus my probe). After damage, Advance round and a selection, the serialized block keeps the `statblock:` strings and has no new keys.
- Existing tracker behaviour: no regression found. The view.ts "+168 −71" is mostly re-indentation. `git diff -w` shows 129 changed lines in view.ts, and the only logic changes are the link builder, a one-shot focus-skip flag in `openModal`, and an extra optional argument to the two Stamina windows.
- LOW-1: a focus-skip flag can leak. Confirmed in jsdom. It is reachable only if a row link is activated while a Stamina window is open. Follow-up.
- LOW-2: the book icon prints on paper/PDF. Confirmed in Chromium and in the realprint shot. The add-condition "+" already does the same (it is visible in the frozen print shot). Freeze does not cover it. Follow-up.
- LOW-3: the hit target is about 16 px tall, under WCAG 2.5.8's 24 px. The PR says so itself. INFO: a feature in a patch release.
- **Safe to ship in 7.0.2:** yes. The change is additive, writes nothing, and appears only where a `statblock:` string already resolves to a note. Its CSS moves no frozen byte.

## What was checked against what

Issue #78 asks for a clickable link to a string `statblock:` for a hero or creature, and ideally a way to quick-reference it from the creature's modal. The PR delivers both:
- a book icon button after the name (hero row, creature detail row, refused row);
- an "Open statblock" button in StaminaEditModal and MinionStaminaPoolModal.

Every claim in the PR body was checked:

| Claim | Evidence |
|---|---|
| Nothing new is written; side-table WeakMap, rebuilt every parse | `model.ts` `setStatblockFile`/`statblockFileOf`; resolveRefs sets/clears per entry. Probe P1: writes after damage / Advance round / select contain only `current_stamina`, `round`, `selectedInstanceKey`; statblock strings intact |
| Deleted note → Notice, nothing opened/created; window stays open with typed input | PR tests (fail on develop, pass on PR); `getAbstractFileByPath` re-lookup at click time + `getLeaf().openFile` (never `openLinkText`) |
| Rename follows the file | TFile kept, `file.path` read at click; PR test renames Bandit → opens `Bestiary/Bandit.md` |
| Works on Canvas (read-only host) | PR test `canPersist:false` → 3 links, opens, no writes; census test both hosts |
| Refused rows keep the link | PR test + refused-companion shot shows the icon |
| Modifier chords: plain=tab, Mod/middle=tab, Mod+Alt=split, Mod+Alt+Shift=window | `getLeaf(Keymap.isModEvent(evt) \|\| 'tab')`; PR test asserts each; auxclick button 1 only (right click ignored) |
| Window "Open statblock" closes like Escape, no focus hand-back | PR test; e2e INIT-SB03/SB04 in real Obsidian 1.14.4 |
| Wikilink / plain file-name refs | Probe P3: `"[[Wolf]]"` and `Bandit` both get links and open the right note |
| Two creatures in one group with different statblocks | Probe P4: each detail row opens its own note (no cross-talk) |

Links survive Reset encounter, because `rebuildFromWrittenReset` re-runs `resolveInitiativeRefs` on fresh entries. They also survive Advance round and selection (probe P1), since those use the same model objects.

## Findings

### LOW-1: a one-shot focus-skip flag can be armed by a row link while a window is open
- **Where:** `src/elements/initiative/view.ts`, in `statblockLinkOf`: `if (this.activeModal) this.leftForStatblock = true;`. The flag is consumed in `openModal`'s wrapped `onClose` (the `leftForStatblock` read, around view.ts:411).
- **What goes wrong:** `statblockLinkOf().open` cannot tell a click on the WINDOW's button from a click on the ROW's link. A row link activated while any tracker window is open therefore sets the flag. The window stays open, because a row link does not close it. When the user later closes that window (Escape, Cancel, Apply), focus is NOT handed back to the tracker row and falls to `<body>`. That is the SC-603 regression this code exists to prevent.
- **Measured in jsdom:**
  - Probe P2 (open the hero's Stamina window, `.click()` the row link, Escape) leaves `document.activeElement` = `<body>`.
  - Control P2b (same steps without the link click) leaves focus on the opener.
- **Reachability:** only if the row link can be activated with a modal up. Obsidian's modal backdrop blocks pointer clicks. A Tab out of the modal into the note, if Obsidian allows it, would reach it. The impact is a lost focus position, never data.
- **Fix:** arm the flag only on the window path. For example, `buildStatblockLink`'s `follow` could pass a `fromWindow` marker, or `StatblockLink.open(evt, { fromWindow: true })` could be the only caller that sets `leftForStatblock`. Alternatively, check `this.activeModal.containerEl.contains(evt.target as Node)`.
- **Status:** follow-up, does not block.

### LOW-2: the statblock icon prints on paper / PDF export
- **Where:** `styles-source.css`, in the new `.dse-init__statblock { display: inline-flex; … }`. It sits inside the `[data-dse-element="initiative"] .dse-init { … }` nesting block, at specificity (0,3,0).
- **What goes wrong:** the print hide lists are `@media print { .dse-btn { display:none } }` at (0,1,0) and `[data-dse-print="on"] .dse-btn` at (0,2,0). Both lose to the new rule. The stylesheet's own comment above that list warns about exactly this precondition.
- **Measured:**
  - Chromium probe (`a-print-probe.cjs` on the built `styles.css`): the statblock button is `inline-flex 16x16` on screen, in the print twin and under real `@media print`. The stamina button next to it is `none` in both print modes.
  - The PR's own `initiative-refused-companion--steel-realprint.png` shows the boxed book icon next to "Wolf".
- **Why freeze stays 280/280:** no frozen print fixture has a resolvable `statblock:`. Only the unfrozen `not-set*`, `refused-*` and `rival-squad` fixtures use the `statblocks` mode.
- **Precedent:** the add-condition "+" (`.dse-cond--add`, also `display:flex` at (0,3,0)) already prints. It is visible in the frozen `initiative--steel-print.png`. So this is consistent with today's tracker, not new breakage.
- **Fix (follow-up):** add `[data-dse-element="initiative"] .dse-init .dse-init__statblock` to a print hide at (0,3,0)+. Do the same for `.dse-cond--add` in the same ticket, in both the `@media print` block and the `[data-dse-print="on"]` twin. That moves frozen print bytes only for `.dse-cond--add`, so it is a sanctioned rebaseline ticket of its own.

### LOW-3: touch/pointer target below 24 px tall
- **Where:** `styles-source.css`, in `button.dse-init__statblock::after`.
- **What goes wrong:** the hit target is about 16 px tall and about 27 px wide. The tracker's other glyphs use a ≥44 px (`--dse-touch-min`) overlay. The PR comments that it deliberately avoids overlapping the conditions row below. On a phone this is a small tap target, under the WCAG 2.5.8 24 px minimum.
- **Fix (follow-up, design call):** a taller target that reaches upward only (the name line has no control above it), or `min-height: 24px` on the button.

### INFO
- **Feature in a patch release.** The owner already ruled that it is judged on risk. Every user with a resolving `statblock:` sees a new icon after updating, with no setting to hide it. That seems acceptable.
- **Plain click opens a new tab, unlike an Obsidian link.** The PR flags this as a choice for the maintainer, the docs state it, and it is a one-line change.
- **Unapplied input is dropped by "Open statblock".** The PR flags this as a choice, and the docs state it.
- **Docs (`docs/initiative-tracker.md`).** All new statements match the measured behaviour, and the anchors (`#open-a-statblock`, `#3-monsters-…`) resolve. The `++ctrl++` keys syntax has precedent in other docs. One gap: "What works" says printing works, and does not mention the icon on paper (see LOW-2).
- **Test mock (`test/mocks/obsidian-core.ts`).** It adds `FakeWorkspace.getLeaf().openFile`, which records calls. The 101 related suites are unaffected. The full jest run is the merge worker's.
- **Relaxed assertions in `initiative-stamina-state.test.ts`.** Four refused-row "no control" assertions now exempt `.dse-init__statblock`. The exemption is narrow (by class), and one test pins the link as the row's ONLY control, so this is acceptable.
- **e2e registration.**
  - Manifest rows: `init.statblock` (click: SB01, press:Enter: SB02), `sedit.statblock` (click: SB03) and `pool.statblock` (click: SB04).
  - The jsdom census (`e2eCensus.test.ts`) mounts the new fixture with its notes on both hosts, and the real-Obsidian census passes.
  - The partial runs report 564 manifest pairs (baseline 560 + 4), and SB01..04 drive all 4 new pairs. So a full run's `coverage: Y/Y` should read **564/564**: update the expected e2e line in dse-verify CURRENT after the merge.
- **Obsidian guidelines.**
  - No `innerHTML`; uses `createEl`/kit `iconButton`.
  - `auxclick` listeners go through `owner.registerDomEvent` / `modal.lifecycle.registerDomEvent`.
  - No bare `document`/`window` in the new code. Mobile- and popout-safe: `workspace.getLeaf(paneType).openFile(file, { active: true })`, the public API.
  - Sentence-case text ("Open statblock"), and an aria-label on the icon button ("Open statblock: Wolf").
  - Keyboard: Enter works (e2e SB02).
  - The CSS uses `--dse-fg-muted`/`--dse-fg`/`--dse-pad` tokens and is scoped under the initiative nesting block. `.dse-sedit__statblock` is global, like the other `.dse-sedit__*` modal rules (modals mount in `document.body`).
  - No existing selector moved: `.dse-init__statblock` was only appended to one selector list.
- **Textual merge with the other 9 PRs:** legacy `git merge-tree` reports 0 conflict hunks for #300 paired with each of #301–#309. #308 also edits `model.ts` and `docs/initiative-tracker.md`, in different hunks.

## Non-vacuity probe

I applied the PR's `test/` and `e2e/` trees onto `origin/develop` source and ran the 3 touched suites (log `a-nv-dev.log`). Result: **20 failed / 167 passed** on develop, all green on the PR.

The three tests that pass on both are inherently negative:
- "no link for an entry without a statblock / inline map / empty-block ref";
- "block written byte for byte";
- "hero without a statblock has no Open statblock".

Each would turn red if a link or a write appeared where none belongs, so they are not vacuous guards.

## Patch-release safety

Yes. The change is additive and writes nothing (no change to parse, serialize or persist paths beyond one side-table write in resolveRefs). It shows only for entries whose `statblock:` string already resolved, and its CSS moves no frozen byte. Its own e2e passes in a real Obsidian, and the existing initiative (129) and minion-pool (43) e2e suites stay green. The residual risks (LOW-1..3) are cosmetic or focus-position only.

Drive-by fixes: none.

Follow-ups:
1. LOW-1: arm `leftForStatblock` only from the window button path (view.ts `statblockLinkOf`).
2. LOW-2: hide `.dse-init__statblock` (and `.dse-cond--add`) on both print surfaces. This needs a sanctioned print rebaseline for `.dse-cond--add`.
3. LOW-3: give the statblock link a ≥24 px tall hit target.
4. Bookkeeping: after the merge, the dse-verify CURRENT e2e coverage line should read 564/564 (+4 pairs), and the e2e count rises by 4.

## Evidence (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-r1-A/`)

- **tsc / lint / lint:review:** `a-pr-tsc.log`, `a-pr-lint.log`, `a-pr-lintrev.log` (rc files alongside).
- **Jest:** `a-pr-jest.log` (101 suites, list `a-suites2.txt`); `a-nv-dev.log` (non-vacuity run on develop).
- **Probes:** `a-probe.log`, `a-probe2.log`, from `a-zz-sc738-probe.test.ts.txt`, the throwaway test that was removed from the tree.
- **Print:** `a-print-probe.cjs` + `a-print-probe.log`; `a-ev-refused-companion-realprint.png`; `a-ev-rival-squad-dark.png`.
- **Shots / freeze:** `a-pr-shots.log` (rc 0, 656 PNGs); `a-pr-freeze.log` (freeze OK 280/280).
- **e2e:** `a-e2e-sb.log` (4/4), `a-e2e-init.log` (129/129), `a-e2e-pool.log` (43/43), `a-e2e-census.log` (20/20).
- **Build hashes of the PR alone** (not the release build): `main.js` `5814db090d86d03c4004f569466cbcc30c5681da860558a2e223cbf2f79d44f1`, `styles.css` `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536`.
- The scratch worktree was removed. The shared dse clone's worktree list and status are untouched by this review.
