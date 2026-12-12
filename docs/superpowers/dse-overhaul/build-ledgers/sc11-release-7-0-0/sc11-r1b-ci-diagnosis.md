# SC-11 r1b — dse Plugin CI `test` job red: diagnosis

**Executive summary**
- Root cause: a **timing race in the SC-699 test's `arrange()`**. It has nothing to do with the CI environment. Phase 1 of `CompendiumSyncService.sync` writes in parallel (`Promise.all`, `src/data/CompendiumSyncService.ts:218`), so the deliberately failed first sync can reject before its write of `class/a.md` lands. The test then retries straight away.
- **SC-653 (894146ae) made that race visible.** Before it, any child (even the empty `rule/` folder) opened the window. Since then a folder holding only empty subfolders syncs with no window (`main.ts` `folder.filesInRoot === 0`). So the retry's result now depends on whether a.md got written first.
- **This is a flake, not a steady red.** Test job at bcaf10bc (has SC-653): green. a6dc9321 and 5561e4c3: 1 failed (only the `test.failing`). 294372be: 2 failed. 3a6b97e5 (run 48988422701): **green**. Local runs are mostly green. Under 2-core contention it failed 1 of 24 runs.
- **Reproduced locally:** yes, naturally (1/24, the 1-failed signature) and deterministically (slowing a.md's WebCrypto digest by 30 ms gives exactly the 2-failed signature of run 48822400125).
- **SC-699 is NOT fixed.** When a.md does land, the retry still opens "This folder already has files in it" with no manifest. Keep the known-bug pair; do not flip it.
- **Fix: test-only, 4 lines** in `test/dom/framework/syncCompendiumBugs.test.ts`. The fix waits for the failed sync's own a.md write before the retry. Verified: passes under the forced adverse timing, 48/48 under contention, tsc 0. No src change needed.
- Side note: the separate `e2e` job is also red on most of these runs, failing one *different* spec each time (reset / gate-on / counter-wrong-block). Out of scope here, but main's Plugin CI stays red until that is handled too.

## 1. CI facts

`gh run list --workflow plugin-ci.yml --branch develop` (develop, newest first):

| run | sha | test | e2e |
|---|---|---|---|
| 48988422701 | 3a6b97e5 | **success** | failure (negotiation/reset.e2e.ts) |
| 48822400125 | 294372be | failure (2 failed) | success |
| 48811783114 | 5561e4c3 | failure (1 failed: only the `test.failing`) | failure (authoring/gate-on.e2e.ts) |
| 48774179949 | a6dc9321 | failure (1 failed: only the `test.failing`) | success |
| 48765631895 | bcaf10bc | **success** (SC-653 already in) | failure (negotiation/reset.e2e.ts) |
| 48752491787 | c4e67a05 | success (last all-green run; no SC-653) | success |
| 48722065596 | 48b4c2c5 | success | failure (counter/counter-wrong-block.e2e.ts) |

The brief's premise ("red on every push since bcaf10bc") is not quite right. bcaf10bc and 3a6b97e5 had a green test job. In two runs only one of the pair failed, which is not possible if the outcome were fixed for each environment. Within one run, the plain test and the `test.failing` (each with its own `arrange()`) saw different outcomes.

Run 48822400125 assertions (test/dom/framework/syncCompendiumBugs.test.ts):
- `:306` `expect(windowTitles()).toEqual([FILES_WINDOW])`: received `[]`. The preceding `:305` assertion (`a.md === 'A1'`) passed.
- `:308` `test.failing(...)`: "Failing test passed even though it was supposed to fail."

The environment is not a factor. CI is node 24 (`plugin-ci.yml:17`), `npm test -- --ci`, the same as local devbox node v24.12.0. `CI=true npx jest --ci` on that file is green locally 3/3. The lockfile did not change across 894146ae^..3a6b97e5. The test uses no gitignored fixture or cache.

## 2. Mechanism

`arrange()` (`syncCompendiumBugs.test.ts:292-302`, at 3a6b97e5):
1. It publishes `class/a.md` and `rule/b.md` and refuses the write of `rule/b.md`.
2. The first sync runs `Promise.all` over both entries. Each entry runs `sha256Hex` (WebCrypto, which completes on libuv's thread pool), then `ensureParentFolders`, then `createBinary`.
3. If b.md's digest finishes first, b's `createBinary` throws, `Promise.all` rejects and the sync rejects. a.md's digest is still in flight, so the vault holds only `DS Compendium/rule/` (an empty folder).
4. The test clears `failWrites` and retries **straight away**. `main.ts` sees no manifest. Root has children, but `assessFolder(...).filesInRoot === 0`, so it syncs with **no window**. a.md is written soon after, by the dangling first-sync task or by the retry, so `:305` still passes.

Before SC-653, `root.children.length > 0` alone opened the window, so the empty `rule/` folder was enough and the order did not matter. SC-653 added the `filesInRoot === 0 → sync` arm (SC-701 semantics) and turned the order into the outcome.

## 3. Reproductions (scratch clone at 3a6b97e5; fresh `npm ci`; node 24.12.0)

| probe | result |
|---|---|
| `jest -t SC-699` alone, plain and `CI=true --ci`, 3× each | 6/6 green |
| 24× `-t SC-699`, 8 at a time, `taskset -c 0,1` | 24/24 green (with the filter, no earlier tests leave work running) |
| 24× **whole file**, 8 at a time, `taskset -c 0,1` | **1/24 failed**: "Failing test passed…", the 48811783114 signature |
| Probe: digest of `A1` delayed 30 ms, real test file loaded under it, `-t SC-699` | **2 failed**: the exact 48822400125 signature |
| Same probe, custom arrange, logging the tree | after the failed sync: a.md absent, tree = `DS Compendium/`, `DS Compendium/rule/`; windows `[]` |
| Same probe at **894146ae^** | window opens in all three orders ("Existing compendium folder found"), so the outcome does not depend on order |
| Same probe at **894146ae** | slow-A order gives `[]`, so this is the commit that made it diverge |

## 4. Is SC-699 fixed? No.

When a.md has landed (the control and slow-B orders), the retry still finds the plugin's own half-written tree with no manifest and asks "This folder already has files in it". SC-653 only narrowed the bug: a failed sync that wrote no *file* no longer asks. The ticket's defect (the manifest is written only at the end, and the partial install is not recognised as the plugin's own) is untouched. Flipping the pair would be dishonest: the bug would read as fixed on the runs where the race went one way.

## 5. Prescribed test-only fix

```diff
--- a/test/dom/framework/syncCompendiumBugs.test.ts
+++ b/test/dom/framework/syncCompendiumBugs.test.ts
@@ -294,6 +294,10 @@ describe('SC-699 a failed sync leaves its own files looking like a foreign folder', () => {
 		h.server.publish('v1', { 'class/a.md': 'A1', 'rule/b.md': 'B1' });
 		h.vault.failWrites.add(`${ROOT}/rule/b.md`);
 		await h.plugin.syncCompendium().catch(() => {});
+		// Phase 1 writes in parallel (Promise.all), so the failed sync can reject before its write of a.md lands; that write still finishes a
+		// moment later. Wait for it: the defect is the retry finding the failed sync's OWN file. Since SC-653 a folder holding only empty
+		// subfolders syncs with no window, so a retry that raced this write passed or failed by timing (the CI flake).
+		await until(() => h.vault.text(`${ROOT}/class/a.md`) === 'A1', 'the failed sync\'s write of a.md');
 		h.vault.failWrites.clear();
 		Notice.notices.length = 0;
 		await h.plugin.syncCompendium();
```

(`until` is already imported in this file from `../../fakes/syncHarness`. The saved diff is at `sc699-fix.diff` in scratch.)

Why this is honest:
- No assertion changes.
- It makes certain the defect's own precondition holds: the failed sync **has created a file** (the describe header says exactly that).
- It does not let the race pick the scenario.
- It matches real use: a user's retry comes seconds after the failure, long after the dangling write finished.
- The wait cannot hang. The dangling a.md task always completes (a.md is not refused). `until` caps at 8 s anyway.

Verification in the scratch clone with the fix applied:
- Forced adverse timing (a.md digest +30 ms, real file loaded): 2/2 pass. The window opens, so the bug stays pinned.
- Whole file alone: 31/31.
- 48× whole file under `taskset -c 0,1`, 8 at a time: 48/48 pass (before the fix: 1/24 failed).
- `npm run tsc`: exit 0.
- `eslint`: test files are outside `npm run lint`'s scope (`eslint src main.ts e2e`).

`failWrites.add` has no other user in `test/`, so no sibling test has the same race.

## 6. Out of scope, for the owner

- The `e2e` job fails one different spec per run (negotiation/reset, authoring/gate-on, counter/counter-wrong-block). That looks like separate e2e flakiness. After the jest fix lands, main's Plugin CI can still go red through `e2e`. A Backlog ticket may be warranted.
- The SC-699 product defect itself still needs its own ticket (it exists as SC-699). Nothing here touches src.

## Artifacts (scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc11-r1b-ci/`)
- `failed-48822400125.log`, `failed-48811783114.log`, `failed-48774179949.log`, `failed-48988422701.log`, `failed-48765631895-e2e.log`, `failed-48722065596.log`, `runlist.txt`, `runshas.txt`
- `stressfile-r1-k7.log` (the natural repro), `probe-race.log`, `probe-at-894146ae.log`, `probe-at-894146ae-parent.log`, `skew-.log` (unfixed, 2 failed), `skew-fixed.log`, `fixed-file.log`, `fixstress-r*-k*.log`, `fixed-tsc.log`
- `sc699-fix.diff`
- Scratch clone `dse-ci-probe/` (detached 3a6b97e5, carrying the fix plus two untracked `zzProbe*` files; throwaway)
