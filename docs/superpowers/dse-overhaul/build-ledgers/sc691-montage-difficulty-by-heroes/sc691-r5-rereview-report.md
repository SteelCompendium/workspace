# SC-691 R5 scoped re-review: the R4 delta at `c4e67a05` (on `48b4c2c5`)

- **VERDICT: LAND.**
- Status of each finding: **MEDIUM-1 FIXED** · **LOW-1 FIXED** · **LOW-2 FIXED** · **LOW-3 FIXED** · **INFO-6a FIXED** · **INFO-6b FIXED** · **INFO-7 FIXED**.
- New findings: BLOCKER 0 · HIGH 0 · MEDIUM 0 · LOW 0 · INFO 3 (all optional; two are behaviour that predates this ticket and is the same on base, one is a wording nit).
- My gates at `c4e67a05`:
  - tsc (incl. `-p e2e`) rc 0, clean. Lint rc 0.
  - Jest: `Tests: 1 skipped, 15171 passed, 15172 total`, which matches the implementer.
  - Docs: `mkdocs build --strict` rc 0, 0 WARNING lines. Docs jest 26/26.
  - e2e `--element=montage` in the worktree: `153/153 ok, 0 failed`. MONT-S08..S21 alone in the scratch copy: 14/14.
- Not re-run: full e2e, lifecycle, shots, freeze, parity. The implementer's full e2e line (`965/984 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs`, under the lock) is on `c4e67a05` itself, and nothing has been committed after it. The delta has no CSS change, so shots, freeze and parity are not affected.
- Mutations, run in a scratch `git archive` copy of `c4e67a05`:
  - M8, M11, M14 and the focus mutation MF all go red now.
  - My added controls also go red: the check rule without truncation, the `aria-describedby` removed, a fixed hint id, the kit ignoring the hook, and the kit without its `contains` guard.
  - Survivors: none.
- Range-diff: the 3 code and test commits are `=`. The old docs commit now carries the plugin CHANGELOG bullet only, and its text is byte-identical to `7d49e5aa`'s (only its place in the file moved). Out-of-scope work did not creep in: SC-719, SC-723, SC-724, SC-725, SC-726 and INFO-4 are untouched.
- Worktree is as found: plugin `git status --short` is empty at `c4e67a05`; the superproject shows ` M draw-steel-elements` (the unstaged pointer) at `ab81ddeb`; `demo-vault/DS Compendium` and `demo-vault/Harness` are in place.

---

## Ruled fixes, checked

### MEDIUM-1: initial focus (FIXED)

**The kit hook.** `src/framework/kit/managedModal.ts:183-191`. The default `initialFocus()` returns the same `FOCUSABLE` query the window used before. `open()` focuses the hook's answer only when it is an element inside `contentEl`; otherwise it falls back to that same query. For every window that does not override the hook, the behaviour is therefore identical. Only `MontageSetLimitsModal` overrides it (`grep initialFocus src`: the kit and `ConfigModals.ts:295`), and no Obsidian `Modal` member has that name.

**Other windows, measured in real Obsidian, head against base `48b4c2c5`** (`ZR5-P02`). Identical, field for field:

| Window | Focus on open (head and base) | Ring |
|---|---|---|
| Remove a hero | `montage.remove-hero.hero` (Kira) | `fv: true` |
| Add a hero | `montage.add-hero.name` | `fv: true` |
| Log an action | `montage.log.result.success` | `fv: true` |
| Stamina edit (not a montage window) | `sedit.apply-amount` | `fv: true` |

