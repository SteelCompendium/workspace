# SC-412 review brief (independent, bounded)

## 1. Context
- Read `decisions.md` and `sc412-r1-brief.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc412-emdash-none/`. The implementer's report is `sc412-r1-report.md` in the same folder: treat its numbers as claims to check.
- Code: `/home/scott/code/steelCompendium/worktrees/sc412-emdash-none` ($W), branch `sc412-emdash-none`. Diffs: `git -C $W/steel-etl diff origin/main...HEAD` and `git -C $W diff origin/main...HEAD`.
- Do not edit, commit or push anything in $W. Never touch the tracker. Never write under `/home/scott/code/steelCompendium/workspace/` except your report.

## 2. Task
Try to break the change. Execute; do not only read.
1. Do your own gen in your own clones: make two scratch clones of steel-etl in your private folder (base = origin/main, head = the branch), each with its own `../data`, run `gen --config pipeline.yaml --all`, and diff the data yourself. The sibling paths that pipeline.yaml names must resolve inside your folder, never into $W or the main checkout. Confirm that only `movement` lines on the expected statblocks change, in all formats.
2. Validate every statblock json in the head output against `statblock.schema.json` with Ajv 2019-09. Report checked / passed / failed and each distinct error.
3. Check that the site output is unchanged apart from `movement:` frontmatter (build both, or audit the implementer's kept diff and spot-check at least 5 of the 31 cards for the Movement cell).
4. Mutation-check the new tests: put a literal-dash comparison back for each label in a scratch clone and confirm that a test fails each time.
5. Other consumers of the field: grep v2 (hand-written js), data-sdk-npm, draw-steel-elements and statblock-adapter-gl-pages for anything that needs `movement` present or equal to a dash. Say what each does with a missing key.
6. Read the scc-log and CHANGELOG entries for facts that are wrong or unclear to a reader outside the project.
Out of scope (ruled; do not report): `ev: "-"`, dashes in `features[]` cells, dynamic-terrain dashes.

## 3. Footguns
- `devbox run -c /home/scott/code/steelCompendium/worktrees/sc412-emdash-none -- bash <script file>`. Devbox swallows `$?`, so record exit codes inside a script file, and send output to log files.
- Site build only with v2's `site.yaml`; NEVER `steel-etl site` with pipeline.yaml.
- Private folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc412-r1-review/`. Everything goes there; never key a wait on a file you did not create this run.
- Write tool for scripts, no heredocs; `git -C <abs path>`, no `cd` in compound commands; no `rm` with a variable or glob; no pkill by pattern; never delete `.superpowers/`.
- Each long command is one blocking foreground call; no background jobs or monitors.
- You cannot SendMessage me: end with `STATUS: NEEDS_CONTEXT` and the question if stuck.

## 4. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc412-emdash-none/sc412-r1-review.md`, opening with a summary of 10 lines or fewer (inline if the write is blocked). Findings by severity with file:line, failure scenario and prescribed fix. Final text to the ticket-owner: verdict (LAND or FIX), finding counts, measured numbers, artifact paths.
