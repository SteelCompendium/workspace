# SC-538 decisions ledger — embedded tracker shows an old version / refuses clicks

Ticket: SC-538 "An embedded tracker can show an old version and refuse clicks after its note changes"
(Backlog -> picked up 2026-11-02). Related: SC-522 (Done; filed this as its r3 INFO-3 / r1 Follow-up 4).

## Environment
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc538-embed-stale-tracker` (branch `sc538-embed-stale-tracker` in every submodule).
- dse tracked branch `develop` @ `88cb7db9` at start (2026-11-02).
- CURRENT baselines (dse-verify @ 88cb7db9): tsc + lint clean · jest 6245 passed / 1 skipped / 249 of 250 suites (fresh worktree 6244 / 2 until a shots run) · lifecycle 45/45 in THREE `--only` parts (21 + 16 + 8) · e2e `124/124 ok, 0 failed, 0 known-bug, coverage: 87/87 pairs` · shots 592, 0 FAIL, host-leak 157/942 · freeze 280/280 · parity 0 GAPs / 0 undeclared / 24 DECLARED.

- **2026-11-02 update (dispatcher):** develop moved to `97284051` (SC-530 landed; harness-only — shots button-sweep keys + a jest file; no src or lifecycle change). **Rebase target is now `97284051`.** Baselines at 97284051: jest 6252 passed / 1 skipped / 249 of 250 · lifecycle 45/45 · e2e 124/124 87/87 · shots 592 0 FAIL, button host-leak 161/966 · freeze 280/280 · parity 0/0/24. (r1 repro ran on 88cb7db9 — valid, since no src/lifecycle change.)

## Dispatcher constraints (2026-11-02, from the dispatcher's launch message — not Scott rulings)
- "Reproduce in real Obsidian first; Live Preview probe rule: scroll each block into view, never count `.cm-embed-block`."
- "Overlap: SC-537 (running) is in Live Preview twin-reuse; SC-472 (running) in the scroll-pin/hold timers (livePreviewScrollHold.ts, previewScrollPin.ts) — avoid those areas or tell the dispatcher."
- "Lifecycle id G-S60 if you need one; G-S56 must stay last."
- "At land-ready put proposed dse-verify text in a proposal file (don't edit SKILL.md in the branch)."
- "Report land-ready to the dispatcher and stop; the dispatcher lands."

## Ticket text (filed by the SC-522 owner, 2026-11-01)
- "**What:** note A embeds tracker note B (`![[B]]`). A stays open in the same pane while B is rewritten (in the app or on disk), and the pane then switches A from Reading view to Live Preview. The Live Preview embed still shows B's old body: 26 heroes, while the file has 25. A click in that embedded tracker is refused with "…the block changed on disk first.""
- "**When it does not happen:** if A is closed when B changes (another note in the pane), the embed shows the new body and the click works."
- "**Open question:** is this Obsidian not redrawing the embed, or a plugin view being kept too long? Reproduce first, then decide."

## Scott rulings
(none yet)

## Owner rulings
- 2026-11-02: r1 = repro + root-cause round (reviewer tier, real Obsidian, base 88cb7db9, no fix code). Decision on fix-vs-workaround-vs-upstream after r1.

## Rounds
- r1 (repro/diagnose): orchestration:reviewer — brief `sc538-brief-r1-repro.md`, report `sc538-r1-repro-report.md`.

## r1 result (2026-11-02, reviewer, on 88cb7db9) — report `sc538-r1-repro-report.md`
- Reproduced 8/8 on the ticket's sequences. Trigger is a REVERT (B returns to the exact text the live embed first loaded); the Reading->LP switch is incidental. Everyday trigger: edit B in another pane, then Undo (4/4, LP and Reading).
- Stale layer = Obsidian's markdown-embed component (`kE`, app.js 1.15.0): `onFileChanged` reloads only when new text `!== this.data`, and `this.data` is never updated on reload. Stock Obsidian with a plain non-DSE embed: stale 12/12. DSE's refusal is correct for a stale render.
- Fix options: A = DSE redraws stale embedded cards on modify (overlaps SC-537: `remountReused.ts` mount, `registerFrameworkElements.ts`); B = on a 'miss' inside an embed, redraw the card from disk + embed-specific Notice; C = upstream Obsidian bug report; D rejected (private API / host rerender hits SC-472).
- Owner eyeballed `sc538-r1-u2-stock-undo-lp-stale.png`: LP embed shows "Hero 01x" after the file was undone to "Hero 01". Confirmed.

## Owner rulings (cont.)
- 2026-11-02: approach is a product call (cards fresh but surrounding embed prose stays stale; A overlaps running SC-537) -> asked Scott (Needs Review). Owner recommendation: A with B as its fallback, built after SC-537 lands; C regardless (owner drafts the report text for Scott to post).

## Baseline update (dispatcher, 2026-11-02)
- SC-537 LANDED: dse develop now `dabfb518`. Option 1's overlap (`remountReused.ts`, `registerFrameworkElements.ts`) is CLEAR — build on SC-537's code as landed.
- Baselines at dabfb518: jest 6262 / 1 / 249 of 250 · lifecycle **46/46** (three parts 21 + 16 + 9; G-S57 before G-S56; G-S56 stays last) · e2e 124/124 87/87 · shots 592, host-leak 161/966 · freeze 280/280 · parity 0/0/24.
- When Scott answers: rebase onto the THEN-current develop (re-check with the dispatcher's latest numbers / dse-verify CURRENT at dispatch).

## Scott ruling — 2026-11-05 00:19Z (comment 4484e286, verbatim)
> Can you give me the text for the obsidian team so I can report it.  Doesnt need to be fancy.  Just a summary and simple, minimal steps to reproduce.
>
> If this is rare, I dont think I want to bloat the plugin with this workaround.  Obsidian team will likely fix it relatively quickly if its reproducible.
>
> If this is not rare, let me know

- Effect: ~~owner recommendation "1+2 built after SC-537 lands"~~ superseded by the ruling above — **no DSE workaround code unless it is shown NOT rare**; deliverable now = (a) Obsidian bug-report text (summary + minimal repro), (b) a rarity verdict for Scott.
- Dispatcher relay 2026-11-04 (develop now `d689b719`; "run the full battery … G-S60 … re-review … dse-verify proposal") assumed an implementation; it does NOT apply unless Scott later asks for the workaround. Owner will tell the dispatcher.

## Owner rulings (cont.)
- 2026-11-04: r2 = rarity probe + validate the plain-note repro steps for the Obsidian report, real Obsidian, on develop `d689b719`, no code. Implementer tier (written spec). Report `sc538-r2-rarity-report.md`.

## Baseline update (dispatcher, 2026-11-04)
- SC-490 landed: dse develop now `248e202b` (was d689b719). Montage-only (sticky hero column in styles-source.css, montage board-scroll gate in shoot.mjs, G-S13 extended); no embed-path change. jest 6470 / 1 / 256 of 257. r2 (probing on d689b719) stays valid. Rebase onto the then-current develop only if code ends up landing.

## r2 result (2026-11-04, implementer, dse d689b719, Obsidian 1.15.1) — report `sc538-r2-rarity-report.md`
- Part A plain-note repro (no plugins): stale 6/6 default (Reading + LP), 6/6 even with Undo BEFORE autosave (embed follows the editor's unsaved text), 6/6 disk edit+restore; control 0/6; reopening A clears it.
- Part B (default settings): clicks inside the embed then reversed: clean 0/27. Tracker note open in a second Reading pane, damage/heal there: stale+refused 18/18. Source edit + Ctrl+Z: 6/6. Play in a Reading host then Ctrl+E to LP: 8/9. Requires bytes in DSE canonical YAML (any note DSE wrote once).
- Owner eyeballed `sc538-r2-plain-undo-stale.png`: plainA embed shows "Hello world", plainB pane shows "Hello". Confirmed.
- **Owner verdict: NOT rare** (B2 side-by-side session+tracker note and Undo are ordinary). Reported to Scott with the Obsidian report text; asked whether to build the workaround or wait for Obsidian.

## Follow-up rulings (r2)
- FU1 B4 silent wrong write (edit-form save + revert in an embed, next click writes the stale value over the file, SC-343 guard silent; experimental-gated) -> FILE Backlog ticket (data integrity).
- FU2 `0/30` readout after "Reset encounter state" in an embedded Reading card (file fine, fresh render 30/30) -> FILE Backlog ticket (possibly release-visible display bug).
- FU3 byte-revert depends on serialization path -> DROP as a ticket; noted here for any future workaround brief.
- Two kept lifecycle temp dirs left by r2: `/tmp/dse-obsidian-lifecycle-68beW0`, `/tmp/dse-obsidian-lifecycle-t6HKqf` (literal paths; r2's own). Clean up at teardown by literal path.

- 2026-11-04: posted `sc538-comment-r2-rarity.md` (Obsidian report text + NOT-rare verdict; ask "build it" vs "wait"). SC-538 In Progress + Needs Review. Filed SC-559 (FU1) and SC-560 (FU2), Backlog, related SC-538. Worktree clean at d689b719 (rebase onto current develop before any build).

## Scott ruling — 2026-12-10 (relayed verbatim by the dispatcher from Scott's dispatcher-session reply; not posted on the ticket)
> sc-538: Im not ready to deal with this right now.  I want to release 7.0.0 without resolving this in a formal way.

- Effect: the 2026-11-04 ask ("build it" vs "wait") is ~~open~~ deferred by Scott, not answered. No workaround is built, and nothing goes into 7.0.0. The ticket is NOT closed: Obsidian's fix and the build-it/wait decision both stay open.
- Owner action 2026-12-10: posted `sc538-comment-r3-deferred.md`. SC-538 moved In Progress -> Backlog, `Needs Review` removed (labels kept: DSE Plugin, Bug). No worker dispatched.
- Worktree `sc538-embed-stale-tracker` KEPT per the dispatcher (clean at d689b719; dse develop is now `545a4804`). If this is picked up again: rebase onto the then-current develop, re-check whether Obsidian has fixed the embed (re-run the plain-note steps in the r2 report on the current Obsidian), then re-ask Scott build-it vs wait.
- Session for this round: e255a3cd-5cdb-4dc4-83be-b58e80eb1057, model opus-5.5.
- 2026-12-10 verified on the tracker: SC-538 status Backlog, labels [DSE Plugin, Bug], comment posted. The ticket is still in the Linear project "DSE 7.0.0". Left there (moving it out is Scott's or the dispatcher's call); flagged to the dispatcher.
