# SC-393 r2 — hero-side vs Director-side text stamina, and what the tracker supports

## Executive summary

1. **Hero-side or not?** Mostly hero-side. 55 of the 64 text-stamina statblocks belong to a hero:
   - 35 summoner portfolio minions
   - 4 summoner champions
   - 14 beastheart companions
   - 2 minions of the Devil Detective retainer, whose minions the mentor's player controls

   **The other 9 are Director-side:** the Rival Summoner's summons (zombie lumberer, accursed mummy, grave knight, ceaseless mournling, false vampire, across the four echelons). They store stamina as `N | N[ | N]`.
2. **Rival Summoner:** yes, it exists, with a plain number at every echelon (60 / 120 / 180 / 220). Its single-cell summons are numbers too: skeleton 2–5, zombie titan 50. No Director-side statblock uses `= yours` or `SPECIAL`.
3. **Pipe form:** `N | N` gives one per-minion value for each minion that one cost summons. Parsing it to N per minion is rules-correct for a Director squad (Monsters: pool = "each individual minion's Stamina multiplied by the number of minions in the squad").
4. **Supported in the tracker?** Only partly.
   - `heroes[]` is a flat list of single actors. A hero entry may take `statblock:` (documented), so a companion, champion or retainer entered there is a supported shape. The r1 Wolf-as-hero render was not an accident. Their text stamina still turns to NaN, and nothing in the code or docs mentions companions, champions, retainers or summons.
   - **Hero-side minion squads have no home at all:** squads exist only under "Enemy groups". The builder writes everything to `enemy_groups` with `heroes: []`, and it has no picker or type filter.
5. **Revised recommendation:**
   - Refuse hero-side statblocks in enemy groups, with a message (S), in both tracker and builder.
   - Keep `N | N` → N; it matters today only for the 9 rival minions.
   - The "Stamina not set" state (r1 B3+) and the hero link (B4) apply only to companions and champions in `heroes[]`.
   - A hero-side squad home for summoner minions is new work (M–L) and should be its own ticket.

