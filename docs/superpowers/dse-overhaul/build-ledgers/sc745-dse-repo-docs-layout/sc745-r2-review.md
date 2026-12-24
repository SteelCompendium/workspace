# SC-745 round 2 re-review of 12f21e31 (delta from aa742516)

## Executive summary

- Verdict: **CHANGES**, for one line. HIGH 0, MEDIUM 1, LOW 2 open.
- 20 of the 21 findings are resolved. M1 is only partly fixed: its new text is still false for one case (N1).
- N2 (LOW) is a gap in the new M3 text. N3 (LOW) is an older gap that the new release step makes easier to hit.
- The implementer was right to change my wording on M1, M3, M5 and M6. My originals were wrong on M1 and M5 and incomplete on M3.
- The `npm version <version> --no-git-tag-version` text is correct.
- Links: 140 checked with my own script, 0 dead. No other page became false or inconsistent.
- Scope and gates are clean, and the logs name 12f21e31.
- If the replacement text below is used as written, I see no need for another review round.

## Open findings

### N1 (MEDIUM). `.repo-docs/troubleshooting.md:168`: `reference` covers more than an unresolved `statblock:`
The text says `reference` means a `statblock:` reference in the initiative tracker could not be resolved. The tracker's required-field checks run in the same step. `resolveInitiativeRefs` throws "Hero at index 0 is missing the 'name' field." (`src/elements/initiative/resolveRefs.ts:220`; creatures at `:229-237`), and `src/framework/pipeline.ts:433` tags everything thrown there `reference`. The file's own comment says a hero with no reference at all must fail there.

Failure: a tracker with no `statblock:` line and an unnamed hero shows "failed to render (reference)", and this page sends the reader looking for a reference that does not exist. My round 1 text had the same gap.

Replace the `reference` part of the sentence with:
> `reference` (in the initiative tracker: a `statblock:` reference could not be resolved, or a hero or creature has no `name` or no usable `max_stamina` once references are filled in)

### N2 (LOW). `.repo-docs/development.md:98-103`: a `deferred` element's scenario goes in another file
Step 8 sends every scenario to `e2e/specs/authoring/insert-commands.e2e.ts`. That spec runs with `experimental` off, where a deferred element has no insert command. The deferred elements' scenarios are in `e2e/specs/authoring/gate-on.e2e.ts:23-30`, and their commands are also listed in `GATE_ON_COMMANDS` (`e2e/manifest/authoring-commands.ts:53`).

After "`e2e/specs/authoring/insert-commands.e2e.ts`" add:
> (for a `deferred` element: `gate-on.e2e.ts` in the same folder, plus `GATE_ON_COMMANDS` in the manifest)

### N3 (LOW). `.repo-docs/ci-cd.md:155-165`: the manual release never commits
Step 1 now says the command changes four files "without committing or tagging". No later step commits or pushes them before step 4 creates the GitHub release, so the new tag could point at a commit without the version bump. The gap is older than this round.

Between steps 3 and 4 add:
> 4. Commit the version files and `CHANGELOG.md`, and push

## The four reworded findings

| Finding | Judgement |
|---|---|
| M1 | The implementer is right and my text was wrong. `RefUnwrapView.errorCard` passes a plain `Error` (`src/elements/shared/RefUnwrapView.ts:404`), which `renderErrorCard` shows as `render`. The initiative tracker is the only element with `resolveRefs`, and none sets `autoResolveRefs: true`. N1 is what remains. |
| M3 | Right, and better than mine. `commandTrip` looks the id up in `ELEMENTS` and throws if it is missing (`e2e/driver/authoringTrips.ts:59-63`), and each element has its own `it(...)`. "Unless it is `hidden`" is correct. N2 covers the deferred case. |
| M5 | Right; mine was wrong to limit it to `src/framework/`. `src/data/manifest.ts` (`ManifestStore`), `src/data/migrationState.ts` and `src/authoring/suggest.ts` are camelCase too, and my own example `pipeline.ts` holds a class. The three files now named each hold one class. |
| M6 | "Several" is accurate: `Characteristics`, `ComponentWrapper`, `Counter`, `KeyValuePairs`, `Skills` and `StaminaBar` have a static `parse`; the SDK-backed configs, `NegotiationData` and `PowerRollTiers` do not. No code in `src/` calls a model's static `parseYaml`. |

## Other findings from round 1

M2, M4, M7, M8, M9 and L1 to L12 are resolved, and the changed lines match the code. Points I checked again:

- **M2:** the diagram matches `prepareModel` (`pipeline.ts:430-438`).
- **L12:** the new host-file row matches the three files' header comments and their registration in `registerFrameworkElements.ts`.
- **L11:** all the lists that name `counter` are Steel frame, padding or heading rules, so the instruction works.
- **M8 extras:** "optional stats" in `project.md` and `integration.md` matches `docs/featureblock.md`.

## `npm version` (ci-cd.md, manual release step 1)

Confirmed by reading:
- `npm version` updates `package.json` and `package-lock.json`, then runs the `version` script: `node version-bump.mjs && git add manifest.json versions.json`.
- `version-bump.mjs` writes the new version to `manifest.json` and adds a `versions.json` row with `minAppVersion`.

The implementer's log of a run in a throwaway clone shows the same four files changed, with HEAD and the tags unchanged. I did not run it. That npm commits and tags by default is its documented behaviour. The note under `just release` is also correct: its two `jq` lines set only `manifest.json` and `package.json`.

## Scope and gates

- Delta: 10 `.md` files. Against develop 480d0381: `.md` files only, no ADR body changed. One commit, no AI attribution.
- Logs at 12f21e31: tsc rc 0; lint 0 errors / 1 warning; lint:review 0 / 42; build rc 0; jest 15886 passed / 2 skipped, rc 0.
- `main.js` `40e687ad...` and `styles.css` `9209e985...`, both as expected; I re-hashed the files in the worktree.
- The worktree is clean at 12f21e31.

## Not checked

- I ran no jest, lifecycle, e2e, shots, freeze or parity. N2 comes from reading the specs.
- The older passages that round 1 listed as unproven are unchanged in this delta and still unproven.
