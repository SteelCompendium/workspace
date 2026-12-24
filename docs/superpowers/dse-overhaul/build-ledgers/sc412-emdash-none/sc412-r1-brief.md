# SC-412 round 1: implementation brief

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc412-emdash-none/decisions.md` (rulings R1 to R4 bind you).
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc412-emdash-none` ($W below), every submodule on branch `sc412-emdash-none`. Verify you are under it before any write. NEVER write under `/home/scott/code/steelCompendium/workspace/`, except your report in the ledger dir. The workspace-level files (`docs/scc-log.md`, `CHANGELOG.md`) live in YOUR worktree's superproject at `$W/docs/scc-log.md` and `$W/CHANGELOG.md`.
- Bases: steel-etl `cb2f05c`, superproject `cbb6d421`. `git -C <path> fetch origin` in both and rebase onto origin/main if it moved; report the shas.
- Read `$W/steel-etl/AGENTS.md`. Never touch the Linear tracker. Do not push anything. Do not deploy.

## 2. Task
Ticket ask, verbatim: "apply the placeholder → omitted-field rule to every statblock and stop the json emitter writing `null` for absent list fields (`features[].keywords`, `weaknesses`, `immunities`), so every statblock json validates against its schema. Confirm the site renders identically (the renderer already treats empty as "none"), and note it in `docs/scc-log.md`."

The null half already landed in steel-etl `6970c07`. What is left:

A. `steel-etl/internal/content/statblock_parse.go`, `ParseStatblockFields`: Stamina / Size / Movement, With Captain and Free Strike Damage Type compare against literal dashes. Use `isDashPlaceholder` (career.go) for all of them, so "-", "–" and "—" all leave the key out. Do not change `ev`, `cost`, or any `features[]` cell (R2, R3).
B. `steel-etl/internal/content/monster.go`, `parseCompanionStatblock`: remove the now redundant movement clean-up and its comment. Update any other comment or doc the change makes false (check `steel-etl/docs/statblocks.md` near line 371 and the comments in `internal/site/statblock_page.go`).
C. Tests, written to fail first: each of the five labels with each of the three dashes leaves its key out, a real value survives, and a value with an inner hyphen survives. Put them beside the existing ones in `internal/content/empty_list_test.go` or `statblock_parse_test.go`.
D. `$W/docs/scc-log.md`: append a short dated entry (2026-12-24, SC-412) in the file's style: what changed in the data, how many statblocks, that no code changed (registry count as you measured it), that the null half landed on 2026-12-12 in steel-etl#21, and that `ev: "-"` stays on purpose and why. `$W/CHANGELOG.md`: one bullet under `## Unreleased` for people who read the data, modelled on the 2026-12-12 bullet at about line 1792 ("Data: a list with nothing in it is now left out…"). Plain words, no internal jargon.

## 3. Verification (all of it, with numbers)
1. `go build ./... && go vet ./... && go test ./...` in steel-etl: all pass, 0 FAIL.
2. Before/after data diff. Run the full pipeline (`go run ./cmd/steel-etl gen --config pipeline.yaml --all`, in `$W/steel-etl`) once at the base commit and once with your change. It writes into `$W/data/data-unified`, which is scratch; copy the base output to your private folder before the second run. Expected: only `movement` lines are removed, on 31 statblocks, in every format that carries the field, in both `books/` and `unified/`. ANY other changed line needs an explanation (the SCC API json carries a `generated` timestamp; ignore that one). Report files changed per format and per book, and the full set of distinct changed lines.
3. Registry: the same code set before and after (compare the two `classification.json` files); report the count.
4. Schema: validate EVERY statblock json (both `books/` and `unified/`, `type == "statblock"`) against `statblock.schema.json` with Ajv 2019-09 (`ajv` is a dependency of `$W/data-sdk-npm`, `npm ci` there). Load the sibling schemas it `$ref`s. Report files checked, passed and failed, before and after. If anything still fails, list each distinct error with its count and stop short of fixing it: that comes back to me.
5. Site: build the site before and after (`./steel-etl site --config ../v2/site.yaml`; NEVER with pipeline.yaml, which empties the working tree). Diff the two `v2/docs` trees. Expected: the only differences are the `movement:` frontmatter lines of the 31 pages; the card html, search json and every page body are byte-identical. Report the exact diff classes with counts.
6. Clean up the generated dirt. `v2/docs/javascripts` and `v2/docs/stylesheets` are HAND-WRITTEN: never `git checkout -- .` in v2. Use exactly: `git -C $W/v2 clean -fdq docs site`, `git -C $W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C $W/steelCompendium.github.io checkout -- docs/api/v1/`. Then `git -C <repo> status --short` must be empty in the superproject and every submodule, apart from the steel-etl pointer.

Commit steel-etl work inside the submodule BEFORE running gen or site. Commit the two docs in the superproject. Leave the steel-etl pointer bump unstaged; I handle it. Commit messages carry no AI attribution or co-author line of any kind (project rule).

## 4. Footguns
- Toolchain: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc412-emdash-none -- bash <script file>`. Devbox swallows `$?`, so record exit codes from inside a script file, and redirect output to log files (a 600 s silent stream kills agents).
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc412-r1-impl/`. The scratchpad is shared with other agents: put everything in your folder. Never key a wait on a file you did not create this run.
- Use the Write tool for scripts, not heredocs. No `cd` inside compound commands; use `git -C <abs path>`. No `rm` with a variable or a glob. Never pkill by pattern. Never delete `.superpowers/`.
- Run each gate as one blocking foreground call. No background jobs, no monitors.
- You cannot SendMessage me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question.
- Other small finds: fix what is plainly correct and local, and list it under `Drive-by fixes:`; list everything else under `Follow-ups:`.

## 5. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc412-emdash-none/sc412-r1-report.md`, opening with an executive summary of 10 lines or fewer. If that write is blocked, return the report inline. Your final text goes to the ticket-owner, not a human: verdict, shas, measured numbers, and the absolute path of every log and diff you kept.
