# gh237 r2: G-S115 wait fixed, proven locally, GitHub probe pushed

## Executive summary
- **Superseded by r4 (end of file):** fix commit is now `8951483e`, docs commit `13b7cb06`, both on develop `e0e7b92d`; gates re-run there. Shas and results below up to r4 are the r2 state.
- Fix commit `0b0f5f7f` on `gh237-gs115g` (not pushed): `gs115Cell` clicks only after the metadata cache's 'changed' event carries the written text and `getFileCache` is non-null; 5000 ms bound, then no click.
- Probe branch `gh237-probe-fix` pushed, tip `17137e3ccd44c9eacecb795cf88aa50bce675404`. Runs: **51103127240** (gh237 fix probe), **51103127127** (Plugin CI with lifecycle jobs). Both queued at push; not waited for.
- Local, pinned 1.15.1: knobs off ok; OLDWAIT+WORKDELAY=30 red on (g) with the known line; WORKDELAY=30 ok; OLDWAIT+THROTTLE=20 red on (g), same line; THROTTLE=20 ok (1 run each).
- Fix branch: `--only=G-S115` ok 2/2, `--part=7/7` 3/3 ok, `--check-parts` ok, lint 0 errors (1 warning in untouched `src/model/CompendiumDestination.ts`), `lifecycleParts.test.ts` 12/12.
- origin/develop moved during the round: `5eca7d82` -> `1ff42546` (#335, #336, #338). None touches `obsidian-lifecycle.mjs`; neither branch is rebased onto it.

## Commits
- `gh237-gs115g`: `0b0f5f7fce4c7a5741f66c43cab335550178e2db` (1 file, +24 -12). Cut at develop `5eca7d82`.
- `gh237-probe-fix` on top of it: `26c57812` revert of 26f9e1fa; `53cc28b8` env knobs + `GH237-CELL` line; `17137e3c` `.github/workflows/gh237-fix.yml`, `.github/probe/probe-loop.sh`, and `gh237-probe-fix` added to `plugin-ci.yml` push branches.
- Private clone (left in place): `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r2/dse`.

## Probe workflow (run 51103127240)
prime, then one matrix of 18 jobs, `max-parallel: 8`, all `--only=G-S115`: forced-old 2x5 (OLDWAIT, WORKDELAY=30), forced-new 2x10 (WORKDELAY=30), throttle-old 1x5 (OLDWAIT, THROTTLE=20), throttle-new 1x10 (THROTTLE=20), natural-new 12x10. A red run does not stop a loop; the job fails at the end (forced-old and throttle-old are expected to fail). Artifacts `probe-<arm>-copy<n>-attempt1`; per-cell lines start `GH237-CELL`, per-run `PROBE end run=N rc=`, per-job `PROBE summary`.
The 8-job cap is for this workflow only: Plugin CI (51103127127) runs beside it on the same push, including the seven lifecycle parts.

Knob notes: `run.held` in the `GH237-CELL` line (only with WORKDELAY) says the metadata worker's answer was in fact held; `metaAtClick` is null if no click happened. Cell (h) has no outside write and prints no line.

## Local results (2026-12-22, pinned Obsidian 1.15.1, host shared)
| # | tree | knobs | result | cell (g) run | load 1 min (start -> end) | log |
|---|---|---|---|---|---|---|
| 1 | probe | none | ok 1/1 | tCache 8, metaAtClick true, [6,5] | 15.1 -> 12.3 | p1-knobs-off.log |
| 2 | probe | OLDWAIT, WORKDELAY=30 | FAIL (g) 1/1, known line | tCache 5, metaAtClick false, [5,5] | 12.3 -> 8.0 | p2-oldwait-wd30.log |
| 3 | probe | WORKDELAY=30 | ok 1/1 | tCache 33, metaAtClick true, [6,5] | 8.0 -> 3.0 | p3-wd30.log |
| 4 | probe | OLDWAIT, THROTTLE=20 | FAIL (g) 1/1, known line | tCache 32, metaAtClick false, [5,5] | 2.8 -> 1.7 | p4-oldwait-thr20.log |
| 5 | probe | THROTTLE=20 | ok 1/1 | tCache 52, metaAtClick true, [6,5] | 1.8 -> 1.6 | p5-thr20.log |
| 6 | fix | --only=G-S115, twice | ok 2/2 | - | 30.3 -> 35.2, 35.2 -> 36.1 | fix-only-1.log, fix-only-2.log |
| 7 | fix | --part=7/7 | 3/3 ok | - | 37.7 -> 16.4 | fix-part7.log |

In runs 2 and 4 all 8 outside-write cells were clicked with metaAtClick false (the cells expecting a refusal passed that way); in runs 1, 3, 5 all 8 with metaAtClick true.

Other logs: `fix-build.log`, `fix-lint.log`, `fix-checkparts.log`, `fix-jest.log`, `yamlcheck.log` (node --check, workflow YAML parse, eslint on the probe harness).
All logs under `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r2/`.
FAIL screenshots: `/tmp/dse-obsidian-lifecycle-BF4Blp/shots/G-S115-FAIL.png` (run 2), `/tmp/dse-obsidian-lifecycle-2w9Vca/shots/G-S115-FAIL.png` (run 4).
The r1a probe file was moved out of the worktree to `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r2/gh237-r1a-probe.mjs.moved`.

Drive-by fixes: none.

Follow-ups: none.

Not verified:
- Nothing on GitHub runners yet (both runs queued at push).
- The 5000 ms timeout branch (no 'changed' event: no click, existing "OLD card was not clicked" line) was not forced.
- Fix branch against origin/develop `1ff42546` (only file overlap checked: none).

## Diff of the fix commit
```diff
diff --git a/visual-harness/obsidian-lifecycle.mjs b/visual-harness/obsidian-lifecycle.mjs
index 4fbcabcf..9de0d251 100644
--- a/visual-harness/obsidian-lifecycle.mjs
+++ b/visual-harness/obsidian-lifecycle.mjs
@@ -2551,7 +2551,6 @@ async function gs115Cell(t, { id, kind, mode, how, edit }) {
 	const rec = { id, kind, mode, how, edit };
 	const valuesOf = () => (t.read(SRC).match(/^[> ]*current_value: (\d+)$/gm) ?? []).map((x) => Number(x.replace(/^[> ]*current_value: /, '')));
 	const namesOf = () => (t.read(SRC).match(/^[> ]*name: (\w+)$/gm) ?? []).map((x) => x.replace(/^[> ]*name: /, ''));
-	const SIG = `(() => { const f = app.vault.getAbstractFileByPath(${J(SRC)}); const m = app.metadataCache.getFileCache(f) ?? {}; return (m.headings ?? []).map((h) => h.heading + '@' + h.position.start.line).join(',') + '|' + Object.entries(m.blocks ?? {}).map(([k, v]) => k + '@' + v.position.start.line).join(',') + '|' + (m.sections ?? []).length; })()`;
 	const inPart = kind === 'hover' ? `e.root.closest('.hover-popover')` : `e.root.closest('.internal-embed, .markdown-embed')`;
 	const ES = `app.plugins.plugins['draw-steel-elements'].viewRegistry.liveEntries().filter((e) => e.host.sourcePath === ${J(SRC)} && e.root.isConnected && ${inPart})`;
 	const BTN = `(${ES})[0].root.querySelector('button[aria-label^="Increase"]')`;
@@ -2586,18 +2585,29 @@ async function gs115Cell(t, { id, kind, mode, how, edit }) {
 			else await t.ev(`(${PENCIL}).click()`);
 			rec.run = { clicked: true, real: how === 'card' };
 		} else {
+			// Click once the metadata cache has PARSED the written text: its 'changed' event carries that text and the file has an entry again. While
+			// Obsidian re-indexes, getFileCache is null -- not "caught up", and the product refuses a click there (#237). No event in 5 s: no click.
 			rec.run = await t.ev(`(async () => {
-  const sig = () => ${SIG};
-  const b = ${target}; const before = sig(); const t0 = performance.now();
-  ${OUTSIDE}
-  let tCache = null, clicked = false;
-  while (performance.now() - t0 < 1500 && !clicked) {
-    if (tCache === null && sig() !== before) tCache = performance.now() - t0;
-    if ((tCache !== null || performance.now() - t0 > 250) && b.isConnected) { b.click(); clicked = true; }
-    if (!b.isConnected) break;
-    await new Promise((r) => setTimeout(r, 0));
+  const f = app.vault.getAbstractFileByPath(${J(SRC)});
+  const b = ${target}; const events = []; let wake = () => {};
+  const ref = app.metadataCache.on('changed', (file, data) => { if (file === f) { events.push({ data, at: performance.now() }); wake(); } });
+  try {
+    const t0 = performance.now();
+    const written = ${OUTSIDE}
+    const parsed = () => events.find((e) => e.data === written);
+    const caughtUp = () => !!parsed() && app.metadataCache.getFileCache(f) !== null;
+    await new Promise((done) => {
+      const timer = setTimeout(done, 5000);
+      wake = () => { if (caughtUp()) { clearTimeout(timer); done(); } };
+      wake();
+    });
+    const tCache = parsed() ? Math.round(parsed().at - t0) : null;
+    let clicked = false;
+    if (caughtUp() && b.isConnected) { b.click(); clicked = true; }
+    return { tCache, clicked, oldCardGone: !b.isConnected };
+  } finally {
+    app.metadataCache.offref(ref);
   }
-  return { tCache: tCache === null ? null : Math.round(tCache), clicked, oldCardGone: !b.isConnected };
 })()`);
 		}
 		rec.edited = edit === 'none' ? rec.before : t.read(SRC);
@@ -9195,7 +9205,8 @@ const SCENARIOS = [
 	{
 		// G-S115 (SC-621): a counter drawn in a hover preview / an embed of PART of a note (`#Tracker`, `#^p`); one outside write deletes the counter the
 		// card was drawn from AND edits a line on one side of the pair (the part's text is unchanged: no redraw), then a scripted + (or the pencil + Save)
-		// on the OLD card once the metadata cache caught up. (a)-(f): nothing written, exactly one "changed on disk first" Notice (df92a3f6 wrote the
+		// on the OLD card once the metadata cache has parsed the written text (its 'changed' event; an empty entry mid-index does not count, #237).
+		// (a)-(f): nothing written, exactly one "changed on disk first" Notice (df92a3f6 wrote the
 		// OTHER counter in every one); (g)-(h) controls saved into the hovered counter; (i) the same deletion with TOP edited instead (refused on both).
 		// One note per cell. It sits before G-S56, which runs last.
 		id: 'G-S115',
@@ -9222,6 +9233,7 @@ const SCENARIOS = [
 					} else {
 						if (J(r.values) !== J(want.values)) bad.push(`values ${J(r.values)}, want ${J(want.values)}`);
 						if (r.notices.length) bad.push(`unexpected Notice ${J(r.notices)}`);
+						if (bad.length) bad.push(`run ${J(r.run)}`);
 					}
 					if (r.modalsLeft) bad.push(`${r.modalsLeft} modal(s) left open`);
 					if (bad.length) problems.push(`${label}: ${bad.join('; ')}`);
```

## r4 (2026-12-22): review finding folded in, rebased on develop
- `8951483e70f9d70c966251137d45ea11d3cd6fc5`: the fix commit, amended (every failing G-S115 cell now ends with its `run` record; not repeated on the "not clicked" line; no assertion changed) and rebased on `origin/develop` `e0e7b92d`. Same message.
- `13b7cb06d910a14ee0c33e7c50e896626027187e`: `docs: G-S115 is fixed; three lifecycle scenarios remain flaky (#237)` (`visual-harness/README.md`, one line).
- Not pushed. `package.json` / `package-lock.json` unchanged by the rebase, so no `npm ci`. Probe branch and clone untouched.

| gate at `13b7cb06` | result |
|---|---|
| `npm run build` | rc 0 |
| `npm run tsc` | rc 0 |
| `npm run lint` | 0 errors, 1 warning (`src/model/CompendiumDestination.ts`) |
| `npm test` | suites 344 passed, 1 skipped (345); tests 15763 passed, 2 skipped (15765) |
| `--check-parts` | ok, 7 parts, 64 scenarios |
| `--part=7/7` | 3/3 ok, 0 failed (load 16.0 -> 4.7) |

Forced failure, scratch clone only (`/tmp/claude-1000/s/064837149387/scratchpad/gh237-r4/force/visual-harness/gh237-r4-force.mjs`; cell (a) expects a prefixed Notice text, cell (g) expects [7,5]):

```
(a) hover rv card del-P-rename+end: expected the one Notice "FORCED Draw Steel Elements: a change to a block in gs115-a-src was not saved — the block changed on disk first.", got ["Draw Steel Elements: a change to a block in gs115-a-src was not saved — the block changed on disk first."]; run {"tCache":4,"clicked":true,"oldCardGone":false}
(g) hover rv card top: values [6,5], want [7,5]; run {"tCache":3,"clicked":true,"oldCardGone":false}
```

Logs in `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r4/`: `build.log`, `tsc.log`, `lint.log`, `test.log`, `checkparts.log`, `part7.log`, `forced.log`.
