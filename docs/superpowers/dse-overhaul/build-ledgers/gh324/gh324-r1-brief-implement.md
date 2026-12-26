# gh324 r1 — implement: the FAIL screenshot shows the failing state

Read `gh324-brief-common.md` first, then the ledger `gh324-decisions.md` (D1 to D10 are the spec; both in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh324/`). Work in `/home/scott/code/steelCompendium/worktrees/gh324/draw-steel-elements`, branch `gh324`. Start with `npm ci`.

## Where
`visual-harness/obsidian-lifecycle.mjs`: class `Cdp` (`call`, about line 938), `makeHarness` (`t.ev`, `t.waitFor`, `t.expect`, `t.shot`, 1045 to 1118), the scenario loop in `main()` (about 10258 to 10290) and the "temp dir kept" test after it. New module beside `visual-harness/lifecycle-parts.mjs`, for example `visual-harness/lifecycle-fail-shots.mjs`.

## Suggested shape (deviate if you find better, say why)
- A recorder, one per scenario run, given a function that takes a PNG (bypassing the hold, own timeout of about 5 s) and returns a Buffer or null. `failed(message)`: unless an earlier capture's message is contained in `message`, start a capture and set the hold. `pick(finalMessage)`: the captures whose message the final error contains, in order.
- `Cdp.call`: no hold: exactly today's code path, sent in the same tick. Hold: wait for it, then send; the call's own timeout starts when it is sent. A closed socket must still reject at once, also for calls waiting on the hold.
- `t.expect(false, msg)`: `failed(msg)`, then throw as now. `t.waitFor` timeout: the same. `t.ev` exception: the same (consider the cost: some callers swallow these on purpose).
- Lists: `t.problems()` returns an array whose `push` calls `failed(text)` and then pushes. Replace the `const problems = []` style declarations in scenarios and in the module-level trial helpers (they receive `t`) with it. Look at EVERY such list: only lists whose content makes the scenario fail; not `outcomes`, not lists inside page-code strings, not lists a cell inspects and retries. Check that nothing passes them through `JSON.stringify`, spread, `concat` or `Array.isArray` in a way your type breaks (a plain array with an own non-enumerable `push` is the safest).
- Hand-written `throw new Error(...)` in scenarios and trial helpers: route through one helper (`throw t.fail(msg)`, or similar) wherever cleanup follows. Leave the environment ones (`envFail`, pin parsing, start-up).
- Errors thrown by plain code (a TypeError in a scenario): no capture possible at that point; handled by D3's "no picture" wording.
- If a message is altered on its way (cut, reformatted) the match by text fails. Search for such cases (`slice`, `.split`, `replace` on messages) and handle them, for instance by remembering the Error object.
- Bound the memory: a scenario with many swallowed failures must not keep unlimited PNGs. But the FIRST failure that turns out to matter must not be evicted by later ones. Choose and state the rule.
- FAIL line today: `OBSIDIAN-LIFECYCLE <id> FAIL: <message> [shot <path>]`. Keep `[shot <path>]` for the failure picture(s) and add the end one, for example `[shot A] [shot at the end B]`. Check that nothing parses that line (grep `scripts/`, `.github/`, `test/`).
- `gs83Kit`'s own `pointer-FAIL-*` shots: keep them.
- SIGINT/SIGTERM path (`shuttingDownOnSignal`): unchanged; no hang.

## Tests
Jest for the module (subprocess pattern of `test/unit/build/lifecycleParts.test.ts`), one per rule: capture starts before the throw; calls made after a failure wait for it and keep their order; same-tick send without a failure; no second picture for a re-pushed message; swallowed failure not picked; a failed or hanging screenshot releases the hold; closed socket; cap rule; file names. Break each rule once and note which test goes red.

## Proof in real Obsidian (not committed)
In a scratch clone or by a temporary edit you revert, break one check each and LOOK at the PNGs (Read tool):
1. `G-S52`, one cell (the issue's own case); 2. `G-S62`, one cell; 3. a `t.waitFor` that times out; 4. a check that fails while a modal is open (e.g. `G-S1`); 5. two failing cells in one scenario; 6. a hover preview scenario (`G-S83`).
For each: before the change (develop's harness, same break) and after. State in words what each picture shows. Keep them in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh324/evidence/` as `gh324-<n>-before.png` / `-after.png`.
Also: a green single scenario must still delete its scratch dir and print no `temp dir kept`.
And: over your full green lifecycle run, count how many captures were taken by swallowed failures and in which scenarios (temporary log line, or a debug environment variable if you find it worth keeping), and give the time each took.

## Docs (same commit series)
`.repo-docs/ci-cd.md` (the Artifact bullet), the comment above "Upload failure evidence" and the TMPDIR comment in `.github/workflows/plugin-ci.yml` if they become wrong, the harness's own header comment, and any place that tells authors how to write a scenario: new scenarios should use `t.problems()` and `t.fail`. Short, plain sentences. `dse-verify` is the owner's, not yours: list what in it becomes wrong.

## Gates
tsc, `tsc -p e2e` (as `npm run tsc` does), lint, `lint:review`, jest, `node visual-harness/obsidian-lifecycle.mjs --check-parts`, build + the two sha256, then under the lock the full lifecycle, then the full e2e. All on the final commit.

## Report
`gh324-r1-implement.md` in the ledger dir: summary (at most 10 lines), head sha, files changed, design as built, every list and throw you converted or deliberately did not (table, short), break-one-rule results, the proof table with picture paths, gate numbers with log paths, not verified, drive-bys, follow-ups.
