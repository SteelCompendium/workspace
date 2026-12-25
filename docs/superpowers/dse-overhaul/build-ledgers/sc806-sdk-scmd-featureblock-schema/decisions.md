# SC-806 decisions ledger

STATUS: WAITING ON SCOTT (decision posted 2026-12-25). No code written, nothing to land.
Repo: data-sdk-npm, tracked branch v3, base c414811.

## Ticket ask (verbatim; no comments before mine)
"**Needs a decision:**
* Declare the older fields in the schema. This is the smaller change, but the schema then allows two shapes for the same facts. It has to be made in
  both copies (`data-sdk-npm/src/schema/` and `steel-etl/schemas/`).
* Or have the sc-md reader and writer use `terrain_type`, `role` and `stats`. That gives one shape, but it changes what sc-md users get. The Obsidian
  plugin reads `featureblock_type` for the card head."

## Why the owner did not decide
Dispatcher: "If it needs a design decision only Scott can make (note SC-750 ...) stop, post the options with your recommendation on the ticket".
Both options change a public contract: the published schema, or the fields npm users get from sc-md plus the title lines sc-md writes. The second
also blanks part of the plugin's card head until dse GitHub #156 is done.

## Facts measured by owner at c414811 (probe: sc806-probe.cjs)
- 6/6 sc-md fixtures fail: featureblock_type 6; ev, stamina, size 4 each; feature trigger 2 (both in The Throne of A'An).
- Published JSON -> sc-md -> JSON, fields kept: kind 0/64, role 0/39, terrain_type 0/39, stats 0/39 (EV/Stamina/Size move to ev/stamina/size), type 121/156.
- Published Throne of A'An is written as "(Level 4)"; the sc-md fixture says "(Level 4 Relic Controller)".
- Published twins: Ajax's Malice kind malice; Tactical Stance kind feature ("Ajax Feature" in sc-md); Throne triggers are an `effects` entry named Trigger.
- The plugin (develop) reads featureblock_type and ev, never role, terrain_type or an EV entry in stats. dse GitHub #156 (open) already covers that.
- The plugin does not use the sc-md readers. Its users' YAML blocks do use featureblock_type/ev/stamina/size, so the model must keep those fields in any option.
- The two schema copies are identical. The repo has no lockfile: use `npm install --no-package-lock`.

## Owner recommendation (not a ruling)
Option A: sc-md reads and writes the published shape; old fields stay on the model for JSON/YAML input; do dse #156 first or before the next SDK release.

## 2026-12-25
Decision comment posted (options A/B/C, A recommended). Ticket In Progress + Needs Review. Worktree removed (it held no commits); recreate with wt-new on Scott's answer.
