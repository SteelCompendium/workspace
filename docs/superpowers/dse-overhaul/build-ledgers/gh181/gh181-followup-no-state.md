A hero sheet with no `state:` section opens at 0 Stamina and says "Dying", although the hero's maximum is known. The first click on anything saves that 0 into the note. `ds-hero` is behind the experimental setting, so no released user sees this.

**Repro:** a level 3 `ds-hero` with class Fury and the Mountain kit (synced compendium), no `max_stamina:` and no `state:`. The sheet shows 0/48, "Dying", 0 Recoveries. Press + on Surges: the note now holds `state: stamina: { current: 0, temp: 0 }`, `recoveries: 0`, `surges: 1`.

**Expected:** a hero with no saved state starts at full Stamina with all Recoveries. If the maximum is not known, a click on something else does not save a Stamina of 0.

Agent notes:
- Cause: `defaultState` in `src/elements/hero/model.ts:228` uses `defn.max_stamina ?? 0` and `defn.recoveries_max ?? 0`. It runs before the class and kits are resolved, and nothing fills the two numbers in afterwards.
- With an unusable maximum the default is stored as it is: 0, `.inf` or -5.
- Found by the review of #181, which stops the sheet from overwriting a saved Stamina. Related: #93.
