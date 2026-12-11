# SC-393 r1 — text stamina in the encounter tracker: survey + options

## Executive summary

1. **Inventory (data-unified md-dse, steel-etl 1b57338):** 64 of 527 statblocks have text stamina. There are 3 shapes: **46 × `N | N[ | N]`** (35 summoner portfolio minions, 9 summoner rival minions, 2 summoner retainers), **14 × `= yours`** (every beastheart companion) and **4 × `SPECIAL`** (every summoner champion). Heroes and monsters books: 0. No other shapes exist, and every pipe value repeats one integer.
2. **Live code path:** the ticket's `EncounterData.ts:701/:779` runs only as a test oracle. Users hit the copies in `src/elements/initiative/resolveRefs.ts:122/:158`. `ds-initiative` ships in 7.0.0; the builder (`ds-encounter`) is experimental-only.
3. **Integrity finding (HIGH):** no error is shown. The tracker renders `NaN/NaN`, labelled "Steady", with `--dse-fill: NaN%`. The first ordinary click (Advance round, a turn toggle, a condition) writes `max_stamina: .nan`, `current_stamina: .nan` and `minion_stamina_pool: .nan` into the user's note. `.nan` reads back as a number, so it passes validation. `current_stamina` and the pool keep `.nan` even after the user adds a real `max_stamina`, so the note stays broken until edited by hand.
4. **The escape hatch half-works.** A hand-typed `max_stamina: 30` overrides the statblock. `max_stamina: 0` does not, because the check is falsy, so it re-merges to NaN. The builder writes exactly that 0 for `SPECIAL` and `= yours` (`parseInt(..)||0`), so builder-made trackers turn into NaN.
5. **Rules:** `N | N` is one per-minion Stamina per summoned minion. The tracker already stores per-minion max and multiplies by `amount`. `= yours` and `SPECIAL` both mean "equals the owning hero's Stamina maximum".
6. **Recommendations:**
   - **`N | N`:** parse to N. It is a real number, so no badge is needed.
   - **`= yours` and `SPECIAL`:** show the row in an explicit "Stamina not set" state. Quote the statblock text, disable the stamina controls, and add a **Set max Stamina…** button that writes `max_stamina` into the entry. Never 0, never a block-level refusal. Linking to a hero (`stamina_of:`) can be a later ticket.
   - **Every case:** never persist a non-finite number, treat a stored `.nan` as unset, and switch `!max_stamina` to `== null`.

Evidence:
- Probe output: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r1-probe.json`
- Probe source (deleted from the tree): `…/sc393-r1-probe.test.ts.txt`
- Probe jest log: `…/sc393-r1-probe-run.log` (15/15 probes ran)
- Inventory: `…/sc393-r1-text-stamina-inventory.tsv`
- No screenshot: a harness shot needs a new fixture in the tracked `visual-harness/entry.ts`, and the brief forbids touching tracked files. The DOM probe captured the rendered text and CSS variables instead (§1.3).

---

## 1. Current behaviour, observed

### 1.1 Where the coercion actually runs

| Site | Role at runtime |
|---|---|
| `src/drawSteelAdmonition/EncounterData.ts:701` (hero), `:779` (creature) — `+(resolved.stamina)` | **No production caller.** `parseEncounterData` is imported only by tests (`test/unit/model/encounter-data.test.ts`, `initiative-resolve-refs.test.ts` as the "legacy oracle", `initiative-serialize.test.ts`, `test/dom/views/minion-stamina-pool-modal.test.ts`). |
| `src/elements/initiative/resolveRefs.ts:122` (hero), `:158` (creature) — `+(data.stamina)` | **The live path.** This is the `resolveRefs` stage of the shipped `ds-initiative` element, for both `scc.v1:` refs (`SccRefProvider`) and bare-path refs. |
| `src/elements/encounter/view.ts:367/:393/:405` — `parseInt(sb.stamina, 10) \|\| 0` | Builder hand-off (`ds-encounter`, `deferred: true`, experimental only). It writes the result into the generated `ds-initiative` block, next to `statblock: scc.v1:<code>`. |

A fix must change both copies in lockstep. `initiative-resolve-refs.test.ts` deep-equals legacy and live on ref fixtures. Those fixtures are numeric today, so a one-sided change would not fail the test, but the two would drift silently. There are no other `+()`/`Number()`/`parseInt` stamina coercions: `grep -rnE "\+\(|Number\(|parseInt\(|parseFloat\(" src | grep -i stamina` returns only these sites plus `StaminaEditModal.ts:341/:372` and `MinionStaminaPoolModal.ts:142-143`, which parse user input. The statblock renderer only displays the string.

### 1.2 Model-level probe (bare-path `ds-sb` note, the same `stamina:` string on a hero, a 2× solo creature and a 4× squad minion)

Source: `sc393-r1-probe.json` → `model:*`. Results are identical for `SPECIAL`, `5 | 5`, `17 | 17` and `= yours`. The control `40` behaves correctly.

| Field | Legacy oracle | Live (`parse` + `resolveInitiativeRefs`) |
|---|---|---|
| hero `max_stamina` / `current_stamina` | NaN / NaN | NaN / NaN |
| solo instances `current_stamina` | — | NaN, NaN |
| squad `minion_stamina_pool` | NaN | NaN |
| validation (`typeof max_stamina !== 'number'`, `resolveRefs.ts:197/:208`, `EncounterData.ts:718/:803`) | passes (`typeof NaN === 'number'`) | passes |

`serialize()` writes the whole model, merged fields included:

```yaml
    current_stamina: .nan
    name: Probe
    max_stamina: .nan
