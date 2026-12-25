# gh353 r2 — independent review

Read `gh353-brief-common.md`, `gh353-decisions.md` and `gh353-r1-implement.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh353/` first. You did not write this code. Review `origin/develop..gh353` in the worktree's plugin dir. Execute and probe, do not only read. Leave no change in the branch: put probes in a scratch clone (`git clone` of the plugin dir into your own scratch folder, `npm ci` there) and mutate there.

## Check
1. **The ticket.** Reproduce it on the base (`484c31e4`) with about 25 real map entries, a stop, and a second plan + run; then the same on the head. Quote both second report notes.
2. **Nothing but text moved.** For a set of varied trees (random mixes of legacy files, moved files, user notes on 7.0.0 paths, occupied destinations, differently spelled folders, a stop at each point), base and head give identical `renames`, `blocked`, rename calls, final tree bytes, backup copies, migration state and manifest. Only `unmapped` (minus the new bucket) and the texts may differ.
3. **Buckets.** Every file under the root is in exactly one of renames / blocked / unmapped / alreadyInPlace, for the same trees.
4. **D4, the letter-case rule**, against the whole shipped map: no pre-7.0.0 key and no page listed as unmapped in `docs/compendium-migration-map.md` as an OLD path is taken for a 7.0.0 path. Test also a root folder spelled with odd case or nested, and non-markdown files.
5. **A user's own note on a 7.0.0 path**: is any information lost compared with the base, and is the wording true? Say if you disagree with D1 or D3 and why.
6. **Wording**: true in every state (preview of a first run, of a resumed run, after a Sync, summary of a run stopped twice, report note), no contradiction with "An earlier run stopped". Plain English.
7. **Tests**: mutate the new code (drop the bucket, exact-case only, case-insensitive file name, count not copied to the report, line shown at 0, line missing in each of the four texts) and say which test goes red for each; survivors are findings.
8. Docs and CHANGELOG entry true and in the file's style. Diff confined to the task.
9. Separately, for information only (not a fix here): when a moved file lands in a differently spelled folder on a case-sensitive disk, does `reconcile()` still adopt it into the manifest, and what does the next Sync do with it? Report what you measure on the base.

Run jest, tsc, lint. Do not run the full e2e or lifecycle.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh353/gh353-r2-review.md`: at most 10 lines of summary with the verdict (LAND / FIX), then findings by severity with file:line, failure scenario and prescribed fix, then the evidence. Final text: verdict, findings in one line each, paths.
