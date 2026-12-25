# SC-313 round 2: fix brief

Same worktree, branch, ledger, gates, commit rules and working rules as `sc313-r1-implementer-brief.md` in this folder (L); read that first if you are new to this. The rulings are under "Round 1 review rulings" in `L/sc313-decisions.md`. Fetch and rebase both repos on `origin/main` first and report whether it moved.

## Fixes

1. `internal/content/feature_effects.go:58-64`. Input, blank lines between blocks: `Lead.` / `**Power Roll + Might:**` / `- **≤11:** low.` / `**Power Roll + Agility:**` / `- **12-16:** mid.` / `- **17+:** high.` gives one entry with `roll: Power Roll + Agility` and all three tiers; "Power Roll + Might" is lost. A bare `≤11` list followed by a headered `12-16` list likewise puts the header on the first list's tier. Cause: eligibility checks only for a repeated tier key, not whether the entry already took a tier list. The reviewer's fix: replace the loop at lines 60-62 with `eligible = eligible && len(b.held) == 0`. Test both inputs; no text may be lost.
2. Tests for the behaviors these mutations break today without a test failing (line numbers at 2c976a8):
   - `:214` the wrapped line of a tier item is dropped
   - `:67` no flush before tiers, so a heading lands after its tier list
   - `:241` a list swallows a heading, table or label directly under it
   - `:211` the same for a tier list
   - `:115-120` wrapped prose is split into one entry per line
   - `:239` nested bullet indentation is lost
   - `:61` the held check is removed
   - `:64` a full headered list with nothing before it is refused
   - `tierList`: a tier item with its own indented paragraph is accepted
   Apply each mutation in a scratch copy and show the new tests catch it.
3. `docs/statblocks.md`: line 228 calls the plain-feature parser "line-based", line 237 "block-based"; make them agree. Add one sentence saying that code fences, numbered lists, `+` bullets and multi-line HTML comments are not recognized in feature bodies (none are in the books), and that `metadata.content` has the original text.
4. `steel-etl/AGENTS.md:163`: `findAbilityChild()` should be `collectAbilityChildren()` for `FeatureParser`.
5. `W/CHANGELOG.md`, the SC-313 bullet: say that a sub-heading stays as Markdown at the top of the text of the entry that follows it; and "The Markdown formats now carry the `effects` list" is not true of the 12 fixture members (for example `barrow-gates/level-9/size-increase`), so word it to be true. Keep the bullet no longer than it is now.

## Evidence and gates

- `gen --all` at the new tip against the round 1 output in `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r1-impl/after`: `data-unified` must be byte-identical. If main moved, compare against a build of the new base plus round 1 instead and say so.
- All gates from the round 1 brief.
- Fold the changes into the existing commits, so the branch stays one steel-etl commit and one superproject commit, whose subject names the new steel-etl short sha. Trees end clean. Do not push.
- New scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r2-impl`.

## Return

Report in `L/sc313-r2-implementer-report.md` (summary of 10 lines or fewer first), or inline if the write is blocked. Final text: verdict, shas, whether main moved, numbers, the mutation table, artifact paths, `Drive-by fixes:`, `Follow-ups:`.