...
    minion_stamina_pool: .nan
```

`parseYaml('x: .nan')` returns the number NaN. A second load of the written block therefore stays NaN with no error.

### 1.3 Real pipeline render (`ElementPipeline` + `SccRefProvider`, the real data-unified md-dse files loaded into the vault, `statblock: scc.v1:<code>`)

Source: `sc393-r1-probe.json` → `render:*`.

| Statblock | Rendered stamina text | Bar CSS | Error card? | After one "Advance round" click |
|---|---|---|---|---|
| Demon Lord's Aspect (`SPECIAL`, solo) | `NaN/NaN`, state label "Steady" | `--dse-fill: NaN%; --dse-zone: NaN%; --dse-temp-fill: NaN%` | none | 1 write; note contains `max_stamina: .nan`, `current_stamina: .nan` |
| Gorrre (`17 \| 17`, squad ×2) | `NaN/NaN (NaN)` ×3 (detail + cells) | NaN% | none | `.nan` written (incl. `minion_stamina_pool`) |
| Archer Spittlich (`5 \| 5`) | same | same | none | same |
| Ceaseless Mournling, rival 2nd echelon (`6 \| 6 \| 6`) | same | same | none | same |
| Wolf companion (`= yours`, as hero) | `NaN/NaN`, "Steady" | NaN% | none | `.nan` written |
| Goblin Spinecleaver (`"5"`, control) | `5/5` | normal | none | clean write |

Re-rendering each written block reproduces `NaN/NaN` with no error. The user never sees anything that says the number is fake. "Steady" is shown because every NaN comparison is false.

### 1.4 Downstream math (StaminaEditModal over a NaN max)

Source: `modal:*`.
- With max NaN and current NaN, the modal shows `/ NaN`. Damage 5 produces the label "No Stamina Change". Pressing Apply still calls the update callback, and `current_stamina` stays NaN.
- With max NaN and a real `current_stamina: 30` (for example, a hand-fixed note), Damage 5 produces "Lose 5 Stamina" correctly. Adding Healing 3 turns the pending change into NaN (`Math.min(3, amountToMaxStamina(.., NaN))`). Full Heal does the same. **Apply then overwrites the valid 30 with NaN.**
- In the hero floor `Math.ceil(-0.5 * max)` (`StaminaEditModal.ts:259`), a NaN max yields NaN, so the dying floor and the winded threshold are both undefined.
- Squad readout (`initiative/view.ts:1946`) and pool modal (`MinionStaminaPoolModal.ts:279-296`): the per-minion divisor is NaN, so the kill ladder returns `floor(NaN)` and cannot work.

### 1.5 The existing escape hatch

Source: `escapeHatches`. The merge is `if (!creature.max_stamina && data.stamina)`, which is only-if-falsy.
- **`max_stamina: 60` hand-typed:** wins over the statblock and works. This hatch exists today, but nothing tells the user about it.
- **`max_stamina: 0`:** falsy, so it re-merges to NaN. `parse` had already filled `current_stamina: 0` from the 0, so the result is max NaN with current 0.
- **The builder writes exactly that 0:**
  - `SPECIAL` and `= yours`: `parseInt('SPECIAL') || 0` gives 0, so builder-made trackers containing a champion or a companion go NaN.
  - `17 | 17`: `parseInt` gives 17. That is truthy, so the tracker keeps 17. Summoner minions placed through the builder already work, by accident.
- **`max_stamina: "60"` (quoted):** rejected with "missing or has an invalid 'max_stamina' field". This is a separate wart (see §5).

## 2. Inventory of text stamina in the data

Corpus: `/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/md-dse` (what `CompendiumSyncService.ts:10-11` syncs: `SteelCompendium/data-unified`, format `md-dse`). There are 527 `ds-sb` statblocks, none of them without a `stamina` key. The values below come from the `ds-sb` block; the frontmatter carries the same values. Full per-file table: `sc393-r1-text-stamina-inventory.tsv`.

| Value | Count | Statblocks |
|---|---|---|
| `= yours` | 14 | every beastheart companion (`monster/companion/beastheart/statblock/*`) |
| `SPECIAL` | 4 | every summoner champion: demon-lords-aspect, dragons-portent, celestial-attendant, avatar-of-death |
| `17 \| 17` | 8 | summoner 7-essence pairs (gorrre, faded-blightling, vicisittante, light-of-the-sun, nixie-corallia, sprite-olyender, false-vampire, phantom-of-the-ripper) |
| `4 \| 4 \| 4` | 7 | 5-essence triples + rival 1st-echelon accursed-mummy |
| `6 \| 6` | 5 | 3-essence pairs |
| `5 \| 5 \| 5` | 5 | 5-essence triples |
| `5 \| 5` | 5 | 3-essence pairs |
| `8 \| 8` | 3 | sprite-orchiguard, zombie-lumberer, rival-1 zombie-lumberer |
| `7 \| 7 \| 7` | 2 | hulking-chimor, retainer violent |
| `16 \| 16` | 2 | knight-of-blood, pixie-belladonix |
| `10 \| 10 \| 10` | 2 | iron-reaver, rival-4 ceaseless-mournling |
| `9 \| 9`, `8 \| 8 \| 8`, `6 \| 6 \| 6`, `27 \| 27`, `22 \| 22`, `15 \| 15`, `14 \| 14` | 1 each | rival 2nd–4th echelon minions; retainer gorrre (`27 \| 27`) |

Per book (`en/books/*/md-dse`): heroes 0, monsters 0, beastheart 14, summoner 50. The ticket did not list these:
- **The 9 rival minions** (`monster/rival/*/summoner/minion/*`, costed "N Malice for two/three minions"). They are Director-side enemies, which makes them the most likely real `ds-initiative` use of the pipe form.
- **2 retainer minions.**
- **Every pipe value has identical parts**, and the number of parts equals the "for two/three minions" count.

Monsters-book minions store a plain per-minion number (e.g. goblin-spinecleaver `stamina: "5"`, `ev: 3 for four minions`).

There are no `"10 + level"`-style formulas. Numeric stamina is a quoted string (`stamina: "10"`) throughout, which `+()` handles.

Data tangent (for filing): all 4 champion statblocks carry `flavor: 'Stamina: Your maximum Stamina'` (e.g. `monster/champion/summoner/demon/statblock/demon-lords-aspect.md:8` and `:89`). The ETL captured the book's stamina footnote (`Draw Steel Summoner.md:2766`) as the statblock's flavor.

## 3. What each value means in the rules

**`N | N` (summoner minions).** Each cell is one minion's Stamina, one cell per minion the cost summons ("7 essence for two minions", giving `17 | 17`). The book prints it the same way: `Draw Steel Summoner.md:2238`, `| **17 \| 17**<br>Stamina |` under "7 essence for two minions". The pool rule makes per-minion Stamina the unit:

> "Minions in a squad pool their Stamina together. … Each time the pool is reduced by an amount equal to a single squad member's Stamina, one minion dies …" — `steel-etl/input/summoner/Draw Steel Summoner.md:429`

The tracker's model matches this exactly. `max_stamina` is per-minion, and the pool is `max_stamina * amount` (`EncounterData.ts:318`, `:351`). So `17 | 17` means max_stamina 17, with amount set to however many are on the field. For the rival/Director conversion, "Minion stat blocks now account for four minions" (`Draw Steel Summoner.md:4376`) changes the count, not the per-minion number. Level-up increases ("4th-Level Minion Stamina Increase", `:2075-2093`) are "not reflected in the stat blocks", so a table player's real number may be N+k. That is an argument for keeping the hand override, not for a different parse.

**`= yours` (beastheart companions).**

> "**Companion Stamina and Recoveries.** Your companion's Stamina maximum equals your Stamina maximum. Your companion has no Recoveries. When an effect would allow your companion to spend a Recovery, your companion spends one of your Recoveries." — `steel-etl/input/beastheart/Draw Steel Beastheart.md:993`
>
> "**Companion Death.** A companion can become dying at 0 Stamina and die at negative half their Stamina, just like a hero." — `:994`

So the companion has the same max as the beastheart hero, its own current Stamina, and a hero-style dying range. That means it belongs in `heroes[]`, where the tracker already gives it the dying zone.

**`SPECIAL` (summoner champions).**

> "Stamina: Your maximum Stamina" — `steel-etl/input/summoner/Draw Steel Summoner.md:2766` (and `:2837`, `:2904`, `:2975`, the footnote under each champion statblock)
>
> "Your champion can regain Stamina and gain temporary Stamina." / "Your champion uses your Recoveries to regain Stamina." — `:2739-2740` (Portfolio Champion)

This has the same shape as `= yours`: the max equals the summoner's max. It differs from ordinary minions in that the champion is a single creature with regain and temp Stamina, so it uses per-instance stamina, not a squad pool. Edge case, the Delegator title (`:3550`): "The champion uses your Stamina, Recoveries, …", which is a shared current pool, not just a shared max. That is out of scope for any per-row fix; note it and move on.

## 4. Options per case

The read-only-state principle (`docs/working-preferences.md` "UI principle: explicit read-only states") says: when a value can't be trusted or edited, say so explicitly with a badge, banner or disabled control, and never let controls look live while they discard or corrupt data. Prefer a framework-level affordance.

### Case A: `N | N` (46 statblocks)

| Option | User sees | Read-only implication |
|---|---|---|
| **A1. Parse to N** (strict: `/^\s*(\d+)(\s*\|\s*\1)*\s*$/`, all parts equal; otherwise fall to Case B handling) | `17/17`-style numbers that are right by the rules; pool = 17 × amount | None needed: the number is real. Optional: a small provenance hint ("17 per minion") already exists as the `(17)` parenthetical in the squad readout. |
| A2. Prompt / badge as for B | A friction step for a number the data already states | Unneeded. |
| A3. Treat as 0 + badge | Squad dead on arrival | Wrong. |
| A4. Refuse | Whole tracker blocked for a valid creature | Wrong. |

**Recommend A1.** It is rules-exact and lossless, and it makes the tracker agree with what the builder already writes (`parseInt` gives N). A summoner who has taken the 4th/7th/10th-level minion increases types `max_stamina:` by hand, which still wins.

### Case B: `= yours` (14) and `SPECIAL` (4)

The real value is another hero's max, which the statblock cannot supply.

| Option | User sees | Read-only implication / cost |
|---|---|---|
| B1. Treat as 0 + badge | Creature reads "Dead"; companion (hero row) reads "Dying" | **Reject.** 0 has rules meaning (dead or dying), so the badge would contradict the bar. 0 is also falsy at the merge site and re-merges to NaN on every load unless that check changes. |
| B2. Refuse to add (pipeline error card) | The whole tracker becomes an error card because one row lacks a number | Explicit, but it punishes the whole encounter. The message could still name the fix ("add `max_stamina: <your Stamina max>` to the Wolf entry"). Acceptable only as the minimum-cost fallback. |
| **B3. Per-row "Stamina not set" state** | The row renders: name, turn, conditions and actions all work. The stamina lane shows a badge such as *"Stamina not set: statblock says '= yours'"*, the statblock's own text quoted, with the bar empty or neutral. Stamina controls (bar click, grid dblclick, modal, pool modal) are disabled with a tooltip. | This is the principle exactly: disabled affordance plus explicit badge, nothing that looks live. No NaN is ever written. Cost: one "unset" state threaded through the row, bar and modal entry points. |
| **B3+. B3 plus a Set max Stamina… button** (the ticket's "prompt for a number") | The badge carries a button that opens a number prompt (kit modal, required positive integer) and writes `max_stamina: n` onto that entry through the normal persist. The row becomes live. | Turns the escape hatch that already exists (§1.5) into something the user can find. The prompt is user-initiated, not opened on render. The hint text works on read-only hosts too: show the badge without the button, and stamp it on `data-dse-readonly` the way canvas does. |
| B4. Inherit from a linked hero (e.g. new optional `stamina_of: "<hero name>"` on the entry, or the companion follows the hero listed just before it) | Companion or champion max tracks the hero's `max_stamina` automatically | Most faithful to the rules, but it adds schema, needs a policy for when the hero row itself is unset, and an implicit "previous row" link is guesswork. **Defer to a backlog ticket.** It slots behind B3+, where an unresolved link falls back to the B3 state. |
| B5. Prompt automatically on first render | Modal pops on note open | Intrusive: fires on every reader, in hovers and on canvas. Reject in favour of B3+'s button. |

**Recommend B3+ now and B4 as a follow-up.** This is the ticket's "prompt for a number", reached from an explicit unset state instead of a modal on render. It also gives the "user types the number" hatch a visible message: *"Set this entry's max Stamina (the beastheart's / summoner's Stamina maximum)."* If Scott wants the smallest change, B2 with that message is the fallback. Even then, add the `== null` and non-finite guards below.

### Cross-cutting fixes, whichever option is picked

1. **Never persist non-finite stamina.** Validate with `Number.isFinite`, not `typeof === 'number'`, at `resolveRefs.ts:197/:208` and the legacy `:718/:803`. A hand-written `max_stamina: .nan` passes today.
2. **Repair notes already written with `.nan`.** On load, treat non-finite `current_stamina`, `minion_stamina_pool` and `minion_stamina_pool_max` as unset so the `??`/`== null` refills run. Without this, a note corrupted today stays corrupted after the fix and after the user adds a max. Should Scott want a visible sign of the repair, it can show as a one-time Notice; that is a judgment call.
3. **Make the override `== null`, not falsy** (`resolveRefs.ts:122/:158` + legacy), so an explicit value always wins. Then decide what an explicit `max_stamina: 0` means. Suggestion: treat ≤0 as unset, the B3 state, since no statblock has 0 max.
4. **Builder:** stop writing `parseInt(..) || 0` (`encounter/view.ts:367/:393/:405`). Use the same parser as the tracker and omit `max_stamina` when it is unknown, so the tracker's unset state handles it.
5. **StaminaEditModal:** do not open on an unset max. Even with B3 in place, a guard keeps a NaN max from turning a valid current into NaN through Healing/Full Heal (§1.4).
6. **Test oracle:** change `EncounterData.ts` in lockstep and add a ref fixture with a text-stamina statblock to `initiative-resolve-refs.test.ts`, so the two parse paths cannot drift.

## 5. Side findings (owner to file if wanted)

- **LOW:** champion statblocks' `flavor` is `'Stamina: Your maximum Stamina'`, the footnote captured as flavor (steel-etl). See §2.
- **LOW:** `max_stamina: "60"` (quoted string) is rejected by the tracker, while the merge accepts quoted strings from statblocks. That is an inconsistent leniency, separate from this ticket.
- **LOW:** a NaN stamina bar labels itself "Steady" (`dse-stamina__cstate`), because every NaN comparison is false. This goes away with B3, but a NaN-safe state helper would fix the whole class.
- **Info:** the probe ran through the real `SccRefProvider` against real data-unified files, the same path as production. Trackers built with `ds-encounter` would only reach users once experimental ships; hand-written `statblock: scc.v1:` refs reach them today.
