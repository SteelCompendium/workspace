# gh352 r2: independent review

Read `gh352-brief-common.md` and `gh352-decisions.md` in this folder first. You did not write this code. Execute and probe, do not only read. The implementer's long gates may be running in that checkout: change NOTHING there and build nothing there. Probe in your own scratch clone (`git clone <checkout> <your private scratch>/clone`, `npm ci` there).

Checkout to review: `/home/scott/code/steelCompendium/worktrees/gh352-statblock-roles-organization/draw-steel-elements`, diff `origin/develop...HEAD`.

Check:
1. The set equals the SDK reader's on data-sdk-npm origin/v3 (`git -C /home/scott/code/steelCompendium/workspace/data-sdk-npm show origin/v3:src/io/markdown/MarkdownStatblockReader.ts`), and covers every `organization` value in `/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json` (count them).
2. Mutation: remove each of the three names in turn; at least one test must go red each time, and only for that name.
3. Behaviour, base against head, through `StatblockConfig.readYaml` and the rendered card (jsdom): `[Retainer, Harrier]`, `[Harrier, Retainer]`, `[Champion]`, `[Companion]`, `[Companion, Brute]`, `Retainer` as a scalar, lower and upper case, `[Harrier Retainer]` (one combined entry), blocks with modern keys. Header text, `data-dse-role` tint and crest: did anything change that should not have?
4. Any other hard-coded list of organizations in the plugin's `src/` with the same gap.
5. Changelog, comments: accurate, plain, no overclaim. No attribution trailer in the commits.
6. tsc, lint and jest in your clone (expected: 15913 passed / 2 skipped plus the new tests).
Do not run e2e or lifecycle.

Already ruled, do not report: combined entries are not split (D2); shots, freeze and parity not run locally (D3).

Findings by severity (HIGH / MEDIUM / LOW / INFO) with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX. Report: `gh352-r2-review.md` in this folder.
