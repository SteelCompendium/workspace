# SC-393 r3 — implementation brief (orchestration:implementer)

You are implementing SC-393 in the draw-steel-elements (DSE) plugin. Your final text goes to the
ticket-owner, not a human. **Workers never call the tracker (Linear)** — not to read history, not to post.

## 0. Context loading (read first, in order)
1. `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/decisions.md` — THE ledger.
   The "Scott ruling 2026-12-10" section is your spec. Anything struck through is superseded.
2. `.../sc393-stamina-nan/sc393-r1-survey.md` — §1 (where the coercion runs, NaN behaviour), §4 "Cross-cutting
   fixes" 1-6 (all in scope). Code line numbers there are from dse 0d69ec9 — re-locate them; develop has moved a lot.
3. `.../sc393-stamina-nan/sc393-r2-sides.md` — executive summary + §1 (hero vs Director side classification).
4. Workspace `/home/scott/code/steelCompendium/workspace/docs/working-preferences.md` → "UI principle: explicit
   read-only states". Workspace `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (gates).
5. `draw-steel-elements/AGENTS.md` (or CLAUDE.md) in your worktree.

## 1. Worktree and rebase
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan`, branch `sc393-stamina-nan` in every
  submodule. DSE clone: `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan/draw-steel-elements`.
  Verify `pwd`/paths before every write. **Never write under `/home/scott/code/steelCompendium/workspace/`** except
  your report into the ledger dir. Workspace-level files (CHANGELOG.md etc.) live in YOUR worktree's superproject at
  `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan/<file>`.
- The branch has no commits yet (it sits at dse 772c3cd). First:
  `git -C <dse clone> fetch origin && git -C <dse clone> rebase origin/develop` → must be at/above **545a4804**.
  Also fast-forward the worktree superproject: `git -C /home/scott/code/steelCompendium/worktrees/sc393-stamina-nan fetch origin && git -C … merge --ff-only origin/main`
  (do NOT `git submodule update` over your dse branch). Run `npm ci` in the dse clone after the rebase
  (package.json moved; adapter footgun 2).
- Use `git -C <absolute path>` for EVERY git command. Never `cd X; git …`.
- Commit after every coherent step (nothing sits uncommitted through a gate).
- The MAIN checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json`,
  `demo-vault/*.md`) is Scott's live vault — expected, not yours, ignore it.

## 2. The task — Scott's ruling, verbatim
Scott (2026-12-10): **"sc-393: go with recommended approach"**. The recommended approach is the text below, quoted
verbatim from the ask he approved (comment of 2026-10-21):

