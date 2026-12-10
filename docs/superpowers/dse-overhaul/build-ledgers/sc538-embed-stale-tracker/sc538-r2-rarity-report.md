# SC-538 r2: how rare is it? + validation of the plain-note Obsidian repro

## Executive summary
- **Probed:** dse `d689b719` (= `origin/develop`; the worktree was rebased from `88cb7db9`; `package.json`/lockfile unchanged), stock bundle `main.js 8e969de241ee`, **Obsidian 1.15.1** (r1 ran 1.15.0). No code, no commits.
- **Part A (no plugin at all, real CDP typing + Ctrl+Z): reproduces 100%.** Default steps 6/6 (A Reading 3/3, A Live Preview 3/3). Quick variant (undo before autosave) **also stale 6/6** (my expectation was wrong, see 1.2). External disk edit + restore 6/6. Control (end on a text the embed never showed) 0/6. Reopening A (switch away and back) clears it 100%.
- **Part B, B1 as specified (damage/heal, condition add/remove, turn mark/unmark by clicks inside the embed, default settings):** bytes revert exactly 27/27, but the card is **not stale 0/27 and the next click lands 27/27** (A Reading 18, A Live Preview 9). Adoption OFF: bytes never revert (DSE writes `current_stamina: 30` / `conditions: []` / `has_taken_turn: false`), so 0/18 stale.
- **B1 plus one ordinary step:** after those same click pairs in a Reading host, switching the host to Live Preview shows the pre-undo card **8/9 stale** and the click there is **refused 8/9**.
- **B2 (tracker note itself open in a Reading pane, clicks done there, session note elsewhere): stale 18/18, refused 18/18** (A Reading 9/9, A Live Preview 9/9). B pane in Live Preview: bytes do not revert, 0/18. **B3 (real typing then real Ctrl+Z in B's source): stale 6/6, refused 6/6.**
- **B4 (edit form, needs the experimental gate, not in the 7.0.0 release): stale 6/6, and the next click LANDS but writes the stale card's value over the reverted file 6/6** (malice 2 written onto a file that says 1): the SC-343 guard did not fire.
- **Rarity verdict: NOT rare, owner to confirm.** The literal B1 rows are clean, but the everyday "tracker note open beside the session note" (B2), "edit B's source then Undo" (B3) and "play in a Reading host, then Ctrl+E to Live Preview" rows are stale and refuse the click. It needs the note's bytes to be in DSE's own canonical YAML, which any note a DSE write has touched (and unquoted hand-written YAML) already is. Quoted hand-written YAML escapes until its first DSE write (B2 quoted fixture 0/6).
- Side findings for follow-up: see "Follow-ups" (the B4 silent wrong write; a `0/30` readout after "Reset encounter state").

## 1. Part A: plain notes, no DSE (vault with no community plugins; `plugin:false`, 0 DSE roots)
Files: `R2/plainB.md` = `Hello` (no trailing newline), `R2/plainA.md` = `![[plainB]]`. A in the main pane. B in a vertical split in Live Preview, focused, cursor to the end with a real Ctrl+End, ` world` typed with CDP `Input.insertText`, Ctrl+Z as CDP `Input.dispatchKeyEvent` (ctrl modifier, `z`) until the editor reads `Hello` (1 press each time). Autosave wait 3 s. Obsidian version string `1.15.1` (`ipcRenderer.sendSync('version')`; Electron 21.4.1, Chrome 106; `app.getVersion` is not a function; no `apiVersion` reachable from the console).

| variant | stale (A's embed != the file) | runs | notes |
|---|---|---|---|
| default, A Reading | **3/3** (+1 earlier smoke run) | `a1` | embed `Hello world`, file `Hello`, still `Hello world` 4 s later |
| default, A Live Preview | **3/3** | `a1` | same |
| quick (undo ~0.4 s after typing, before autosave), A Reading | **3/3** | `a2` (+3 in `a1`, same result) | no `modify` event, disk never left `Hello`; the embed already showed `Hello world` at 0.4 s |
| quick, A Live Preview | **3/3** | `a2` | same |
| external disk edit then restore (no B pane; models sync / git checkout), A Reading | **3/3** | `a2` | |
| external disk edit then restore, A Live Preview | **3/3** | `a3` | |
| control: B ends on `Hello there` (select all, type over) | **0/6** (A Reading 0/3, A Live Preview 0/3) | `a3` | the embed shows `Hello there` |
| reopen A (open another note in A's tab, then A again) | cleared 27/27 (+1 smoke) | all | the new embed reads the file |

### 1.1 What the repro needs
- No plugin, no autosave wait, no external edit: **embed B in A, show B in another pane, type in B, undo back to the exact original text; A's embed keeps the typed text.** A does not need a particular mode (Reading and Live Preview both).
- Disk edit and restore also does it, with no B pane.

### 1.2 Correction to the brief's expectation
- The brief expected NO bug for "type then Ctrl+Z before autosave". Measured: **still stale 6/6**. Obsidian updates a live embed from the editor's in-memory text while you type (the embed showed `Hello world` at 0.4 s with `modify` count 0), so the embed already holds the intermediate text; the undo returns the note to the text the embed first loaded and the `this.data` guard (r1 root cause) skips it. So the autosave step is unnecessary and the repro is shorter.

Screenshot (default case, step 5): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-r2-plain-undo-stale.png` (A, left: `plainB` embed shows `Hello world`; B, right: `Hello`).

## 2. Part B: rarity in DSE use
Fixture: tracker note `R2/r2trk.md` (4 heroes Alice/Bob/Cara/Dan, `max_stamina: 30`, `enemy_groups: []`, malice 1; one fence between `S-TOP` and `S-BOTTOM`); host `R2/r2host.md` = prose, `![[r2trk]]`, prose; 1440x1100 window. Obsidian 1.15.1, plugin `data.json` = `{}` (true defaults: `viewAdoption` ON, `experimental` OFF, tracker is not a deferred element) unless a row says otherwise. Every click is a real CDP mouse event (move, press, release at the element centre, occlusion checked); numbers are typed with `Input.insertText`. Each run starts with A closed and B rewritten on disk (so the embed is created on the fixture bytes). "Stale" compares the visible card (per hero: name, stamina, condition count, turn flag; round, malice, title) with the file parsed with `yaml`. "Refused" = the next real click (Dan's turn toggle in A's embed) did not change the file AND the Notice `Draw Steel Elements: a change to a block in r2trk was not saved — the block changed on disk first.` appeared. Raw rows: `sc538-r2-<tag>-*.json`.

**Fixture bytes matter.** The fixture is DSE's own canonical YAML (unquoted names, as `- name: Alice`). The first DSE write re-serializes the block (the harness's usual quoted `"Alice"` becomes `Alice`; run `b0`), and a revert can then never equal the first-loaded text. So the bug needs the embed to be created on text DSE would itself emit: any tracker that a DSE write has touched, and unquoted hand-written YAML. Quoted fixture, B2 Reading/Reading, 3 pairs x 2 reps: bytes revert 0/6, stale 0/6, refused 0/6 (`b2q-rr`).

### 2.1 Results (3 runs per cell; canonical fixture)
| flow | A mode / B pane | adoption | pair | byte-revert to the start bytes | stale | next click refused |
|---|---|---|---|---|---|---|
| **B1** clicks in A's embed | Reading | ON | damage 5 then heal 5 | 6/6 | **0/6** | **0/6** (6/6 landed, exact) |
| | Reading | ON | add condition then remove | 6/6 | 0/6 | 0/6 |
| | Reading | ON | turn mark then unmark | 6/6 | 0/6 | 0/6 |
| | Live Preview | ON | damage/heal, condition, turn | 9/9 | 0/9 | 0/9 |
| | Reading | OFF | damage/heal, condition, turn | **0/12** (3 of them are early condition runs that stopped after step 1; rerun 3/3 also 0) | 0/12 | 0/12 |
| | Live Preview | OFF | damage/heal, condition, turn | **0/9** | 0/9 | 0/9 |
| B1 + A switched Reading -> Live Preview after the pair (then a click in LP) | Reading, ON | ON | damage/heal 3, condition 3, turn 3 | 9/9 | **8/9 stale in LP** (dmg rep 0 was fresh) | **8/9 refused in LP** (`b1-on-reading-t3`) |
| B1 + A switched Live Preview -> Reading | Live Preview | ON | 3 pairs x 3 | 9/9 | 0/9 | click lands (toggle run `b1-on-lp`, before the click-at-other step existed) |
| **B2** same pairs in a 2nd pane | A Reading / B Reading | ON | dmg, cond, turn x 3 | 9/9 | **9/9** | **9/9** |
| | A Live Preview / B Reading | ON | x 9 | 9/9 | **9/9** | **9/9** |
| | A Reading / B Live Preview | ON | x 9 | **0/9** (the LP pane writes `current_stamina: 30` / `conditions: []` / `has_taken_turn: false`) | 0/9 | 0/9 |
| | A Live Preview / B Live Preview | ON | x 9 | 0/9 | 0/9 | 0/9 |
| **B3** real typing `x` after `Alice` in B's Source pane, 3 s autosave, real Ctrl+Z | A Reading | ON | type + undo | 3/3 | **3/3** (card `Alicex`, file `Alice`) | **3/3** |
| | A Live Preview | ON | type + undo | 3/3 | **3/3** | **3/3** |
| **B4** edit form (pencil, raw YAML box): malice 1 -> 2, Save; paste the original text back, Save | A Reading | ON, `experimental: true` + `authoringControls` pref ON | form edit + revert | 3/3 | **3/3** (card malice 2, file 1) | **0/3 refused, but 3/3 LANDED with the wrong state** |
| | A Live Preview | same | form edit + revert | 3/3 | **3/3** | **0/3 refused, 3/3 landed wrong** |

Notes on the B1 rows:
- With adoption ON (default) the clicked view updates in place and (inferred, not traced) DSE's own bookkeeping follows its own writes, so the card the user clicked stays right (and the file is right). The embed's own Obsidian component is stale under it (r1), which shows up the moment another surface redraws from it: the Live Preview widget after Ctrl+E, a second pane, a source edit.
- With adoption OFF each write redraws the card from the file, so the second step writes explicit defaults (`current_stamina: 30`, `has_taken_turn: false`, an empty `conditions` list) and never returns to the first-loaded bytes. (Also, with adoption OFF the open Conditions modal is closed by the redraw, so the probe skips "Done" when it is already gone.)
- B1 with `exact` check (`b1f-on-*`): the next click wrote exactly "file + Dan toggled" 18/18.

### 2.2 B5: other flows that write B back (A Reading, ON, clicks in the embed; 3 runs each; the "switched to LP" columns are from the same runs)
What exists in the tracker UI: stamina modal (Damage, Healing, Full Heal, Kill, Reset, temp stamina, recoveries), conditions add/remove/customize, portrait/turn toggle, per-actor action toggles, Malice stepper + log + quick add, "Advance round", chrome panel "Reset turns (this round)" and "Reset encounter state" (confirm), encounter title rename, enemy cell selection / captain / squad-pool edits (no enemies in this fixture).

| flow | byte-revert | card stale in A | click refused in A | after Ctrl+E to LP: stale / click refused |
|---|---|---|---|---|
| Malice +1 then -1 | 3/3 | 0/3 | 0/3 | 3/3 / 3/3 |
| Rename title to `Night`, then clear it | 3/3 | 0/3 | 0/3 | 3/3 / 3/3 |
| Damage 5 then **Full Heal** (stamina modal) | 3/3 | 0/3 | 0/3 | 3/3 / 3/3 |
| Mark a turn, then **Reset turns (this round)** | 3/3 | 0/3 | 0/3 | 2/3 / 2/3 |
| Toggle the Main action on then off | 0/3 (`actions` written) | 0/3 | 0/3 | 0/3 |
| Damage, then **Reset encounter state** | 0/3 (malice 1 -> 0) | flagged 3/3, see Follow-up 2 | 0/3 | 0/3 / 0/3 |
| **Advance round** (no undo exists) | n/a | 0/3 | 0/3 | 0/3 |

## 3. Rarity verdict
**NOT rare** (owner to confirm; here are the rows that decide it):
- **B1 as literally worded** (clicks inside the embed, default settings, then check the card and the next click): clean, **0/27 stale, 0/27 refused**. Adoption OFF cannot produce it at all (bytes never revert).
- But **three ordinary DM flows hit it**, all with default settings: (1) the tracker's own note open in a Reading pane next to the session note, play with clicks there: **18/18 stale, 18/18 refused** (B2); (2) edit B's source, Undo: **6/6, 6/6** (B3; and in plain Obsidian with no plugin 100%); (3) play in the host in Reading, then press Ctrl+E for Live Preview: **8/9 stale, 8/9 refused** (B1 + toggle; the same for Malice, title, Full Heal, Reset turns).
- B4 (not in the 7.0.0 release gate) is the worst row: stale **and** the next click silently writes the stale value over the reverted file (6/6).
- What keeps it from being universal: the note's bytes must be DSE's canonical YAML (quoted or otherwise non-canonical hand-written YAML escapes until its first DSE write, quoted fixture 0/6), and a Live Preview pane showing B itself does not revert the bytes (B2 with B in LP: 0/18).
- Obsidian-side: the plain-note repro is 100% and needs no plugin, no wait, no save. Whether Obsidian fixes it quickly is outside what this probe can say; until it does, the DSE-visible symptoms above stay.

## 4. Follow-ups
1. **B4 silent wrong write (not stale-embed specific, needs the owner's call).** After "edit form: change a value, Save, then paste the original back, Save" in an embedded card, the next ordinary click (Dan's turn toggle) is NOT refused and writes the stale card model (malice 2) into a file that says malice 1: `afterSum.malice` 2 vs file 1, 6/6 (`sc538-r2-b4-b4.json`, rows' `click.afterSum`). The SC-343 knownBody guard did not refuse it (mechanism not investigated; likely the Save path leaves the card's known body equal to the form's text). Experimental-gated (the pencil and `authoringControls` do not exist in the 7.0.0 release build), so a Backlog candidate, not a blocker.
2. **`0/30` stamina readout after "Reset encounter state"** in an embedded Reading card (adoption ON): all four hero cards read `0/30` in the live card while the file has no `current_stamina` (= full) and a fresh render in Live Preview reads `30/30` (`sc538-r2-b5c-b5c.json`, `raw` fields). The next click's write was exact, so the file was not damaged. Not checked in a non-embedded note, so I cannot say if it is embed-specific. Backlog candidate.
3. **Serialization differs between the adopted view and a redraw**: with adoption ON a heal back to full drops `current_stamina`; with adoption OFF, in an LP pane, or in a B Live Preview pane, the same click pair writes `current_stamina: 30`, `conditions: []`, `has_taken_turn: false`. This decides whether a revert is byte-exact (and so whether SC-538's trigger fires). Worth knowing if a workaround is ever built; nothing to fix by itself.
4. Obsidian drifted to 1.15.1 since r1 (1.15.0); the behavior is unchanged. `~/.config/obsidian` also holds 1.14.4; the harness uses the newest asar.

## 5. Method and deviations
- **Scratch harness:** `sc538-r2-mkharness.cjs.txt` builds a copy of the in-tree `visual-harness/obsidian-lifecycle.mjs` with (a) the two `../scripts/*.mjs` imports made absolute, (b) the demo-vault path overridable, (c) the plugin `data.json` taken from `S538_DATA` (default `{}`, whereas the in-tree harness writes `{ experimental: true }`), (d) `S538_NOPLUGIN=1` = a vault with an empty `community-plugins.json` and no enable step, (e) the probe blocks injected before `main()`. The tree was never edited (`git status` clean in dse; the superproject shows only the expected submodule pointer move from the rebase). Own Xvfb, OS-assigned CDP port (SC-551).
- **Bundle:** `git archive d689b719` built in scratch with the worktree's `node_modules` symlinked (`sc538-r2-bundles-summary.log`): `main.js 8e969de241ee`, `styles.css 93be34afd907`.
- **Deviations from the brief:**
  - The scenario files are named `R2/plain*`/`R2/r2*` (not `A.md`/`B.md`), to stay clear of the harness's own `Lifecycle/A.md`, `Lifecycle/B.md`.
  - B2 pairs ran with canonical YAML; the quoted fixture ran only for B2 Reading/Reading (2 reps).
  - B4 needs `experimental: true` plus the `authoringControls` pref ON (the pencil does not exist otherwise); the Part A/B1/B2/B3/B5 runs use `data.json` `{}`.
  - Part A "variant 3" is stale, contrary to the brief's expectation (1.2).
  - The "external disk edit" variant runs without a B pane.
  - The probe was iterated while running: `b0`/`b1` are earlier probe revisions (quoted fixture; no `exact` check; no toggle). Rows in the table come from: B1 ON `b1-on-reading` + `b1f-on-reading`, `b1f-on-lp`; B1 OFF `b1-off-*`; toggle `b1-on-reading-t3`, `b1-on-lp`; B2 `b2-rr/rl/lr/ll`; B3 `b3`; B4 `b4`; B5 `b5a`, `b5b`, `b5c`. The earlier-revision runs lack the `exact` field (only the later `b1f-*`, `b2-*`, `b3`, `b4`, `b5*` have it), they differ from the final script only in the order of the toggle step and a tolerance for a missing "Done" button.
  - One infrastructure miss: `b2-rl` cond #2 step 2 threw `Cannot read properties of null (reading 'hit')` (a transient missing element); it is counted as run, with bytes/stale/refused measured from the file state as it was (0/3 stale either way since that cell never reverts bytes).
  - One run (`b1-on-reading-t3` dmg rep 0) was fresh in LP; I did not chase why (8/9, not 9/9).
- **Tracker hygiene:** two early exploration failures (`x1`, selector not clickable) left their temp dirs `/tmp/dse-obsidian-lifecycle-68beW0` and `/tmp/dse-obsidian-lifecycle-t6HKqf` (kept by the harness for FAIL screenshots; not removed by me). No process of mine is running.

## 6. Evidence (all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc538-embed-stale-tracker/`, prefix `sc538-r2-`)
- Screenshot: `sc538-r2-plain-undo-stale.png`.
- Part A rows: `sc538-r2-a1-a1.json` (default Reading/LP, quick Reading), `sc538-r2-a2-a2.json` (quick Reading/LP, disk Reading), `sc538-r2-a3-a3.json` (disk LP, controls), `sc538-r2-a0-a0.json` (smoke); logs `sc538-r2-run-a0..a3.log`.
- Part B rows: `sc538-r2-b1f-on-reading-*.json`, `sc538-r2-b1f-on-lp-*.json`, `sc538-r2-b1-on-reading-*.json`, `sc538-r2-b1-on-reading-t3-*.json` (toggle), `sc538-r2-b1-on-lp-*.json`, `sc538-r2-b1-off-reading-*.json`, `sc538-r2-b1-off-reading-cond-*.json`, `sc538-r2-b1-off-lp-*.json`, `sc538-r2-b2-rr/rl/lr/ll-*.json`, `sc538-r2-b2q-rr-*.json`, `sc538-r2-b3-b3.json`, `sc538-r2-b4-b4.json`, `sc538-r2-b5a/b5b/b5c-*.json`; every row carries `steps` (landed, error, notices; `diskAfter` for rep 0), `diff` (lines only in the start / only at the end), `cardA`, `disk`, `click`, `toggle`.
- Early/smoke: `sc538-r2-b0-b0.json` (quoted fixture, shows the normalization), `sc538-r2-b1-b1.json`, `sc538-r2-b1-on-reading-t-*.json`, `sc538-r2-b1-on-reading-t2-*.json` (toggle ordering iterations), `sc538-r2-b4t-b4t.json`, `sc538-r2-x1-explore.json`, `sc538-r2-x2-explore2.json` (DOM exploration: selectors, modal HTML, chrome items, edit form is a raw YAML box).
- Logs: `sc538-r2-run-<tag>.log` for every run above (each ends `rc=0`, `done: 1/1 ok` except the two exploration FAILs that are not kept as logs).
- Scripts: `sc538-r2-probe-a.mjs.txt`, `sc538-r2-probe-b.mjs.txt`, `sc538-r2-probe-x.mjs.txt`, `sc538-r2-mkharness.cjs.txt`, `sc538-r2-run.sh.txt`, `sc538-r2-mkbundle.sh.txt`, `sc538-r2-bundles-summary.log`.
- Scratch (not kept elsewhere): `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/be71a0a9-199f-4e14-967b-191935312b05/scratchpad/sc538-r2-w7k3/`.