**Set limits on the head** (`ZR5-P01`, `ZR5-P05`):
- **Mouse open** (click in the note text, then the menu item; or click a hero's name, then the menu item): focus is on `montage.limits.success`. **0** Difficulty buttons match `:focus-visible`. Screenshot `shots/sc691r5-head1-p01-mouse-open.png`: the caret and the ring are in Success limit, and the buttons are plain.
- **Keyboard open** (Tab to the menu item, then Enter): the same.
- **Stray Enter, then stray Space, on open:** the fields stay at 4 / 3, the note stays at 4 / 3, the window stays open, and no button is checked.
- **Tab forward** from Success limit: Failure limit, Cancel, Save, then wraps to Easy.
- **Shift+Tab** from Success limit: Hard, Moderate, Easy, then stays on Easy (see INFO-N2).
- The new MONT-S19 and MONT-S21 assert this. MF (the hook returning `null`) turns both red (`sc691r5-e2emut.out`).

### LOW-1: the non-colour cues of the pressed state (FIXED)

MONT-S10 now asserts that the check is `visible` on the pressed button and `hidden` on the others, and that the pressed name's weight is 600 or more. Results at the head:
- **M11** (the check is never hidden): MONT-S10 red. 13/14 ok.
- **M14** (the name is not bold): MONT-S10 red. 13/14 ok.
- Jest alone still passes both mutations (89/89). That is acceptable: computed CSS is only real in Obsidian, so e2e is the right layer for it.

### LOW-2: the check agrees with what Save writes (FIXED)

`savedLimit()` (`model.ts`) is now the only truncate-and-floor; the window's check uses it (`ConfigModals.ts:259`) and so does `setMontageLimits`. Real Obsidian on a 2-hero board (`ZR5-P04`):

| Typed (success / failure) | Checked before Save | Saved | Checked on reopen |
|---|---|---|---|
| `2.5` / `2` | Easy | 2 / 2 | Easy |
| `3.9` / `2.2` | Moderate | 3 / 2 | Moderate |
| `4e0` / `2` | Hard | 4 / 2 | Hard |
| `-3` / `2` | none | 0 / 2 | none |
| (empty) / `2` | none | 0 / 2 | none |
| `1e3` / `2` | none | 1000 / 2 | none |
| `-0.5` / `2` | none | 0 / 2 | none |

The check always agrees with what Save writes. The control ML2 (the check rule without truncation) turns jest red.

### LOW-3: the hero count comes from the board (FIXED)

M8 (counting the raw `participants` list) turns jest red: 1 failed of 89 across the three files.

### INFO-6a: the hint line describes the Difficulty group (FIXED)

`ZR5-P03`: three windows in one session (MID, then the first and second block of the two-block note). Each group's `aria-describedby` resolves to exactly one element. That element is the `.dse-mt__sheet-hint` line with the right text ("For the 4 heroes on the board.", "For the 1 hero on the board." ×2). The ids `dse-mt-limits-hint-5`, `-6` and `-7` are all different. Controls MD (no `aria-describedby`) and MID (a fixed id) both turn jest red.

### INFO-6b and INFO-7: docs (FIXED)

- `docs/gm-trackers.md`:
  - The passage now sits in "The montage menu" as a bold-lead paragraph block after the menu table, in the same style as the Reset progress paragraph.
  - The table row names the buttons.
  - "3. Rounds and limits" links `#the-montage-menu`. That id exists in the built site.
  - The "doesn't store a difficulty" entry is true for this head.
  - The one-hero sentence is present ("With one hero, Easy and Moderate are the same numbers, so both show the check.").
- `docs/known-limitations.md` mirrors the entry.
- Both changelogs are unchanged in substance.
- Language check: "Moderate" throughout, no angle brackets, no internal names beyond the usual (SC-691) tag.
- The text matches the behaviour I measured at this head. Neither changelog mentions where focus lands, which is correct, because it is back where it was before this ticket.
- Build: `mkdocs build --strict` rc 0 with 0 warnings; docs jest 26/26.

## The rebase

`git range-diff 1c7e9c73..7d49e5aa 48b4c2c5..c4e67a05`:
- `e1792b4a`, `1c9a15ce` and `4877e48b` are `=`.
- `7d49e5aa` became `659ef7e2`, which carries only the CHANGELOG bullet. The bullet text is the same as at `7d49e5aa`; it now sits after the `/ds`-inside-a-block bullet and before SC-690's.
- The develop `docs/gm-trackers.md` was taken whole and the SC-691 passage re-added in `c4e67a05`.

My round-3 probes that still apply, re-run on the head (`probe-out-r3probes-head2.jsonl`), give the same results as in round 3:
- **Odd values:** the decimal case now checks Easy (that is the LOW-2 fix); the rest are unchanged.
- **Finished, over-limit and unset montages:** the same transitions.
- **Callout and list item:** the callout writes `success_limit: 4` with the `> ` prefixes kept; the list-item block shows the existing "blocks inside lists can't be edited yet" Notice, as before.
- **Hand-edited block:** 3 heroes, and `gm_note` and `player` are kept.

## New findings (INFO only, no action required to land)

1. **INFO-N1: typing straight after the window opens adds to the stored number.** `ConfigModals.ts:295` focuses the field with the caret at the end. MID (stored limit 4): open the window, type `7`, and the field reads `47`. Base `48b4c2c5` gives `47` too (`ZR5-P05` on both), so this predates the ticket. Optional: call `successInput.select()` after the focus so typing replaces the value. A kit-level `select` on open would change other windows, so do it in this window only, and only if Scott wants it.
2. **INFO-N2: Shift+Tab at the start of a window does not wrap.** At base, Shift+Tab from the first control of Set limits stays on Success limit, and in Remove a hero it stays on the first hero. At the head it walks up to Easy and stays there. Tab forward from Save wraps to the first control. This is how Obsidian's focus trap behaves; this ticket did not change it.
3. **INFO-N3: a docs wording nit,** `docs/gm-trackers.md` "What works and what doesn't yet": "Nothing in the note records Easy, Moderate or Hard, and nothing else is worked out from it." The second half is vague, and the same bullet then cites the Test tiers strip, which uses "Medium" for a single test. Optional rewording: "…and adding or removing a hero never changes the limits. The **Test tiers** strip (a single test's Easy / Medium / Hard) is a reminder…".

## What I did not do

- No full e2e and no lifecycle run of my own, by the brief's conditions (the implementer's full line is on this head, and nothing was committed after it). So I did not take the lock and did not move any demo-vault folders.
- No shots, freeze or parity run: the delta has no CSS change.

## Artifacts

Scratch folder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r5-rereview/`:
- Gates: `sc691r5-tsc.log`, `sc691r5-lint.log`, `sc691r5-jest.log`, `sc691r5-docsjest.log` and `sc691r5-e2emontage.log`, each with its `.rc`; `sc691r5-mkdocs.log` and `.rc`.
- Probes: spec `sc691r5-probe.e2e.ts.txt` (also installed in `headwt/` and `basewt/`). Output in `probe-out-head1.jsonl`, `probe-out-head2.jsonl`, `probe-out-base1.jsonl` and `probe-out-r3probes-head2.jsonl`. Run logs `sc691r5-probe-*.log`.
- Screenshots: `shots/sc691r5-head1-p01-mouse-open.png` and `shots/sc691r5-r3p-p05-*.png`.
- Mutations: `sc691r5-mutate.py`, `sc691r5-jestmut.out` and `sc691r5-jestmut-*.log`, `sc691r5-e2emut.out` and `sc691r5-e2emut-*.log`.
- Copies: `headwt/` (`c4e67a05` plus the probe files; mutated files restored, checked with `cmp`) and `basewt/` (`48b4c2c5` plus the probe file).