> **1. Refuse hero-side creatures in Enemy groups, in the tracker and the builder.** Recommend: **refuse just that row,
> not the whole tracker.** The row shows a plain message such as *"Wolf is a beastheart companion. It belongs to a hero,
> so it can't be an enemy. Move it under heroes."* It has no stamina or turn controls, and the rest of the encounter
> works. This also catches the 38 hero-side statblocks that have a real number, such as the 22 retainers.
>
> **2. Hero-side minion squads (the summoner's minions). Recommend: their own ticket, not this one.** [...] Until it
> ships, the row message from item 1 says plainly that summoner minions can't be tracked yet, and the plugin's site
> docs say so too.
>
> **3. A companion or champion in the Heroes list (`= yours`, `SPECIAL`). Recommend: a "Stamina not set" row with a Set
> max Stamina button.**
> - The row works for turns and conditions.
> - A badge quotes the statblock, for example *Stamina not set: statblock says "= yours"*, and the bar is empty and grey.
> - The stamina controls are disabled.
> - The button asks for a number and writes `max_stamina:` onto that entry in the note.
> - On canvas, where the note can't be edited, the badge shows without the button.
>
> **4. Enemy minions written `6 | 6 | 6`. Recommend: read it as 6 per minion.** A squad of three gets a pool of 18.
>
> **5. A hand-typed `max_stamina: 0`. Recommend: treat it as "not set"** and show the same badge. No statblock has a 0 max.
>
> **6. Notes that already contain `.nan` from this bug. Recommend: repair them silently on load.** The row then shows
> real numbers or the "Stamina not set" badge.
>
> **7. [...] `stamina_of: Kaela` [...] a Backlog ticket.**
>
> **Fixed regardless:**
> - A NaN Stamina is never accepted, saved or shown.
> - The heal buttons can't turn a valid Stamina into NaN.
> - A quoted `max_stamina: "60"` is accepted.
> - The builder and the tracker read Stamina the same way.
>
> Mechanics: Side is decided by the statblock's SCC code: `monster.minion.summoner.`, `monster.champion.`,
> `monster.companion.`, `monster.retainer.` or `monster.summon.` mean hero side. Everything else, including all
> `monster.rival.`, is enemy side. Inline and homebrew statblocks have no code and aren't checked.

Owner notes on scope (mine, not Scott's):
- **OUT OF SCOPE, filed:** SC-715 (a hero-side squads/allies section — do NOT build it), SC-716 (`stamina_of:` link —
  do NOT build it), SC-452 (steel-etl champion flavor text — do not touch steel-etl). Item 2 here means only: the
  refusal message for a summoner minion says summoner minions can't be tracked yet, and the plugin's user docs say it.
- Also in scope (owner folded earlier): the NaN-labelled-"Steady" state label → NaN-safe; quoted `max_stamina: "60"`.
- Survey r1 §4 cross-cutting fixes 1-6 are all in scope (Number.isFinite validation; `.nan` repair of
  current_stamina / minion_stamina_pool / minion_stamina_pool_max; override `== null` not falsy; builder stops writing
  `parseInt(..)||0` and omits unknown max_stamina, using the SAME parser as the tracker; StaminaEditModal never opens on
  an unset max; EncounterData.ts test oracle changed in lockstep + a text-stamina ref fixture in the resolve-refs tests).
- `N | N` parse: strict — all cells equal integers; anything else is "not set" (item 3 badge, quoting the text).
- Text stamina on an ENEMY-side statblock that isn't `N|N` (none exist in the data today; homebrew could): treat as the
  "not set" state with the quoted badge, same as item 3, but the Set button writes onto that group entry. If that is
  awkward in the squad model, stop and return NEEDS_CONTEXT rather than inventing.
- The refused row (item 1): name visible + message; no stamina, turn, or condition controls; never written to/mutated
  in the note; the rest of the tracker behaves normally (turn order skips it). The message names the creature and its
  kind (companion / champion / retainer / summoner minion / summon); for summoner minions it adds that they can't be
  tracked yet. Builder: refuse adding a hero-side statblock to an enemy group with the same message (Notice or inline,
  your call — match existing builder error conventions).
- Set max Stamina button: user-initiated only (never on load), required positive integer, writes through the normal
  persist path; any read-only host (canvas, `data-dse-readonly`) shows the badge without the button.
- Integrity probes required (this writes into user notes): content above/below the block survives a Set-max write;
  two entries with text stamina don't cross-talk (setting one leaves the other unset); a hand-edited field on the
  entry survives; the `.nan` repair rewrites only the corrupted keys. Cover these in tests.
- Docs/changelog: a bullet in the DSE changelog per that repo's convention; the plugin's user/site docs for the
  initiative tracker gain a short note (hero-side statblocks don't go in enemy groups; summoner minions can't be
  tracked yet; how to set max Stamina for companions/champions). Find the docs location in the dse repo.

## 3. Gates — `dse-verify` skill, full battery, in its order. Expected on develop 545a4804:
tsc clean · lint clean · **jest 15101 passed / 2 skipped** (yours: more passed, same skipped) · **lifecycle 64/64**
(add a scenario if the skill's rules require one for a new user-facing flow; report its id) · **e2e 949/969 ok,
0 failed, 20 known-bug, coverage 540/540 pairs** (coverage may grow if you add pairs; must stay Y/Y) · **shots 636**
(more if you add shots) · **freeze 280/280** · **parity 0/0/24**. A freeze move is NOT yours to rebaseline: if frozen
bytes move, ship `.superpowers/sdd/sc393-stamina-nan/sc393-rebaseline.txt` + before/after crops and report it.

## 4. Evidence I need for Scott (screenshots, real rendered tracker)
PNG screenshots (light theme is fine; one dark if cheap) of:
(a) an encounter with a beastheart companion (e.g. Wolf) wrongly in Enemy groups → the refused row, rest working;
(b) a summoner minion in Enemy groups → refused row with the "can't be tracked yet" wording;
(c) a companion in Heroes with `= yours` → "Stamina not set" row with badge + Set max Stamina button;
(d) the same after setting max (live row);
(e) a Rival Summoner summon squad `6 | 6 | 6` × 3 → pool 18.
Use the visual harness / obsidian-shots per dse-verify. Save under
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r3-shots/` with descriptive names.

## 5. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r3-impl-report.md`,
opening with a ≤10-line executive summary. If the report write is blocked by your harness, return it inline.
Return contract (final text): raw facts, no prose — STATUS (DONE / NEEDS_CONTEXT / BLOCKED), dse branch head sha,
superproject sha, every gate's measured line, new lifecycle/e2e ids, the absolute path of every artifact (report,
screenshots, logs), `Drive-by fixes:` and `Follow-ups:` lists.

## 6. Footguns (each has cost real time)
- devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc393-stamina-nan/draw-steel-elements -- <cmd>`;
  never `cd` inside a compound command. Devbox eats `$?`/`$PIPESTATUS` and `| tail` hides failures: record exit
  codes from a script FILE run via `devbox run -c <path> -- bash <script>`, and read each gate's own summary line.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r3-impl/`
  with uniquely named scripts/logs. Write scratch files with the Write tool, not heredocs.
- Run each gate as ONE blocking foreground call (split lifecycle into the skill's `--only` parts; e2e/shots in
  separate calls), output redirected to a file — no background jobs, no Monitor, no waiting for notifications. If a
  gate exceeds the tool timeout, poll the gate's own log/pid (`tail --pid`), never a notification.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches; a stale log from another branch will match. Read the process's own output or a per-run unique path.
- Never `pkill`/`killall` by pattern. Kill only by PID whose cwd (`readlink /proc/<pid>/cwd`) is inside your worktree.
- Never `rm -rf` a glob (incl. `/tmp/dse-obsidian-lifecycle-*`), never `rm` with a shell-variable path, never touch
  the shared `.superpowers/` beyond your own `sc393-` files. Never edit `freeze-baseline.sha256`.
- Never create a tag or release on draw-steel-elements. Never push. Never run `just deploy*` / `just wt-finish`.
- Never run `steel-etl site` (not needed here).
- If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT and the question in your report. You cannot
  SendMessage me; `to: 'main'` goes to the dispatcher. If you ever send a message anyway, its first word must be `SC-393:`.