Evidence: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r2-statblock-sides.json` (all 527 statblocks: family, side, organization, stamina, text flag) · `…/sc393-r2-sides-counts.txt` (the table in §1) · script `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/be71a0a9-199f-4e14-967b-191935312b05/scratchpad/sc393-r2-reviewer/sides_r2a.py`. Worktree: dse reset to `origin/develop` **772c3cd**. It moved past the expected bc4a0c5 during the round, and the superproject's main pins 772c3cd. That move touches none of the files cited here. The superproject is fast-forwarded to `origin/main` da4d8aa. Both trees are clean.

---

## 1. Side, for every text-stamina statblock

The family is classified by the SCC type segment. Corpus: data-unified `en/unified/md-dse/monster`, 527 `ds-sb` statblocks.

| Family (SCC type prefix) | Side | Statblocks | Text stamina | `organization` |
|---|---|---|---|---|
| `monster.minion.summoner.*` — summoner portfolio | **hero** | 49 | **35** (`N \| N…`) | Minion ×49 |
| `monster.champion.summoner.*` | **hero** | 4 | **4** (`SPECIAL`) | Champion ×4 |
| `monster.companion.beastheart.*` | **hero** | 14 | **14** (`= yours`) | Companion ×14 |
| `monster.retainer.summoner.minion.*` — Devil Detective's minions | **hero ally** | 3 | **2** (`27 \| 27`, `7 \| 7 \| 7`) | Minion ×3 |
| `monster.retainer.*` (Monsters book retainers) | hero ally | 22 | 0 | Retainer ×22 |
| `monster.summon.elementalist.*` (heroes book, Source of Earth) | hero | 1 | 0 | — |
| `monster.rival.*` (incl. `…summoner.minion.*`) | **Director** | 46 | **9** (`N \| N…`) | Elite ×32, Minion ×14 |
| every other `monster.*` (Monsters book) | Director | 388 | 0 | Minion/Horde/Platoon/Elite/Leader/Solo |
| **Total** | | **527** | **64** | |

**Per side:** hero-side text stamina **55** (35 + 4 + 14 + 2). Director-side text stamina **9**, all `N | N[ | N]`. Among hero-side statblocks overall (93), 38 carry numeric stamina: 14 single-cost portfolio minions, 1 retainer-summoner minion, 22 retainers and 1 class summon. Scott's rule ("never in enemy groups") therefore covers more statblocks than the text-stamina set does.

**The two groups r1 left ambiguous:**
- **Rival minions → Director-side.** "Any minions that the rival can summon can be replaced with the equivalent minions available within a heroic summoner's portfolio." (`steel-etl/input/summoner/Draw Steel Summoner.md:3740`). Its Call Forth is costed in Malice: "The summoner summons the listed number of minions for their Malice cost …" (`:3778`, also `:3891`, `:4004`, `:4122`). Cost lines read e.g. "3 Malice for three minions". These are the enemy's summons.
- **Retainer-summoner minions → hero side, the mentor's player controls them.** Retainer rule: "A retainer is a follower of a specific hero. This hero is called the retainer's mentor, and their player controls that retainer in battle." (`steel-etl/input/monsters/Draw Steel Monsters.md:27155`). The retainer's minions are commanded by the retainer: "The detective can command up to two squads of minions with a maximum of 4 minions per squad." (Devil Detective, `Draw Steel Summoner.md:3590`). The section header describes the "Retainer Summoner" as a mentor's follower (`:3574`). Their cost cells are "-", meaning they are not bought with essence or Malice.

## 2. The Rival Summoner and the pipe form

- **The statblock exists at four echelons, with numeric stamina:** `monster/rival/{1st..4th}-echelon/statblock/rival-summoner.md`, SCC `mcdm.summoner.v1/monster.rival.<n>-echelon.statblock/rival-summoner`, stamina `"60"`, `"120"`, `"180"`, `"220"` (EV 16/28/40/48). Book: `Draw Steel Summoner.md:3746-3750` ("| **60**<br>Stamina |", Elite Controller, EV 16).
- **Its summons** (`monster/rival/*/summoner/minion/statblock/*`, 14 files):
  - skeleton: `"2"`/`"3"`/`"4"`/`"5"`, "1 Malice per minion summoned"
  - zombie titan: `"50"`, "6 Malice for one minion"
  - the other 9 are pipe-form: zombie lumberer `8 | 8` / `14 | 14`, accursed mummy `4 | 4 | 4`, grave knight `9 | 9` / `15 | 15`, ceaseless mournling `6 | 6 | 6` / `8 | 8 | 8` / `10 | 10 | 10`, false vampire `22 | 22`
- **No rule explains the pipe notation in so many words.** I searched the summoner text for an explanation and found none. It follows from three things:
  - The cost cell ("for two minions"/"for three minions") always matches the cell count.
  - Single-summon statblocks print a single number. Zombie titan "for one minion" = `50`; signature minions "per minion summoned" = `2`, both hero and rival versions.
  - Call Forth summons "the listed number of minions for their Malice cost" (`:3778`); for heroes, "the set number of minions listed on the stat block for their essence cost" (`:565`).
- **Parsing to N per minion is rules-correct for a Director squad.** "Each squad of minions shares a Stamina pool, with initial Stamina equal to each individual minion's Stamina multiplied by the number of minions in the squad." and "Whenever a minion squad's Stamina pool is reduced by an amount equal to an individual minion's Stamina, one minion dies" (`Draw Steel Monsters.md:415`, `:419`). The tracker's model is per-minion `max_stamina` × `amount` (`EncounterData.ts:318`), so `max_stamina` = N and `amount` = the number on the field. The rival can field "up to two squads of minions with a maximum of 4 minions per squad" (`Draw Steel Summoner.md:3756`). That count, not the cell count, is what goes in `amount`.
- **Other Director-side non-numeric stamina:** none. The 388 Monsters-book statblocks and the 37 non-pipe rival statblocks are all numeric.

## 3. What the tracker and the builder support today

### `ds-initiative` (shipped)

- **Shape:** two top-level lists.
  - `heroes: Hero[]` — `EncounterData.ts:58`: `name, max_stamina, current_stamina?, temp_stamina?, image?, isHero, has_taken_turn?, actions?, conditions, with_captain?, statblock?`. No `amount`, no `instances`, no squad fields.
  - `enemy_groups: EnemyGroup[]` — `EncounterData.ts:169`: `name, creatures: Creature[], is_squad?, minion_stamina_pool?, …`; `Creature` carries `amount`, `instances`, `squad_role: minion|captain|attached`.
  - Rendered as two sections headed **"Heroes"** (`src/elements/initiative/view.ts:243`) and **"Enemy groups"** (`:266`).
  - Parse: heroes `src/elements/initiative/model.ts:157-167` (single actor, `current_stamina ?? max_stamina`); enemy groups `:170` onward.
- **Can a hero reference a statblock?** Yes. The merge is `resolveRefs.ts:122` (the same `+()` coercion, so text becomes NaN). It is documented in `docs/initiative-tracker.md:98`: "`statblock` (string or object, optional): A reference to a statblock file or an inline statblock object. If provided, `name`, `max_stamina`, and `image` will be populated …".
- **Can a hero entry hold a squad of minions?** No. Squads (`is_squad`, shared pool, minion pool modal, captain logic) exist only under `enemy_groups` (`docs/initiative-tracker.md:126`, `:212-216` "To define a minion group, set the `is_squad` field to `true` in the enemy group definition").
- **Can it hold a companion?** Only as a single `heroes[]` actor with `statblock:`. That is a generic supported shape, and the r1 Wolf render used exactly the documented hero-statblock path. Nothing is companion-aware: there is no link to the owning hero, and `= yours` gives NaN. The hero row draws the dying zone, which happens to suit a companion ("can become dying at 0 Stamina and die at negative half their Stamina, just like a hero", `Draw Steel Beastheart.md:994`). For a champion it is wrong, since champions "follow the same rules as your other minions" apart from the listed exceptions (`Draw Steel Summoner.md:2735`).
- **Docs or code for summons, companions, retainers:** none in the tracker. `grep -rni "summon|companion|retainer|ally|allies"` over `src/elements/initiative/`, `src/elements/encounter/` and `docs/initiative-tracker.md`, `running-an-encounter.md`, `gm-trackers.md` finds nothing relevant. The only user-doc mention is `docs/compendium-sync.md:115` ("Statblocks — monsters, retainers, summoned creatures, and beastheart companions"), which is about syncing, not the tracker.
- **Where a user can put them today:**
  - A companion, champion or retainer goes in `heroes[]` with `statblock:` and a hand-typed `max_stamina` (the r1 escape hatch).
  - A summoner minion squad can only go in `enemy_groups` with `is_squad: true`. **That is the shape Scott says must never happen,** and nothing currently stops it.

### `ds-encounter` builder (experimental, `deferred: true`)

- **No picker exists.** Rows are hand-typed `monsters: [{ code, count, squad? }]` (`src/elements/encounter/model.ts`; empty state "No monsters yet — add rows to this block.", `view.ts:224`). Each row resolves through `cx.compendium.getStatblock(bareCode)` (`view.ts:171-182`) with **no type or path filter**: any statblock SCC, hero-side included, resolves and counts.
- **Section:** everything is handed off as enemies. `return { heroes: [], enemy_groups, malice: { value: 0 } }` (`view.ts:414`). Rows with `organization: Minion` become squads (`isMinionRow`, `view.ts:599`), so a summoner portfolio minion or a retainer minion row becomes an **enemy squad**. A companion or champion row becomes an enemy solo creature with `max_stamina: 0` (`view.ts:368`, `parseInt(..)||0`), which then turns NaN in the tracker.
- The roster heading is literally "Monsters". All hero-side statblocks carry `ev: ""`, so they add 0 EV and are silently accepted.
- The authoring Compendium search modal does have a `filter` option (`src/authoring/CompendiumSearchModal.ts:50`, used at `compendiumInsert.ts:381`). The builder does not use it, because it has no search.

## 4. Options consistent with "hero-side never in enemy groups"

The hero-side predicate is cheap and data-backed. SCC type prefix `monster.minion.summoner.`, `monster.champion.`, `monster.companion.`, `monster.retainer.` or `monster.summon.` means hero side; everything else, including all of `monster.rival.`, is Director-side. `organization` agrees for Champion, Companion and Retainer. It cannot tell portfolio minions (`Minion`) from Director minions, so the SCC prefix is the discriminator. Bare-path refs into the compendium also carry `metadata.scc` in the `ds-sb` block. Inline or homebrew statblocks have no SCC, so they are not checked, which is fine.

| # | Option | Exists today | Missing | Size |
|---|---|---|---|---|
| K1 | **Tracker: refuse a hero-side statblock in `enemy_groups`.** Message names the entry and the fix, e.g. "'Wolf' is a beastheart companion, a hero-side creature, so it can't be an enemy. Move it under `heroes:`". Either a block error card, or a per-row explicit refusal state that never writes stamina (read-only principle). | merge site `resolveRefs.ts:158`; `ResolvedRef.data` has the resolved block | the SCC-prefix predicate; message; per-row vs block-level choice | **S** |
| K2 | **Builder: reject hero-side rows** (shown in the roster as "hero-side, not an enemy", excluded from EV and hand-off, like an unresolved row). If a picker is added later, the filter goes in with it. | row resolution `view.ts:171-182`; the excluded-row path already exists for unresolved rows | predicate (shared with K1) + row state | **S** |
| H1 | **Companion, champion, retainer as `heroes[]` entries:** the hero-side home for *single* actors. | `heroes[].statblock` (documented) | `= yours`/`SPECIAL` handling (r1 B3+, "Stamina not set" + Set max Stamina…); optional link to the owning hero (r1 B4, e.g. `stamina_of: <hero name>`); docs for the shape; champion uses the hero dying zone, which needs a "no dying zone" flag or should be accepted as is | **S–M** |
| H2 | **Hero-side minion squads** (summoner portfolio, retainer-summoner minions): a hero-side home for *squads*, e.g. an `allies:`/`ally_groups:` list rendered under Heroes and reusing the EnemyGroup squad machinery, or squads nested under the owning hero entry. | the full squad engine (pool, kill ladder, pool modal, captain) — enemy-side only | the schema; rendering under Heroes; turn semantics (summoner minions act on the summoner's turn, `Draw Steel Summoner.md:439`); serialize byte-compat; e2e/manifest coverage; for full fidelity, the owner link for "excess damage → you take 2 + your level" (`:429`) | **M–L**, own ticket |

**Suggested combination:** K1 + K2 (the guard Scott asked for) + H1 (the single-actor home, nearly free) now. File H2 as its own Backlog ticket, because until it exists summoner players have no tracker home for their minions. K1's message should say so plainly rather than point them at a section that doesn't exist.

## 5. How the r1 recommendations change

| r1 item | Before | After r2 |
|---|---|---|
| **A1 — parse `N \| N` → N** | all 46 pipe statblocks | Still recommended. **Today it matters only for the 9 Director-side rival minions** in `enemy_groups`, a legitimate shape. The 37 hero-side pipe minions are refused by K1, and need A1 again only if H2 is built (same parser). |
| **B3+ — "Stamina not set" + Set max Stamina…** | `= yours`/`SPECIAL` anywhere | **Applies only in `heroes[]`** to the 18 companions and champions. In `enemy_groups` they hit K1's refusal first. |
| **B4 — link to the owning hero** | backlog | More natural now: a hero-side home sits beside its owner in the same `heroes[]` list. Still a follow-up, behind B3+. |
| B2 — block-level refusal | fallback for `= yours`/`SPECIAL` | Its role is taken by **K1** (refuse by *side*, not by stamina shape), which also covers the 38 numeric hero-side statblocks. |
| Cross-cutting 1–6 (finite validation, `.nan` repair, `== null` override, builder `\|\|0`, modal guard, oracle lockstep) | in scope | **Unchanged, all still needed.** Item 4 (the builder) now pairs with K2: hero-side rows never reach the hand-off. |
| r1 open questions Q1–Q5 | open | Q1 → the A1 row above, now scoped to rival minions. Q2 → B3+ in `heroes[]` plus K1 in `enemy_groups`. Q3 (`max_stamina: 0` = unset) and Q4 (`.nan` repair silent vs Notice) unchanged. Q5 (B4 backlog): unchanged, stronger case. **New for Scott:** K1 as a block error card or as a per-row refusal; file H2 (hero-side squads) now or later. |
