# SC-393 r5 — fix round + rebase (orchestration:implementer)

Your final text goes to the ticket-owner, not a human. **Workers never call the tracker (Linear).**

## 0. Context
- Ledger `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/decisions.md` (spec = "Scott
  ruling 2026-12-10"; current baselines = the LAST "Baselines" section; owner rulings on follow-ups).
- Original brief `.../sc393-r3-brief-impl.md` (§1 worktree rules, §6 footguns all still apply).
- Your r3 report `.../sc393-r3-impl-report.md`; review `.../sc393-r4-review.md`.
- Worktree `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan`, dse clone `.../draw-steel-elements`,
  branch `sc393-stamina-nan`, head dd9ca970 on 1c7e9c73.

## 1. Rebase first
`git -C <dse clone> fetch origin && git -C <dse clone> rebase origin/develop` → on **48b4c2c5** or newer. SC-419 (docs
rewrite) landed there: expect conflicts in `docs/initiative-tracker.md` (or wherever the initiative docs moved),
`mkdocs.yml`, `CHANGELOG.md`. Resolve by keeping SC-419's new structure and re-adding your SC-393 content in its
style. If the docs-examples test checks examples, make yours pass it. `npm ci` after the rebase.
Fast-forward the worktree superproject to origin/main (≥ 0dc852c5) and bring v2 + steelCompendium.github.io to its pins.
Report the conflicts you resolved and how.

## 2. Findings to fix (verbatim from sc393-r4-review.md)
Read `sc393-r4-review.md` in full (MED-1, LOW-1..3, INFO-1..4, with file:line and probes). The owner's rulings
on each are in decisions.md under "2026-12-11: r4 review DONE" — quoted here:

1. **Squad with a refused creature (MED-1 part you DO fix).** Scott's item 1, verbatim: "refuse just that row, not the
   whole tracker. The row shows a plain message [...] It has no stamina or turn controls, and the rest of the encounter
   works." So: a refused creature shows its message row; the REST of its squad (captain, other minions) keeps working
   as a normal group/squad without it. Today `src/elements/initiative/model.ts:324-326` (`liveCreatures` returns [])
   and `view.ts:1881` hide the whole group. If the remaining squad has only a captain, running the captain as it would
   run alone is fine. The builder already hands off an orphan captain (`encounter/view.ts:189`) — make the two agree.
   Add a jsdom test for repro D4 (4 Gorrre + Rival Summoner captain): Gorrre row refused, captain has row/turn/Stamina.
2. **MED-1 option (a) — DO NOT BUILD.** It changes Scott's approved side rule; it is asked of Scott separately.
3. **LOW-1:** Advance round, Reset turns and Reset encounter must not change refused entries in the note at all
   (`model.ts:670`, `EncounterData.ts:637`). Test it byte-for-byte on the refused entry.
4. **LOW-2:** docs + CHANGELOG say what happens after fix 1 (the refused creature is shown as a message; the rest of
   its squad keeps working; nothing in the refused entry is changed).
5. **LOW-3 (owner rule):** authored `max_stamina` in number OR string form is accepted iff it is a finite positive
   integer (`1e3` and `"1e3"` -> 1000 both). Every other authored value (`0`, `"0"`, negatives in either form,
   decimals in either form, `5 | 6`, `.inf`, `.nan`) is the "not set" state with its badge quoting the value — never
   the error card. Authored `''`/`null` = absent (fall back to the statblock). Statblock numeric `0` -> "not set"
   badge like `"0"` (fix `!statblockStamina` at `src/model/StatblockStamina.ts:106`). Set max window keeps rejecting
   decimals. Builder uses the same reader (keep it so). Table-test the whole matrix from the review's LOW-3.
6. **INFO-2:** the builder's refusal message must not say "Move it under heroes" (the builder has no heroes
   section); say to add it to the Heroes list of the generated tracker. Tracker wording unchanged.
INFO-1, INFO-3, INFO-4: no action.

Out of scope (filed, do not build): SC-715, SC-716, SC-452.

## 3. Gates — dse-verify, full battery. Expected at 48b4c2c5:
jest 15144 passed / 1 skipped (+ your tests) · lifecycle 63/64 (G-S112 = SC-719 only) · e2e 950/970 ok baseline with
INIT-W10 a known load flake (passes alone; anything else failing must be rerun alone before reporting), 19 known-bug,
coverage 540/540 + your 5 = 545/545 · shots 636 + your 20 · freeze 280/280 · parity 0/0/24.
- **Shared lock:** every FULL e2e or lifecycle run (incl. each `--only` part) runs as
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>`. It blocks until free — expected.
- **SC-725:** G-S97 fails once `npm run docs-shots` has run in a worktree. Before lifecycle, if
  `demo-vault/DS Compendium` / `demo-vault/Harness` exist in the dse clone, mv them to a literal path in your scratch,
  then put them back after.
- Refresh the screenshots in `.../sc393-r3-shots/` only if your fixes change what they show; name new ones `r5-…`.

## 4. Report
`.../sc393-stamina-nan/sc393-r5-fix-report.md`, ≤10-line executive summary first; per-finding: fixed how, commit sha,
test that proves it. Return raw facts: STATUS, dse head, superproject sha, each gate's measured line, artifact paths,
`Drive-by fixes:`, `Follow-ups:`. If the report write is blocked, return it inline.
Footguns: all of r3 brief §6 (devbox -c, no compound cd, script-file exit codes, private scratch
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r5-impl/`,
one blocking foreground call per gate, no wait-loops on scratch names, no pattern pkill, no glob or variable `rm`,
no tags/pushes/deploys). Need input → STATUS: NEEDS_CONTEXT; any stray message starts `SC-393:`.
